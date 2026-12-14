# Public retrofit evidence matrix, net-intent audit, and release blockers

**Date:** 2026-12-14
**Status:** research and pre-build net-intent record as of its initial authoring; the manually written pin table below is not an exported netlist or ERC/DRC report. Current EV0 CAD-generation decisions and validation source of truth are in [`21-ev0-drive-design-freeze-and-ci-review.md`](21-ev0-drive-design-freeze-and-ci-review.md). The historical 0.40 Ω shunt and “no CAD exists” statements are superseded by that implementation.
**Design branch:** wired external control, DRV8833PWPR single H-bridge.
**Related:** `19-cell-topology-and-provisional-drive-decision.md`, `18-manual-torque-to-drive-board-gates.md`.

## 1. Forum and retrofit test quick-reference matrix

These are distinct devices, setups, sources, and test definitions. Current readings, battery chemistry/impedance, voltage points and motor loads are not interchangeable. No rows represent LockPCB measurements.

| Evidence / source | Motor / lock | Driver | Source | Reported observation | How it informs this project | Not established |
|---|---|---|---|---|---|---|
| Pololu Forum, 2014 user thread: [DRV8833 not providing enough current](https://forum.pololu.com/t/drv8833-not-providing-enough-current/6657) | User motor not identified in the excerpt; DC motor load | DRV8833 | 1S LiPo reported as 3.7–4.2 V; same user separately mentions 2S operation | User measured about 1.2 A when the motor was connected directly to the pack and about 0.8 A through the driver, reporting inadequate torque in that application. User said 2S made motors try to draw too much current; the reply warns a 2S logic-input mistake could exceed an input pin's limit. | Use this as a caution to measure motor-terminal voltage/current as well as battery current. Keep logic pins separate from motor supply and respect pin ratings. | No calibrated torque, known motor model, common test fixture, or repeatable 1S/2S comparison. Do not use the 0.8 A reading as a LockPCB limit. |
| Pololu Forum, 2013: [DRV8833 driving two DC motors](https://forum.pololu.com/t/drv8833-problems-driving-2-dc-motors/5535) | Two Tamiya motors/gears, later substituted 6 V motors | DRV8833 | Initial setup described as 3 V pack; later 4×AA / ~6 V | User reported two motors would not start together in the initial setup, then operation improved after changing to 6 V motors and 4×AA. Forum replies raised both VM droop below the driver's 2.7 V minimum and current/OCP as possible causes. | Require loaded `VBAT` and `VM` capture at the driver; a DMM's static battery value is not enough. | Root cause is not conclusively isolated; no torque or calibrated current waveform. Not a product pass rate. |
| TI E2E, 2019: [DRV8837/TIDA-00757 motor and supply](https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/862839/drv8837-need-help-and-clarification-on-designing-for-stall-torque-and-current) | Two named-by-user but no MPN brushed motors used in a smart-lock project; one rated 3.6 V and one 6 V | DRV8837, not DRV8833; 4×AA pack | 4×AA alkaline, user reports pack around 5.8 V in one test; another fresh-pack test starts near 6.2 V | User reports 1.6–1.7 A stall for one motor with motor terminals around 1.4 V; fresh pack test reports pack sag to 3.64 V and motor voltage 2.0 V. Another motor measured about 1.1 A stall under that specific setup. TI engineer response discusses motor winding resistance and battery V-I curve. | Battery droop and winding resistance can set the actual motor current/torque below ideal datasheet extrapolation. Measure both VM and the motor terminals and retain exact source impedance context. | Not a 1S-vs-2S test; not a LockPCB load; no winding temperature or success-rate denominator. |
| TI E2E, 2019: [DRV8837 current-limit feature in a smart lock](https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/845348/drv8837-clarification-on-current-limit-feature) | User's smart lock/mortise-lock application; motor unspecified | DRV8837; user also discusses TIDA-00757 changes | Four AA, user's low-pack example about 5 V | User proposes holding up to about 1.2 A for up to 200 ms; TI response discusses shunt+amplifier+MCU thresholding vs a driver with integrated current regulation, and warns battery sag can reset logic. | Confirms that hold time and battery state are part of a current threshold; a single instantaneous threshold is not enough. | 1.2 A/200 ms are a proposed, device-specific user requirement, not a validated recommendation for LockPCB. |
| Power Electronics News / Dialog GreenPAK smart-lock application example: [dynamic overcurrent detection](https://www.powerelectronicsnews.com/integrated-smart-lock-motor-driver-with-dynamic-overcurrent-detection/) | Application motor in a specific four-AA smart-lock design; model and calibrated torque not fully exposed in the article | GreenPAK-specific circuit, not DRV8833 | Article gives conditions at about 6.0, 3.6 and 3.0 V | Describes around 2 A startup at 6 V, then current reduction; lists example RMS and turn-off current levels that vary with supply/load; uses an approximately 100 ms start check. | Show that startup masking and current thresholds depend on voltage/state and a particular lock mechanism. Include startup, run, endpoint and low-battery cases in test plan. | Not independent review, not a LockPCB waveform, not winding-temperature evidence, no cross-product pass/fail statistics. |
| Nuki Smart Lock Ultra review: [ITdaily](https://itdaily.com/reviews/security/nuki-smart-lock-ultra-review/) | Nuki Ultra fifth generation; reviewer reports operation on its test door and brushless actuator | Integrated commercial controller; exact motor driver/current undisclosed | Integrated rechargeable battery; exact current trace undisclosed | Review reports about 1.28 N·m versus a prior generation's reported 1.50 N·m in its test context; the unit worked in that reviewer's door setup. | Provides an adjacent commercial actuator torque scale and demonstrates a brushless commercial product. | Not cylinder resisting torque; no motor current/winding temperature; one reviewer setup is not an applicable LockPCB probability denominator. |
| Nuki developer forum, 2023: [motor blocked reports](https://developer.nuki.io/t/motor-blocked-and-cant-access-the-home/20348) | Nuki Smart Lock 3.0 user accounts; varying doors, firmware, and unit histories | Integrated commercial device | AA batteries; no calibrated power trace | Multiple users describe motor-blocked events, one says device became warm during a prolonged stuck condition; reports are anecdotal and include differing diagnoses/outcomes. | Treat prolonged energization as a foreseeable single-fault mode; require hard disable and manual override/door safety review. | No measured temperature, current, torque, sample denominator or thermal limit. Cannot derive winding temperature from “warm”. |
| Pololu Forum, 2020: [HPCB gearmotor overvoltage discussion](https://forum.pololu.com/t/exceeding-rated-motor-voltage-on-hpcb-micro-metal-gearmotor/19893) | Pololu micro metal gearmotor; user considers 6 V motor at higher-than-rated voltage and a torque/speed point | DRV8833 carrier in question | User considers 3S LiPo; respondent warns 12.6 V full pack exceeds DRV8833 10.8 V max | Forum respondent says stated speed/torque point is unlikely for that motor and warns overvoltage may shorten motor life; advice references motor curve and stall-current fraction. | Keep both motor voltage rating and IC absolute/recommended supply limits as independent hard gates. | Robotics gearmotor is not a smart-lock motor; no LockPCB torque or temperature transfer. |

### Decision from matrix

- Carry 1S and 2S as separate power branches, but **do not select 2S as universally better**: 1S forum data show driver drop/low-voltage issues for some examples; 2S can overdrive a low-voltage motor or exceed an IC/pin voltage if routed incorrectly. Only a named motor's torque-speed/current curve and guarded loaded tests resolve this.
- Current EV0 candidate: DRV8833PWPR, bridge A only, with R3=0.27 Ω / 1% on AISEN (nominal 0.741 A; tolerance estimate 0.587–0.898 A). This supersedes this record's earlier 0.40 Ω / 0.50 A proposal; the current implementation is documented in `21-ev0-drive-design-freeze-and-ci-review.md`.
- No numeric probability of successful operation is defensible from reviews. There is no denominator, common torque protocol, target cylinder distribution, battery-age stratum, installation alignment stratum, or consistent definition of “success”. Reported successes and failures are selection-biased case reports.

## 2. N·m estimate vs expected success: evidence boundary

| Quantity | Defensible public anchor | What can be estimated now | What cannot be estimated now |
|---|---|---|---|
| Target cylinder resisting torque | One commercial review reports Nuki actuator torque around 1.28–1.50 N·m in its product context; see linked review. No compatible cylinder resisting-torque distribution has been identified. | Nuki review figures may inform a provisional actuator torque fixture range around 1.3–1.5 N·m, but this is only a comparison reference. The actual cylinder load range remains unmeasured and unspecified. | A LockPCB cylinder torque-angle curve, average/peak distribution, exact motor output torque needed, or fraction of doors that will operate successfully. |
| Motor torque capability | Must come from a motor/gearbox torque-speed curve at the actual VM, current, duty, temperature and gear ratio; none selected. | Directionally, at a fixed brushed-motor winding and absent magnetic saturation, developed torque varies with winding current; reduced 1S VM can reduce speed and may fail to reach a load; current regulation can cap torque. | Convert 0.50 A shunt setting to N·m; infer gear efficiency or torque margin without motor constants and gearbox data. |
| Success rate | Retrofit reviews/forum logs contain mixed anecdotes and no controlled denominator. Nuki review reports operation on one reviewer's setup; Nuki forums contain reported blocks/failures under different conditions. | Only categorical statements: compatible/smooth test setups can work; binding, alignment, battery sag, calibration and faults can cause failures. | Percent success or a probability-vs-N·m curve. No binomial estimate can be calculated without known sample counts and a common protocol. |

**No fabricated probability:** even if a review reports “worked every time” for a few weeks, it cannot be combined with unrelated user failures to compute reliability. The approximately 1.28–1.50 N·m commercial actuator figures are not a target-cylinder load distribution and must not be used to predict successful LockPCB cycles.

## 3. Winding-temperature limits from retrofit-brand data

The reviewed retrofit brand/review/forum sources disclose **no motor winding temperature traces, insulation class, internal thermal protector trip point, or winding resistance before/after a matched lock duty cycle**. The Nuki forum’s “quite warm” report has no sensor, calibration, ambient, current or winding-temperature conversion; it cannot be turned into °C. Commercial products do not provide enough data to freeze a LockPCB motor winding temperature range.

| Proposed value | Status | Why |
|---|---|---|
| Minimum winding-temperature limit across brands | **Not available** | No common winding measurement or motor insulation data in public smart-lock reports. |
| Maximum winding temperature across brands | **Not available** | Reviewers do not expose thermocouple/RTD or resistance-derived winding temperature. Surface feel/temperature is not a winding measurement. |
| LockPCB winding limit | **TBD / do not freeze** | Requires identified motor MPN, manufacturer rated winding insulation/temperature class and either internal sensor or resistance-method measurement under target duty and locked-rotor fault. |
| Driver review target from prior memo | Provisional design target only: estimated DRV8833 Tj ≤125 °C at 40 °C ambient; not a motor thermal threshold and not yet verified. | Needs selected package, copper/pad, loss and enclosure calculation, then temperature test. |

The correct next thermal action is to choose a candidate motor with published thermal class and allowable locked-rotor duration, then measure hot winding resistance promptly after a controlled run/short fault test. A case thermocouple may supplement but cannot stand in for winding temperature.

## 4. Manually audited **net intent** for first single-bridge schematic

This is a hand-reviewed circuit-intent table against the TI DRV8833 Rev. E datasheet pin functions and **PWP/HTSSOP pin numbering** (not the different RTY/WQFN map) ([datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf)), **not** a KiCad-exported netlist. It defines what the first schematic should say. No assertion is made that a `.kicad_sch` file exists or has passed ERC.

| RefDes.pin | Intended net | Connected component(s) | Review note |
|---|---|---|---|
| J_PWR.1 | `VBAT_RAW` | Input connector positive | Must match selected 1S or 2S path; neither pack is frozen. |
| J_PWR.2 | `PGND` | Input connector return | Power return/star connection; current measurement point to be defined. |
| F1.1 | `VBAT_RAW` | J_PWR.1 | Fuse selection requires wire/connector/prospective fault review. |
| F1.2 | `VBAT_FUSED` | SW1.1 | Fuse is wiring/fire fault protection, not a motor current regulator. |
| SW1.2 | `VM_BUS` | U3.10, C_VM.1, C_BULK.1, TP_VM | Physical e-stop must disconnect power; switch DC rating/inrush must be qualified. |
| C_VM.2, C_BULK.2 | `PGND` | U3.11, exposed PowerPAD, J_PWR.2 | C_VM is at least 10 µF ceramic per datasheet; place close to VM/GND. Confirm DC-bias derating and bulk value. |
| U3.12 (`VM`) | `VM_BUS` | SW1.2, local decoupling | PWP/HTSSOP pin 12. |
| U3.13 (`GND`) + U3.17 exposed PowerPAD | `PGND` | Ground copper/thermal pad | Both GND pin 13 and exposed pad 17 must connect to ground. |
| U3.14 (`VINT`) | `VINT` | C_VINT.1 | PWP pin 14; bypass with 2.2 µF to `PGND`, per datasheet. |
| C_VINT.2 | `PGND` | Ground | Place close to U3.14/U3.13. |
| U3.11 (`VCP`) | `VCP` | C_VCP.1 | PWP pin 11; 10 nF ceramic from VCP to VM per datasheet; place close to pins. |
| C_VCP.2 | `VM_BUS` | U3.12 | Charge-pump capacitor must connect VCP-to-VM, not VCP-to-ground. |
| U3.1 (`nSLEEP`) | `NSLEEP` | J_CTRL.NSLEEP, R_SLEEP.1, TP_SLEEP | PWP pin 1; active high enables; R_SLEEP 100 kΩ to PGND so disconnected controller defaults disabled. |
| R_SLEEP.2 | `PGND` | Ground | Confirm control connector cannot back-power the bridge. |
| U3.16 (`AIN1`) | `AIN1` | J_CTRL.IN1, R_IN1.1, TP_IN1 | PWP pin 16; test command; explicit pull-down to PGND for fail-safe reset state. |
| U3.15 (`AIN2`) | `AIN2` | J_CTRL.IN2, R_IN2.1, TP_IN2 | PWP pin 15; test command; explicit pull-down to PGND. |
| R_IN1.2, R_IN2.2 | `PGND` | Ground | 100 kΩ each, pending chosen controller I/O leakage review. |
| U3.2 (`AOUT1`) | `MOTOR_A` | J_MOTOR.1 | PWP pin 2; motor lead 1; route with `MOTOR_B`, not under sense/logic nodes. |
| U3.4 (`AOUT2`) | `MOTOR_B` | J_MOTOR.2 | PWP pin 4; motor lead 2. |
| U3.3 (`AISEN`) | `AISEN` | R_SA.1, TP_AISEN | PWP pin 3; dedicated low-side sense net; do not join to `BISEN`. |
| R3.1/R3.2 | `AISEN` / `PGND` | U3.3 to 0.27 Ω, 1%, 0.5 W shunt to ground | Current EV0 R3 design intent; calculate pulse/RMS power and validate before powered tests. |
| U3.8 (`nFAULT`) | `NFAULT` | J_CTRL.NFAULT, R_FAULT.1, TP_FAULT | PWP pin 8; open-drain fault net. |
| R_FAULT.2 | `VIO_3V3` | J_CTRL.VIO | Pull-up only to a verified compatible 3.3 V control rail; no logic rail source selected yet. |
| U3.7 (`BOUT1`), U3.5 (`BOUT2`) | `NC_BOUT1`,`NC_BOUT2` | No-connect flags | PWP pins 7 and 5. Single-bridge configuration; do not parallel B outputs in the first layout. |
| U3.6 (`BISEN`) | `PGND` | Ground | PWP pin 6. Datasheet permits ground when current control is not needed. This is **not** an inference about TIDA-00757 R3. |
| U3.9 (`BIN1`), U3.10 (`BIN2`) | `PGND` | Ground | PWP pins 9 and 10; tie the unused bridge inputs low. |

### Net-intent audit results

- **Names and topology are internally consistent at the logical level:** selected bridge A has a dedicated current sense resistor; bridge B is disabled/not paralleled; `AISEN` does not share a net with `BISEN`; motor outputs only use AOUT1/AOUT2; `NSLEEP` defaults low; nFAULT has a pull-up only to an explicitly compatible logic rail.
- **Not verified as KiCad connectivity:** no actual KiCad symbol pins, footprints, wire endpoints, power symbols, ERC flags, exported netlist or PCB pad nets exist in the workspace. This table is a human-readable net-intent audit, not the “project netlist” the user requested.
- **Do not release from this table:** exact connector ratings, capacitor part numbers/derating, fuse/switch DC interruption rating, control rail source, 1S/2S cutoff, shunt pulse/RMS thermal design, layout, and motor MPN remain open. A KiCad-enabled build must generate the actual netlist and compare every U3 pin and footprint pad to this table before ERC/DRC and safety review.

## 5. KiCad runtime discovery / acquisition attempts

The current machine scan checked `/usr`, `/opt`, `/home/user`, `/tmp`, Debian package inventory, and Python import paths for `kicad-cli`, `pcbnew`, `eeschema`, `gerbview`, and common Python bindings; none are installed. `apt-cache policy` has no KiCad package candidates, `/etc/apt` has no configured package source lines, and there is no local KiCad package cache. No Docker/Podman/Flatpak/Snap/Conda runtime was found by `command -v`. A public GitHub KiCad AppImage release was previously located, but its binary asset redirects to `release-assets.githubusercontent.com`, which is outside this sandbox's permitted network hosts and returns EOF. The prior sandbox mentioned by the user is not mounted in this workspace, so its binary cannot be accessed from this session.

No installer or binary was copied into the repository. No remote service was asked to process project-specific files.

### Release gate

`FABRICATION = NO-GO`. To change this, require: (1) a KiCad CLI that can run here; (2) exact motor MPN, ratings and mechanical interface; (3) selected battery chemistry/pack protection and loaded voltage window; (4) verified current/thermal assumptions and physical E-stop/fuse; (5) project `.kicad_sch` and `.kicad_pcb`; (6) CLI-exported netlist + independent pin/pad audit; (7) successful ERC and DRC with reviewed exceptions; (8) generated Gerber/drill/assembly outputs plus layer-stack and manufacturing check; (9) signed current/thermal/lock-safe review. Public retrofit reports cannot replace the missing items.
