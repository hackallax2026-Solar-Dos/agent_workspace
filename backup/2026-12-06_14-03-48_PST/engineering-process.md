# Engineering process — design iterations and results (presentation source)


**Purpose:** one page that tells the story of how the team's design and its predicted performance changed, for the final presentation. Written 2026-12-06 21:20 UTC by Claude Code for the team, from the Notion records and GitHub branches listed at the bottom.  **Read this first:** every power number here is **simulated** unless it says measured. The only measurements on record are the air-supply (hose blowdown) tests. No bench test of a built engine is recorded in Notion as of this timestamp. If one exists, add it and lead with it.


## The story in six lines

1. **We started with a model, not a guess.** A lumped simulation of tank, hose, engine, generator and load ranked every engine type. First answer: a compound vane motor, about 1,046 W average.
2. **We measured the air supply and the model was wrong.** The hose delivers about 3.5 times less air than assumed. Predicted power fell from about 1 kW to about 180 to 270 W.
3. **We audited our own model and found two more errors** in how it treated the tank. Fixing them made the supply model match all six gauge readings within ±1.1 psi.
4. **We found the real lever: leakage.** Air that leaks past the vanes does no work. Halving the leak gap is worth more than any change in size or shape.
5. **We cross-checked the model with CFD.** A moving-mesh OpenFOAM model built in one evening agrees with the model's power within 2%. It also showed which part of the model it cannot confirm (end-face leakage).
6. **We optimised what was left.** About 41,000 simulated designs for port timing, vane count and size, then generator and gearing, led to a compact two-stage vane motor sized for what a one-day build can seal.

## The challenge

- A compressed-air engine drives a DC motor as a generator for one 30 s run.
- Score: electrical power in the load resistor, P = V²/R, as the 30 s average and the best 1 s peak.
- Air: one 15 gal tank, compressor off during the run, through 25 ft of 1/4 in hose.
- Generator: one of four motors; a gearbox is allowed. Load: resistor bank.
- Source: Requirements — Hackallax Challenge Specs

## Iteration timeline

Times are UTC. "Predicted" is the 30 s average electrical power of the best design at that step.

| # | When | What we did | What we learned | Predicted |
| --- | --- | --- | --- | --- |
| 0 | Dec 5 | First tank blowdown script | An open port empties the tank in about 4 s. The engine must meter the air | n/a |
| 1 | Dec 5 | Full system model: tank thermal model, regulator, engine cycle, generator, load. Compared full admission, early cut-off, piston, single vane, compound vane, split generators | Closing the inlet early (cut-off) raises power from about 560 W to 940 W. Tank cooling costs about 15%. Baldor 2 hp is the only generator that can absorb the power | **1,046 W** compound vane (piston 1,012 W, single vane 964 W) |
| 2 | Dec 5 20:50 | **Measured** the supply: hose blowdown, gauge read from video | Flow is about 13 falling to 7 g/s. The model assumed about 3.5 times more. The hose is the bottleneck, not the engine | all earlier numbers marked optimistic |
| 3 | Dec 5 21:25 | Reran every design on the measured supply | Only about 55 psig reaches the engine. Power drops about 4 times. The piston now leads | piston 273 W, compound vane 182 W |
| 4 | Dec 5 21:31 | Asked why the vane lost more than the piston | Work per gram of air: piston 43 J/g, vane 27 J/g. 3.4 of 8.8 g/s leaks past the first stage. Leak gap 0.03 → 0.015 → 0 mm gives 182 → 244 → 315 W | leakage identified as the lever |
| 5 | Dec 5 22:30 | Audited our own supply model | Two errors found. The decay curve was pinned to the reading before the valve opened. The tank was assumed to drain at the open-hose rate even with an engine attached. A tank mass balance fixes both and matches six readings within ±1.1 psi | piston 266 W, vane 149 W |
| 6 | Dec 5 22:30 | Added a buildability rule (each vane keeps 40% of its length in its slot) | Only a rotor offset of 0.15 can hold its vanes. The best-looking designs were not buildable | buildable vane 152 W |
| 7 | Dec 5 23:00 to Dec 6 06:20 | Built a CFD model of one vane stage (OpenFOAM) and ran the sweep designs through it | Power agrees with the model within 2%. Air use does not: the 2D CFD has no end-face leakage. See the CFD section | model power confirmed |
| 8 | Dec 6 01:10 | Swept vane count, port positions and rotor geometry: about 35,000 designs | 8 vanes per stage. Inlet closing angle is the only port edge that matters much | vane 151 → 171 W |
| 9 | Dec 6 02:09 | Swept size for 30 s energy: 6,498 designs | Displacement and the ratio between stages matter. Bore and offset barely do. Best energy 5.20 kJ | vane 173 W |
| 10 | Dec 6 03:01 | Matched generator, gearing and load resistor | The 1 hp Baldor has less drag than the 2 hp and does as well at these power levels | vane 179 W (1 hp, 4:1, 6 Ω) |
| 11 | Dec 6 03:07 | New organizer video and clarification on the supply | Tank charged to about 200 psig with a 120 psig regulator, not 121 psig. Open-hose flow about 11 to 12 g/s, held for the whole run | vane 392 W, piston 475 W |
| 12 | Dec 6 03:26 | **Team decision (accepted):** rotary vane is the primary build, a simple turbine is the backup | Planning range for a one-day vane build: 200 to 300 W; 300 to 400 W is a strong result | single-stage vane 316 W |
| 13 | Dec 6 04:24 to 04:29 | Sized a direct-drive two-stage vane, then a compact version with a 2:1 reduction | Halving the displacement and doubling the speed keeps the power, shortens the stack from 65 to 50.8 mm and makes the end faces easier to seal | **345 W** at a 0.03 mm gap; 242 W at 0.05 mm; 147 W at 0.075 mm |
| 14 | Dec 6 04:48 to 05:46 | Port windows, clearances, vane and slot dimensions, printed fit-trial plan, air-pressure vane bias for start-up | Design is ready for fit trials. Sealing and start-up are bench questions | build inputs |

## How the prediction moved

Data for a chart. 30 s average / best 1 s peak, electrical watts, simulated.

| Step | Supply assumed | Compound vane | Piston |
| --- | --- | --- | --- |
| First model (guessed supply) | 200 psig tank, hose as a 0.20 in orifice, adjustable regulator | 1,046 / 1,940 | 1,012 / 1,740 |
| Measured hose curve | 121 psig start, measured decay | 182 / 310 | 273 / 410 |
| Supply model corrected (tank balance) | 121 psig start | 149 / 230 | 266 / 360 |
| Buildable design, re-optimised gear and load | 121 psig start | 152 / 233 | 267 / 360 |
| Port timing and 8 vanes | 121 psig start | 171 / 256 | 267 / 360 |
| Size sweep | 121 psig start | 173 / 256 | 267 / 360 |
| 1 hp Baldor, 4:1, 6 Ω | 121 psig start | 179 / 264 | 263 / 357 |
| Organizer-clarified supply | about 200 psig tank, 120 psig regulator | 392 / 399 | 475 / 484 |
| Compact two-stage vane, 2:1, 12 Ω | about 200 psig tank, 120 psig regulator | 345 at 0.03 mm gap | not rerun |

Two things to say about this table:

- The big moves came from **better information about the supply**, down and then up. The engine changes are worth tens of watts each.
- Within one supply assumption, our own design work took the buildable vane from 149 W to 179 W (+20%).

## The lever: leak gap

Same design, same supply, only the effective leak gap changes (simulated average power).

| Design and supply | 0.03 mm | 0.015 mm | 0.0075 mm |
| --- | --- | --- | --- |
| Buildable two-stage vane 16/44 cc, 121 psig supply | 152 W | 223 W | 265 W |

| Design and supply | 0.03 mm | 0.05 mm | 0.075 mm |
| --- | --- | --- | --- |
| Compact two-stage vane 22.5/54 cc, 2:1, clarified supply | 345 W | 242 W | 147 W |
| Direct-drive two-stage vane 45/108 cc, clarified supply | 340 W | 219 W | 117 W |

This is why the final design is small and fast: smaller end faces are easier to make flat, and the compact version loses less power as the gap grows.

## Cross-check with CFD

**Why:** the lumped model assumes an ideal pressure cycle and a simple leak formula. We wanted an independent check before trusting its rankings.

**What we built (about 7 hours, Dec 5 to 6):**

- OpenFOAM 11 in Docker. A 2D model of one vane stage with the real axial length, so torque and flow are in real units.
- A custom mesh-motion library: the mesh rotates with the rotor and stretches so each chamber follows the housing.
- Stationary inlet and exhaust ports joined through a sliding interface.
- A driver that generates a case from design parameters, runs many cases in parallel, and prints CFD against the model at the same operating point.

**How the CFD itself improved:**

| Problem | What we found | Fix |
| --- | --- | --- |
| First runs were far too slow | The mesh-flux solver hit its 1,000-iteration cap every time step | Changed the solver and dropped an unneeded correction step. A run now takes 45 to 90 minutes |
| Air flow 80% too high and noisy | Time step too large (Courant limit 5). Torque was only 6% off, so it looked plausible | Courant limit 2. Checked against a limit of 1: torque changes 0.3% |
| Small-gap cases did not conserve mass (7 to 13% imbalance) | One cell across the vane tip gap is not enough | Two cells. Imbalance fell to 2% |
| Wanted GPU speed-up | The mesh is about 6,700 cells, far too small to benefit, and OpenFOAM 11 has no GPU solvers | Ran 10 to 12 cases side by side on the CPU instead |

**Result (two-stage vane, offset 0.15, start-of-run operating point, gas power for both stages):**

| Leak gap | CFD | Lumped model | CFD / model |
| --- | --- | --- | --- |
| 0.03 mm, 22/59 cc | 409 W | 415 W | 0.98 |
| 0.03 mm, 22/59 cc, at t = 15 s | 260 W | 264 W | 0.99 |
| 0.03 mm, 16/44 cc | 433 W | 428 W | 1.01 |
| 0.015 mm, 22/59 cc | 532 W | 561 W | 0.95 |
| 0.0075 mm, 22/59 cc (lower confidence) | 594 W | 645 W | 0.92 |

*Notion figure: cfd-vs-model-summary.png.* [Related figure in the public CFD repository](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/blob/25f885eca4c94e55e52cd74e4c60a125c55608ea/software/src/openfoam/vane/results/summary.png)

*Notion figure: cfd-baseline-pressure-cycle.png.* [Related figure in the public CFD repository](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/blob/25f885eca4c94e55e52cd74e4c60a125c55608ea/software/src/openfoam/vane/results/sw_s100_e15_g30_t0_hp.png)

Bottom panel of the second figure: the simulated chamber pressure (blue) lies on the ideal cycle the model assumes (dashed).

**What the CFD told us:**

- **The power model is sound.** Two independent methods agree within 2% for the buildable designs.
- **Air use is the open question.** The CFD uses 4.8 to 5.5 g/s where the model says 7.8 g/s. The difference is leakage across the rotor end faces, about 78% of the model's leak area, which a 2D model does not contain. So the CFD supports the power estimate but cannot confirm the leakage estimate.
- **The two stages are not perfectly matched.** At the model's interstage pressure the second stage takes 13% more air than the first delivers.
- Gas power is before mechanical, gear and generator losses, so it is higher than the electrical numbers elsewhere on this page.

Full record: Research — vane motor CFD vs lumped model (OpenFOAM, preliminary)

## Where the design ended up

Proposed build (simulated, not yet bench-verified on record):

| Item | High-pressure stage | Low-pressure stage |
| --- | --- | --- |
| Displacement | 22.5 cc/rev | 54 cc/rev |
| Housing bore | 48.0 mm | 64.0 mm |
| Rotor diameter | 41.12 mm | 53.60 mm |
| Rotor offset | 3.36 mm | 5.12 mm |
| Active length | 23.3 mm | 27.5 mm |
| Vanes | 6, each 3.00 mm thick | 6, each 3.00 mm thick |
| Inlet / exhaust window (from the seal line, in the direction of rotation) | 30 to 95° / 205 to 325° | 30 to 75° / 205 to 325° |

- Both stages on one shaft, 2:1 reduction to the 1 hp Baldor, 12 Ω load. About 4,000 rpm at the vane shaft and 2,000 rpm at the generator.
- Predicted 345 W average at a 0.03 mm effective leak gap.
- Backup: a simple turbine with a 3.5 mm nozzle (about 62 psig at the nozzle, 9.6 to 9.9 g/s).
- Earlier candidate with drawings and a dimension list: 16/44 cc, 8 vanes, 5:1 to the 2 hp Baldor.

## What is measured, simulated and assumed

| Kind | Items |
| --- | --- |
| Measured (low precision, gauges read from video) | Open-hose supply flow and tank pressure decay |
| Simulated | Every power, torque, speed and engine air-flow number on this page |
| Assumed | Leak gap (0.03 mm), mechanical efficiency (0.70), vane friction, vane retention rule, discharge coefficients |
| Not yet on record | Bench power, start-up behaviour, real leak gap, pressure at the engine inlet under load |

## Engineering practices worth showing

- **Measure the thing you guessed first.** One 30 s hose test changed the answer by a factor of four.
- **Audit your own model.** We found and fixed two errors in our supply model and one wrong reading of the tank pressure, and recorded each correction instead of overwriting it.
- **Check a model with a different kind of model.** The CFD agreed on power and exposed what neither model can prove.
- **Check the checker.** Time-step, mesh and solver checks on the CFD caught two results that looked plausible and were wrong.
- **Find the lever before optimising.** Leak gap outweighs every geometry choice, so the design was shaped around sealing.
- **Design for what can be built in a day.** A buildability rule removed the best-looking designs early.
- **Keep a shared record.** Three people and several AI agents worked in parallel from one Notion home and one GitHub repository, with every result labelled measured, simulated or assumed.

## Suggested slide outline

1. The challenge and how it is scored.
2. Our approach: model first, measure early, verify, then build.
3. First model and first answer (about 1 kW).
4. The hose test: reality is 3.5 times less air. Use the prediction table.
5. Finding the lever: leakage. Use the leak-gap table.
6. Checking the model with CFD. Use the two figures and the CFD table.
7. Optimising: 41,000 designs, generator and gearing.
8. The final design and why it is compact.
9. Test result (add when available) against the prediction.
10. What we would do next.

## Figures available

- CFD against the model, and the CFD pressure cycle: on this page.
- [Supply rerun plot](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/95e0093/src/air-motor-sim/results/real_supply.png)
- [Port timing and vane count sweep](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/95e0093/src/air-motor-sim/results/port_vane_sweep.png)
- [Size sweep for 30 s energy](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/95e0093/src/air-motor-sim/results/size_sweep.png)
- [Drawing of the 16/44 cc design](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/95e0093/src/air-motor-sim/results/compound_drawing.png)
- [Compact vane assembly sketch](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/b3da112134371d34c9663e0fdf121f702acb0700/docs/diagrams/compact-vane-2-to-1.svg)
- [Vane pressure-bias cutaway](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/3e9498eadf5e4e6f19d02950592d5db2de7d4942/docs/diagrams/vane-pressure-bias.svg)
- [Modelled 30 s hose curves, CSV](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/data/hose-blowdown-30s.csv)

## Sources

- Design — compound vane air motor (simulation study): every design step and number in the timeline.
- Test — hose blowdown flow (run 01): the supply measurements and both corrections.
- Research — vane motor CFD vs lumped model (OpenFOAM, preliminary): CFD setup, tables and limits.
- Parts inventory — Hackallax air engine
- GitHub: lumped model on `air-motor design study branch` (commit 95e0093); generator matching, compact design and 3D CFD starter cases on `dyno-matching study` (commit 3e9498e); CFD model on `original OpenFOAM setup branch` (commit 45a2b28, local only, not pushed yet).

## Caveats for whoever builds the slides

- The supply assumption changed twice (200 psig guessed, 121 psig from the first video read, then about 200 psig with a 120 psig regulator from the organizer clarification). Rows in the prediction table are only comparable within the same supply.
- The piston was the model's recommendation on the 121 psig supply. The team chose the vane as the primary build on Dec 6 03:26 UTC. The record does not give the reason beyond bench sealing and start-up driving the decision; ask the team before stating one.
- "About 41,000 designs" is 35,000 (port, vane count, geometry) plus 6,498 (size).
- CFD numbers are gas power for a fixed operating point, not 30 s electrical averages. Do not put them on the same axis as the electrical numbers.

## 4:1 operating plan

- **Author:** Codex for Solar Dos. **Recorded:** 2026-12-06 13:26 America/Los_Angeles. **Status:** Modeled starting point. The team reports that the available reduction is 4:1. The 18T/90T STEP is the 5:1 CAD revision.
- For the 22.5/54 cc reference and corrected air supply, use the 1 hp Baldor CDP3450 with 8 Ω to start. Put two 10 Ω units in parallel, then three 1 Ω units in series with that pair. Try 6 Ω after a clean spin-up and 10–12 Ω if it bogs under load.
- At 8 Ω, modeled 30 s average / best 1 s electrical output is 206 / 210 W at 50 µm effective gap and 60% mechanical efficiency, 121 / 123 W at 75 µm and 55%, and 55 / 56 W at 100 µm and 45%. The effective gap represents modeled bypass paths and is distinct from individual CAD clearances. The simulation assumes the motor starts. A stalled build can score 0 W.
- The [software validation branch](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/blob/25f885eca4c94e55e52cd74e4c60a125c55608ea/software/README.md) includes the moving-mesh model and design sweeps. The [hardware branch](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/tree/4588bc5dbad95818479eda1f18373b36ff06a457) carries the final STEP, multi-material fin views and the independent frozen-rotor case starter under `fw/`.

## Physical prototypes and cold blowdown

- **Author:** Codex for Solar Dos. **Recorded:** 2026-12-06 13:32 America/Los_Angeles. **Status:** Team observations and prototype photos.
- The first rotor and its bending flaps were printed in TPU. The team observed poor sealing, excessive flex and high friction. The first two photos show this rotor by itself and in the housing.
- The next photographed rotor used rigid plastic with yellow TPU sliders. The sliders still flexed enough to create excess friction. Both rigid and TPU slider versions used shafts made from nails with the heads removed. The arrangement extended the sliders without springs or waiting for rotor speed.
- The team estimated blowdown air at roughly −50 to −10 °C. Cold stiffening of the TPU and durability through repeated cooling and flexing were concerns. Temperature and cycling remain uninstrumented.
- [Hardware photos and iteration notes](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/tree/4588bc5dbad95818479eda1f18373b36ff06a457/hardware).
