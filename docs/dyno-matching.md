# Dyno matching for the 30-second blowdown

Prepared by Codex for Parthiv on 2026-12-05 at 19:00 PST. Status is proposed. Power figures below are steady-running simulation results. Startup and production output still need bench measurements.

## First test

Start with the 150 cc piston configuration from the team model, at 40% cutoff, directly coupled to the 1 hp Baldor CDP3450 with 5 Ω. Try 6 Ω for a lighter electrical load. Keep the 2 hp CDP3590 with 12 Ω as the comparison. The model gives the two direct-drive candidates nearly the same score, so let reliable starts and measured 30-second power decide. The 2 hp unit has more modeled current headroom. The 1 hp unit has lower listed running drag, 0.22 versus 0.48 N·m. Measure breakaway for both.

| Air engine | Generator | Engine rpm / generator rpm | Load | Average / best 1 s | Max generator current | Max generator rpm |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Piston | Baldor 1 hp | 1 | 5 Ω | 263 / 357 W | 8.49 A | 1,383 |
| Piston | Baldor 1 hp | 1 | 6 Ω | 260 / 354 W | 7.71 A | 1,488 |
| Piston | Baldor 2 hp | 1 | 12 Ω | 267 / 360 W | 5.50 A | 962 |
| Compound vane, 16/44 cc | Baldor 1 hp | 4 | 6 Ω | 179 / 264 W | 6.67 A | 1,287 |
| Compound vane, 16/44 cc | Baldor 2 hp | 5 | 16 Ω | 171 / 256 W | 4.02 A | 928 |

The 1 hp piston case at 4 Ω gives only about 1.5 W more average than 5 Ω and uses 9.49 A of the event sheet's 9.7 A continuous figure. The bank can make 5 Ω from two 10 Ω resistors in parallel, 6 Ω by adding one 1 Ω in series, 12 Ω from a 10 Ω plus two 1 Ω in series, and 16 Ω from a 10 Ω plus six 1 Ω in series. For the 1 hp vane pairing, the modeled maximum engine speed is about 5,150 rpm.

The modeled piston runs for about 910–1,380 rpm and 2.1–2.9 N·m at the 1 hp generator shaft, or about 700–960 rpm and 3.2–4.2 N·m with the 2 hp unit. Treat those as running targets. For a turbine, measure loaded torque versus speed and air consumption at the hose. Gear down to a generator operating point in the measured usable range. This study contains no comparable turbine run.

## How to choose a load

The rated power and rpm describe an operating point when the machine is powered as a motor. On the dyno, use $E=k_n n$, $I=E/(R_w+R_L)$, $P_L=I^2R_L$, and $T_g \approx T_{\mathrm{drag}}+k_t I$, with the voltage constant $k_n$ in V/rpm. These estimates neglect additional brush voltage drop and assume constant running drag. A smaller $R_L$ steepens the generator's torque demand versus rpm. The operating point is where the geared generator load and air-engine torque meet. Evaluate that point throughout the blowdown and score the voltage trace using $V_L^2/R_L$. Match the load to the engine, and check current, speed, and per-resistor dissipation. At $R_L=R_w$, half of the electrical power is lost in the winding even at fixed speed.

For example, 250 W into 5 Ω needs 7.07 A. The 1 hp Baldor requires approximately 1,150 rpm and 2.47 N·m to supply that point. The 2 hp Baldor can deliver 250 W into 12 Ω at roughly 800 rpm and 3.59 N·m. At the event sheet's rated speeds and continuous currents, the winding-only upper bounds for the two Pittmans are about 39 and 46 W into an optimally chosen resistor. Their lower listed drag makes them useful for a lower-power test.

## Startup and sizing

- With air isolated, pull tangentially on a known-radius lever with a spring scale or force gauge. The breakaway torque is $T_{\mathrm{break}}=F r$. Repeat across starting angles for the engine, generator, and assembled drivetrain, and record the maximum. Then verify air starts at the same angles and the pressures you expect to encounter. The pressurized starts capture pressure-dependent seal drag and valve timing. Record spin-up time with the chosen load connected.
- A stationary generator feeding a passive resistor has zero steady electromagnetic braking torque. Breakaway still includes the brushes, bearings, seals, drivetrain and angular torque detents. Once moving, net torque sets acceleration through $J_{\mathrm{eq}}\alpha$. Generator inertia referred to the engine shaft is $J_g/G^2$ for $G=n_{\mathrm{engine}}/n_{\mathrm{gen}}$. Keep gearbox and flywheel inertia in the same budget.
- A single-cylinder crank can have zero effective moment arm at dead center. If the piston has a start-angle gap, verify that a repeatable start position is allowed or address it with phased cylinders. A flywheel helps carry a moving crank through low-torque portions of the cycle and adds inertia during startup. Vane starting torque can also vary with rotor position. [Atlas Copco vane motor performance guide](https://www.atlascopco.com/en-us/itba/industry-solutions/Airmotors/technicalguide/performance)
- For piston and vane, size by admitted volume per revolution and work per revolution at the available inlet pressure. For a given inlet volumetric flow, more displacement trades speed for torque. Too much air demand pulls down inlet pressure or drains the tank early. Contact drag, leakage and valve or port restrictions can dominate the effect of size. Measure inlet pressure under load and log rpm and resistor voltage on the same 30-second runs.

## Model and evidence

- Inputs use the event sheet's motor constants, resistor values, and rated speeds as screening ceilings. The latter are a conservative modeling choice. Confirm operating and measurement limits for the actual dyno hardware. ABB's CDP3590 performance sheet gives 68.3 V/krpm versus the event sheet's 71.5 V/krpm. Substituting the ABB value and the corresponding SI torque constant changes the modeled 12 Ω piston average from 267.4 to 266.6 W, with modeled peak speed rising from 962 to 1,005 rpm. [ABB CDP3590 performance sheet](https://www.baldor.com/api/products/CDP3590/infopacket#page=6) · [maxon generator equations](https://support.maxongroup.com/hc/en-us/articles/360004496254-maxon-Motors-as-Generators)
- The comparison uses the team study at [95e0093](https://github.com/hackallax2026-Solar-Dos/agent_workspace/commit/95e009338a389e25a63a5bee6c0ad2c9c09f3042). It uses one 15 gal tank starting at 121 psig and the fit to the open-hose blowdown. Flow in the open-hose test was estimated from tank gauge readings at about 13 g/s early and 7 g/s late. Motor inlet pressure and flow depend on the load. [Corrected hose test](https://github.com/hackallax2026-Solar-Dos/agent_workspace/blob/95e009338a389e25a63a5bee6c0ad2c9c09f3042/docs/tests/hose-blowdown-01.md)
- The piston sweep kept the baseline cycle and mechanical efficiency, balanced hose flow against piston demand at the steady torque intersection, updated tank mass at each time step, and evaluated the same 30-second average and moving one-second peak. The 12 Ω Baldor 2 hp case reproduces the team's rounded reference values. The vane sweep kept the 8+8 vane reference geometry and ran the team's compound model with each generator. It used a 0.03 mm assumed gap, fixed engine geometry, discrete resistor values, and the study's assumed gear efficiencies. The models omit breakaway, physical acceleration, and the piston's cycle-by-cycle torque ripple. Reported peaks are modeled moving averages, so use logged bench peaks for the final comparison.
