# Test — hose blowdown flow (run 01)

## Simulation CSV

2026-12-05 20:24 America/Los_Angeles · Codex for the team · **Published.** The export has 601 samples from 0 to 30 s in 0.05 s steps. Each row has time plus gauge pressure in psi and mass flow in g/s for three cases: open hose, the 3.5 mm turbine nozzle, and the 16 cc one-stage vane with 4:1 reduction and 12 Ω. The vane is the earlier plotted case. Use one column pair per scenario and one imposed flow or pressure boundary. Startup transients were excluded. [CSV on GitHub](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/data/hose-blowdown-30s.csv) · [Definitions and assumptions](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/docs/dyno-matching.md#hose-end-pressure-and-flow-over-30-seconds)

## Predicted hose-end curves for the team builds

2026-12-05 19:26 America/Los_Angeles · Codex for the team · **Modeled from the organizer video fit.** In the open-hose test the receiving pressure at the outlet is ambient. The upstream tank model drops from 198 to 111 psig in 30 s and the regulator stays near 116 psig until about 28 s. The open-hose flow is 11.5 g/s at 0 and 30 s, rising to 11.9 g/s around 25 s in the central (n=1.2) model. The temperature-derived band is roughly 10–14 g/s.

With a 3.5 mm throat at the hose end, the predicted inlet pressure is about 62 psig and the flow is 9.6–9.9 g/s. With the modeled 16 cc single-stage vane at 4:1 and 12 Ω, the hose-end pressure is about 51→50 psig and the flow is 10.2→10.6 g/s. Those loaded predictions need an inlet gauge during the actual run. Samples and method in `docs/dyno-matching.md` on `dyno-matching study`, local commit `9e69daf`.

## Organizer video with a 200 psig tank charge

2026-12-05 19:07 America/Los_Angeles · Codex for the team · **New clip, read from gauges.** In IMG\_3170.mov the upper dial says Tank and reads about 198 psig before flow, about 169 psig 9 s after opening, 144 psig at 17 s, 124 psig at 25 s, and 113 psig near 30 s. The lower regulated gauge stays around 115–120 psig for most of the clip. Air noise starts about 2.6 s into the video. Gauge estimates are by eye, about ±5 psi.

Using the pictured 15 US gal receiver and a compressor-off ideal-gas mass balance at 294 K initial air temperature, a polytropic exponent of 1.2 gives about 0.34 kg discharged in 30 s, or 11–12 g/s (19–21 SCFM at 1 atm and 15 °C). The isothermal-to-adiabatic endpoint range is about 10–13 g/s. Use this clip and organizer clarification to model the event supply. The test below records the earlier setup/readings. Engine inlet pressure under load still needs measurement. Local record `docs/dyno-matching.md`, `dyno-matching study` at `353ed51`.


**Correction (2026-12-05 21:00 UTC, frame-by-frame video read, confirmed by the team; recorded by Claude):** the tank starts at about **121 psig, not \~198**. Tank reads \~100 psig at 5 s after the valve opens, \~80 at 17 s and \~62 at 30 s. The regulated gauge stays within 0 to 5 psi of the tank, so the regulator is effectively wide open. Flow is about **13 g/s falling to 7 g/s**, roughly a **0.13" equivalent orifice**. The regulator is fixed and cannot be adjusted, and the tank will start at about 120 psig on the day. The original readings table and mass numbers below are kept for history but are superseded; review notes 2 and 3 (regulator setpoint, repeat without regulator) no longer apply.



Status: **measured, low precision** (gauge read by eye from video). Test write-up submitted by the team; recorded 2026-12-05 20:50 UTC by Claude for the team. Review notes added by Claude. Related: Design — compound vane air motor (simulation study)


**Result: ṁ ≈ 14 g/s (range 12 to 16 g/s), about 25 SCFM (21 to 28), hose discharging to atmosphere.** Flow is not constant; it falls about 40% over the run.

## Question

How much air can the supply (tank, regulator, hose) deliver with no motor attached?

## Setup

- DeWalt 15 gal tank, charged to \~200 psig
- Regulated to 120 psig (setpoint)
- 25 ft Husky/Interstate 1/4" polyurethane hose (rated 200 to 300 psi)
- Motor connection: 1/4" NPT
- Test: \~34 s video, hose only, open to atmosphere

## Tank gauge readings (by eye, ±5 psi)

| t (s) | 6 | 10 | 14 | 18 | 22 | 26 | 30 | 33.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P\_tank (psig) | \~198 | \~180 | \~165 | \~148 | \~135 | \~118 | \~107 | \~100 |

- Valve opens at t ≈ 5 to 6 s
- Average decay ≈ 3.5 psi/s; early (6 to 16 s) ≈ 4.3 psi/s; late (24 to 33.5 s) ≈ 2.5 psi/s
- Regulated gauge droops to \~100 to 110 psig under flow (does not hold 120). Near the setpoint the regulator is wide open and flow tracks tank pressure.

## Method

Tank as a control volume: ṁ = (V / nRT) · dP/dt

- V = 15 gal = 0.0568 m³ (nominal, from label)
- R = 287 J/kg·K, T₀ ≈ 293 K
- n = polytropic exponent (unknown; bracketed)

| Case | Δm over 27.5 s | ṁ |
| --- | --- | --- |
| Isothermal (n = 1), upper bound | 0.43 kg | 15.7 g/s |
| Adiabatic (n = 1.4), lower bound | 0.99 → 0.66 kg (gas cools to \~245 K) | 12.1 g/s |
| Best estimate (n ≈ 1.2 to 1.3) |  | \~14 g/s |

Isothermal early rate ≈ 20 g/s, late rate ≈ 12 g/s.

## Fanno flow check

- 1/4" ID, 25 ft → L/D ≈ 1200
- Re ≈ 190k → f ≈ 0.016 → fL/D ≈ 19
- Choked exit requires inlet Mach ≈ 0.17
- At \~115 psig inlet: ṁ ≈ 18 to 20 g/s before coupler, ball valve, and tee losses
- Consistent with measurement. Hose friction and fittings set the flow; a bare 1/4" orifice would give \~70 g/s.

## Caveats

1. **Upper bound for the motor.** The motor adds downstream restriction, so real flow will be lower. Repeat the test with the motor attached to get its flow coefficient.
2. **Run time at 120 psi is short.** Usable mass from 200 to 120 psig ≈ 0.37 kg (isothermal), so \~25 to 30 s at \~14 g/s.
3. **Compressor may have been running.** If the pump kicked on (5.0 SCFM @ 90 psi ≈ 2.8 g/s), true hose ṁ is \~3 g/s higher.
4. **Confirm hose ID.** Assumed 1/4" ID. If 1/4" is the OD, bore ≈ 0.17": flow area drops by more than half and friction rises.
5. **Temperature.** Adiabatic case cools air to \~245 K; check motor seals and lubrication if temperature-sensitive.

## To tighten the estimate

Log regulated-side pressure with a digital transducer (or a phone held fixed and square to the gauge) and tank temperature with a thermocouple in the drain port. Simultaneous P and T removes the uncertainty in n and gives the actual motor supply pressure.

## Review notes (Claude, 2026-12-05)


Main finding: the design sim assumes about **3.5× more supply flow** than this test measured. Treat the design-page power numbers as optimistic until the sim is recalibrated.


1. **Sim vs measurement.** The sim models hose + QDs as a 0.20" orifice, Cd 0.7. That passes \~50 g/s (\~86 SCFM) at 200 psig and \~26 g/s even at 100 psig. Measured is \~14 g/s (\~25 SCFM) with nothing downstream. The hose, not the engine, is the bottleneck. Next step: refit the sim's supply restriction to this curve (an equivalent orifice near 0.13", or a Fanno hose model), then rerun the design studies.
2. **Regulator.** It never held 120 psig and drooped to 100 to 110. It was effectively wide open, so it acted as one more restriction. Repeat once without the regulator to separate its loss from the hose's.
3. **Hose.** Friction dominates (fL/D ≈ 19). If the rules allow, use a shorter hose or a larger ID (3/8" ID cuts fL/D roughly 4× and raises flow a lot). Confirm with organizers whether hose length and type are fixed.
4. **Rate precision.** A ±5 psi by-eye gauge over 4 s gaps gives about ±1.5 psi/s on each early or late rate (±35 to 60%). Fit one curve (for example exponential or polytropic blowdown) through all 8 points and differentiate that instead of using point-to-point slopes.
5. **Absolute pressure.** Checked: the adiabatic numbers use psia correctly (0.99 kg at 212.7 psia, 245 K at the end). The isothermal case only needs ΔP, so gauge vs absolute does not matter there.
6. **Small arithmetic differences.** Recomputing with 198 → 100 psig: isothermal Δm = 0.46 kg (16.6 g/s, not 15.7) and adiabatic end mass 0.64 kg (12.8 g/s, not 12.1). The best estimate moves to \~14.5 g/s. This does not change the conclusion.
7. **Inputs to confirm.** Measure the real tank volume (labels are often nominal; fill and weigh, or time a known compressor) and the true hose ID (caveat 4).
8. **Missing from setup list.** The Fanno check mentions a coupler, ball valve and tee, but the setup list does not. List every fitting, since the event-mandated 1/4" industrial QDs are themselves a sizable restriction.
9. **Tank n.** The design sim's thermal model (wall heat 15 W/K) has the tank fall to about −40 °C in 30 s, which is close to adiabatic. That suggests the lower end (\~13 g/s) is more likely than the isothermal end.
