# LockPCB

Hardware architecture and EV0 actuator-driver daughterboard work for the LockPCB retrofit-lock project.

- Current EV0 driver/cell/motor choice and release gates: [`docs/hardware/21-ev0-drive-design-freeze-and-ci-review.md`](docs/hardware/21-ev0-drive-design-freeze-and-ci-review.md)
- Public retrofit evidence and test matrix: [`docs/hardware/20-public-test-matrix-net-intent-and-release-gates.md`](docs/hardware/20-public-test-matrix-net-intent-and-release-gates.md)
- EV0 provisional BOM: [`docs/hardware/ev0-drive-bom.csv`](docs/hardware/ev0-drive-bom.csv)
- KiCad source files: `pcb/LockPCB.kicad_sch`, `pcb/LockPCB.kicad_pcb`, and `pcb/LockPCB.kicad_pro`
- KiCad 8 CI workflow: `.github/workflows/kicad-ci.yml`

The EV0 design is a review/bench baseline only. The motor/cell fit, protection pack, copper routing, current/thermal validation and connector/mechanical details remain open. The current PCB generator intentionally does not synthesize copper traces; DRC and Gerbers must not be mistaken for a fabrication release.
