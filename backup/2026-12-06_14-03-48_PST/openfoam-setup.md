# Setup — OpenFOAM via Docker (WSL2)

Status: **verified** (smoke test only). Recorded 2026-12-05 by Claude Code for the team . GitHub: branch `original OpenFOAM setup branch` (local, not pushed), files `docs/openfoam-setup.md`, `src/openfoam/`.

## Result

- OpenFOAM Foundation v11 via Docker image `openfoam/openfoam11-paraview510`, run inside WSL2 Ubuntu 24.04. Native `apt` install was not possible: sudo needs a password.
- Smoke test `src/openfoam/validate.sh` (tutorial pitzDaily, incompressibleFluid) ran to `End` in \~40 s.

## Gotchas

- Image entrypoint is a banner shell, so commands must override it with `--entrypoint bash`.
- `$FOAM_TUTORIALS` is empty in the container; tutorials are in `/opt/openfoam11/tutorials`.
- pitzDaily needs `blockMesh -dict .../resources/blockMesh/pitzDaily`.
- Docker is not on the Windows PATH; use WSL.

## Limitations / next step

- Only a tutorial was run. No turbine or air-motor CFD case exists yet, and nothing was compared with the hose blowdown test.
- Next: define a first case (e.g. hose/orifice flow to check the \~14 g/s measurement).
