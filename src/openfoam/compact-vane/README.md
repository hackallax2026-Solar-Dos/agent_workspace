# Compact compound vane CFD

Two independent 3D frozen-rotor cases for OpenFOAM Foundation 11. Each includes the axial plate windows, both end clearances, the rotor seal-line clearance, six slots, vane flanks and the tip gaps. Use these cases for geometry, port and leakage studies at a selected shaft angle. A moving mesh or a separate chamber model is needed to obtain work and torque across a complete cycle.

[Dimensioned assembly sketch](../../../docs/diagrams/compact-vane-2-to-1.svg) · [Bench design and port sizing](../../../docs/dyno-matching.md#assembly-port-windows-and-first-fit-clearances) · [OpenFOAM 11](https://openfoam.org/release/11/) · [Gmsh reference](https://gmsh.info/doc/texinfo/)

## Build inputs

[design.json](design.json) contains the case dimensions. Both stages use six 3.00 mm thick vanes, 60° apart and centered in the slots for the reference case.

| Dimension in mm unless noted | HP | LP |
| --- | ---: | ---: |
| Bore diameter | 48.00 | 64.00 |
| Rotor OD | 41.12 | 53.60 |
| Rotor offset | 3.36 | 5.12 |
| Rotor working length | 23.30 | 27.50 |
| Vane, radial × axial × thickness | **12.00 × 23.27 × 3.00** | **18.00 × 27.47 × 3.00** |
| Slot, radial depth × width, through axial length | **12.70 × 3.08, through 23.30** | **18.70 × 3.08, through 27.50** |
| Slot-bottom radius from shaft center | 7.86 | 8.10 |
| Nominal tip travel over a revolution | 6.72 | 10.24 |
| Inlet / exhaust angular windows | 30°–95° / 205°–325° | 30°–75° / 205°–325° |
| Inlet / exhaust open area | 30 / 115 mm² | 28 / 230 mm² |

Measure slot depth **radially inward from the finished rotor OD on the slot centerline**. The 8 mm shaft leaves about 3.9 mm HP and 4.1 mm LP from shaft OD to the bottom of the slot before any keyway or pilot drilling. Check that ligament before cutting deeper. The 0.70 mm difference between blade length and slot depth is nominal packaging space. Account for tool radii, preload hardware and retraction over the full travel.

The reference rotor is centered axially, with 0.06 mm to each plate and 0.08 mm radial clearance at the seal line. Blade ends have 0.075 mm each, and slot flanks have 0.04 mm each. The model conforms the vane tip to the local bore and holds it at **0.04 mm radial gap for meshing**. The hardware concept uses tip contact once biased. The four plate windows use the crescent definition in the design notes and extend **4 mm** beyond the ported face to expose inlet and outlet boundary patches. This is a CFD reference depth. Replace it with the as-built plenums and drilling geometry for a manifold study. The cases model each isolated stage, with shaft bypass and the transfer tube outside the domain.

The shaft is the +Z axis, the rotor center is at Y = +offset, and the ported plate is at Z = 0. Viewed from −Z, clockwise is measured from +Y toward +X. The default first vane lies at 14°, as shown in the sketch. Use the actual clocking when comparing stages and keep the same reference face.

## Reference flow conditions

These are candidate interface conditions from the one-tank model at the 12 Ω operating point, with approximately 4,000 rpm at the vane shaft and 2,000 rpm at the Baldor. The solver uses absolute pressure in Pa. Temperatures are representative dry-air conditions for initialization and inlet boundaries.

| Stage | Inlet total pressure | Outlet static pressure | Inlet temperature |
| --- | ---: | ---: | ---: |
| HP | 473,642 Pa | 290,241 Pa | 294 K |
| LP | 248,183 Pa | 101,325 Pa | 250 K |

The HP outlet and LP inlet are distinct pressure planes across the transfer path. For a coupled model, replace both with a short 8–10 mm clear-bore passage and resolve its pressure loss. At the inlet prescribe pressure and use mass flow to compare with the supply model. The [earlier hose CSV](../../../data/hose-blowdown-30s.csv) covers the open hose, nozzle and single-stage vane.

## Generate and run

Use a Python environment with Gmsh 4.15.2 to generate the mesh, then an OpenFOAM Foundation 11 terminal for conversion and solving. From this directory:

```sh
python3 -m pip install gmsh==4.15.2
python3 build_case.py --stage hp --phase 14 --mesh-mm 1.2 --output runs/hp14
python3 build_case.py --stage lp --phase 14 --mesh-mm 1.2 --output runs/lp14

cd runs/hp14
gmshToFoam stage.msh > log.gmshToFoam
checkMesh > log.checkMesh
foamRun > log.foamRun
```

Repeat the last three commands in the LP directory. The first-order MSH 2.2 file uses meters. Its physical patches are `inlet`, `outlet`, `rotorVanes` and `housing`. Generated `inputs.json` captures the actual dimensions, stage and angle used. The solver is transient compressible laminar perfect-gas flow with adiabatic, stationary no-slip walls. The `inletMassFlow` and `outletMassFlow` tables sum `phi` in kg/s with outward-positive sign.

For the team's Docker setup, the steps in the OpenFOAM terminal can also run together:

```sh
docker run --rm --platform linux/amd64 --entrypoint /bin/bash \
  -v "$PWD/runs/hp14:/case" openfoam/openfoam11-paraview510 \
  -c 'source /opt/openfoam11/etc/bashrc && cd /case && gmshToFoam stage.msh && checkMesh && foamRun'
```

From the case directory, a short setup check can use `foamDictionary system/controlDict -entry endTime -set 1e-7` and `foamDictionary system/controlDict -entry maxDeltaT -set 2e-8` before running `foamRun`. Restore the template settings or regenerate the case for a longer run.

The HP and LP meshes generated at 14° with a 1.2 mm maximum target size both returned `Mesh OK` after import into Foundation 11. Both completed the short setup solve. Many faces near the narrow gaps were severely non-orthogonal. These runs verify mesh import and solver startup. Use a locally refined mesh with multiple cells across each clearance and compare successive resolutions before using the flow values.

For an angle sweep, generate cases across one 60° vane pitch. The sample mesh is a coarse setup check. Refine the end, tip and slot gaps locally, inspect `checkMesh`, and check convergence of inlet/outlet mass flow and pressure before interpreting leakage. For a moving model, move the rotor and vanes together while letting the vanes slide radially, with the port plates fixed. A 30 s prediction needs changing supply conditions or a sequence of operating points.

## PLA/TPU fit trial and springless bias

Use PLA for fitting the rigid geometry and captured TPU on stationary face joints outside the working bore. Set the plate gap with hard stops or shims independently of gasket compression. Full-pressure testing requires verified pressure containment. At a stall, the inlet can approach the regulator setting around 120 psig. If rated containment is unavailable, use the printed vane parts for dry fit and low-pressure airflow trials. [Pressure safety guidance](https://ehs.lbl.gov/resource/esh-manual-pub-3000/ch07/) · [Static face seal guidance](https://www.parker.com/literature/Praedifa/Catalogs/Catalog_O-Ring-Handbook_PTD5705-EN.pdf#page=9)

For a printed fit trial, start with a slot coupon with 0.15, 0.20, 0.25 and 0.30 mm **total extra slot width** over the actual blade thickness. Try roughly 0.15–0.25 mm seal-line radial clearance and 0.10–0.20 mm rotor-to-plate clearance per face, then select the smallest combination that turns freely with the plates bolted, both before and after cooling. Rotor and casing can cool at different rates. As an illustration, a 64 mm bore at 70 μm/(m·K) shrinks about 0.13 mm in diameter across 30 K. Measure the printed part. When editing minimum radial clearance in the case inputs, adjust the rotor OD to match. [Printed-polymer expansion measurements](https://www.mdpi.com/1996-1944/17/18/4668) · [Printed fit guidance](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

Centrifugal force supports the vanes once running. At zero rpm it supplies zero preload. A springless pneumatic option feeds each stage's own inlet pressure through a separate stationary face groove to the roots of that stage's vanes. Check that the groove reaches the individual slot roots at every start angle and allows air to return as a vane retracts. A restriction can limit bleed flow. Use a pressure regulator or a designed bleed to limit static pilot pressure. With the example blades, 10 psi differential across the root gives about 4.8 N HP or 5.7 N LP. Excess bias increases drag. The reference cases close the pilot path and hold the vane positions fixed. Add the as-built gallery and a separate pilot boundary when evaluating springless bias. [Pressure-backed vane example](https://patents.google.com/patent/US5163825A/en)
