#!/usr/bin/env python3
"""
Designs re-run on the MEASURED air supply (hose-only test video IMG_6460.MOV).

Supply (revised 2026-12-05 22:45 UTC; see supply_check.py for the comparison):
  Gauge readings from the video (long thin needle end = pointer; regulated gauge reads
  ~120 = setpoint before the valve opens, which confirms it). Tank and regulated gauges
  stay within ~5 psi of each other, so the regulator was wide open.
  Hose-only decay, least-squares fit to the readings taken while air flowed (4.5-30.5 s):
     P_abs = 123.9 psia * (1 + 0.00279 t)^-6   (rms 0.6 psi)
  This curve is used ONLY to fit the hose friction K below. The earlier fit pinned to the
  static 121 psig reading ran 2-9 psi above every flowing reading.
  Tank during a run: mass balance on a 15 gal tank, polytropic n = 1.2 (GUESS), starting at
  TANK_P0 = 121 psig static (expected event-day start), drained by the engine's own flow.
  With the hose open to air this reproduces the six readings within ~1.1 psi.
  The tank pressure is applied at the hose inlet. Regulator: wide open, no sweep.
Hose: 25 ft x 1/4" ID plus quick-disconnects/fittings, isothermal compressible pipe flow
  m = A P1 sqrt((1 - x^2) / (R T (K - 2 ln x))),  x = P2/P1, choked below x*
  K (friction fL/D + fittings) is fitted so that the hose alone, open to atmosphere,
  passes the mass flow implied by the fitted tank decay (V/(nRT) dP/dt).
  With an engine on the end the hose outlet sits above atmosphere and flow drops.
Engines (same models as before, now fed by the hose):
  compound vane  : compound_ported.py chain (HP inlet kidney + shared transfer hole),
                   offset 0.15-0.30, size x0.5/0.75/1.0 of 22/59 cc, ports one/two-face
  single vane    : one stage with its inlet kidney, offset, size, inlet close
  piston 150 cc  : engine_layouts.py cycle, 2 x single / 1 x double, cutoff, gear (no port model)
Generator: Baldor 2 hp, limits 3,000 rpm / 10 A; vane tips <= 50 m/s.
"""
import math, os, itertools, sys
from multiprocessing import Pool
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import vane_motor as vm
import compound_ported as cp
import engine_layouts as el
from optimize_run import orifice, R, K, PSI

PA = vm.PA
T0 = 294.26
N_POLY = 1.2
V_TANK = 15 * 3.785411784e-3
A_HOSE = math.pi / 4 * (0.25 * 0.0254) ** 2
DUR, DT = 30.0, 0.25
TANK_P0 = 121.0 * PSI + PA          # static tank pressure when the valve opens (event day ~120 psig)
READINGS = [(4.5, 101), (8.5, 92), (12.5, 86), (16.5, 80), (22.5, 72), (30.5, 61)]   # psig, flowing


def p_supply(t):
    """hose-only test decay (fit to the flowing readings); used only to fit K_HOSE"""
    return 123.9 * PSI * (1 + 0.00279 * t) ** -6


def t_supply(t):
    return T0 * (p_supply(t) / p_supply(0)) ** ((N_POLY - 1) / N_POLY)


def _g(x, Kf):
    return math.sqrt(max(0.0, 1 - x * x) / (Kf - 2 * math.log(x)))


def fit_K():
    xs = np.linspace(0.005, 0.999, 4000)
    def mh(P1, T, Kf):
        xstar = xs[np.argmax([_g(x, Kf) for x in xs])]
        return A_HOSE * P1 * _g(max(PA / P1, xstar), Kf) / math.sqrt(R * T), xstar
    Ks = []
    for t in np.arange(1, 29, 1.0):
        P = p_supply(t); T = t_supply(t)
        dPdt = (p_supply(t + 0.01) - p_supply(t - 0.01)) / 0.02
        m_meas = -V_TANK / (N_POLY * R * T) * dPdt
        lo, hi = 1.0, 2000.0
        for _ in range(60):
            Kf = math.sqrt(lo * hi)
            if mh(P, T, Kf)[0] > m_meas:
                lo = Kf
            else:
                hi = Kf
        Ks.append(Kf)
    Kf = float(np.median(Ks))
    xstar = mh(p_supply(0), T0, Kf)[1]
    return Kf, xstar


K_HOSE, X_STAR = fit_K()


def hose(P1, T, P2):
    x = max(P2 / P1, X_STAR) if P1 > 0 else 1.0
    if x >= 1:
        return 0.0
    return A_HOSE * P1 * _g(x, K_HOSE) / math.sqrt(R * T)


class Tank:
    """15 gal tank, polytropic blowdown from P0 (n = N_POLY), drained by the hose flow"""
    def __init__(self, P0=TANK_P0):
        self.P0 = P0; self.m0 = P0 * V_TANK / (R * T0); self.m = self.m0

    def state(self):
        P = self.P0 * (self.m / self.m0) ** N_POLY
        return P, T0 * (P / self.P0) ** ((N_POLY - 1) / N_POLY)

    def drain(self, mdot, dt):
        self.m = max(self.m - mdot * dt, 1e-9)


def hose_only(P0=p_supply(0), dt=0.05, dur=31.0):
    """tank blowdown with the hose open to air: (t, psig) for checking against READINGS"""
    tk = Tank(P0); out = []
    for i in range(int(dur / dt)):
        P, T = tk.state(); out.append((i * dt, (P - PA) / PSI))
        tk.drain(hose(P, T, PA), dt)
    return out


# ---------------- engine demand models ----------------
def gen(W_rev_eta, G, RL):
    """generator speed from per-rev shaft work (already x eta_mech)"""
    tq_g = W_rev_eta * vm.gear_eta(G) / (2 * math.pi) * G
    return max(0.0, (tq_g - vm.TDRAG) * (RL + vm.RW) / vm.KT ** 2)


def make_single_vane(disp, ecc, close, faces):
    Rh = 0.025 * (disp / 42e-6) ** (1 / 3)
    g = cp.geometry(Rh, ecc, disp)
    a, b, mi, mc, _ = vm.coeffs(g, close)
    # close angle: trailing vane where the cell reaches fraction `close`
    e, r, L = g["e"], g["r"], g["L"]; beta = 2 * math.pi / vm.NV
    phi = np.linspace(0, 2 * math.pi, 3601)
    rho = e * np.cos(phi) + np.sqrt(Rh ** 2 - (e * np.sin(phi)) ** 2)
    dA = 0.5 * (rho ** 2 - r ** 2)
    cum = np.concatenate([[0], np.cumsum(0.5 * (dA[1:] + dA[:-1]) * np.diff(phi))])
    f = lambda x: np.interp(x % (2 * math.pi), phi, cum) + cum[-1] * np.floor(x / (2 * math.pi))
    cell = lambda c: f(c + beta / 2) - f(c - beta / 2)
    vmin, vmax = cell(math.pi), cell(0)
    th = next(t for t in np.arange(0, 181, 0.5) if (cell(math.pi + math.radians(t)) - vmin) / (vmax - vmin) >= close - 1e-9)
    a_in = faces * g["kidney"](30, max(th - 30, 35))
    def demand(Pe, T, w):
        w = max(w, 1.0)
        lo, hi = PA, Pe
        for _ in range(26):
            pc = 0.5 * (lo + hi)
            cellflow = max(0.0, (pc * mi - PA * mc) / (R * T)) * w / (2 * math.pi) + orifice(pc, T, PA, g["a_leak"], 0.8)
            if orifice(Pe, T, pc, a_in, cp.CDP) > cellflow:
                lo = pc
            else:
                hi = pc
        pc = 0.5 * (lo + hi)
        m = orifice(Pe, T, pc, a_in, cp.CDP)
        return m, vm.ETA_MECH * max(0.0, a * pc - b * PA), dict(pc=pc)
    return demand, g["tip_r"], dict(Rh=Rh, L=g["L"], e=g["e"], a_in=a_in, close_deg=th - 30)


def make_compound(size, ecc, faces):
    gh = cp.geometry(0.020 * size ** (1 / 3), ecc, cp.DISP_HP * size)
    gl = cp.geometry(0.028 * size ** (1 / 3), ecc, cp.DISP_LP * size)
    kh, kl = gh["kidney"](30, 90), gl["kidney"](30, 67.5)
    geo = dict(gh=gh, gl=gl, ch=vm.coeffs(gh, 0.7), cl=vm.coeffs(gl, 0.5),
               ports={"p": (faces * kh, faces * kl)})
    state = {"Tmid": T0 - 50}
    def demand(Pe, T, w):
        c = cp.chain(Pe, T, w, "p", state["Tmid"], geo)
        if c is None:
            return 0.0, 0.0, {}
        m, ph, p1, p2, W, Tmid = c
        state["Tmid"] = Tmid
        return m, vm.ETA_MECH * W, dict(ph=ph, p2=p2)
    return demand, gl["tip_r"], dict(HP_cc=gh["disp"] * 1e6, LP_cc=gl["disp"] * 1e6, a_in=faces * kh, a_x=faces * kl,
                                     HP=(gh["Rh"] * 2e3, gh["L"] * 1e3, gh["e"] * 1e3), LP=(gl["Rh"] * 2e3, gl["L"] * 1e3, gl["e"] * 1e3))


def make_piston(kind, cutoff, scale=1.0):
    alpha, beta, mv_in, mv_cl = [scale * v for v in el.cycle_coeffs(el.layout(kind), cutoff)]
    def demand(Pe, T, w):
        m = max(0.0, (Pe * mv_in - PA * mv_cl) / (R * T)) * w / (2 * math.pi)
        return m, el.ETA_MECH * max(0.0, alpha * Pe - beta * PA), {}
    return demand, None, {}


def simulate(demand, tip_r, G, RL, record=False, P0=TANK_P0):
    n = int(round(DUR / DT))
    P = np.zeros(n); rec = {k: np.zeros(n) for k in ("ps", "pe", "rpm", "m", "T")} if record else None
    w = 3000 * math.pi / 30
    Imax = rg = tip = 0.0
    tank = Tank(P0)
    for i in range(n):
        ps, T = tank.state()
        for _ in range(6 if i == 0 else 3):
            lo, hi = PA, ps
            for _ in range(22):
                pe = 0.5 * (lo + hi)
                if hose(ps, T, pe) > demand(pe, T, w)[0]:
                    lo = pe
                else:
                    hi = pe
            pe = 0.5 * (lo + hi)
            m, Weta, _ = demand(pe, T, w)
            wg = gen(Weta, G, RL)
            w = 0.5 * w + 0.5 * max(wg * G, 1.0)
        wg = w / G
        I = vm.KT * wg / (RL + vm.RW)
        P[i] = I * I * RL
        Imax = max(Imax, I); rg = max(rg, wg * 30 / math.pi)
        if tip_r:
            tip = max(tip, w * tip_r)
        if record:
            rec["ps"][i] = (ps - PA) / PSI; rec["pe"][i] = (pe - PA) / PSI
            rec["rpm"][i] = w * 30 / math.pi; rec["m"][i] = m; rec["T"][i] = T
        tank.drain(m, DT)
    win = int(round(1 / DT))
    roll = np.convolve(P, np.ones(win) / win, "valid")
    out = dict(avg=P.mean(), E=P.sum() * DT, peak=roll.max(), peak_t=roll.argmax() * DT, Imax=Imax, rg=rg, tip=tip,
               ok=Imax <= vm.IMAX and rg <= vm.RPM_MAX and tip <= 50)
    if record:
        rec["t"] = np.arange(n) * DT; rec["P"] = P; out["rec"] = rec
    return out


def job(args):
    kind = args[0]
    if kind == "compound":
        _, size, ecc, faces, G, RL = args
        d, tr, info = make_compound(size, ecc, faces)
    elif kind == "vane":
        _, disp, ecc, close, faces, G, RL = args
        d, tr, info = make_single_vane(disp, ecc, close, faces)
    else:
        _, layout, cutoff, G, RL, sc = args
        d, tr, info = make_piston(layout, cutoff, sc)
    r = simulate(d, tr, G, RL)
    r["args"] = args; r["info"] = info
    return r


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    print(f"Hose fit: K = {K_HOSE:.1f} (fL/D + fittings), choked below P_out/P_in = {X_STAR:.3f}")
    print("Check, tank balance with the hose open to air vs gauge readings:")
    ho = hose_only()
    for t, p in READINGS:
        pm = min(ho, key=lambda s: abs(s[0] - t))[1]
        print(f"  t={t:4.1f}s model {pm:5.1f} psig, reading {p} psig ({pm - p:+.1f})")
    print(f"Run start: tank {(TANK_P0-PA)/PSI:.0f} psig static, engine attached, tank drains at the engine's flow")
    jobs = []
    jobs += [("piston", k, c, G, RL, sc) for k in ("single", "double") for c in (1.0, 0.7, 0.5, 0.4)
             for G in (0.5, 1.0, 1.5, 2.0, 3.0) for RL in (12, 20, 30) for sc in (0.25, 0.5, 1.0)]
    jobs += [("vane", d * 1e-6, e, c, f, G, RL) for d in (10, 20, 40, 80) for e in (0.15, 0.2, 0.25, 0.3) for c in (0.6, 0.5, 0.4)
             for f in (1, 2) for G in (2.0, 3.0, 4.0, 6.0) for RL in (16, 20, 30)]
    jobs += [("compound", s, e, f, G, RL) for s in (0.25, 0.5, 1.0) for e in (0.15, 0.2, 0.25, 0.3) for f in (1, 2)
             for G in (2.0, 3.0, 4.0) for RL in (16, 20, 30)]
    with Pool(min(16, os.cpu_count() or 4)) as pool:
        res = pool.map(job, jobs, chunksize=2)
    ok = [r for r in res if r["ok"]]
    import pickle
    pickle.dump(res, open(os.path.join(here, "real_supply_results.pkl"), "wb"))

    def show(r):
        a = r["args"]; i = r["info"]
        if a[0] == "piston":
            desc = f"piston {a[1]:<6} {150*a[5]:.0f}cc cutoff {a[2]*100:3.0f}%  G {a[3]:.2f} RL {a[4]}"
        elif a[0] == "vane":
            desc = (f"vane {a[1]*1e6:3.0f}cc off {a[2]:.2f} close {a[3]*100:.0f}% ({i['close_deg']:.0f}deg) {a[4]}-face "
                    f"G {a[5]:.0f} RL {a[6]}  [{i['Rh']*2e3:.0f}mm bore x {i['L']*1e3:.0f}mm, inlet {i['a_in']*1e6:.0f}mm2]")
        else:
            desc = (f"compound x{a[1]} ({i['HP_cc']:.0f}/{i['LP_cc']:.0f}cc) off {a[2]:.2f} {a[3]}-face G {a[4]:.0f} RL {a[5]}"
                    f"  [HP {i['HP'][0]:.0f}x{i['HP'][1]:.0f} e{i['HP'][2]:.1f}, LP {i['LP'][0]:.0f}x{i['LP'][1]:.0f} e{i['LP'][2]:.1f}; "
                    f"inlet {i['a_in']*1e6:.0f}, transfer {i['a_x']*1e6:.0f} mm2]")
        return (f"{desc} -> {r['E']/1e3:5.1f} kJ, avg {r['avg']:5.0f} W, peak {r['peak']:5.0f} W, gen {r['rg']:.0f} rpm, "
                f"{r['Imax']:.1f} A" + (f", tip {r['tip']:.0f} m/s" if r['tip'] else ""))

    best = {}
    for kind in ("compound", "vane", "piston"):
        c = [r for r in ok if r["args"][0] == kind]
        ba = max(c, key=lambda r: r["avg"]); bp = max(c, key=lambda r: r["peak"])
        best[kind] = ba
        print(f"\n== {kind}: best average\n   {show(ba)}\n   best peak\n   {show(bp)}")
    print("\nCompound, best average by offset and ports:")
    for f in (1, 2):
        for e in (0.15, 0.2, 0.25, 0.3):
            c = [r for r in ok if r["args"][0] == "compound" and r["args"][2] == e and r["args"][3] == f]
            if c:
                print("  " + show(max(c, key=lambda r: r["avg"])))
    print("\nSingle vane, best average by offset (two-face ports):")
    for e in (0.15, 0.2, 0.25, 0.3):
        c = [r for r in ok if r["args"][0] == "vane" and r["args"][2] == e and r["args"][4] == 2]
        if c:
            print("  " + show(max(c, key=lambda r: r["avg"])))
    print("\nPiston, best average by cutoff:")
    for co in (1.0, 0.7, 0.5, 0.4):
        c = [r for r in ok if r["args"][0] == "piston" and r["args"][2] == co]
        print("  " + show(max(c, key=lambda r: r["avg"])))

    # ---- plots ----
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.4))
    ho = [s for s in hose_only() if s[0] <= 30]
    ax[0].plot(*zip(*ho), "k-", lw=2, label="hose-only test, tank model")
    ax[0].plot(*zip(*([(0, 121)] + READINGS)), "ko", ms=5, label="gauge readings from video")
    cols = {"compound": "C3", "vane": "C0", "piston": "C2"}
    recs = {}
    for kind, r in best.items():
        a = r["args"]
        if kind == "compound":
            d, tr, _ = make_compound(*a[1:4]); G, RL = a[4], a[5]
        elif kind == "vane":
            d, tr, _ = make_single_vane(*a[1:5]); G, RL = a[5], a[6]
        else:
            d, tr, _ = make_piston(a[1], a[2], a[5]); G, RL = a[3], a[4]
        rc = simulate(d, tr, G, RL, record=True)["rec"]; recs[kind] = rc
        ax[0].plot(rc["t"], rc["ps"], color=cols[kind], ls=":", lw=1.8, label=f"tank, {kind}")
        ax[0].plot(rc["t"], rc["pe"], color=cols[kind], ls="--", lw=1.8, label=f"engine inlet, {kind}")
        ax[1].plot(rc["t"], rc["P"], color=cols[kind], lw=2, label=f"{kind}: avg {r['avg']:.0f} W, peak {r['peak']:.0f} W")
        ax[2].plot(rc["t"], rc["m"] * 1e3, color=cols[kind], lw=2, label=kind)
    tk = Tank(p_supply(0)); hf = []
    for i in range(121):
        Pt, Tt = tk.state(); f = hose(Pt, Tt, PA); hf.append((i * 0.25, f * 1e3)); tk.drain(f, 0.25)
    ax[2].plot(*zip(*hf), "k:", lw=2, label="hose open to air (test)")
    ax[0].set(title="Tank and engine inlet pressure", xlabel="s after valve opens", ylabel="psig", xlim=(0, 30))
    ax[1].set(title="Load power, best design of each type", xlabel="s", ylabel="W", xlim=(0, 30))
    ax[2].set(title="Air flow", xlabel="s", ylabel="g/s", xlim=(0, 30))
    for a_ in ax:
        a_.grid(alpha=0.3); a_.legend(fontsize=8); a_.set_ylim(bottom=0)
    fig.suptitle("Measured supply: 15 gal tank from 121 psig, 25 ft 1/4\" hose, regulator open, Baldor 2 hp")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(os.path.join(here, "results", "real_supply.png"), dpi=120)


if __name__ == "__main__":
    main()
