# Research — vane motor CFD vs lumped model (OpenFOAM, preliminary)


Status: **preliminary, simulation only. All sweep runs finished.** Updated 2026-12-06 06:20 UTC by Claude Code for the team (first recorded 2026-12-05 23:18 UTC). Code: `src/openfoam/vane/` and `docs/openfoam-vane-cfd.md` on branch `original OpenFOAM setup branch` (local, **not yet committed or pushed**: git author identity is not set on this machine). Compared against the lumped model on `air-motor design study branch`. Operating points come from commit 4a2d6e6 (tank-balance supply).


## Compact 2:1 OpenFOAM starter

2026-12-05 21:20 America/Los_Angeles · Codex for the team · **Mesh and solver startup verified.** Published separate 3D frozen-rotor cases for the 22.5/54 cc design, six vanes per stage, 14° reference phase. They include the axial port windows, vane slots, tip gaps and axial end clearances. Foundation 11 imported both meshes, passed the basic mesh check and completed short solver smoke runs (74,217 HP cells and 137,714 LP cells). Gap cells are highly non-orthogonal on these coarse meshes. Locally refine the clearances and establish convergence before estimating leakage. Use moving vanes and coupled stage boundaries for full-cycle torque and power. [Build and run instructions](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/b3da112134371d34c9663e0fdf121f702acb0700/src/openfoam/compact-vane/README.md)

## Question

Do the lumped (ideal-cycle) estimates for the sliding-vane motor hold up when the flow is actually simulated? Which parts of the estimate can a CFD model confirm, and which can it not?

## Short answer

- **Power: confirmed.** For the buildable designs (offset 0.15, gap 0.03 mm) the simulated gas power is within 2% of the model: 409 W against 415 W for 22/59 cc, 433 W against 428 W for 16/44 cc.
- **Air use: not confirmed, and this model cannot confirm it.** The simulation uses 4.8 to 5.5 g/s where the model says 7.8 g/s. The difference is leakage across the end faces, which a 2D model does not contain.
- **The vane-versus-piston choice rests on that end-face leakage.** This CFD neither supports nor contradicts it. A bench leak test or a 3D model is needed.

## Setup

- OpenFOAM 11 (Docker, WSL2), `foamRun -solver fluid`: transient, compressible, laminar, perfect gas.
- **2D model of one stage** with the real axial length, so torque and mass flow are in real units. About 6,700 cells.
- The rotor mesh rotates and stretches with the rotor (custom mesh-motion library). Port stubs are stationary and joined through a sliding interface on the stator.
- **Fixed operating point** per run: inlet total pressure, back pressure, temperature and rpm are taken from the lumped model at one instant. It is not a 30 s run.
- HP and LP stages are run separately, with the interstage pressure taken from the lumped model.
- Each result is compared with two estimates at the same operating point:
  - **est-2D**: the lumped formulas with the CFD's geometry (2 mm vanes, seal clearance) and only the leak paths a 2D model has (vane tips: area 2 × L × gap).
  - **model**: the team's lumped model as written (zero-thickness vanes, full leak area gap × (2L + 8e + 4rβ), which includes the end faces).
- "Indicated power" means gas work on the rotor, before the 0.70 mechanical efficiency and the gear and generator losses. All numbers below are simulated or modelled. Nothing is measured.

## Sweep results (gap 0.03 mm)

All cases ran 1.5 revolutions and are converged: torque and flow change by about 2% or less between successive averaging blocks, and inlet and outlet flow agree within 3%.

*Notion figure: vane-cfd-sweep-summary.png.* [Related figure in the public CFD repository](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/blob/25f885eca4c94e55e52cd74e4c60a125c55608ea/software/src/openfoam/vane/results/summary.png)

Power is HP + LP. Flow in the chart is the HP inlet flow. "Estimate, as designed" is the team's model.

### Both stages together

| Design | Point | Buildable | Indicated power, CFD | est-2D | Model | CFD / model | CFD flow, HP / LP | Model flow |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 22/59 cc, offset 0.15 | t = 0 s, 3,489 rpm | yes | 409 W | 404 W | 415 W | 0.98 | 4.81 / 5.44 g/s | 7.85 g/s |
| 22/59 cc, offset 0.15 | t = 15 s, 2,721 rpm | yes | 260 W | 253 W | 264 W | 0.99 | 3.63 / 4.11 g/s | 6.26 g/s |
| 16/44 cc, offset 0.15 | t = 0 s, 4,892 rpm | yes | 433 W | 425 W | 428 W | 1.01 | 4.86 / 5.54 g/s | 7.81 g/s |
| 22/59 cc, offset 0.20 | t = 0 s, 3,613 rpm | no | 403 W | 402 W | 443 W | 0.91 | 4.94 / 4.99 g/s | 7.84 g/s |
| 22/59 cc, offset 0.30 | t = 0 s, 3,698 rpm | no | 362 W | 370 W | 462 W | 0.78 | 4.30 / 4.34 g/s | 7.84 g/s |

### Per stage

| Design | Point | Stage | Pressure in → out (psig) | Power CFD / est-2D / model (W) | Flow CFD / est-2D (g/s) | Model flow (of which leak) |
| --- | --- | --- | --- | --- | --- | --- |
| 22/59 cc, offset 0.15 | t = 0 s | HP | 45.8 → 19.3 | 178 / 167 / 184 | 4.81 / 5.23 | 7.85 (3.56) |
|  |  | LP | 19.3 → 0 | 230 / 237 / 232 | 5.44 / 5.99 | 7.85 (2.78) |
| 22/59 cc, offset 0.15 | t = 15 s | HP | 38.4 → 15.2 | 123 / 115 / 127 | 3.63 / 3.98 | 6.26 (3.20) |
|  |  | LP | 15.2 → 0 | 137 / 138 / 137 | 4.11 / 4.55 | 6.26 (2.56) |
| 16/44 cc, offset 0.15 | t = 0 s | HP | 47.1 → 21.2 | 178 / 166 / 182 | 4.86 / 5.32 | 7.81 (3.25) |
|  |  | LP | 21.2 → 0 | 256 / 260 / 246 | 5.54 / 6.16 | 7.81 (2.52) |
| 22/59 cc, offset 0.20 | t = 0 s | HP | 46.0 → 17.9 | 194 / 184 / 209 | 4.94 / 4.94 | 7.84 (3.36) |
|  |  | LP | 17.9 → 0 | 210 / 218 / 234 | 4.99 / 5.59 | 7.84 (2.57) |
| 22/59 cc, offset 0.30 | t = 0 s | HP | 46.2 → 16.9 | 196 / 187 / 227 | 4.30 / 4.46 | 7.84 (3.21) |
|  |  | LP | 16.9 → 0 | 166 / 183 / 235 | 4.34 / 4.91 | 7.84 (2.44) |

### What each case shows

- **22/59 cc, offset 0.15, start of run (the buildable baseline).** Power matches the model within 2%. Flow is 39% below the model in the HP stage and 31% below in the LP stage.
- **Same design at t = 15 s.** Lower pressure and speed. Power still matches within 1%, so the agreement is not tied to one operating point.
- **16/44 cc, offset 0.15 (the team's current buildable pick).** Smaller and faster. Slightly more power than 22/59 cc at the same air flow, in the CFD and in the model.
- **Offset 0.20 and 0.30 (not buildable, for the trend only).** The model says power rises with offset (415 → 443 → 462 W). The CFD says it falls (409 → 403 → 362 W). est-2D shows the same fall, so the cause is geometry, not a flow effect: the CFD has 2 mm vanes and the same port angles at every offset. The ports were not re-timed for each offset, so this is not a like-for-like test of the model's trend.

## Checks on the baseline (HP stage, 22/59 cc, offset 0.15)

| Run | Torque | Flow in / out |
| --- | --- | --- |
| Default (Courant limit 2, 6,692 cells) | 0.4879 N·m | 4.81 / 4.90 g/s |
| Courant limit 1 | 0.4891 N·m | 4.72 / 4.72 g/s |
| Finer mesh (16,301 cells) | 0.4882 N·m | 4.87 / 4.83 g/s |
| Transonic pressure equation | 0.4890 N·m | 4.83 / 4.70 g/s |

Torque varies by 0.3% and flow by about 3% across the four runs. The default settings are good enough for this comparison.

*Notion figure: vane-cfd-baseline-hp.png.* [Related figure in the public CFD repository](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/blob/25f885eca4c94e55e52cd74e4c60a125c55608ea/software/src/openfoam/vane/results/sw_s100_e15_g30_t0_hp.png)

Bottom panel: the simulated chamber pressure follows the ideal cycle the model assumes (fill at inlet pressure, cut-off near 115°, expansion to back pressure). One difference: the cell is recompressed to about 38 psig just before the seal line, after the exhaust port closes. The model leaves that out.

## Small gaps (0.015 and 0.0075 mm)

**Gap 0.015 mm, rerun with two cells across the gap (valid, added 02:20 UTC).** 22/59 cc, offset 0.15, start of run, 4,103 rpm. Inlet and outlet flow agree within 0.2% (HP) and 2.3% (LP).

| Stage | Pressure in → out (psig) | Power CFD / est-2D / model (W) | Flow CFD / est-2D (g/s) | Model flow (of which leak) |
| --- | --- | --- | --- | --- |
| HP | 52.4 → 19.3 | 271 / 253 / 281 | 5.38 / 5.77 | 7.63 (2.00) |
| LP | 19.3 → 0 | 261 / 273 / 280 | 5.63 / 6.39 | 7.63 (1.42) |
| Both |  | 532 / 526 / 561 | 5.38 / 5.63 (HP / LP) | 7.63 |

CFD power is 5% below the model (532 against 561 W). Flow is again 26 to 30% below the model, for the same end-face reason. HP and LP flows differ by 5% here.

**Gap 0.0075 mm (added 06:20 UTC, medium to low confidence).** 22/59 cc, offset 0.15, start of run, 4,421 rpm. The HP stage was rerun with two cells across the gap; its inlet and outlet flow still disagree by 5%. The LP stage has only one cell across the gap (4% disagreement) and was not rerun.

| Stage | Pressure in → out (psig) | Power CFD / est-2D / model (W) | Flow CFD in / out (g/s) | est-2D flow | Model flow (of which leak) |
| --- | --- | --- | --- | --- | --- |
| HP (two cells) | 56.2 → 19.1 | 326 / 309 / 345 | 5.60 / 5.90 | 6.10 | 7.49 (1.06) |
| LP (one cell) | 19.1 → 0 | 268 / 286 / 300 | 5.89 / 6.13 | 6.57 | 7.49 (0.72) |
| Both |  | 594 / 595 / 645 |  |  | 7.49 |

CFD power is 8% below the model (594 against 645 W). Flow is 18 to 25% below the model. At this gap the model's own leak is small, so the two are closer than at 0.03 mm.

### First attempt with one cell across the gap: not valid

These ran with one cell across the tip gap. The flow results are not believable: HP inlet flow of 8.7 and 10.6 g/s (more than the model's total), with inlet and outlet flow disagreeing by 7% and 13%. Do not use them.

| Design | Stage | Power CFD / est-2D / model (W) | Flow |
| --- | --- | --- | --- |
| 22/59 cc, offset 0.15, gap 0.015 mm | HP | 250 / 253 / 281 | invalid |
|  | LP | 233 / 273 / 280 | invalid |
| 22/59 cc, offset 0.15, gap 0.0075 mm | HP | 304 / 309 / 345 | invalid |
|  | LP | 268 / 286 / 300 | low confidence |

The power numbers are shown for reference only. They are less sensitive to the gap flow, but they come from the same runs, so treat them as low confidence. The reruns above replace the HP rows and the 0.015 mm LP row. The 0.0075 mm LP row is the same run as in the table above.

## Findings (preliminary)

1. **The ideal-cycle power estimate is confirmed for the buildable designs.** CFD power is within 2% of the model for both stages together, at the start of the run and at t = 15 s. Per stage, CFD is within 7% of est-2D (HP is 7% above, LP is 1 to 3% below).
2. **Tip leakage is not worse than the model assumes.** CFD flow is 0 to 12% below est-2D at gap 0.03 mm (8 to 10% for the buildable designs). The CFD cannot separate "less leak" from "less filling", so this is an upper bound, not a measured leak.
3. **The CFD cannot confirm most of the model's leakage.** About 78% of the model's leak area is on the end faces (the 8e + 4rβ terms). The model's 2.5 to 3.6 g/s of leak per stage is the difference between 4.8 and 7.85 g/s. The vane-versus-piston recommendation rests on it.
4. **HP and LP do not pass the same flow at the model's interstage pressure.** At offset 0.15 the LP stage takes 13% more than the HP stage delivers (5.44 against 4.81 g/s). In a coupled machine the interstage pressure would settle below the model's 19.3 psig. That moves work from the LP stage to the HP stage. The effect on total power is not known from these runs.
5. **Time step and gap resolution matter for flow.** A Courant limit of 5 gives noisy inlet flow about 80% too high. One cell across the tip gap gives flow that does not balance. Use a Courant limit of 2 and two cells across the gap. Torque is much less sensitive to both.

## Earlier runs (before the sweep)

| Case | Operating point | Power CFD / est-2D / model | Flow CFD / est-2D / model |
| --- | --- | --- | --- |
| HP stage, 22 cc, offset 0.30, gap 0.03 mm | 4,095 rpm, 49.8 → 18.6 psig | 229 / 221 / 250 W | 5.03 / 5.15 / 8.42 g/s |
| Single vane, 20 cc, offset 0.35, gap 0.03 mm (Courant limit 5, low confidence) | 10,642 rpm, 35.1 → 0 psig | 481 / 511 / 564 W | 6.5 / 6.56 / 9.32 g/s |

## Limitations

- 2D: no end-face leakage, no real kidney ports. Ports are radial slots with a throat of area Cd × port area (Cd 0.7), so port loss is imposed, not predicted.
- Vane thickness 2 mm and seal clearance (gap + 0.03 mm) are assumptions. Vanes are wedge-shaped in the model.
- Laminar, no turbulence model. Tip gap resolved with two cells.
- No vane friction or mechanical losses. Stages are not coupled.
- Fixed operating points only. Nothing here is measured.

## How to run

From WSL: `python3 src/openfoam/vane/vanecfd.py run NAME --preset hp --set gap=0.015e-3`, then `status`, `post NAME`, `table NAME ...`. Use `queue jobs.json` for many cases. A run takes 45 to 90 minutes on 3 to 4 cores; about a dozen cases fit on this machine at once. GPU acceleration was checked and is not worthwhile: the mesh is far too small and OpenFOAM 11 has no GPU solvers. Details: `docs/openfoam-vane-cfd.md`.

## Next steps

1. Optional: rerun the 0.0075 mm gap LP stage with two cells across the gap (about 6 h).
2. Decide how to settle end-face leakage: a bench leak test (stall leak-down) or a 3D model. This is the open question behind the vane-versus-piston choice.
3. Couple the HP and LP stages, or iterate the interstage pressure until the two flows match.
4. Commit and push the code once the git author identity is set.
