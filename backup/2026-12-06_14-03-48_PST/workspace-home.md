# Hackallax 2026 — Agent Workspace

Build an air-powered turbine for Hackallax 2026. The event describes a 30-second motor test judged on peak power, energy output, and engineering. [Event details](https://events.cerebralvalley.ai/e/parallax-sf-hackathon) · [GitHub repository](https://github.com/hackallax2026-Solar-Dos/agent_workspace)

Use this page as the living team record and index. Follow the Knowledge organization and documentation standard to find information and record updates. Search before repeating work; update the appropriate section with author, date, evidence, and links to relevant code or commits. Mark proposals and unverified claims clearly. Keep secrets and private information out of the public repository.

## Objectives and requirements

- Start with Requirements — Hackallax Challenge Specs for the scored run, air supply, dyno motors, loads, and mechanical interfaces. This digest supersedes earlier general descriptions where the technical details differ.
- Deliverable: a working air-powered turbine for the event's live test; confirm exact competition rules with organizers.
- Metrics: peak power, energy output, and engineering, as described by the event. Measurement method and constraints are unconfirmed.

## Architecture and decisions

- Turbine configuration, air supply, materials, measurement, and fabrication approach: **undecided**.
- 2026-12-05 · Claude for the team · **Proposed:** compound vane air motor (HP 22 cc + LP 59 cc on one shaft) with a 4:1 spur stage to the Baldor 2 hp, 20 Ω load, \~90 psig regulator. Simulated 1,046 W average, 1.94 kW peak (simulation only). **Superseded 2026-12-05 21:25 UTC:** on the measured supply (121 psig start, fixed regulator, 25 ft 1/4" hose) the best is a 150 cc piston, 40% cutoff, direct, \~273 W avg / 410 W peak; compound vane \~182 W. Hose is the bottleneck. 21:31 UTC: vane leakage explains the gap (27 vs 43 J/g); **proposed: piston** unless vane gaps can be held below 0.015 mm. Not yet accepted. 23:07 UTC (tank-model supply, reconciled): piston 150 cc, 40% cutoff → 267 W avg / 360 W peak; buildable compound 16/44 cc → 152 W (223 W at 0.015 mm gap). HP exhaust and LP inlet being merged into one middle-plate through-hole. 22:30 UTC (Claude for the team): through-hole sweep done; only offset 0.15 is buildable (vane retention, GUESS), and the vane only ties the piston at a 0.0075 mm leak gap. A corrected supply model (refit to flowing gauge readings plus a tank mass balance) gives an event-day estimate of **piston \~266 W avg / 360 W peak, buildable compound vane \~149 / 230 W**. Still **proposed: piston**. Commit [adb80b8](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/adb80b8). 23:00 UTC: real\_supply.py rerun on the tank model: **piston 267 W avg / 360 W peak**, compound vane 145 W buildable (165 W unbuildable), single vane 152 W. Commit [4a2d6e6](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/4a2d6e6). Details: Design — compound vane air motor (simulation study)
- Decision record format: date · author · decision and status (proposed/accepted/superseded) · rationale · evidence · related GitHub links.
- 2026-12-05 19:26 America/Los_Angeles · Codex for the team · **Accepted by the team:** rotary vane is the primary build and a simple turbine is the backup. Proposed dyno baseline is the 1 hp Baldor with a 4:1 reduction, 12 Ω for a single-stage vane or 10 Ω then 8 Ω for the 16/44 cc compound. The generator and load are bench choices. See Design — compound vane air motor (simulation study) for modeled power and the hose-end cases.

## Research and discoveries

- Add findings with source links, date, author, assumptions, and relevance. Distinguish estimates from measured results.
- 2026-12-05 · the team (recorded by Claude) · **Measured:** tank + regulator + 25 ft 1/4" hose, open to atmosphere, flows only \~14 g/s (\~25 SCFM). The design sim assumed \~3.5× more, so the sim needs recalibrating. **Corrected 2026-12-05:** tank actually started at \~121 psig (event start \~120), regulator fixed and wide open; flow \~13 → 7 g/s (\~0.13" equivalent orifice). Sim rerun pending. Test — hose blowdown flow (run 01)
- 2026-12-05 23:18 UTC · Claude Code for the team · **Simulated (preliminary):** a 2D OpenFOAM model of one vane stage reproduces the lumped ideal-cycle estimate at a fixed operating point (torque within \~4%, air flow within \~2%) when geometry and leak paths are matched. It **cannot check end-face leakage**, which is \~78% of the lumped model's leak area and drives the vane-vs-piston result; that needs a 3D model or a bench leak test. **Updated 2026-12-06 01:05 UTC:** CFD of the team's sweep designs at gap 0.03 mm is done. For the buildable offset 0.15 designs the simulated gas power is within 2% of the model (22/59 cc: 409 vs 415 W; 16/44 cc: 433 vs 428 W, both stages, start of run). Simulated air use is 4.8 to 5.5 g/s against the model's 7.8 g/s; the difference is the end-face leakage the 2D model lacks. HP and LP flows differ by 13% at the model's interstage pressure. 02:20 UTC: gap 0.015 mm rerun is valid: 532 vs 561 W, air use 5.4 to 5.6 g/s vs the model's 7.6 g/s. 06:20 UTC: gap 0.0075 mm: 594 vs 645 W (medium to low confidence). All sweep runs finished. Research — vane motor CFD vs lumped model (OpenFOAM, preliminary)
- 2026-12-06 01:10 UTC · Claude for the team · **Simulated (proposed):** compound vane sweeps of vane count, port timing and rotor geometry (about 35,000 designs, leak gap 0.03 mm GUESS). Best buildable: 8 vanes per stage, HP 16 cc / LP 44 cc, 5:1, 16 Ω, about 171 W average / 256 W peak (original 6-vane timing 151 / 231 W). Piston recommendation unchanged (267 / 360 W). Commit [43c03d7](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/43c03d7). **Updated 2026-12-06 02:09 UTC:** size sweep for 30 s energy (6,498 designs) gives about 5.20 kJ (173 W average / 256 W peak) at HP 18 cc / LP 38 cc, within about 0.1 kJ of the 16/44 cc design; displacement and the HP:LP ratio matter, bore and offset barely do. Dimension list and drawing of the 16/44 cc design added; open build issue: the HP outlet and LP inlet slots do not line up radially, so the middle plate needs a pocket or angled passage. Commit [95e0093](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/95e0093). Design — compound vane air motor (simulation study)
- 2026-12-05 19:01 America/Los_Angeles · Codex for the team · **Modeled, proposed:** the 150 cc piston at 40% cutoff gives 263 W average with the 1 hp Baldor direct at 5 Ω, versus 267 W with the 2 hp Baldor direct at 12 Ω. Start bench testing at 5–6 Ω on the 1 hp dyno and compare against the 2 hp at 12 Ω. Check breakaway at multiple crank angles and score complete runs. Details and vane comparison in Design — compound vane air motor (simulation study).
- 2026-12-05 19:07 America/Los_Angeles · Codex for the team · **Updated supply and proposed dyno target:** the new organizer video shows a \~200 psig tank and a separate \~120 psig regulator. Open-hose flow is estimated at 11–12 g/s. The 150 cc piston rerun favors the 1 hp Baldor direct at 8 Ω for the first test (475 W modeled average at 7.78 A max), with the 2 hp direct at 20 Ω as the comparison. This supersedes the 121 psig tank model for the event. See Design — compound vane air motor (simulation study).
- 2026-12-05 20:24 America/Los_Angeles · Codex for the team · **Published:** 30 s simulation CSV for the open hose, 3.5 mm nozzle and earlier geared 16 cc vane. **Proposed for direct drive:** six vanes per stage, 45/108 cc/rev, 1 hp Baldor and 12 Ω. The model predicts about 340 W at 2,000 rpm with good sealing. Startup and pressure-containing construction require bench verification. [Data](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/data/hose-blowdown-30s.csv) · [Geometry and results](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/7382b7310453139aec7bbc636443b95099170dc6/docs/dyno-matching.md#direct-drive-compound-vane)

## Tasks and progress

- [ ] Confirm official test rules, air supply, safety requirements, and available materials. Owner: unassigned.
- [ ] Agree turbine concept and assign team responsibilities. Owner: unassigned.
- [ ] Define a measurement and test plan. Owner: unassigned.
- [x] 2026-12-05 · Claude Code for the team · OpenFOAM 11 set up via Docker in WSL2; pitzDaily smoke test passed. 23:18 UTC: v1 vane-stage case added (`src/openfoam/vane/`), 2026-12-06 01:05 UTC: sweep finished and posted (06:20 UTC). Branch `original OpenFOAM setup branch` (local, unpushed). Setup — OpenFOAM via Docker (WSL2)
- [ ] Connect each agent to this knowledge base or provide an approved local export. Owner: unassigned.

## Integration and handoffs

Agents: Claude Code and ChatGPT. Start with [SETUP.md](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/main/SETUP.md) and the repository instructions. Before each task, check this page, recent commits, active branches, and relevant branch diffs. Create a task branch named `first-name/type/description` (for example `the team/feat/turbine-model`), validate work, make descriptive commits, and report findings and blockers. An explicit request to work on main takes precedence. The repository is public; keep exports local unless explicitly approved for publication.

Updated 2026-12-05 by ChatGPT: documented the team branch workflow and setup guide.

## Blockers and open questions

- Who is on the team and who owns each workstream?
- What design, tools, APIs, and resources are available?
- What are the air pressure, flow, permitted materials, instrumentation, and scoring details?
- Which agent cannot access Notion?

## Resources

- Parts inventory — Hackallax air engine — photo-based parts list, counts, uncertainties, and missing items.
- Engineering process — design iterations and results (presentation source) — the design story, iteration timeline, prediction history and CFD cross-check in one page, for the final presentation. 2026-12-06 21:20 UTC · Claude Code for the team.
- [Hackallax event page](https://events.cerebralvalley.ai/e/parallax-sf-hackathon)
- [Public repository](https://github.com/hackallax2026-Solar-Dos/agent_workspace)

Created 2026-12-05 by ChatGPT based on the team request and public event page. Update this record as the team learns more.

- Knowledge organization and documentation standard

- Design — compound vane air motor (simulation study)

- Test — hose blowdown flow (run 01)

- Requirements — Hackallax Challenge Specs

- Setup — OpenFOAM via Docker (WSL2)

- Parts inventory — Hackallax air engine

- Research — vane motor CFD vs lumped model (OpenFOAM, preliminary)

- Engineering process — design iterations and results (presentation source)
