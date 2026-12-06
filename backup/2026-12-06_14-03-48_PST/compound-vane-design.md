# Design — compound vane air motor (simulation study)


Status: **proposed**, simulation only, nothing measured. Recorded 2026-12-05 20:45 UTC by Claude for the team. Source: `docs/air-motor-design.md` and scripts in `src/air-motor-sim/` on GitHub branch `air-motor design study branch` (PR link added below once open). The through-hole offset sweep is **done** (2026-12-05 22:30 UTC, on the measured supply; the old regulator sweep no longer applies because the regulator is fixed). See the supply-model check section below.


Everything below is from simulation, not testing. Every model value marked GUESS should be replaced with a measurement when one is available. Scripts need Python 3 with numpy and matplotlib.

## Compact vane dimensions and printed fit trial

2026-12-05 21:20 America/Los_Angeles · Codex for the team · **Proposed reference dimensions.** HP vane 12.00 × 23.27 × 3.00 mm, LP vane 18.00 × 27.47 × 3.00 mm (radial × axial × thickness). Slot depth from finished OD is 12.70 mm HP and 18.70 mm LP. Slots are 3.08 mm wide and through the rotor axially. Reference port-window pockets are 4 mm deep for CFD. Update them when actual plate passages are chosen.

With PLA and TPU only, use PLA for fit trials and captured TPU for stationary joints outside the bore. Use hard stops or shims for face clearance. Test fit coupons and repeat the rotation check cold. A pressure-rated enclosure is required for the full supply. For springless bias, a proposed separate groove in each stage feeds its own slot roots using stage inlet pressure. Make sure the roots have a return flow path on retraction. The baseline CFD holds vanes fixed, with the proposed feed gallery omitted. [Dimensioned sketch](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/b3da112134371d34c9663e0fdf121f702acb0700/docs/diagrams/compact-vane-2-to-1.svg) · [CAD and CFD inputs](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/b3da112134371d34c9663e0fdf121f702acb0700/src/openfoam/compact-vane/README.md)

- 2026-12-05 21:46 America/Los_Angeles · Codex for the team · **Proposed springless pilot layout.** The end-plate groove lets pilot air enter axially into each slot root and push radially on the vane heel. Provide a return path when the bore pushes the vane inward. At full retraction, nominal open root pockets span radii 7.86–8.64 mm HP and 8.10–8.88 mm LP. A 10 psi root-to-tip differential gives about 4.8 N HP and 5.7 N LP outward. The groove dimensions and startup response need bench work. [Cutaway](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/3e9498eadf5e4e6f19d02950592d5db2de7d4942/docs/diagrams/vane-pressure-bias.svg)

## Compact vane assembly, ports and first-fit clearances

2026-12-05 20:48 America/Los_Angeles · Codex for the team · **Proposed gas path and first-fit targets.** Six vanes per stage on a common shaft. HP ports are on the front plate's rotor-facing side. LP ports are on the LP-facing side of the middle plate. Link HP exhaust to LP inlet externally with an 8–10 mm clear-bore passage.

- Face windows measured from the minimum-gap line in the direction of rotation: HP inlet 30–95°, 30 mm². LP inlet 30–75°, 28 mm². Exhausts 205–325°, about 115 mm² HP and 230 mm² LP. The wraparound sealing land is 65°. Keep that land when enlarging openings. Cutting modeled transfer area by 30% raised the pressure drop from 6 to 12 psi and reduced modeled average power from 345 to 320 W.
- Finished parts at room temperature: 0.06–0.10 mm radial rotor-to-bore at the seal line, 0.05–0.08 mm axial rotor clearance per face and 0.06–0.10 mm total vane-slot side clearance. An 0.08 mm radial target gives rotor ODs of 41.12 and 53.60 mm at the nominal bores and offsets. Fit the vanes to their measured slots and check full retraction, shaft end float, and cold-to-warm blade length. Vane tips use light spring-biased contact.
- The assembly sketch documents the gas path and fit targets. Check housing, plate and fastener strength against the pressure available at a stall, and verify the assembled clearances before a guarded low-pressure test.

[Assembly sketch](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/cfe93ff1f6c20ecb49a1fbe377fcf29805a518bc/docs/diagrams/compact-vane-2-to-1.svg) · [Port and clearance notes](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/cfe93ff1f6c20ecb49a1fbe377fcf29805a518bc/docs/dyno-matching.md#assembly-port-windows-and-first-fit-clearances)

## Smaller compound vane with 2:1 reduction

2026-12-05 20:29 America/Los_Angeles · Codex for the team · **Proposed.** Two vane shaft turns per Baldor turn let the team halve the swept volumes to HP 22.5 and LP 54 cc/rev. Keep six vanes each. Starting HP dimensions are 48 mm bore, 41.3 mm rotor, 3.36 mm offset and 23.3 mm active length. LP dimensions are 64 mm bore, 53.8 mm rotor, 5.12 mm offset and 27.5 mm active length. Use the same port timing as the direct-drive baseline and start with 12 Ω on the 1 hp Baldor.

The active stack shrinks from 65 to 50.8 mm. The smaller end faces are easier to flatten, and the model predicts 345 / 242 / 147 W at 30 / 50 / 75 µm effective leakage gap, versus 340 / 219 / 117 W for direct drive. At the central point the vane shaft turns around 4,000 rpm, the Baldor turns around 2,000 rpm and the LP tip speed is about 16 m/s. The comparison assumes 96% reduction efficiency and the same 70% air-motor mechanical efficiency. Verify end-face sealing, rubbing and restrictions in the smaller ports. [Updated sizing notes](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/4b38b4c585370585615c495b077a96266433e5be/docs/dyno-matching.md#compact-compound-vane-with-21-reduction)

## Direct-drive compound vane sizing

2026-12-05 20:24 America/Los_Angeles · Codex for the team · **Direct-drive constraint. Geometry and performance proposed.** Start with six spring-biased sliding vanes per stage, a common shaft to the 1 hp CDP3450 and a 12 Ω bank setting. The 45 cc/rev HP stage has a 60 mm bore, 51.6 mm rotor, 4.2 mm offset and 29.8 mm active axial length. The 108 cc/rev LP stage has an 80 mm bore, 67.2 mm rotor, 6.4 mm offset and 35.2 mm active length. Use one ported face per stage. Starting inlet arcs are HP 30–95° and LP 30–75°, both exhausts 205–325°, measured from minimum clearance in the direction of rotation.

The model gives 340 W average and 346 W best one second at roughly 2,000 rpm and 1.9 N·m with 30 µm effective leakage gap and 70% mechanical efficiency. At 50 and 75 µm, the same model drops to about 219 W and 117 W. Estimated hose-end pressure is 48 psig and LP inlet is 19 psig. At the proposed LP timing the modeled chamber reaches roughly 1 psig above ambient at exhaust opening. Verify end sealing, vane travel, starts at several positions, inlet and interstage pressure, rpm and voltage. [Direct-drive sizing on GitHub](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/docs/dyno-matching.md#direct-drive-compound-vane) · [Original plotted curves CSV](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/data/hose-blowdown-30s.csv)

## Vane primary, simple turbine backup

2026-12-05 19:26 America/Los_Angeles · Codex for the team · **Team choice accepted. Sizing proposed.** With the regulated one-tank supply, start a six-vane single stage around 16 cc/rev (44 mm bore, 37.8 mm rotor, 19.7 mm working length). A 4:1 reduction to the 1 hp Baldor at 12 Ω models at 316 W average / 321 W best 1 s around 1,930 generator rpm at a 30 µm effective gap. The 5:1 version models at 329 / 335 W with higher rotor speed. For the existing 16/44 cc compound, start at 10 Ω and try 8 Ω with the same 4:1 reduction. At 8 Ω the modeled average is 392 W at 30 µm, 233 W at 75 µm and 81 W at 150 µm. Effective leakage gap is a model parameter. Bench sealing and breakaway drive the decision.

For the backup, a single 3.5 mm nozzle at the end of the hose models at about 62 psig and 9.6–9.9 g/s. The 24 V Pittman at 8 Ω is a low-drag starting dyno, with about 37 W available at 2,950 rpm if the turbine reaches that loaded speed. The ideal air-side capacity of the fitted supply is about 1.05 kW before drivetrain losses. Plan for 200–300 W average from a good one-day vane prototype. 300–400 W is a strong result, and the tight-gap compound model approaches 500 W. Local method and curves sampled in `docs/dyno-matching.md`, branch `dyno-matching study`, commit `9e69daf`. [Ideal expansion equation](https://www.grc.nasa.gov/WWW/K-12/BGP/powtrbth.html)

## Updated dyno target from the regulated 200 psig blowdown

2026-12-05 19:07 America/Los_Angeles · Codex for the team · **Proposed, modeled.** The organizer clip and labeled gauges support a \~198 psig tank charge and \~116 psig downstream cap while flowing, with 11–12 g/s open-hose flow in the central estimate. See Test — hose blowdown flow (run 01). This supply supersedes the 121 psig tank assumption for the event comparison below.

- Start with the 150 cc piston at 40% cutoff, direct to the 1 hp Baldor with **8 Ω**. The regulated rerun gives 475 W average / 484 W best 1 s, 7.78 A max and about 1,950 rpm. The earlier 5 Ω target reaches 9.91 A with this supply, over the 9.7 A continuous rating. Try 6 Ω after verifying current. The 2 hp Baldor direct at 20 Ω models at 477 / 485 W and 4.93 A max.
- The 16/44 cc vane model at 4:1 reduction to the 1 hp Baldor and 8 Ω gives 392 / 399 W. The piston size check gives 496 W at 125 cc and 30% cutoff, within 3 W of 150 cc at 30% with the load tuned. Bench the existing 150 cc target and compare cutoff settings.
- A thermal sensitivity check spans about 0.40–0.59 kW for the 1 hp piston at 8 Ω. Startup, built losses, and loaded inlet pressure remain unverified. At this load the model estimates 42–43 psig at the motor. Log inlet pressure, rpm, voltage and startup from multiple crank angles. Local record `docs/dyno-matching.md`, `dyno-matching study` at `353ed51`.

## Generator and load comparison for the measured supply

2026-12-05 19:01 America/Los_Angeles · Codex for the team · **Proposed, modeled.** Four generators screened against the 150 cc piston at 40% cutoff and the 16/44 cc compound vane, with the one-tank hose fit and event-sheet constants. Model reference [95e0093](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/95e009338a389e25a63a5bee6c0ad2c9c09f3042). Local write-up `docs/dyno-matching.md`, branch `dyno-matching study`, commit `44382c5`.

- **First bench pairing:** piston directly driving the 1 hp CDP3450, 5 Ω (two 10 Ω in parallel), gives 263 W average / 357 W best 1 s in the model at 8.49 A max. Try 6 Ω for a lighter load. The direct-drive 2 hp CDP3590 at 12 Ω gives 267 / 360 W at 5.50 A max. The 1 hp unit has lower listed running drag. Measure assembled breakaway at several crank angles and compare pressurized starts with both dynos before selecting.
- **Vane fallback:** with the same 16/44 cc geometry and assumed 0.03 mm leak gap, the 1 hp dyno at 4:1 reduction and 6 Ω gives 179 / 264 W. The 2 hp dyno at 5:1 and 16 Ω gives 171 / 256 W. The turbine has no comparable performance data.
- **Limits:** the model omits breakaway, physical spin-up time and piston torque ripple. ABB lists 68.3 V/krpm for the CDP3590 versus the event sheet’s 71.5 V/krpm. Using ABB's number and the corresponding torque constant changes the modeled 12 Ω piston average by less than 1 W. Verify actual rpm, voltage and current during a loaded run. [ABB performance sheet](https://www.baldor.com/api/products/CDP3590/infopacket#page=6)

## Compound vane: vane count, port timing and rotor geometry sweeps (2026-12-06 01:10 UTC)


Author: Claude for the team. Timestamp: 2026-12-06 01:10 UTC (posted to Notion 01:18 UTC). Status: **proposed**; simulation only, no test data. GitHub: branch `air-motor design study branch`, commit [43c03d7](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/43c03d7). Write-up: `docs/air-motor-design.md` (top section). Scripts: `src/air-motor-sim/port_vane_sweep.py`, `mixed_vane_sweep.py`, `geometry_sweep.py`. Results: `src/air-motor-sim/results/port_vane_sweep*`, `mixed_vane_sweep*`, `geometry_sweep*`.


**Question:** best vane count, inlet/outlet port positions (relative to the seal line) and rotor dimensions for the HP and LP stages of the compound vane motor.

**Setup:** measured supply (15 gal tank from 121 psig, 25 ft 1/4" hose), Baldor 2 hp generator, leak gap 0.03 mm (GUESS), 30 s run. About 35,000 designs in total, a few minutes on one core.

**Finding (proposed design), 5:1 gear, 16 Ω: about 171 W average / 256 W peak (5.1 kJ); 186 W / 278 W if friction does not grow with vane count.** Original 6-vane timing: 151 W / 231 W.

|  | HP | LP |
| --- | --- | --- |
| Displacement | 16 cc/rev | 44 cc/rev |
| OD (housing bore) | 44 mm | 62 mm |
| ID (rotor diameter) | 37.8 mm | 51.5 mm |
| Rotor offset | 3.1 mm | 5.3 mm |
| Axial length | 19 mm | 22 mm |
| Vanes | 8 | 8 |
| Inlet port (deg from seal line, direction of rotation) | 25 to 110 | 55 to 90 |
| Outlet port | 200 to 330 | 200 to 290 |

- Inlet close is the only port edge that matters much (HP 100 to 115°, LP 85 to 95° within 1 W).
- 7 or 8 vanes are best if friction grows with vane count; more is better if it does not, but 9 or more vanes leave under 1.5 mm of rotor between 3 mm slots on the HP rotor.
- Mixed HP/LP vane counts: no gain unless friction is flat (then 8 HP / 12 LP, 191 W / 283 W).
- Bore optimum HP 44 mm / LP 62 mm; 16/44 cc and 5:1 remain best.
- Piston recommendation is unchanged (267 W average / 360 W peak in the same model).

**Limitations:** friction vs vane count, slot web (3 mm vanes, 1.5 mm web), vane retention and leak gap are guesses. Not modelled: vane thickness, gradual port opening, vanes in series reducing leakage, swept vane slots, friction depending on rotor size.

**Next step:** measure or estimate the real leak gap and vane friction; they move the result more than any geometry choice.

## Compound vane: size sweep for 30 s energy, dimension list and drawing (2026-12-06 02:09 UTC)


Author: Claude for the team. Timestamp: 2026-12-06 02:09 UTC. Status: **proposed**; simulation only, no test data. GitHub: branch `air-motor design study branch`, commit [95e0093](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/95e0093). Scripts: `src/air-motor-sim/size_sweep.py`, `src/air-motor-sim/draw_compound.py`. Results in `src/air-motor-sim/results/`: `size_sweep.txt/.csv/.png`, `compound_dims.txt`, `compound_drawing.png`.


### 1. Size sweep for total energy over the 30 s run

`size_sweep.py`: 6,498 designs in 54 s, 8 vanes on both rotors, buildable designs only. Swept per stage: housing bore (OD), rotor diameter (ID, via offset ratio), axial length and inlet close angle; plus gear.

**Best: about 5.20 kJ in 30 s (173 W average, 256 W peak), 5:1 gear, 16 Ω; 5.67 kJ (189 W / 279 W) if friction is held at 0.70.**

| Best size | HP | LP |
| --- | --- | --- |
| Displacement | 18 cc/rev | 38 cc/rev |
| OD (housing bore) | 44 mm | 51 mm |
| ID (rotor diameter) | 37.0 mm | 42.3 mm |
| Rotor offset | 3.5 mm | 4.3 mm |
| Axial length | 19 mm | 28 mm |
| Inlet port (deg from seal line, direction of rotation) | 25 to 105 | 55 to 100 |
| Outlet port | 200 to 330 | 200 to 290 |

- Displacement and the HP:LP ratio are what matter: energy ranges from 3.3 to 5.2 kJ across HP 9 to 30 cc × LP 16 to 49 cc. The best LP displacement is about twice HP; too small is worse than too big.
- Bore, offset ratio and inlet close each move the result by under 0.2 kJ (HP bore 36 to 54 mm: 5.07 to 5.20 kJ; LP bore 51 to 76 mm: 5.11 to 5.20 kJ).
- Gear: 3:1 gives 4.72 kJ, 4:1 gives 5.00 kJ, 5:1 gives 5.20 kJ.
- This is within about 0.1 kJ of the earlier recommended design (16/44 cc, bores 44/62 mm, 5.1 kJ); the difference is within what the model resolves. LP bore is free from 51 to 62 mm.

### 2. Dimension list and drawing of the earlier recommended 16/44 cc design

`draw_compound.py`: geometry only, no simulation. Front/side drawing in `results/compound_drawing.png`; values below from `results/compound_dims.txt`. Angles are from the seal line, in the direction of rotation.

|  | HP | LP |
| --- | --- | --- |
| Displacement, cc/rev | 16 | 44 |
| Housing bore (OD), mm | 44.0 | 62.0 |
| Rotor diameter (ID), mm | 37.8 | 51.5 |
| Rotor offset, mm | 3.08 | 5.27 |
| Axial length (rotor and vane), mm | 19.3 | 22.0 |
| Vanes | 8 | 8 |
| Vane radial length, min, mm | 10.3 | 17.6 |
| Vane travel in and out, mm | 6.2 | 10.5 |
| Slot depth (= vane length), slot-bottom radius, mm | 10.3, R 8.7 | 17.6, R 8.2 |
| Rotor web between 3 mm slots at slot bottom, mm | 3.8 | 3.4 |
| Vane spacing, deg | 45 | 45 |
| Inlet port, deg | 25 to 110 | 55 to 90 |
| Outlet port, deg | 200 to 330 | 200 to 290 |
| Inlet port area per face (model), mm² | 39 | 39 |
| Outlet port area per face (model), mm² | 105 | 226 |
| Max crescent gap (opposite the seal), mm | 6.2 | 10.5 |
| Expansion ratio (volume at outlet open / at cutoff) | 1.24 | 1.60 |

- Common: shaft 8 mm, hub radius 6 mm, vane thickness 3 mm, ports on both end faces of each stage, LP housing clocked 200° from HP, gear 5:1 to the Baldor 2 hp, 16 Ω load.
- **Not designed** (placeholders in the drawing): end plate and middle plate thickness, housing wall.
- **Open build issue:** the HP outlet slot sits about 19 to 25 mm from the shaft centre and the LP inlet slot about 26 to 31 mm, so they do not line up radially. The middle plate needs a pocket or angled passage, not a straight through-hole.
- The LP housing clocking of 200° is carried over from earlier scripts and has not been re-optimised.

### 3. Design notes (judgement, not modelled)

- Torque depends on displacement, not radius alone, and power is limited by the hose-fed air supply, so size mostly trades torque for speed.
- Straight radial vanes are recommended.
- Vane radial length only needs about 3.3 × the offset.
- Vanes need springs or air under them at start-up.
- The leak gap matters far more than any size choice (earlier sweep: 152 W at 0.03 mm, 223 W at 0.015 mm).

**Limitations:** same guesses as the previous section (friction vs vane count, slot web, vane retention, leak gap 0.03 mm). Stages were swept alternately; only the two lengths were crossed in full.

## Fast sweeps on the tank-model supply, script reorganisation (2026-12-05 23:07 UTC): current


Recorded by Claude for the team. Simulation only. Same supply physics as the tank-model rerun below (commit 4a2d6e6), now in one module, `supply.py`, which every current script imports. New `compound_fast.py` (vectorised compound solver, one tank per design, vane-retention check); `offset_leak_sweep.py` now runs on it (360 designs in about 6 s). Old 200 psig scripts moved to `src/air-motor-sim/legacy/`. Reproduces 4a2d6e6 exactly. On GitHub in PR #1, results in `src/air-motor-sim/results/`.


| Design (leak gap 0.03 mm) | Key settings | Average | Peak |
| --- | --- | --- | --- |
| **Piston 150 cc (best)** | 40% cutoff, 1:1, 12 Ω | **267 W** | **360 W** |
| Piston 225 cc | 30% cutoff | 269 W | 368 W |
| Compound vane 16/44 cc, offset 0.15 (buildable) | ×0.75, both-face ports, 5:1, 16 Ω | 152 W | 233 W |
| Compound vane, offset 0.30 (not buildable) |  | 173 W |  |
| Single vane, offset 0.15 / 0.35 |  | 145 / 162 W |  |

- Buildable compound vs leak gap: 152 W at 0.03 mm, 223 W at 0.015 mm, 265 W at 0.0075 mm.
- **Recommendation unchanged (proposed): build the piston**, about 267 W average / 360 W peak.

## Rerun with the tank model (2026-12-05 23:00 UTC): same physics, superseded by the section above


Recorded by Claude for the team. Simulation only. `real_supply.py` now fits the hose to the flowing gauge readings and runs a 15 gal tank mass balance from 121 psig static, drained by the engine's own flow. With the hose open to air it matches all six readings within ±1.1 psi. Commit [4a2d6e6](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/4a2d6e6) on `air-motor design study branch`; output in `src/air-motor-sim/results/real_supply.txt` and `inlet_leak_study.txt`. **Supersedes the 21:25 and 21:31 sections below.**


| Design | Key settings | Average | Peak |
| --- | --- | --- | --- |
| **Piston, 150 cc (best)** | 40% cutoff, 1:1 direct, 12–16 Ω | **267 W** | **360 W** |
| Compound vane 22/59 cc, offset 0.30 (not buildable) | both-face ports, 4:1, 16 Ω | 165 W | 253 W |
| Compound vane 22/59 cc, offset 0.15 (buildable) | both-face ports, 4:1, 16 Ω | 145 W | 226 W |
| Single vane 20 cc, offset 0.30 / 0.15 | 50–60% close, 6:1 | 152 / 137 W | 230 / 206 W |

- Piston inlet valve loss (60, 40, 25 mm²) costs under 3% (258–265 W). The hose throttles the flow, not the valve.
- Work per gram of air: piston 43–45 J/g, compound vane 26, single vane 24. Compound HP stage leaks 3.2 of 7.8 g/s at the start.
- Leak gap (unbuildable offsets): compound 165 W at 0.03 mm, 230 W at 0.015 mm, 316 W at 0 mm. Only a perfectly sealed vane beats the piston.


**Recommendation (proposed, not accepted): build the piston.** Event-day estimate about 267 W average / 360 W peak.


## Supply-model check and through-hole offset sweep (2026-12-05 22:30 UTC)


Recorded by Claude for the team. Simulation only. Scripts `src/air-motor-sim/supply_check.py` and `src/air-motor-sim/offset_leak_sweep.py`, results in `src/air-motor-sim/results/`, branch `air-motor design study branch`, commit [adb80b8](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/adb80b8). **Revises the rerun below: its absolute wattages are about 3 to 25% high.**


### Supply model: two issues in real\_supply.py

1. **Decay curve pinned to the static reading.** It passes through 121 psig at t = 0 (gauge before the valve opens) and sits 2 to 9 psi above every reading taken while air flowed. A least-squares fit of the same form to the flowing readings is P = 123.9 psia·(1 + 0.00279 t)⁻⁶ (109 psig at 0 s, rms 0.6 psi). The hose friction fitted to it is higher, so the hose passes less air.
2. **Tank follows the hose-only decay even with an engine attached.** The engine passes less air than the open hose, so the real tank drains more slowly. A tank mass balance (15 gal, n = 1.2) with the refitted hose reproduces all six hose-only readings within ±1.1 psi.

| Design | real\_supply as committed | Refit curve | Refit + tank balance from 109 psig | **Tank balance from 121 psig (event day)** |
| --- | --- | --- | --- | --- |
| Piston 150 cc, 40% cutoff, 1:1, 16 Ω | 273 / 413 W | 216 / 314 | 231 / 315 | **266 / 360 W** |
| Compound vane x0.75 (16/44 cc), offset 0.15, gap 0.03 mm, 5:1, 20 Ω | 165 / 280 W | 115 / 191 | 122 / 191 | **149 / 230 W** |

- Values are 30 s average / best 1 s peak; gear and load not re-optimized per mode.
- **Best current estimate is the event-day column:** hose fitted to the flowing readings, tank starting at the expected \~120 psig and draining at the engine's own flow.
- **Proposed:** (done 23:00 UTC, see the rerun section above) replace the imposed curve in real\_supply.py with the tank balance. Not done yet; real\_supply.py is unchanged.

### Through-hole compound vane: offset × leak gap × size

Both-face ports, measured supply as committed in real\_supply.py (before the correction above, so about 25% optimistic in absolute terms). Offsets 0.15 to 0.40, sizes x0.75 to x2.0, best of five gear/load pairs.

**Buildability (GUESS):** each vane keeps 40% of its length in its slot at full extension, and the slot stops 6 mm from the centre (8 mm shaft plus 2 mm wall). Under that rule **only offset 0.15 fits**; 0.20 is short by 2.6 to 3.6 mm. The 0.30 offset in the rerun below cannot hold its vanes.

| Leak gap | Best buildable (offset 0.15) | Best at any offset | Piston, same supply |
| --- | --- | --- | --- |
| 0.03 mm (default GUESS) | 165 W | 189 W | 273 W |
| 0.015 mm | 228 W | 245 W | 273 W |
| 0.0075 mm | 266 W | 279 W | 273 W |

- Offset gains flatten above about 0.30. Leak gap matters far more than offset.
- Even at a 0.0075 mm gap, which is very hard to machine and hold when cold, the buildable vane only ties the piston.


**Recommendation (proposed, not accepted): build the piston.** Event-day estimate about 266 W average / 360 W peak (simulation only).


## Rerun on the measured supply (2026-12-05 21:25 UTC, real\_supply.py)


Recorded by Claude for the team. Simulation on a **measured** supply curve. Script `src/air-motor-sim/real_supply.py`, plot `src/air-motor-sim/results/real_supply.png` (GitHub). **This supersedes every \~1 kW result below.**


**Supply used:** tank starts at 121 psig and follows the video's decay (fit P = 135.7 psia·(1 + 0.00319 t)⁻⁶). Regulator fixed and wide open. Hose 25 ft × 1/4" ID plus fittings, modelled as isothermal compressible pipe flow with friction fitted to the hose-only test. With an engine attached, about **55 psig reaches the engine at the start and about 40 psig at 30 s**. Flow falls from **9 to 5 g/s**. **The hose is the bottleneck.**

| Design | Key settings | Average | Peak |
| --- | --- | --- | --- |
| **Piston, 150 cc (best)** | 40% cutoff, 1:1 direct, 16 to 20 Ω | **273 W** | **410 W** |
| Piston, 225 cc | 30% cutoff | about the same (270 to 275 W plateau) |  |
| Compound vane 22/59 cc | offset 0.30, ports on both faces, 4:1, 16 Ω | 182 W | 310 W |
| Single vane 20 cc | offset 0.30 to 0.35, 50% close, 8:1, 30 Ω | 177 W | 287 W |

- **Caveat:** the piston runs leave out valve losses, but the vane runs include port losses, so the piston's lead is overstated.
- The piston result plateaus at 270 to 275 W, so engine size and cutoff matter less than the supply.
- **Decision status:** the sim now favours the piston over the compound vane. Choosing between them is still open (proposed, not accepted).
- The biggest lever is the supply side (hose length and ID, fittings), if the rules allow changes.

## Why the engine inlets differ, and vane leak-gap sensitivity (2026-12-05 21:31 UTC)

Recorded by Claude for the team. Same measured supply as the rerun above. Script: `src/air-motor-sim/inlet_leak_study.py` on GitHub (uses real\_supply, compound\_ported, vane\_motor, engine\_layouts and optimize\_run).

| Engine | Hose-outlet psig at 0 / 15 / 30 s | Flow | Air used | Work per gram | Average |
| --- | --- | --- | --- | --- | --- |
| Piston 150 cc | 55 / 46 / 39 | 8.6 → 4.5 g/s | 191 g | 43 J/g | 273 W |
| Compound vane | 50 / 40 / 32 | 8.8 → 4.9 g/s | 200 g | 27 J/g | 182 W |
| Single vane | 35 / 28 / 23 | 9.3 → 5.3 g/s | 214 g | 24 J/g | 177 W |

- **Vane leakage causes the gap.** At the start, 3.4 of the 8.8 g/s leaks past the HP stage and 2.6 g/s bypasses the LP stage. Air that leaks does no work, so the vanes get fewer joules per gram.
- **Piston inlet valve is not the limit.** With an inlet valve area of 60, 40 or 25 mm² the piston gives 268 to 272 W. The hose throttles the flow, not the valve.

Vane leak-gap sensitivity (average power):

| Leak gap | Compound vane | Single vane |
| --- | --- | --- |
| 0.03 mm (model default) | 182 W | 177 W |
| 0.015 mm | 244 W | 228 W |
| 0 mm (no leakage) | 315 W | 297 W |


**Recommendation (proposed, not yet accepted): build the piston**, unless the vane gaps can be held below about 0.015 mm. Caveat: piston ring blow-by is not modelled, so the piston figure is also somewhat optimistic.


## 0. Current status (2026-12-05)

- ~~**Chosen design (proposed):**~~ *Superseded by the measured-supply rerun above.* Earlier choice: compound vane motor, HP 22 cc/rev and LP 59 cc/rev rotors on one shaft, 4:1 single spur stage to the **Baldor 2 hp**, 20 Ω load, regulator about 90 psig. Simulated 1,046 W average and 1.94 kW peak (section 3.9).
- **Change in progress:** the HP exhaust and LP inlet are being merged into **one through-hole in the middle plate** (LP housing clocked so its inlet kidney sits inside the HP exhaust arc). `compound_ported.py` models this with real port areas.
- **Pending:** a sweep of rotor offset and regulator pressure for the through-hole layout is still running. Its results are **not** here yet. The numbers below were computed before the through-hole change and assume ideal ports, so expect them to drop once port restriction is included.
- Nothing here has been measured. Every GUESS should be replaced by a test value.
- **2026-12-05 measurement:** the hose blowdown test (Test — hose blowdown flow (run 01)) measured \~14 g/s (\~25 SCFM) with nothing downstream. The 0.20" hose orifice below passes \~50 g/s, so **all results on this page are likely optimistic** until the supply restriction is refit (about a 0.13" equivalent orifice) and the studies are rerun.
- **Correction (2026-12-05 21:00 UTC, confirmed by the team):** the test tank started at about **121 psig, not 200**, and that is the starting pressure for the event too. The regulator is fixed, sits wide open (within 0 to 5 psi of the tank) and cannot be adjusted, so the regulator set points studied below are not available. Measured supply is about 13 falling to 7 g/s, about a 0.13" equivalent orifice. The 200 psig charge, 0.20" hose orifice and regulator sweeps on this page are superseded; a **sim rerun on the measured supply is pending**.

## 1. Challenge constraints (from the Hackallax spec PDF)

- **Task:** a compressed-air engine drives a DC motor used as a generator, for one 30 s timed run.
- **Score:** electrical power into the load resistor, P = V²/R. It is measured two ways: the 30 s average and the best 1 s peak. **The team cares about the average more.**
- **Air supply:** one DeWalt 15 gal tank (possibly 2 or 3), rated 225 psi max. It is charged, then the compressor (1.6 hp, 5 SCFM at 90 psi) is switched off for the run.
- **Connection:** 1/4" shop hose with 1/4" industrial quick-disconnects. The engine must have a 1/4" NPT male to quick-connect fitting.
- **Generator:** pick **one** of these four. A gearbox between engine and generator is allowed.

| Motor | Rated power | Rated speed | V/rpm | N·m/A | Winding R | No-load torque | Max cont. current |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pittman 12 V 14203S010 | 46 W | 3,000 rpm | 0.00342 | 0.0327 | 0.37 Ω | 0.011 N·m | 4.5 A |
| Pittman 24 V 14203S009 | 46 W | 2,950 rpm | 0.00685 | 0.0654 | 1.38 Ω | 0.011 N·m | 2.8 A |
| Baldor 1 hp CDP3450, 90 V | 746 W | 2,500 rpm | 0.0333 | 0.318 | 0.425 Ω | 0.22 N·m | 9.7 A |
| Baldor 2 hp CDP3590, 180 V | 1,492 W | 2,500 rpm | 0.0715 | 0.682 | 0.494 Ω | 0.48 N·m | 10 A |

- **Load bank:** 6 × 1 Ω, 4 × 10 Ω and 2 × 33 Ω, each 1,000 W. These can be combined in series and parallel. Power lost in the motor windings is not scored.
- **Shaft coupling:** a 6-tooth straight-sided spline hub on the dyno (32.0 mm major diameter, 28.0 mm minor, 7.0 mm teeth, 33 mm long). Your female socket should be 32.5 / 28.5 / 7.5 mm and 32 mm deep, giving 0.25 mm clearance per face.
- **Small-motor mount:** a 150 mm face with 4 × M5 inserts on a 130 mm bolt circle.

## 2. Model assumptions (values exactly as used in the scripts)

### Air supply and tank

| Item | Value | Status |
| --- | --- | --- |
| Charge pressure | 200 psig (tank is rated 225) | GUESS |
| Tank volume | 15 US gal = 0.0568 m³ | spec |
| Ambient and initial temperature | 70 °F (21 °C), 14.696 psia | GUESS |
| Gas | ideal dry air: R = 287.05 J/kg·K, k = 1.4 |  |
| Tank thermal model (early scripts) | polytropic, n = 1.2 | GUESS, superseded |
| Tank thermal model (thermal\_run.py onward) | full energy balance on the air, with wall heat input hA·(T\_wall − T) |  |
| Wall heat transfer hA | 15 W/K (about 15 W/m²K × 0.9 m²). 40 W/K was also tried. | GUESS |
| Wall temperature | held at ambient (steel heat capacity ≈ 10× the air's) | assumption |
| Hose + both quick-disconnects | one equivalent orifice, 0.20" diameter, Cd 0.70 | GUESS, biggest unknown |
| Orifice flow | ideal compressible flow, choked when P\_down/P\_up below 0.528 |  |
| Regulator | ideal: P\_out = min(set point, available), no droop | assumption |
| Throttling (hose, quick-disconnects, regulator) | isenthalpic, so no temperature change (Joule-Thomson effect ignored) | assumption |
| SCFM reference | 14.696 psia, 60 °F |  |

### Generator and load

- Baldor 2 hp: Kt = Ke = 0.682, Rw = 0.494 Ω, drag 0.48 N·m, max 10 A.
  - Speed allowed up to **3,000 rpm**, about 20% over the 2,500 rpm rating (GUESS).
- Baldor 1 hp: Kt = Ke = 0.318, Rw = 0.425 Ω, drag 0.22 N·m, max 9.7 A, ≤ 3,000 rpm.
- Pittmans are excluded everywhere: they top out at about 40 to 46 W.
- Generator speed comes from the torque balance: η·W\_rev·G/(2π) = Kt·I + drag, with I = Ke·ω/(R\_L + Rw).
  - The engine therefore slows as the tank drains.
- Load resistor R\_L is swept and chosen for the best average.
- Early scripts (optimize\_run, sweep\_80scfm, thermal\_run, cutoff\_run) used a flat 80% generator efficiency instead of this model.

### Engine cycle (piston and vane)

- Ideal-valve indicated cycle for each chamber or cell:
  - Admission at P\_in up to the cutoff/close point c (as a fraction of stroke).
  - Adiabatic expansion to the end of stroke.
  - Exhaust to atmosphere, with no recompression.
- Clearance (dead) volume is refilled from atmospheric to P\_in every cycle.
- Work per rev = α·P\_in − β·P\_atm. This is exactly linear in P\_in.
  - Over-expansion below atmospheric late in the run is included as negative work.
- Full-admission work per kg = R·T\_in·(1 − P\_atm/P\_in).
- The engine is at the tank air temperature on entry, so cold air does less work.
- Not modelled:
  - Heat transfer inside the cylinder.
  - Port throttling at speed.
  - Generator rotor spin-up inertia.
  - Uniflow-style recompression.

### Losses

| Item | Value | Status |
| --- | --- | --- |
| Engine efficiency, early scripts | 50% of full-admission work | GUESS, superseded |
| Piston mechanical efficiency (engine\_layouts, piston\_regulated) | 0.60 of indicated work, same for both layouts | GUESS |
| Vane mechanical efficiency | 0.70 of indicated work, with leakage modelled separately | GUESS |
| Gear train | 96% per spur stage: 0 stages at 1:1, 1 stage up to 5:1, 2 stages up to 25:1 | GUESS (95–97% typical) |
| Gear train in piston\_regulated.py | 0.95 when G ≠ 1 | GUESS |

- **Vane leakage:** a choked bypass orifice A\_leak = g·(2L + 8e + 4·r·β) with gap g = 0.03 mm and Cd 0.8 (GUESS). Leaked air does no work.
  - In the compound motor, HP leakage goes to the interstage line, so the LP motor still uses it. LP leakage goes to atmosphere.
- **Calibration check:** a 150 cc vane motor at 90 psig and 2,500 rpm, full admission, gives 1.04 hp per 33 SCFM with 18% leakage. Commercial vane motors give about 1 hp per 33 SCFM.

### Piston geometry

- Stroke 40 mm. Crank radius / rod length = 0.25.
- **2 × single-acting at 90°:**
  - Each cylinder is 49 mm bore × 40 mm stroke, 75.4 cc. Total 150.8 cc/rev.
  - Clearance 6 cc per cylinder (8%).
- **1 × double-acting:**
  - 49.6 mm bore × 40 mm stroke with a 12 mm rod.
  - Head end 77.3 cc plus rod end 72.8 cc gives 150.1 cc/rev.
  - Clearance 7 cc per end. That is 9.6% on the rod end, because the rod gland adds passage volume.
- Generator rotor inertia for the ripple estimate: 0.005 kg·m² (GUESS).

### Vane geometry (all vane scripts)

- N = 6 vanes. Vane pitch β = 60°.
- Rotor offset e = 0.15 × housing radius Rh. Rotor radius r = Rh − e.
- Axial length L = 1.5 × Rh.
- Cell volume vs angle is integrated exactly from the offset-circle geometry.
  - V\_min (cell at the seal line) is about 1.7% of the swept volume and acts as clearance.
- "Inlet close" c = (V\_close − V\_min) / (V\_max − V\_min).
- Tip speed = ω × (r + 2e). Limits:
  - Mach ≤ 0.8 against the speed of sound at the coldest cell air (requested; never binds).
  - Practical tip limit of 50 m/s, accepted because there are only a few runs. 25 m/s was also run as a wear-safe case.
- Compound motor: both rotors on one shaft. LP dimensions = HP × scale, so the volume ratio is scale³.
  - Interstage temperature = T\_in − (HP indicated work per kg)/cp, with no reheat.

## 3. Every design evaluated, with results

Unless noted, all results use a 15 gal tank at 200 psig, the 0.20" hose orifice, and a 30 s run.

### 3.1 First blowdown script (tank\_blowdown.py)

- Defaults: 5 gal tank, open 1/4" NPT port (0.364" Sch 40 bore), Cd 0.7.
- The tank empties in about 4 s, which showed the engine itself must restrict the flow.
- Energy at the defaults was 14 to 26 kJ (isothermal definition).

### 3.2 Constant regulated pressure vs sliding pressure (optimize\_run.py, early model)

- Held at a constant pressure for the full 30 s, the best is about **50 psig and 30 SCFM: about 470 W average.** About half the air is left in the tank.
- **Better:** regulator wide open, engine sized to draw about **80 SCFM** at full pressure (0.23" equivalent orifice). This gives about **650 W average and 1.36 kW peak.**
  - The best-average and best-peak setups are nearly the same.
- At 225 psig the same setup gives about 750 W average and 1.5 kW peak.
- With the 80 SCFM engine (sweep\_80scfm.py), the engine inlet runs from 136 to 17 psig and flow from 80 to 19 SCFM. The engine inlet sits 30 to 60 psi below the tank because of the hose and quick-disconnects.

### 3.3 Thermal effects (thermal\_run.py, 80 SCFM engine, full admission)

| Case | Average | Peak | Tank air at end |
| --- | --- | --- | --- |
| Isothermal tank | 689 W | 1,368 W | 21 °C |
| Early model (n = 1.2, work at ambient T) | 653 W | 1,364 W | −46 °C |
| Adiabatic, no wall heat | 523 W | 1,348 W | −93 °C |
| **Adiabatic + wall heat 15 W/K (default)** | **562 W** | 1,348 W | −41 °C |
| Adiabatic + wall heat 40 W/K | 600 W | 1,349 W | −17 °C |

- Cooling costs about 15% of the average.
- Full-admission engines add no in-cylinder expansion cooling.

### 3.4 Cutoff sweep (cutoff\_run.py, thermal model, engine sized for best average at each cutoff)

| Cutoff | Average | Peak | Engine cc/rev at 2,500 rpm |
| --- | --- | --- | --- |
| 100% | 563 W | 1,308 W | 82 |
| 70% | 738 W | 1,729 W | 117 |
| 50% | 855 W | 1,967 W | 149 |
| 40% | 907 W | 2,127 W | 187 |
| 30% | 941 W | 2,179 W | 226 |
| 25% | 943 W | 2,123 W | 245 |

- Gains flatten below about 30% because of over-expansion late in the run.
- Ideal work per kg at 100 psig, 20 °C:
  - Full admission 73 kJ/kg
  - 75% cutoff 93 kJ/kg
  - 50% cutoff 114 kJ/kg
  - 23% cutoff (full expansion) 131 kJ/kg; exhaust −110 °C
  - Isothermal 173 kJ/kg

### 3.5 Generator choice (analysis)

- Pittmans: about 40 to 46 W maximum. Not usable.
- Baldor 1 hp: about 770 W maximum (current-limited at 2,500 rpm).
- **Baldor 2 hp is the pick.** It is about 90% efficient to the resistor and gives 1.4 kW at about 2,050 rpm or more, with a 15 to 22 Ω load.

### 3.6 Piston layouts, 150 cc, direct drive, no regulator (engine\_layouts.py)

- Generator limited to 3,000 rpm and 10 A.

| Cutoff | 2 × single (energy / avg / peak) | 1 × double (energy / avg / peak) |
| --- | --- | --- |
| 100% | 20.0 kJ / 667 W / 1.71 kW | 19.8 kJ / 660 W / 1.69 kW |
| 90% | 21.9 / 732 / 1.87 | 21.7 / 723 / 1.85 |
| 80%\* | 23.9 / 798 / 2.05 | 23.6 / 788 / 2.02 |
| 60%\* | 28.3 / 942 / 2.47 | 27.9 / 928 / 2.43 |
| 40%\* | 31.2 / 1,040 / 2.83 | 30.7 / 1,023 / 2.78 |

\* No resistor keeps the generator under 3,000 rpm and 10 A at the start.

Torque ripple at 100 psig:

- 2 × single at 90°: zero torque over 25% of each rev, 22 N·m peak against 10 N·m mean, about 6.5% speed ripple. It does not self-start from a quarter of positions.
- 1 × double: no torque gap, 16.5 N·m peak, about 2.2% speed ripple. It self-starts except at the two dead centres.
- Double-acting gives 1 to 2% less energy, because of higher clearance on the rod end.

### 3.7 Piston, 150 cc, with regulator cap and gear option (piston\_regulated.py)

| Cutoff | 2 × single, average | 1 × double, average | Best regulator | Gearing |
| --- | --- | --- | --- | --- |
| 100% | 669 W | 662 W | 70 psig | 1:1 |
| 70% | 860 W | 849 W | 70 psig | 1:1 |
| 60% | 931 W | 919 W | 80 psig | 1:1 |
| 50% | 978 W | 965 W | 80 psig | 1:1 |
| **40%** | **1,012 W** (peak 1.74 kW) | **1,000 W** | **100 psig** | **1:1, 20 Ω** |

Regulator sweep at 40% cutoff:

| Regulator | Average |
| --- | --- |
| 40 psig | 616 W |
| 50 psig | 867 W |
| 60 psig | 929 W |
| 70 psig | 967 W |
| 80 psig | 978 W |
| **100 psig** | **1,012 W** |
| 125 psig | 903 W |
| open | 730 W |

- The regulator holds 100 psig for the first \~7 s. This keeps the generator within its limits.
- All results are within the generator limits.

### 3.8 Single vane motor with early inlet close (vane\_motor.py)

- Run with stage-based gear losses and 50 m/s tips. The best design is:
  - 42 cc/rev, 50 mm housing bore, 37.5 mm long.
  - **Inlet close 40%** (2.44× expansion), **regulator 70 psig**.
  - **5:1 single spur stage**, 20 Ω load.
- That gives **964 W average and 1.88 kW peak**, with 42 m/s tips (Mach ≈ 0.15).
- Earlier, with a flat 0.95 gear efficiency: 953 W at 60 psig, 6:1.
- Wide open regulator: about 615 W. Leakage rises from 20% to 48% of the air.
- **Tips ≤ 25 m/s:** 73 cc, 60 mm bore, 50% close, 60 psig, 3:1 gear. About 866 W average and 1.6 kW peak.
- **Direct drive, no gears:** 246 cc, 90 mm bore, 40% close, 60 psig. About 832 W.
- Full admission (best size): about 650 W.
- **Mach 0.8 never binds.** The worst case is about Mach 0.18. Vane wear limits tip speed long before Mach does.

### 3.9 Compound vane, both stages on one shaft into one Baldor 2 hp (compound\_vane.py) — BEST RESULT

- **HP motor:**
  - 22 cc/rev
  - 40 mm housing bore, 30 mm long, 3.0 mm offset
  - **Inlet close 70%**
- **LP motor:**
  - 59 cc/rev, about **2.7×** the HP volume (scale 1.4)
  - 56 mm bore, 42 mm long, 4.2 mm offset
  - **Inlet close 50%**
- **Regulator 90 psig.** 70 to 80 psig is within 2%; 100 psig gives 980 W.
- **4:1 single spur stage** to the Baldor 2 hp, **20 Ω** load.
- Shaft speed is about 11,000 rpm. The generator runs up to about 2,800 rpm.
- Peak tip speed is 38 m/s. Peak current is 9.8 A.
- **Result: 31.4 kJ, 1,046 W average, 1.94 kW peak.**
- A larger volume ratio does worse: 4.9× gives 880 W.
- Before gear losses (flat 0.95), the best was 1,038 W.
- If the two stages are built as separate units and geared together, expect about 4% more loss.
- **Through-hole update (pending):** the HP exhaust and LP inlet now share one through-hole in the middle plate. `compound_ported.py` adds real port areas (HP inlet kidney 18.5 mm² per face, transfer hole set by the 14.7 mm² LP inlet kidney). The offset and pressure sweep for this layout is still running.

### 3.10 Compound vane split: each stage direct to its own generator, no gears (compound\_split.py)

| Generators (HP + LP) | Average (HP + LP) | Peak | Sizes |
| --- | --- | --- | --- |
| Baldor 2 hp + Baldor 2 hp | 907 W (523 + 383) | 2.13 kW | HP 116 cc, LP 317 cc, closes 70% / 70%, 80 psig, 30 Ω / 30 Ω |
| Baldor 1 hp + Baldor 2 hp | 892 W (296 + 595) | 2.09 kW | HP 116 cc, LP 200 cc, 80 psig, 12 Ω / 20 Ω |
| Baldor 2 hp + Baldor 1 hp | 876 W | 1.51 kW |  |

- The split version is worse for two reasons:
  - Without gears, the motors must be big and slow, and big motors leak more.
  - Each generator has about 125 W of drag.
- It is **probably not allowed**: the spec says to pick one motor, and the scope reads one resistor.

### Summary ranking (30 s average, same loss assumptions)

| Rank | Design | Average | Peak |
| --- | --- | --- | --- |
| 1 | Compound vane, one shaft, 4:1 | 1,046 W | 1.94 kW |
| 2 | Piston, 150 cc, 40% cutoff, 100 psig, direct | 1,012 W | 1.74 kW |
| 3 | Single vane, 42 cc, 40% close, 70 psig, 5:1 | 964 W | 1.88 kW |
| 4 | Compound split, two generators | 907 W | 2.13 kW |
| 5 | Single vane, direct drive | 832 W | 1.99 kW |
| 6 | Full-admission engines | about 560–670 W |  |
| 7 | Constant 50 psig for 30 s (early model) | about 470 W |  |

- The top three are within the model's uncertainty. The biggest unknowns are the vane leakage gap and the hose restriction.

## 4. Final geometry and port angles (vane designs)

Angles are measured in the direction of rotation from the seal line (where the rotor nearly touches the housing). The cell's largest volume is at 180°. These values are computed from the model geometry: 6 vanes, offset 0.15·Rh.

- A cell disconnects from the inlet when its **trailing** vane passes the end of the inlet port. Trailing vane angle = cell centre − 30°.

| Inlet close | Cell centre at close | **Inlet port ends at** |
| --- | --- | --- |
| 100% (full admission) | 180° | 150° |
| 70% (HP stage) | 120.5° | **90°** |
| 50% (LP stage) | 97.5° | **67.5°** |
| 40% (single vane) | 86° | **56°** |

Recommended port layout:

| Stage | Inlet | Exhaust |
| --- | --- | --- |
| HP | 30° → 90° | 210° → 320° |
| LP | 30° → 67.5° | 210° → 320° |
| Single vane, 40% | 30° → 56° | 210° → 320° |

- The exhaust starts when the leading vane of a full cell passes 210°.
- The solid land between exhaust end and inlet start must be wider than the 60° vane pitch, so a cell is never open to both ports. Here it is 70°.
- The land between inlet end and exhaust start is much wider than 60° in every case.
- Note: an earlier chat estimate said "about 48°" for a 40% close; the computed value is 56°. The coordinator's summary quoted HP 15°–84°, LP 15°–60° and exhaust 210°–310°. Those were not produced by these scripts. Use the computed table above, or recompute for the final dimensions.
- With the through-hole layout, the LP housing is clocked 200° so its inlet (230°–267.5° in the HP frame) sits inside the HP exhaust arc.
- Port the inlet through kidney slots in the end plates or the housing. Make the inlet end edge a **replaceable insert**, so the close point can be tuned by test.
- Vanes need springs, or inlet air fed under them, to seal at start.

### Exhaust temperatures, best compound design

These are worst-case figures: all indicated work leaves as shaft work, with no heat from friction or the housing. Real air will be about 20–40 °C warmer.

| Time (s) | Tank air | After HP motor (interstage) | After LP motor |
| --- | --- | --- | --- |
| 0 | 21 °C | −38 °C | −102 °C |
| 5 | 2 °C | −53 °C | −113 °C |
| 10 | −16 °C | −67 °C | −119 °C |
| 15 | −28 °C | −76 °C | −120 °C |
| 20 | −34 °C | −80 °C | −118 °C |
| 30 | −33 °C | −77 °C | −106 °C |

### Piston engine, if chosen instead

- **Double-acting:** 49.6 mm bore × 40 mm stroke, 12 mm rod, 150 cc/rev.
- **Cutoff 40%** of stroke, which is about **72° of crank after TDC** (with rod ratio 0.25).
- Regulator 100 psig, direct drive to the Baldor 2 hp, 20 Ω.
- Valve options, best first:
  1. **Rotary disc valve on the crank.** The window length sets the cutoff; swap discs to tune. One disc can feed both ends of a double-acting cylinder with two windows 180° apart.
  2. Cam-driven poppet valves, about 72° inlet duration (four valves for double-acting).
  3. Bash (ball) valve with uniflow exhaust. Fixed cutoff; recompression is not modelled.
  4. Slide valve. Not recommended: it is hard to cut off below about 70%.

## 5. Build notes

- **Icing:** air reaches −40 to −120 °C. Fit a water separator ahead of the regulator. Keep exhaust ports large and short.
- **Materials:** use aluminum or steel for the interstage pipe and the LP housing. PLA and many printed plastics go brittle long before −100 °C. Allow extra vane clearance for thermal shrinkage.
- **Interstage pipe:** a finned metal pipe (adds a few percent and reduces icing). With the through-hole layout there is no separate pipe.
- **Regulator:** set by test at about 70–90 psig for vane designs and 100 psig for the piston. Regulating is better than running wide open in every design.
- **Generator limits:** stay at or under about 3,000 rpm and 10 A at the start of the run. The regulator is what keeps the start inside these limits.
- **Load bank combinations:**
  - 20 Ω = 2 × 10 Ω in series.
  - 22 Ω = 2 × 10 + 2 × 1.
  - 24 Ω = 2 × 10 + 4 × 1.
  - 30 Ω = 3 × 10.
  - 16 Ω = 10 + 6 × 1.
- **Measure, then refit the model:**
  - The engine-inlet pressure during a test blow (calibrates the hose restriction).
  - Leakage at stall (calibrates the vane gap).
  - The actual charge pressure.

## 6. Scripts

**Current scripts (2026-12-05 23:07 UTC, tank-model supply)**, in `src/air-motor-sim/`; results in `results/`:

| Script | What it does |
| --- | --- |
| `supply.py` | The only supply source: hose fitted to the flowing gauge readings, 15 gal tank mass balance from 121 psig, hose-only check, gauge readings. |
| `real_supply.py` | Piston, single vane and compound sweep (pruned; `--full` for wide grids). Writes `results/real_supply.png/.txt`. |
| `compound_fast.py` | Vectorised compound vane solver, one tank per design, vane-retention check, leak gaps 0.03/0.015/0.0075 mm. |
| `offset_leak_sweep.py` | Through-hole compound: offset × leak gap × size × gear/load with buildability check. |
| `inlet_leak_study.py` | Inlet pressure and J/g differences; piston valve area and vane leak-gap sensitivity. |
| `supply_check.py` | Old imposed decay vs refit vs tank mass balance. |
| `vane_motor.py`, `engine_layouts.py`, `compound_ported.py` | Physics libraries only. |

**Legacy scripts** (old 200 psig supply, superseded) are now in `src/air-motor-sim/legacy/` with their plots; the table below describes them. The top of each script lists its guesses.

| Script | What it does |
| --- | --- |
| `optimize_run.py` | Shared orifice-flow function and constants. Grid search on regulator pressure × engine equivalent orifice, with the hose restriction, n = 1.2 tank, 50% engine, 80% generator. Plots and a Pareto frontier CSV. |
| `tank_blowdown.py` | The first generic blowdown script: lists of tank and regulator pressures, overlaid plots, energy table and CSV. Configurable NPT size, volume, temperature and load orifice. |
| `sweep_80scfm.py` | Pressure, flow and power vs time for the 80 SCFM sliding-pressure setup. CSV at 0.1 s. |
| `thermal_run.py` | Tank energy balance with wall heat. Compares isothermal, n = 1.2, adiabatic, and adiabatic + wall. Contains `work_per_kg()` with cutoff. |
| `cutoff_run.py` | Best average and peak vs cutoff (100% to 25%) using the thermal model. |
| `engine_layouts.py` | Piston cycle model (clearance, rod area), Baldor torque balance, 2 × single vs 1 × double at 150 cc, cutoff sweep, torque-ripple curves. |
| `piston_regulated.py` | The same pistons with a regulator cap and gear option. |
| `vane_motor.py` | Vane geometry, leakage, gear losses, tip Mach and wear limits. Sweeps size × close × regulator × gear × load. `--tip-limit 25` applies the wear-safe limit. Contains `gear_eta()`. |
| `compound_vane.py` | HP→LP compound vane on one shaft, geared to one Baldor 2 hp. Records tank, interstage and exhaust temperatures. |
| `compound_ported.py` | Compound vane with real port areas and the shared middle-plate through-hole (one-face vs two-face kidneys). Offset and pressure sweep results pending. |
| `compound_split.py` | HP and LP each direct to their own Baldor, scored on total power. |

## Final CAD and vane iteration handoff

- **Author:** Codex for Solar Dos. **Recorded:** 2026-12-06 13:21 America/Los_Angeles. **Status:** Branch pushed and ready for team PR.
- The team progressed from compliant flaps to rigid slides to all-TPU sliders. The TPU deformed enough to cause excess friction. The latest fin uses an outer body and a keyed insert to separate compliance from shape retention. The team supplied opaque and transparent CAD views. A same-slot comparison of travel and breakaway torque remains open.
- The final STEP contains an 18T pinion and 90T dyno gear for a 5:1 reduction. The OpenFOAM files cover the earlier compact 2:1 design. Both stage meshes imported and completed a short OpenFOAM 11 startup run. Clearance mesh quality and power from the final assembly require validation.
- [Hardware and fin CAD views](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/tree/d05851b454b4f2184399adfffd0469ef447f96b4/hardware) · [OpenFOAM cases and hose inputs](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/tree/83256af2320a10199a626d87230c3fd2de8fd9e6/fw) · [Branch comparison](https://github.com/hackallax2026-Solar-Dos/TwoStageRotaryVane/compare/main...4588bc5dbad95818479eda1f18373b36ff06a457)
