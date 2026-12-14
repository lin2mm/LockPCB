# 1S / 2S battery branches, first drive-stage decision, and limits of public-data estimates

**Decision record:** 2026-12-14
**Status:** historical architecture/bench proposal. The prior 0.40 Ω setting and unselected-motor statements below are superseded for EV0 by [`21-ev0-drive-design-freeze-and-ci-review.md`](21-ev0-drive-design-freeze-and-ci-review.md). No LockPCB hardware was measured.
**Scope:** wired-controlled first power-stage test. BLE SoC remains separate and can be added later.

> **Current EV0 override (2026-12-14):** choose the 1S Molicel INR-18650-P28A candidate in an externally protected pack; Pololu #1101 motor candidate; DRV8833PWPR bridge A only; R3=0.27 Ω / 1% / 0.5 W to AISEN, with BISEN grounded. The 1S/2S table below remains an architecture comparison, not the current EV0 population plan.

## Executive decision

1. Carry **two separate Li-ion battery branches in parallel**: 1S (3.0–4.2 V cell range) and 2S (6.0–8.4 V pack range). These are architecture windows, not chosen cells or approved cutoff voltages; use each cell/pack datasheet and loaded-sag tests before freezing a product window.
2. Select **TI DRV8833PWPR (PWP/HTSSOP) as the first brushed-DC H-bridge candidate**. It is a genuine dual H-bridge with current-regulation inputs and overcurrent/thermal/undervoltage shutdown. The exact LockPCB schematic and board remain unreleased. First bench setup is a single bridge, external wired control, conservative current chopping, current-limited supply, fuse sized to protect wiring, and a physical emergency disconnect.
3. Use **two independent 0.40 Ω, 1%, low-inductance current-sense resistors** in the design concept if both bridges are later populated. For initial powered characterization, populate one bridge and one shunt only: DRV8833 Rev E VTRIP = 160–240 mV gives approximately **0.396–0.606 A per bridge** across VTRIP and 1% resistor tolerance (0.50 A nominal). This is an initial *bench ceiling*, not a validated motor or product current limit. Do not tie the bridge sense pins together through a single unreviewed shunt.
4. **OM71353 is not the H-bridge.** It is a nonsynchronous buck regulator. Keep it in the BOM only as a conditional 2S-to-5 V rail converter candidate, ahead of a separate DRV8833, after controlled datasheet review and power/thermal validation. Do not place it in the 1S path: its published 3.5 V minimum input does not cover the full 1S cell window. No public third-party motor/lock measurements for OM71353 were found.
5. Do **not** freeze a LockPCB motor winding temperature or operating current limit from cross-product web reports. Freeze a driver thermal *design target* of estimated junction temperature ≤125 °C at a provisional 40 °C ambient (25 °C below the 150 °C absolute maximum) as a review criterion, not as validated performance. Motor winding limit remains `TBD` until motor MPN/rating and winding-temperature data exist. The first motor remains unselected; do not energize a motor with no known rated voltage, stall current, and thermal/locked-rotor limits.
6. TI TIDA-00757 `R3` connectivity remains **unproved** from available text extraction. This decision does not copy its unresolved network. The new project design will use the documented DRV8833 reference topology with explicit separate shunts and will be audited by generated netlist once KiCad CLI is available. No fabrication GO is claimed.

## 1. Parallel battery decision tree

```text
Battery branch
├── 1S Li-ion: 3.0–4.2 V cell chemistry window (under load can be lower)
│   ├── DRV8833 directly at VM; only viable while loaded VM stays ≥2.7 V
│   ├── Same motor must be rated/characterized for this low voltage, or use a
│   │   qualified boost stage (no boost MPN selected)
│   └── OM71353 excluded: 3.5 V minimum input is above the bottom of the cell window
└── 2S Li-ion: 6.0–8.4 V pack chemistry window (under load can be lower)
    ├── DRV8833 directly at VM only with a motor whose rated/safe voltage covers
    │   the pack and its fully charged value
    └── Candidate regulated rail: OM71353 to a motor-compatible rail (e.g. 5 V)
        → DRV8833 H-bridge. Conditional only: control loop, inductor, output
        caps, startup/transient, current-limit, thermal, EMC and pack cutoff TBD.
```

These are not interchangeable with TIDA-00757's four-alkaline-cell 3.7–6.4 V setup. A 1S versus 2S choice changes available voltage, motor speed, current, pack impedance, regulator losses, and cell protection. Do not use a 2S pack to feed a motor rated only for a single cell without an intentionally designed and verified voltage/current stage. Do not configure the 2S buck path until the exact OM71353 datasheet and its inductor/compensation/application requirements are available.

### Power-stage/BOM route table

| Item | 1S direct branch | 2S branch | Decision / open gate |
|---|---|---|---|
| Cell/pack | 1S protected Li-ion cell; MPN/capacity/C-rating TBD | 2S protected matched pack; MPN/capacity/C-rating TBD | Carry both as parallel prototypes; do not purchase/freeze without cell spec, protection and runtime target. |
| Main H-bridge | TI DRV8833PWPR | TI DRV8833PWPR | Selected first brushed-DC H-bridge candidate due 2.7–10.8 V recommended supply and integrated hardware current chopping/OCP/TSD/UVLO. Must derate and verify actual PWP thermal layout, particularly below 5 V. |
| Current sense | 0.40 Ω per used bridge (initial bench setting) | 0.40 Ω per used bridge (initial bench setting) | One bridge populated first; other channel DNP. Each shunt returns its own xISEN pin to power ground with Kelvin routing. 0.5 A typ/bridge; not product limit. |
| OM71353 | Excluded | Conditional upstream buck candidate, not H-bridge | Official OnMicro page specifies 3.5–28 V input, up to 5 A, 570 kHz and eSOP8L; control/output passive selection cannot be completed from product summary alone. [Official page](https://www.onmicro.com.cn/DCDC/757.html) |
| Logic rail | Separate regulated logic rail TBD | OM71353 possible only after rail / idle budget assessment | SoC integration is later; use a wired logic interface for first board. |
| Reverse polarity / pack protection | Protected cell module plus connector and fuse; exact implementation TBD | Protected 2S BMS/pack; exact implementation TBD | Cell protection must not be replaced by MCU firmware. |
| Test/stop | Bench supply with adjustable current limit and physical E-stop | Same; monitor both pack and VM | Current-limited bench supply is mandatory for first tests; no direct battery energizing before preflight. |
| Motor | One reversible brushed gearmotor, MPN TBD | Same MPN only if its allowable voltage and speed are compatible; otherwise independent motor option | Select only after cylinder torque-angle/travel and motor curve/thermal data. |

## 2. Decision on OM71353's role

OM71353's official product category and description identify a **nonsynchronous step-down converter**, not a bidirectional switch bridge. A buck converter produces a regulated DC rail; it cannot reverse motor polarity and cannot implement forward/reverse/brake/coast by itself. Therefore the baseline power path, if OM71353 is used, is:

`2S battery → input protection → OM71353 buck (conditional) → DRV8833 H-bridge → brushed DC motor`

not:

`battery → OM71353 → motor`.

Published user reports found for other motor drivers or other products cannot estimate OM71353 lock performance. No public evidence found here provides an OM71353-based smart-lock motor current trace, converter thermal test, or independent user test. Include the regulator only as a conditional BOM line, not as an electrically qualified baseline. [OnMicro official product page](https://www.onmicro.com.cn/DCDC/757.html)

## 3. What public tests can and cannot predict

| Public evidence | Reported result (source-specific) | Transfer allowed | Transfer prohibited |
|---|---|---|---|
| TI TIDA-00757 manufacturer reference design | Four AA alkaline cells, operating 3.7–6.4 V; brushed DC motor; about 50 mA average and 2 A peak under its stated event/test assumptions. Its guide describes parallel DRV8833 bridges and current regulation. [Guide](https://www.ti.com/lit/ug/tidubv3c/tidubv3c.pdf) | Establish that smart-lock motor current can have short peaks far above event-average current; informs instrumentation bandwidth/range and external test-supply capability. | Not the LockPCB motor's current, torque, cell impedance, or safe threshold. |
| TI E2E user's lock project (secondary rendered copy of forum thread) | User reports roughly 2 A stall motor, aged four-AA cells sagging enough to reset the board; estimates cell resistance from their own measurements. [Forum thread](https://e2e.ti.com/support/tools/simulation-hardware-system-design-tools-group/sim-hw-system-design/f/simulation-hardware-system-design-tools-forum/807338/tida-00757-questions-on-motor-and-relation-to-power-supply-using-batteries) | Makes loaded voltage at both driver and controller a required test signal; shows pack resistance/start current interaction. | Not a universal cell resistance, motor specification, or LockPCB reset/current result. |
| Pololu Forum user with a 1S LiPo and DRV8833 (2014) | In that user's setup, direct battery motor current reported about 1.2 A, versus about 0.8 A through the driver; user noted a different outcome using 2S. [Thread](https://forum.pololu.com/t/drv8833-not-providing-enough-current/6657) | Qualitative warning that 1S vs 2S and bridge voltage drop can change available motion/current. | Not a calibrated or repeatable LockPCB torque/current curve; motor and wiring are unspecified here. |
| Nuki Smart Lock Ultra review (2026) | Reviewer reports actuator torque around 1.28 N·m compared with 1.50 N·m prior generation and a brushless motor. [ITdaily review](https://itdaily.com/reviews/security/nuki-smart-lock-ultra-review/) | Competitor-device scale example only; BLDC can be feasible in an integrated lock product. | Not the target cylinder's resistive torque; cannot infer motor winding current or torque from this device measurement. |
| UAP ZL / Exova cylinder report | 0.15 N·m applied durability load; ≤1.5 N·m operating criterion under the named test conditions. [Report](https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf) | Fixture range and test-method anchors if the target article/test standard is confirmed. | Not an everyday target torque, direct LockPCB motor output requirement, or a measured LockPCB sample. |

**Expected first-article test outcome (engineering estimate, not data):** At the initial 0.50 A nominal per-bridge chop point, current should be hardware-limited near 0.40–0.61 A per populated bridge before tolerance/layout effects; a 1S branch is more likely to encounter undervoltage / low-speed / insufficient-torque behavior than a 2S branch, while the 2S branch is more likely to over-speed or over-voltage a low-voltage motor unless its VM is regulated. These are direction-of-effect estimates only. Without motor torque constant, winding resistance/inductance, rated voltage, gearbox ratio/efficiency and a measured target load curve, no defensible numeric N·m, cycle-success probability, or runtime estimate can be calculated.

## 4. Current and thermal gate decisions

### Current — initial bench-only setting

Use **0.40 Ω, 1% shunt on each used DRV8833 sense pin**. From the DRV8833 Rev E VTRIP range 160–240 mV and 1% R tolerance:

- nominal: 0.200 V / 0.40 Ω = **0.50 A per bridge**;
- tolerance arithmetic: 0.160 V / 0.404 Ω = **0.396 A** low; 0.240 V / 0.396 Ω = **0.606 A** high.

This is the first *bench characterization ceiling*, not an approved product protection threshold. Use one bridge only initially so there is no parallel-current-sharing assumption. Use a programmable supply with an independently conservative input-current compliance setting for the first no-load pulse; do **not** equate its VM input-current setting to winding current, because PWM recirculation and duty cycle make them different. Log both supply and motor current, and stop if the supply folds back or VM collapses. Do not increase either limit until the motor data sheet, lock torque-angle, loaded voltage and temperature evidence support a reviewed change. DRV8833 internal OCP (2 A min / 3.3 A typ) is secondary fault shutdown, not the planned working limit. [DRV8833 Rev E](https://www.ti.com/lit/ds/symlink/drv8833.pdf)

### Thermal — freeze review target, not a fictitious motor limit

- **Driver target for design review:** calculated DRV8833 junction temperature ≤125 °C at a provisional worst-case ambient of 40 °C. This keeps 25 °C margin below the datasheet's 150 °C absolute maximum; verify with the actual copper/pad, enclosure, switching/conduction losses, supply and repetition rate. It is not measured and does not authorize sustained current.
- **Motor winding cutoff:** **not frozen**. The gearmotor is not selected, so no winding insulation class, allowed winding temperature, thermal time constant or locked-rotor duration is known. A case-temperature reading cannot be substituted for winding temperature.
- **First bench exposure:** only a single short, guarded, current-limited motion attempt after the motor datasheet and emergency disconnect are present; no stall/locked-rotor test until a motor-specific time/temperature plan is reviewed. Stop on unexpected noise, binding, voltage collapse, fault, smoke/odor, or temperature rise. The safety gate remains open until the numeric motor thermal rule is tied to an identified MPN and measurement.

## 5. R3/AISEN/BISEN reconstruction status

### Evidence confirmed

- TI TIDA-00757 Rev B BOM lists one `R3 = 0.1 Ω, 1%, 0.5 W, 1206 (CSR1206FKR100)`.
- TI TIDA-00757 guide says both DRV8833 bridges are connected in parallel to the brushed motor and explains the current-sense function. TI DRV8833 datasheet says AISEN is bridge A ground/current-sense and BISEN is bridge B ground/current-sense; each is to connect to a current-sense resistor or directly to ground when regulation is not required.
- TI's separate DRV8833 EVM schematic/guide explicitly uses **two** independent 0.15 Ω resistors, R5 from AISEN to GND and R6 from BISEN to GND, each giving 1.33 A typical per channel. This proves the EVM topology, not TIDA's R3 topology. [EVM guide](https://www.ti.com/lit/ug/slvu498/slvu498.pdf)

### Not confirmed — do not call the reference net audit complete

The TIDA PDF's searchable text and BOM do not preserve its wire geometry, and its associated TIDCCE8A archive could not be obtained in this environment. Therefore we cannot responsibly assert whether TIDA R3 is a common shunt after tied AISEN/BISEN, a single per-bridge sense resistor with the other ISEN grounded, or another implementation. One R3 in the BOM alone is not proof of either net. The motor-parallel output connections also require confirmation from the drawing/source. The TIDA R3 audit is **INCOMPLETE**.

The new LockPCB schematic must not inherit this uncertainty: it will use separate named nets `AISEN` and `BISEN`, each from its DRV8833 pin through its own shunt to `PGND`; output pairs will be explicitly paralleled only after confirming TI's recommended layout and current sharing. Designator naming will use `R_SA` and `R_SB` so neither is confused with reference-design R3. Only generated project netlist + schematic + board pin mapping plus an independent review can close this gate.

## 6. KiCad and release status

A public KiCad 9.0.7 AppImage release asset (214,189,248 bytes; SHA-256 published by GitHub) was located. Download was attempted via both `gh release download` and the GitHub API asset endpoint; both redirect to `release-assets.githubusercontent.com`, where the sandbox returned EOF. Debian package metadata also has no local KiCad package. Thus KiCad CLI is still not available. No source code or generated files were placed in the repository as substitutes.

No KiCad project was created, no netlist was exported, no ERC/DRC executed, no Gerbers were generated and no thermal/current protection release review was passed. **Fabrication status: NO-GO.** Continue only when a KiCad-capable runtime and the required motor/cell/fixture design inputs are available. Do not present simulated or manually drafted net connectivity as ERC/DRC evidence.

## References

- TI DRV8833 datasheet Rev E: https://www.ti.com/lit/ds/symlink/drv8833.pdf
- TI DRV8833 EVM guide: https://www.ti.com/lit/ug/slvu498/slvu498.pdf
- TI TIDA-00757 design guide Rev C: https://www.ti.com/lit/ug/tidubv3c/tidubv3c.pdf
- TI TIDA-00757 schematic/BOM/layout/Gerber file listings: https://www.ti.com/tool/TIDA-00757#design-products
- OnMicro OM71353 official product page: https://www.onmicro.com.cn/DCDC/757.html
- Pololu user forum, DRV8833 and 1S/2S current question: https://forum.pololu.com/t/drv8833-not-providing-enough-current/6657
- TI E2E TIDA-00757 supply/motor discussion: https://e2e.ti.com/support/tools/simulation-hardware-system-design-tools-group/sim-hw-system-design/f/simulation-hardware-system-design-tools-forum/807338/tida-00757-questions-on-motor-and-relation-to-power-supply-using-batteries
- ITdaily Nuki Ultra review: https://itdaily.com/reviews/security/nuki-smart-lock-ultra-review/
- UAP/Exova WIL 344846: https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf
