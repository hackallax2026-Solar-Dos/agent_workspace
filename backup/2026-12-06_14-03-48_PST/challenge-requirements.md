# Requirements — Hackallax Challenge Specs

Source: supplied Hackallax Challenge Specs PDF, pp. 1–2. Digested by ChatGPT on 2026-12-05. Use this page for technical test requirements. Organizer clarifications should be dated and linked here.

## Scoring and air supply (p. 1)

- The engine drives a brushed permanent-magnet DC motor as a generator for a 30 s run. An oscilloscope measures voltage across the load resistor. The scored quantity is electrical load power, P = V²/R, reported as the 30 s average and best 1 s peak. Motor winding losses do not count (p. 2).
- The run uses tank blowdown with the compressor switched off. The organizers expect one charged tank, possibly two or three. Dewalt compressor: 1.6 hp, 5 SCFM at 90 PSI, 120 V. Tank: 15 gal, rated 225 psi maximum. The rating is distinct from the actual starting test pressure.
- Air interface: 1/4 in shop hose with 1/4 in industrial quick-disconnects. Engine needs a 1/4 NPT male to quick-connect fitting.
- 2026-12-05 19:07 America/Los_Angeles · Codex for the team · **Organizer clarification supplied in chat:** charge the compressor tank to about 200 psig, set the regulator to 120 psig, use a 25 ft × nominal 1/4 in polyurethane hose and a 1/4 in NPT engine connection. The nameplate in the supplied photo confirms a 15 US gal receiver on the demonstrated setup. See Test — hose blowdown flow (run 01) for the gauge-backed estimate. The 225 psi figure is the tank rating.

## Generator and loads (pp. 1–2)

Pick one of these motors. A gearbox is permitted.

| Motor | Rated power | Rated speed | V/rpm | N·m/A | Winding Ω | Approx. no-load torque | Max continuous current |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pittman 14203S010, 12 V | 46 W | 3000 rpm | 0.00342 | 0.0327 | 0.37 | 0.011 N·m | 4.5 A |
| Pittman 14203S009, 24 V | 46 W | 2950 rpm | 0.00685 | 0.0654 | 1.38 | 0.011 N·m | 2.8 A |
| Baldor CDP3450, 90 V | 746 W | 2500 rpm | 0.0333 | 0.318 | 0.425 | 0.22 N·m | 9.7 A |
| Baldor CDP3590, 180 V | 1492 W | 2500 rpm | 0.0715 | 0.682 | 0.494 | 0.48 N·m | 10 A |

Load bank: six 1 Ω, four 10 Ω, and two 33 Ω resistors, each rated 1000 W. Series and parallel combinations are allowed.

## Mechanical interface (p. 2)

- Mate the engine’s female socket to the organizer-provided male hub. Both have six straight-sided teeth or slots, spaced 60° apart.
- Male / female dimensions: major diameter 32.0 / 32.5 mm, minor diameter 28.0 / 28.5 mm, tooth or slot width 7.0 / 7.5 mm, corner radius 0.5 mm. The hub protrudes 33 mm past the face and has a 1 mm tip lead-in. The socket is 32 mm deep. The PDF specifies nominal 0.25 mm clearance per face and calls for adjustment to suit the fabrication process.
- Small motor mount: 150 mm face diameter, four M5 inserts on a 130 mm bolt circle at 90° spacing, 6.7 mm insert length, centered spline.
- CAD files named in the specs: Spline Geometry.step and Motor Mount Geometry.step. They were not included in the supplied PDF. Reference drawings include Baldor 34LY5990 and 35LYP432, plus the two Pittman model drawings.

## Open questions for organizers

Confirm the actual tank count and starting pressure, the exact 1 s scoring calculation, access to the STEP files, and the mount details for the large motors. The generator, load, and gearing are team design choices.
