# EV0 actuator-driver design choice, pin audit, and KiCad validation plan

**Date:** 2026-12-14
**Scope:** one brushed-DC motor-driver daughterboard and its interface; this is not a complete BLE smart-lock design. The selected controller, regulator, BLE/NFC and safety firmware are outside this board.
**Status:** engineering baseline for KiCad generation and bench evaluation only. Mechanical fit, copper routing, ERC/DRC results and thermal behavior remain subject to the CI run. **Not for fabrication.**

## 1. Design choice for EV0

| Decision | Choice | Reason / boundary |
|---|---|---|
| Actuator class | Brushed DC gearmotor with one bidirectional H-bridge | Keeps the motor/H-bridge question separate from the BLDC three-phase bridge path. |
| Motor candidate | **Pololu item #1101, 100:1 Micro Metal Gearmotor HP 6V** | Manufacturer lists 6 V, 310 rpm no-load, 100 mA no-load current, 1.6 A theoretical stall current, 1.7 kg·cm extrapolated stall torque, 10 × 12 mm gearbox cross-section and a 3 mm D shaft. Manufacturer warns the stall figures are extrapolated and stalls can damage the motor/gearbox quickly. This is a purchasable bench candidate, not yet shown to fit the LockPCB mechanism. [Manufacturer page](https://www.pololu.com/product/1101). |
| Battery topology | **1S Li-ion, one Molicel INR-18650-P28A candidate cell in an externally protected pack** | 3.6 V nominal, 4.2 V charge ceiling, 2.5 V rated-discharge test cutoff and 2.8 Ah typical capacity. The EV0 operating cutoff is provisionally 3.0 V under motor load, above the DRV8833's 2.7 V minimum. The bare P28A is not a protected cell; pack PCM, contacts, enclosure and exact installed envelope remain to be specified. [Molicel datasheet](https://www.molicel.com/wp-content/uploads/INR18650P28A_1.3_Product-Data-Sheet-of-INR-18650-P28A-80093.pdf) and [product page](https://www.molicel.com/product/inr-18650-p28a/). |
| 2S route | **Not selected for this first actuator spin** | A 2S pack would require a defined 6 V motor rail or a motor specifically rated for 2S voltage, plus a different supply/cutoff and thermal design. Direct 2S on the selected 6 V motor is not accepted. Keep 2S as a separate future variant, not a populate option on this EV0 board. |
| H-bridge | **TI DRV8833PWPR, HTSSOP-16 with exposed PowerPAD (PWP)** | 2.7–10.8 V operating range, integrated current regulation and two bridges; populate only bridge A. Use the exact PWP pin map (different from RTY/WQFN numbering). [TI datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf). |
| Current-limit shunt | **R3 = 0.27 Ω, 1%, 0.5 W, 2512** from AISEN to GND; BISEN directly to GND | Nominal chop threshold `200 mV / 0.27 Ω = 0.741 A`. Datasheet VTRIP and resistor tolerances give **0.587–0.898 A** before dynamic overshoot, blanking, decay mode and layout effects. At 0.898 A, static shunt dissipation is about 0.218 W. This is a first bench setting, not a validated motor current limit. |
| Charging | None on this daughterboard | Avoids adding a charge controller/USB interface before system requirements and pack protection are frozen. |

The 1S choice prioritizes a compact single-cell architecture and avoids a boost stage. Its main tradeoff is that a nominal 6 V motor is under-driven at the 1S rail: available speed/torque and lock success are not presumed. The motor gearhead's 100:1 reduction is not itself evidence of adequate torque at the lock output; a further gear/coupler stage may be needed and has not been selected.

## 2. Torque and current arithmetic (estimates, not product test results)

Pololu's stall figures imply a winding/gearhead torque constant estimate of about `0.1667 N·m / 1.6 A = 0.104 N·m/A`. Assuming winding resistance is approximately constant over the relevant short pulse, the 6 V stall current would scale to about 1.12 A at 4.2 V and 0.80 A at 3.0 V. The corresponding no-load speed scale is approximately 217 rpm at 4.2 V and 155 rpm at 3.0 V, versus 310 rpm at rated 6 V. These are first-order extrapolations from the manufacturer values; battery sag, brush drop, motor temperature and gearbox load will change them.

At the selected nominal 0.741 A chopper point, the same linear torque-current approximation gives about **0.077 N·m at the micro-gearbox output**. Across the 0.587–0.898 A trip tolerance, the approximation is about **0.061–0.094 N·m**. These are near-stall motor/gearbox output estimates, not continuous rated torque, not cylinder torque and not a measured LockPCB output.

For scale only, the unrelated Nuki Ultra review's approximately 1.28 N·m actuator figure is an external commercial reference, not a required LockPCB load. If a separate gear stage were assumed to be 65% efficient, matching 1.28 N·m would require roughly **21:1 to 33:1 additional reduction** across the 0.094-to-0.061 N·m range. No such gear stage, efficiency, shaft, clutch or allowable tooth load has been identified. This candidate therefore has **no demonstrated torque margin** against that comparison point; do not claim the selected motor will operate a LockPCB target lock.

No run-success probability can be computed from mixed reviews/forum anecdotes. They lack a shared lock cylinder, load-angle curve, battery state, cycle protocol and success/failure denominator. Winding temperature is not frozen: the selected motor vendor's available public page gives no matched winding-temperature limit, and surface “warmth” reports from commercial locks are not winding measurements. Set the thermal limit only after obtaining the exact motor winding/insulation rating or conducting a resistance-based winding-temperature test.

## 3. Schematic/netlist audit intent (DRV8833 PWP, not RTY)

The generated schematic must be checked against this exact PWP top-view assignment from the TI datasheet:

| PWP pin | Signal | EV0 net / connection |
|---:|---|---|
| 1 | nSLEEP | `NSLEEP`, with R1 100 kΩ pull-down and host input |
| 2 | AOUT1 | `MOTOR_A` to J2.1 and external motor M1.1 |
| 3 | AISEN | `AISEN` to R3.1 only |
| 4 | AOUT2 | `MOTOR_B` to J2.2 and external motor M1.2 |
| 5 | BOUT2 | Explicit no-connect; bridge B not paralleled |
| 6 | BISEN | `GND` directly; unused bridge current regulation disabled |
| 7 | BOUT1 | Explicit no-connect |
| 8 | nFAULT | `NFAULT`, open-drain, R5 10 kΩ pull-up to host `VIO_3V3` |
| 9 | BIN1 | `GND` |
| 10 | BIN2 | `GND` |
| 11 | VCP | `VCP`, with C3 10 nF to `VM_BUS` |
| 12 | VM | `VM_BUS`; C1 ≥10 µF to GND |
| 13 | GND | `GND` |
| 14 | VINT | `VINT`; C2 2.2 µF to GND |
| 15 | AIN2 | `AIN2`, R4 100 kΩ pull-down |
| 16 | AIN1 | `AIN1`, R2 100 kΩ pull-down |
| 17 | Exposed PowerPAD | `GND`, connected to the ground copper land |

**Required R3 test in generated netlist:** U1.3 and R3.1 are on `AISEN`; R3.2 is `GND`; U1.6 (`BISEN`) is separately `GND`. The pin-audit program fails if AISEN and BISEN are shorted together, R3 is not in the AISEN return, or unused B outputs appear on a net. This is a pin-level KiCad-exported-netlist comparison, not just a text-label check.

The control header is six pins: 3.3 V I/O, ground, nSLEEP, AIN1, AIN2, and nFAULT. The controller is external. nSLEEP and both A inputs default low with external pull-down resistors; this does not protect against a host actively stuck high. The MCU must implement a bounded motor command/timeout and battery-low shutdown before any powered test. Physical e-stop and pack protection are not part of the current board layout and remain blockers.

## 4. KiCad CI and manufacturing-output rules

The active branch now uses the KiCad 8.0 release PPA installation flow on Ubuntu 24.04, preceded by a `kicad-cli version` major-version gate. The workflow generates the pin-level schematic from KiCad 8 library symbols, exports a KiCad netlist, checks all mapped pins (including AISEN/BISEN/R3), creates PCB footprint placement from that exported netlist, runs ERC and DRC, exports schematic/PCB SVG and preliminary Gerber/drill files, and uploads the reports. On a push with a passing pin audit it persists the schematic, project file and exported netlist to this **same branch**. The current placement-only PCB was generated and persisted by CI; later generated PCB revisions stay in the run artifact to avoid non-deterministic UUID-only board commits.

The current PCB generator intentionally does not invent copper routing. Consequently, an unconnected-pad DRC finding is expected until nets are routed; a Gerber from the placement-only board is diagnostic output and is **not usable for fabrication**. A passing library/version/netlist/ERC or structural check cannot substitute for routing, reviewed clearance, mechanical fit, current/thermal analysis, and a second DRC review.

The external historical Actions runs `38880076795` and `38902175365` validated a PRE-CAD placeholder only; their green checks do not count as the present electrical design's ERC/DRC. The current workflow has now been run on `arena/7b997aa6-lockpcb`; the observed outcome is recorded below, not inferred from those earlier runs.

## 5. KiCad 8 CI run observed on 2026-12-14

The final regular KiCad 8 Ubuntu 24.04 Actions run for this placement pass is [49266536562](https://github.com/lin2mm/LockPCB/actions/runs/49266536562), source commit `0fadb7d`. KiCad 8 installation, schematic generation, ERC error policy, exported-netlist pin audit, footprint placement and board-structure check all completed. The matching detailed DRC report was recovered from diagnostic run [49266139879](https://github.com/lin2mm/LockPCB/actions/runs/49266139879) on the identical generated-board inputs; run 49266536562 reproduced its DRC summary after temporary report instrumentation was removed. The netlist auditor passed **15 nets, 43 connected pins and 43 manifest connections**. ERC reported **0 errors and 1 warning**: the embedded DRV8833 symbol's AISEN/BISEN/VINT electrical pin types are intentionally corrected against datasheet semantics, so KiCad marks the cached library symbol as modified. The warning remains for review.

The first placement correction pass changed real geometry (no DRC rules were suppressed): moved F1 away from J1's overlapping pads, shifted C3 laterally, and moved J2 laterally away from J3. The DRC report dropped from **58 to 23 violations** (27 unconnected items remain because copper is still unrouted). The first report had 9 courtyard overlaps, 2 too-close plated-hole pairs, 8 shorting-item entries, 12 solder-mask bridges and 14 silk overlaps; the revised run reports 8 courtyard overlaps, **no hole-near-hole violations**, 3 shorting-item entries, 3 solder-mask bridges, and 2 silk overlaps. The original J1/F1 pad short and J3/J2 pad/hole collision classes were removed. CI's diagnostic counts are rule-entry tallies, not unique-violation counts.

The revised report still contains genuine errors: C3.1 [VCP] physically shorts to U1.12 [VM_BUS] (mask bridge too), with only 0.1781 mm clearance to U1.13 [GND] against a 0.2000 mm footprint rule; R3.1 [AISEN] shorts to both R4.2 [GND] and R5.1 [NFAULT] (two more shorts and mask bridges); and J3.6 [NFAULT] remains at the board edge with 0.000 mm copper-edge clearance against a 0.500 mm requirement. Eight courtyard issues remain, including C3/U1 and C3/R3, J3/R2 and J3/R4, R3/R4, R3/R5, R3/U1, and F1/J1. A further placement iteration is required; no local overrides or relaxed rules should be used to hide these.

The board remains placement-only: 27 unconnected items are a real routing blocker and must not be accepted as final. The current generator still only assigns footprints/pads; it does not route. The tight provisional placement and 14 × 50 mm outline require review of connector orientation/mechanical fit before further major changes. Continue with evidence-based placement changes, rerun DRC/ERC/netlist/structure, then route copper and repeat checks. The board-structure check only verifies labels/layers and outline primitives, not fit or clearance. Preliminary Gerber/drill and SVG exports are diagnostics, not reviewed manufacturing outputs.

This remains a **CI failure / manufacturing NO-GO**, not a board sign-off. The detailed report was recovered from run annotations for diagnosis; no KiCad export/report has been reviewed in the desktop GUI. Do not fabricate from the generated/preliminary CAD.

## 6. Known/open decision split

### Chosen for the EV0 bench-design baseline

- 1S Molicel INR-18650-P28A cell candidate, only in an externally protected pack; no on-board charger.
- Pololu #1101 100:1 6 V HP micro gearmotor candidate.
- DRV8833PWPR PWP package; one bridge only.
- R3 0.27 Ω / 1% / 0.5 W current-sense shunt; separate AISEN and grounded BISEN.
- Host interface at 3.3 V logic; fail-disabled input pulls.

### Still open / no fabrication release

- Exact protected-cell/BMS/holder/connector MPN; pack undervoltage/overcurrent thresholds and charge policy.
- Motor vendor lead/MPN confirmation and suitability/lifetime at 1S; target gearbox/coupler, speed and load torque-angle requirements.
- 3.0 V under-load host cutoff; motor timeout and stall-handling firmware/hardware validation.
- Thermal winding limit, R3 pulse/rated-power margin and DRV8833 junction-temperature measurement.
- Mechanical fit of 18650, motor, 14 × 50 mm board, connector orientation, motor-axis datum and enclosure clearance.
- Copper routing, silkscreen/assembly, DRC clean-up and reviewed manufacturing outputs.

**Release state remains `FABRICATION = NO-GO` until these items are addressed and the current CI reports are reviewed.**
