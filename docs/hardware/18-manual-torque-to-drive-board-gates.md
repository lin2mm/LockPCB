# Manual torque and travel → motor selection → energy-limit gate → driver board

**Status:** research-backed engineering work plan; no LockPCB cylinder, motor, current, temperature, endurance, or compatibility measurements have been made. This is not an approved product specification, purchase authorization, supplier quotation, or permission to contact anyone.

**Purpose:** convert the next work into a traceable sequence: (1) measure the intended lock/cylinder by hand, (2) use those observations to screen motors, (3) derive and review energy/current safeguards from actual motor and load data, then (4) build one DRV8833 reference driver board after the sense network is verified.

## 1. Evidence classes and what the evidence can establish

| Class | Public evidence and traceable details | Permitted use | Not established |
|---|---|---|---|
| A — standards/lab report for named samples | UAP ZL Euro-profile cylinder, 50 × 50 mm, Exova Warringtonfire report WIL 344846, tested to BS EN 1303:2005; sample received 2014-05-07, tests 2014-05-22 to 2014-07-04. Reported durability: 360° at 0.15 N·m, 100,000 cycles; temperature operation and post-test operation criteria include 1.5 N·m. [Full report](https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf). | Shows that a named cylinder was tested under stated standard procedures and loads. Use as context when distinguishing standardized cylinder tests from a retrofit motor load test. | Not a universal required motor torque, not a lockcase/door resistance curve, not a LockPCB test, and not permission to apply standard test loads to a product. The report concerns the cylinder sample and stated test configuration. |
| A — industry installation guidance | GAI/DHF/GGF/MLA, *Cylinder Installation Guide* (2023-09-07 in file name). Advises checking key/thumbturn and cam operation through 360° before installation, checking both sides with door open, ensuring smooth deadbolt/keeper action, and not forcing the key or increasing leverage. [Guide PDF](https://gai.org.uk/common/Uploaded%20files/GAI/Technical/User%20Guides/Cylinder-Installation-Guide-DHFGAIGGFMLA-070923.pdf). | Supports recording installation/alignment/door condition and treating free-cylinder and installed-lock tests separately. It is a useful handling caution. | The 360° check is not proof that every lock needs exactly one turn; the guide explicitly notes cylinder and manufacturer variation. It supplies no LockPCB torque envelope. |
| B — manufacturer reference design and bench report | TI TIDA-00757, Rev C design guide (2018 reference): 4×AA operating range 3.7–6.4 V; brushed DC motor; guide table gives 50 mA average / 2 A peak motor current, with motor drive around 2 seconds per event under its documented design/test conditions. [TI guide](https://www.ti.com/lit/ug/tidubv3c/tidubv3c.pdf); [TI tool/design files](https://www.ti.com/tool/TIDA-00757). | Reference architecture and an example that peak and average current differ substantially. Consult design guide and source files for test conditions and circuit details. | Not the target motor, cylinder, duty, current limit, or battery-life forecast for LockPCB. TIDA data must not be adopted as LockPCB specifications. |
| B — component manufacturer data | TI DRV8833 datasheet: 2.7–10.8 V VM; internal per-bridge current chop compares xISEN against a nominal 200 mV reference; typical relation is ICHOP = 0.2 V / RSENSE. Datasheet gives trip-voltage range and package/thermal conditions; consult the revision used for design. [TI datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf). | Design calculation after confirming actual resistor topology, package, thermal design, supply and motor. Datasheet overcurrent/thermal shutdown is separate from a deliberately set current-chopping point. | A chip rating is not a board limit, nor a guaranteed safe current for a motor, gear train, cylinder, user, or battery. A nominal equation alone does not prove hardware protection is correctly implemented. |
| C — independent/product review | ITdaily Nuki Ultra review search result reported a device torque comparison and action time; see the previously recorded source in `docs/hardware/16-public-validation-landscape-and-evta-next-step.md`. | A product-specific external report may illustrate what reviewers publish; record model, method and uncertainty if the full article is accessible. | Not a direct torque-angle test of the target cylinder or a LockPCB measurement. Do not transfer competitor values into requirements. |
| D — named DIY account, qualitative risk signal | Yiğit Topcu's Hackaday.io Smart Lock project (logs dated 2016-05-29): author says a “6 kg” servo turned the cylinder initially, then its plastic gears failed after a couple of turns; he explicitly says he had not calculated exact torque. Project describes a current-threshold approach but gives no calibrated cylinder torque-angle trace. [Project and logs](https://hackaday.io/project/11917-smart-lock). | Risk prompt: gear/material/fixture damage can occur; a current signal can change with position/load and sensor setup. | No measured N·m, no population sample, no failure rate, no design threshold, and no evidence about LockPCB. “6 kg” is preserved as the author's wording, not interpreted as a calibrated torque value. |
| E — engineering proposal / unmeasured | The measurement protocol, selection equations, test gates and record fields below are proposed engineering workflow. | Use to plan an instrumented, reviewable test sequence. | These are not externally validated product limits or completed tests. |
| Open — project data needed | Exact cylinder/lockcase/door specimen, two-direction torque-angle, travel, repeats, motor winding/start/stall behavior, driver and supply response, and thermal data. | Acquire and review before choosing a motor, freezing limits or energizing a custom board. | None of these values may be inferred from public competitor examples or a BOM. |

### Evidence handling rules

1. Each entry in the experiment record must say whether it is **LockPCB measured**, **external published**, **calculated from identified measurements**, or **assumption / pending**. Do not mix these labels.
2. Preserve the source URL, access date, document revision/date, model/sample, setup, instrument, conditions, and exact quoted parameter. Search snippets alone are leads, not verified primary evidence.
3. Do not derive a failure rate from self-selected forum/DIY posts. Other brands' torque/current/runtime figures are neither LockPCB measurements nor requirements.
4. Supplier/customer landscape work remains desktop-only and public-source-only. No outreach, interviews, quote requests, samples, purchase, or implied endorsement without separate user authorization. A distributor web price is a dated public price snapshot, not a supplier quote.

## 2. Work sequence and stop/go gates

### Gate 0 — identify and preserve the test article

Before measuring, record a unique sample ID and photograph (where available): cylinder make/model/size/handing, key or thumbturn, lockcase make/model, backset/cam details if known, door and strike configuration, furniture/escutcheon, cylinder projection, installation/alignment, lubrication/state/history, and whether the test is cylinder-only, lockcase on a bench, or installed door. Record door open/closed and which side is being operated. Never combine results from different configurations into one curve.

Stop if the cylinder/lock is damaged, key is bent/poorly seated, installation is visibly binding or out of alignment, or an abnormal condition makes further operation unsafe. Follow the maker's instructions; do not force the key or extend its leverage.

### Gate 1 — hand-operated bidirectional torque-angle/travel data

**Goal:** describe what the specimen actually asks of a hand-operated input in stated conditions. This is characterization, not a target product specification.

**Recommended setup (engineering proposal):** rigidly fixture the lock/cylinder without distorting its housing; use an inline rotary torque transducer plus angular encoder, or a calibrated tangential force sensor on a measured-radius arm plus an encoder. Document alignment, zeroing, calibration status/range, sampling rate, and uncertainty. A hand-held peak-reading torque tool alone can provide a coarse screening result but cannot supply a trustworthy torque-angle trace or transient peak timing. Use a non-damaging key/adapter fixture and an independent hard stop; do not use pliers/vice grips or apply leverage to a key bow.

**Per specimen and configuration, record:**

- At least three repeat operations in each direction as an initial repeatability screen; increase the repeats if the spread or operating behavior warrants it. Report individual traces, not only an average.
- Angle from a documented zero to each detent/endpoint; total angular travel and number of revolutions; direction; endpoint behavior; key insertion/extraction state.
- Torque versus angle in both directions. Mark breakaway/start torque, running torque, local peaks, reversals, dwell/stick-slip, and endpoint torque separately. Do not call an apparent mechanical stop “normal endpoint” unless confirmed by the specimen's mechanism and safe test plan.
- Cylinder-only or unloaded baseline, then lockcase on bench if applicable, then installed door with door open, and finally door closed only under an approved guarded procedure. Keep these conditions as separate datasets; door/strike misalignment and latch/deadbolt engagement can materially change load.
- Ambient temperature, test speed/hand rate, lubrication, sample condition, key/adapter, fixture and operator, date/time, calibration ID, uncertainty/resolution, and any anomaly/damage.

**Minimum result summary:** direction-specific travel range and turn count; per-run peak breakaway and peak running torque; distribution/range across repeats; torque-angle overlays; endpoint/stop signature; repeatability and measurement uncertainty. Retain raw traces with units and metadata. Avoid a single “typical torque” until variation and test configuration are understood.

**Gate 1 exit review:** data are repeatable enough to distinguish the operational portions of travel from endpoint behavior; anomalies and high-load points are explained or explicitly marked unresolved; and an independent reviewer agrees that no dangerous or damaging test condition was hidden by averaging. If not, improve fixture/instrumentation or characterize a different specimen; do not select a motor from an untrusted trace.

### Gate 2 — use measured need to screen motor candidates (do not select yet)

For each candidate, obtain the motor/gearbox manufacturer's actual datasheet and identify rated voltage, gearbox output speed/torque, continuous and intermittent limits, stall torque/current, winding resistance (and its tolerance/temperature context), no-load current/speed, gear efficiency/backlash, and thermal/duty limits. Where datasheet values are incomplete, mark them unknown; do not fill gaps with web-shop marketing text.

Use measured load data to estimate a required output torque-vs-angle and speed-vs-angle profile for the intended operation, including an explicit engineering margin justified from measurement uncertainty, specimen variation, friction/aging and the intended operating envelope. Do not multiply by an arbitrary generic margin or use a competitor's torque as the target. Screen candidates for:

- Torque at the required output speed across the full travel, not stall torque alone.
- Travel/time feasibility, gearbox durability/backlash, alignment and mechanical coupling limits.
- Current/voltage at the required operating point and startup; compatible supply/battery sag and driver voltage/current/thermal envelope.
- Safe behavior on a stop/jam, ability to de-energize, and ability to avoid turning a stalled motor into sustained heat or destructive torque.

If a candidate requires unsafe loads, lacks adequate output data, or only appears adequate using stall torque, it does not pass. Select a short candidate list only after the review; no motor model is selected before Gate 1.

### Gate 3 — characterize the actual motor and bound energy/current safely

Before energizing a custom driver board, use a current-limited bench supply and a guarded fixture with an accessible emergency disconnect. Verify supply current/voltage limits, polarity, wiring, probe ratings/bandwidth, instrument grounds, mechanical retention, and fire/thermal precautions. Capture motor-terminal voltage, supply/bus voltage, motor current, driver fault state and temperature as applicable; use appropriately rated differential/current probes where grounding could short a bridge node.

Characterize each selected motor/gearbox independently and then with the representative load: cold winding resistance (four-wire if practical), no-load/start current waveform, acceleration, normal lock/unlock traces, repeated duty, battery/supply droop, and a controlled, brief, guarded jam/stop only after a written risk review. Define abort criteria before running; do not perform uncontrolled hard stalls or repeatedly use the lock's physical endpoint as a sensor. Monitor motor, gearbox, driver, sense resistor, wiring and supply temperature. Stop on unexpected current, abnormal sound, loss of control, fast temperature rise, motion/fixture slip or supply collapse.

**Separate the controls and limits:**

- **Hardware energy/current constraint:** a component and topology-based protection path (e.g., verified DRV8833 sense resistor/chopping network, appropriately rated upstream current protection, thermal design, and mechanical/energy control). It must be auditable against the schematic, PCB layout, component tolerance and measurements. A fuse is not automatically fast or low enough to protect a motor/gear/cylinder; its time-current curve and interrupt rating must be checked.
- **Firmware/test command:** requested PWM, current-monitor threshold, timeout, direction, ramp, retry behavior and software stop. Firmware can fail, reset, or sample too slowly; it is not a substitute for a reviewed hardware bound. Conversely, a driver chopping threshold does not decide what current or torque is safe for the mechanism.

Do not freeze numeric limits until real motor/load/start and controlled-stop data, supply range, resistor tolerance, driver variation, thermal results and hazard review are available. For DRV8833, nominal ICHOP follows 0.2 V / RSENSE, while the actual comparator threshold varies per datasheet; verify package and board thermal design and distinguish current chopping from independent overcurrent shutdown. Account for motor current waveform/recirculation, sense-resistor power and pulse capability, current blanking, wiring/probe errors, and the two H-bridges' actual connection. A firmware current command is not a substitute for this verification.

### Gate 4 — DRV8833 reference schematic/netlist audit before PCB release

The TI TIDA-00757 Rev B BOM lists **R3 = 0.1 Ω, CSR1206FKR100**. The TI design-guide text describes DRV8833 current-sense capability, and the schematic labels AISEN/BISEN, but a parts list or extracted text is not sufficient evidence of the resistor's exact net connection or behavior in the dual-bridge/motor-parallel configuration. Prior notes correctly keep this open. Before drawing/releasing a board:

1. Obtain the authoritative TI schematic and design files from the [TIDA-00757 design page](https://www.ti.com/tool/TIDA-00757); inspect the actual schematic drawing and any available design/netlist source, not a BOM row or text scrape alone.
2. Trace both DRV8833 AISEN and BISEN pins, each resistor pad, ground return, motor outputs and any bridge-parallel connections. Confirm R3's two nets, whether it is common or individual sense, and whether/where the second bridge has a separate sense element. Resolve this against the chosen DRV8833 package and TI's parallel-bridge guidance.
3. Verify resistor value, tolerance, pulse/continuous power, copper/thermal layout, Kelvin sense routing, connector and test points. Calculate nominal and min/max current-chop points using datasheet trip tolerance and actual resistor tolerance, then compare against measured motor/load needs and the explicit hardware safety case. Do not state “R3 limits current to X A” until topology and calculation are reviewed.
4. Review driver VM limits, supply transient/bulk capacitance, reverse protection, decoupling, nSLEEP defaults, nFAULT handling, copper/thermal path, motor connector, polarity, and hardware-disable/bench emergency disconnect. Run ERC/DRC and an independent schematic/netlist review.
5. Archive the exact TI source revision, local schematic/netlist, review notes, calculations, and board revision. Validate the fabricated reference board first with current-limited supply, motor disconnected, dummy load where appropriate, then unloaded motor, then a guarded representative load; verify commanded and measured current and fault/thermal response.

**PCB release gate:** Gate 0–3 evidence exists; schematic and netlist agree; current/energy protection is independently reviewed; test setup and stop criteria are ready; and the board is explicitly a lab prototype. If any of these are missing, hold PCB release and do not use BOM presence as evidence that protection works.

## 3. Record templates (copy per specimen/run)

### Sample/configuration register

| Field | Entry |
|---|---|
| Sample ID / date / operator | |
| Cylinder make, model, size, handing, key/thumbturn | |
| Lockcase make/model; cam and turn geometry (if known) | |
| Door/strike/furniture/escutcheon; cylinder projection/alignment | |
| Condition, history, lubrication, damage/inspection | |
| Mode: cylinder-only / bench lockcase / installed door-open / guarded door-closed | |
| Direction and side operated | |
| Fixture/adaptor/radius; instrument, calibration ID, range and uncertainty | |
| Test speed, ambient temperature, key insertion/extraction protocol | |
| Raw file name(s), notes, deviations/anomalies | |

### Torque-angle run sheet

| Run | Direction | Configuration | Travel (deg / turns) | Breakaway peak (N·m) | Running peak (N·m) | Endpoint behavior | Repeatability / uncertainty | Raw trace ID |
|---|---|---|---:|---:|---:|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |

Add a trace annotation for each peak/detent, the measurement zero, endpoint, pause/reversal, and any operation where the operator felt or heard binding. Keep all raw runs.

### Motor/driver characterization worksheet

| Field | Candidate / measured result | Source or instrument / conditions | Status (measured, datasheet, calculated, pending) |
|---|---|---|---|
| Motor/gearbox part number and revision | | | |
| Rated voltage, output speed/torque curve, gear ratio/efficiency | | | |
| Winding resistance and temperature | | | |
| No-load current/speed; startup waveform/peak/time | | | |
| Representative loaded current, speed and torque/travel match | | | |
| Controlled-stop/jam test method, abort condition and result | | | |
| Bus droop and motor terminal voltage | | | |
| Driver package, VM, sense topology and verified Rsense | | | |
| Nominal/min/max current chop calculation and resistor dissipation | | | |
| Driver/motor/gear/sense/wire temperature over duty | | | |
| Independent reviewer, unresolved risks and disposition | | | |

## 4. Immediate next actions (no procurement or external contact)

1. Review existing `docs/hardware/14-evta-prototype-workpack.md` and use its sample/SOP structure; add the actual sample and instrument fields above before testing.
2. Identify the specific available cylinder, lockcase and door state to characterize. If none is available, record that as a blocked dependency; do not replace it with published competitor numbers.
3. Prepare a non-damaging torque/angle fixture and measurement risk review. Do not test a live/installed door or apply extra leverage without a safe, approved setup.
4. Collect bilateral torque-angle/travel repeats and raw traces; summarize variation and measurement uncertainty. Review the results before making a motor shortlist.
5. Obtain datasheets for candidate motors from existing public sources only; shortlist based on the measured load profile, then measure actual startup/load/controlled-stop behavior on a guarded bench.
6. Resolve TI TIDA schematic/netlist and R3/AISEN/BISEN connectivity before treating the reference BOM as a circuit. Record the audit and independently review the current-limit calculation.
7. Freeze only a **prototype test envelope** after the above evidence and safety review. Product limits remain unapproved until the user approves a formal specification.

## 5. Additional public measurements and what they do (and do not) tell us

The sources below add examples with described instruments/waveforms. They do not provide an interchangeable torque-angle profile for the target Euro cylinder. In particular, none of these provide measured torque-vs-cylinder-angle + real motor winding current + motor/driver/key/cylinder temperature for the same named Euro-profile cylinder, load, supply and fixture.

| Evidence type | Source / declared setup | Reported observations | Use and limitations |
|---|---|---|---|
| Named student prototype report, oscilloscope current measurement | Elliot Barer, James Esau and Albert Phan, BCIT *Formal Report for SmartLock*, dated 2014-12-19; SlideShare-hosted report. The project used an HS-225BB servo, two AA cells plus boost converters and a deadbolt/tumbler prototype. Section 8.1.1 says servo current was measured with an oscilloscope and current-sense resistor; the prototype reset when the servo ran. [Report](https://www.slideshare.net/slideshow/smartlockfinalreport/44049543). | Report says measured current peaks reached 1.3 A, versus an initial estimate around 0.5 A; 3 V dual-AA input/5 V servo boost design had only about 450 mA output capability under the described conditions. Elsewhere it says unloaded servo ≈300 mA and loaded peak around 800 mA. | A traceable student prototype account and a useful current-surge/brownout case, but servo/method details and numeric contexts differ within the report; not a brushed motor winding-current/torque curve or LockPCB result. No temperature measurement identified. Do not merge 0.8 A and 1.3 A as one rating. |
| Author engineering prototype / current threshold + startup/normal/load data | Iryna Bilyk, Hackster *DIY Smart Lock Motor Driver with Voltage Regulation*, published 2021-07-13; GreenPAK SLG47105 and a stated 3 V regulated motor rail. Article includes waveforms and measurement description. [Project](https://www.hackster.io/IrynaBilyk/diy-smart-lock-motor-driver-with-voltage-regulation-e08b23). | Author reports start time ≈100 ms, maximum measured motor current 310 mA and RMS ≈208 mA at 3 V. Design blanks the current comparator for 150 ms; afterward 290 mA is one turn-off threshold. Article also describes a loaded/obstructed condition detected by shortened closing time, and PWM duty ≈50% at 6 V input / ≈83% at 3.6 V input to regulate about 3 V motor output. | Better method transparency than a generic forum comment; a named one-off project and single unspecified cylinder/motor. It is not an independently replicated test; no calibrated N·m, no temperature data, no raw CSV/sample count or uncertainty reported. 290 mA is the author's control setting, not a portable stall limit. |
| Vendor/application-engineering smart-lock example republished by trade press | Power Electronics News, editorial article dated 2020-09-01, describing a Dialog/Renesas GreenPAK SLG47105 application example using a four-AA supply; motor plots included. [Article](https://www.powerelectronicsnews.com/integrated-smart-lock-motor-driver-with-dynamic-overcurrent-detection/); companion Hackster walkthrough [2021 article](https://www.hackster.io/greenpak/smart-lock-motor-driver-with-battery-discharge-compensation-214bf3). | Article reports approximately 2 A motor-start current at 6.0 V, declining after about 200 ms; example RMS / turn-off currents are 170 mA / 620 mA at 6.0 V no-load, 127 mA / 460 mA at 3.6 V no-load, and 310 mA / 670 mA at 3.0 V under the shown loaded case. The logic uses a 100 ms startup/stall check and changes its threshold as supply/load change. | This is an application-engineering example, not a survey or independent product review. Its use of “motor off current”/turn-off threshold must not be read as a guaranteed stall current or safety limit. No torque-angle, mechanical specimen details, temperature rise, uncertainty or LockPCB data. |
| DIY individual reports / user field evidence | Earlier Hackaday Smart Lock logs and the 2026 Hackster/Maker Pro project describe current-threshold stop logic, hand-calibrated timing and mechanical failures/risks. [Hackaday project](https://hackaday.io/project/11917-smart-lock); [Maker Pro project](https://maker.pro/everything-esp/projects/professional-grade-smart-lock-with-esp32-ble-and-android-app-control). | Useful examples of current being used as an end-of-travel clue, with manual calibration and risk of gears/fixtures being damaged. | No denominator, instrumented torque-angle curves or publishable field population; treat only as qualitative hazard prompts, not failure rates or specs. The Maker Pro excerpt does not publish a calibrated current/temperature profile. |
| Industry reference bench tests with thermal instrumentation, but not smart-lock scale or application | REV Robotics publishes locked-rotor survival testing for NEO-series motors, with stated controller, supply, current limits, torque measurement and internal temperature sensor. [Test guide and data](https://docs.revrobotics.com/brushless/neo/locked-rotor-testing). | It shows that temperature/time-to-failure depends on specific motor/current/controller and that sensor temperature lags winding temperature; NEO 550 examples include failure times at high current limits. | The NEO is a robotics BLDC motor and current levels are far above likely compact lock actuators. It is a test-method/thermal-risk reference only, not a candidate motor or LockPCB threshold. |
| Direct cylinder torque-angle instrumentation | ENDUTEQ publicly describes a cylinder tester that actuates a key and logs motor current as a force proxy, with adjustable angular movement; IMADA's TAA system publishes torque-angle acquisition at 2 kHz and an accuracy specification for its own instruments. [ENDUTEQ](https://enduteq.com/en/norm-tests/cylinder-lock-tester/); [IMADA TAA](https://www.forcegauge.net/pdf/taa_e.pdf). | Shows commercial fixtures exist that separate angular motion from force/torque measurement and preserve curves/cycle data. | Supplier product literature, not a test dataset for our lock or a preferred vendor selection. Match transducer range, fixture interface, sampling and calibration to actual sample before any equipment purchase. |
| Current-circuit demonstration vs measured motor safety | No retrieved public DIY/smart-lock record supplies a complete time-aligned dataset of current, motor winding temperature, driver temperature, cylinder torque-angle, travel and stop duration for one identified load. | Record as a **public evidence gap**. Existing examples support designing to measure startup, load and controlled stop, not choosing our numeric thresholds. | Do not fill the gap by borrowing another device's setpoint or using a temperature model as if it were measurement. |

### Thermal evidence: distinction and limit

The smart-lock-specific public examples above provide startup/current thresholds but **do not disclose a measured motor/driver/cylinder temperature-vs-time run** in the material reviewed. Robotics locked-rotor studies are richer in current/time/temperature but concern very different motors and loads. Therefore our thermal plan stays: fixed thermocouple locations on ambient, driver, motor case, gearbox/coupling, key/cylinder where feasible; log steady/repeated duty and controlled short stop, and separately consider winding resistance or motor-internal sensing if the selected motor supports it. Case temperature alone is not winding temperature, and no test is authorized/performed here.

## 6. OnMicro optional control/communications BOM overlay for every parallel power branch

**Scope:** OnMicro (昂瑞微) is included as an optional **controller/BLE SoC overlay** that can be paired with each power-stage BOM route below. It is not represented as the H-bridge or motor-current protection device. In the official product center and datasheets reviewed, OnMicro publicly documents BLE/2.4 GHz SoCs and analog power products; I did not identify a dedicated brushed-DC H-bridge part. Keep each route's existing motor-driver IC and its separately reviewed hardware current/energy limit.

### OC-1 overlay BOM (option, common to each motor-driver branch)

| RefDes / item | Qty | Optional part / requirement | Role and status |
|---|---:|---|---|
| U_MCU | 1 | **OnMicro OM6626B**, QFN32 4 × 4 mm; or OM6626A LGA28 only if layout capability is available | BLE 5.3 + 2.4 GHz SoC, Cortex-M4 up to 64 MHz, 80 KB SRAM, 1 MB serial flash, up to 25 GPIO, timer/PWM, master I²C and 12-bit ADC per official product brief. Published single supply 1.71–3.6 V and 1.2 µA sleep only under its stated retention/clock condition. Optional host/control path, **not yet selected/frozen**. [Official product page](https://www.onmicro.com.cn/BLE/649.html). |
| Y1/Y2 and RF | 1 set | Crystal(s), antenna/matching parts, RF keepout and layout per current OM6626B hardware design guide; exact MPNs/values **TBD from the controlled reference design** | Do not infer crystal or RF matching values from marketing page. Obtain and revision-lock public hardware guide/EVB layout before schematic/layout. |
| U_REG | 1 | 3.3 V logic supply compatible with OM6626 and external driver inputs; MPN **TBD** after battery window and standby budget | Separate control rail. Do not automatically use an OnMicro DCDC simply because it is available; characterize quiescent current, input dropout and motor-transient behavior first. |
| J_MOTOR_IF | 1 | Common logic interface to each power branch: PWM/IN, direction/IN2, nSLEEP/enable, nFAULT, current monitor (if present), GND | Keep motor power stage physically and electrically separable; add deterministic pulls so SoC reset/high-impedance cannot turn on a bridge. Driver-specific pins must not be assumed identical. |
| Decoupling / reset / programming | 1 set | Per OM6626B hardware guide and driver datasheet; programming/debug connector and safe reset/boot straps | Exact capacitor/strap/connector MPNs not frozen until reference design is reviewed. Route motor current return away from RF/ADC ground reference. |
| Conditional 2S supply candidate | 0–1 | **OM71353** buck regulator, 3.5–28 V input, up to 5 A output; official page reports 137 µA operating quiescent current, 2.4 µA shutdown current | This is a regulator, **not** a motor H-bridge. Include only in the conditional 2S branch, ahead of a separate bridge; exclude from the 1S path. Output target/efficiency, light-load behavior, datasheet-required passives, transients and thermal behavior require evaluation. Not a universal baseline component. [Official page](https://www.onmicro.com.cn/DCDC/757.html). |

**Apply OC-1 as an overlay to every parallel power BOM branch, without replacing the driver:**

| Driver/parallel BOM route | Optional OnMicro path | Separation rule |
|---|---|---|
| R: TI DRV8833 reference | OM6626B host + R-branch motor driver | Keep DRV8833 sense network/R3/AISEN/BISEN audit and hardware current bound independent. |
| L: TI DRV8212P | OM6626B host + L-branch motor driver | Validate PWM/control pin behavior and SoC reset defaults; SoC ADC is not automatically an accurate motor-current monitor. |
| S: TI DRV8213 | OM6626B host + S-branch motor driver | Validate IPROPI analog range/filter and OM6626B ADC input/ratiometric performance; no protection delegated to BLE firmware. |
| P: TI DRV8214 EVM | OM6626B host in a separate host/adapter test fixture | Keep EVM I²C and motor power routing as documented; first validate using EVM host interface and external position truth. |
| C/H/D/E/T/G: GC9112, AT8236, DRV8210, DRV8837, TB6612FNG, DRV8874 | OM6626B host + the chosen independent branch board | Check each logic threshold, exposed pins, fault behavior and voltage compatibility before connecting the common interface. |
| M/A/I/U/V/W: MP6612, MAX14870, TLE9201SG, HTD9202, HR1124S, CN8001(A), BDR6122F-S | OM6626B host + each independently laid-out candidate board | Respect candidate VM/VCC mismatch, independent sense networks and required bus translation; don't make one universal footprint. |
| X: discrete MOSFET H-bridge | OM6626B host + separate gate-driver/protection power stage | SoC pins drive only logic inputs; no direct MOSFET gate or motor connection. Hardware interlock/deadtime/current limit remain in the reviewed power stage. |

**OnMicro supplier-screening result (public desktop only):** the official product page places OM6626 in BLE/2.4 GHz SoC, advertises PWM timers/ADC/GPIO and lists an application category for smart fingerprint locks; this supports technical fit as a possible host/control IC, not proof of suitability for key-turning motor control, SDK completeness, production approval, customer acceptance, or a motor-driver product. The OM6626 forum's development index says some full SDK materials are supplied through a business/FAE channel and describes an EVB; that is a public access constraint, not an invitation to contact them. No contact, quote request, sample request or purchase has been made. The newer OM6629 is noted as a possible successor, but this BOM uses OM6626B because the official product page exposes more technical details; replace only after the OM6629 controlled datasheet, pin-compatible differences, toolchain/SDK access and supply status are reviewed.

**Cost/status:** no reliable current public price or full authorized-channel quote has been captured for the exact OM6626B/OM71353 configuration. Mark cost **Q/NV**; do not include it in the existing US$240–730 + €78.24 estimate, and do not represent a price snapshot as a supplier quote.

## 7. Path to a reference driver board — design package vs physical fabrication

The request advances the work to **pre-fabrication design readiness**, not an order or physical build. A board that will be fabricated is still gated by actual cylinder/load and motor data; neither search results nor a parallel MCU/BOM option substitutes for that data. Existing references `10`, `11`, `12`, `14`, `17` remain non-frozen planning files; no KiCad schematic/PCB, Gerbers or assembly files currently exist in this repository.

### Board work sequence

1. **Mechanism/load record first:** identify sample and door/lockcase configuration; obtain repeatable bidirectional torque-angle and travel data. This defines the load/speed envelope used to screen motors.
2. **Motor bench characterisation:** select candidate only after Gate 1; measure winding/start, normal load, controlled short stop/jam, supply droop, driver/motor temperature and signal latency with a current-limited supply and guarded fixture.
3. **Freeze prototype-only protection envelope:** calculate hardware current/energy bound over resistor and comparator tolerance, actual driver topology and thermal layout; separately define firmware PWM/current/timeout commands. Independent review required; no numbers frozen at this stage.
4. **Audit R branch reference netlist:** compare TI TIDA-00757 schematic drawing, BOM and connectivity; specifically trace R3 and both AISEN/BISEN pins including motor-parallel configuration. Record source revision and reviewer sign-off.
5. **Create CAD package:** schematic, ERC, netlist, PCB layout, DRC, fabrication drawing, test-point map and assembly BOM; leave optional OM6626B in a separately isolated control-board option rather than loading RF onto the first motor power-stage PCB.
6. **Review gates before any fab order:** schematic and netlist agree; protection calculation/review complete; current path/thermal/clearance/connector/probe grounds reviewed; exact BOM and board revision signed; fixture/bench abort criteria exist; user authorizes any purchase/fabrication separately.
7. **Commission board in stages:** current-limited bring-up without motor → suitable dummy load / verify disable and fault paths → unloaded motor → guarded representative load → log current and temperatures. Passing this sequence is laboratory evidence only, not production approval.

**Decision now:** continue public evidence review and design documentation; maintain R-branch DRV8833 as the reproducible board candidate; include the OM6626B optional host overlay in every parallel branch. Do **not** create final Gerbers or claim board fabrication readiness until the above data and review gates are satisfied. Do not purchase, contact vendors or order boards under this document.

## 8. 2026-12-14 follow-up: externally anchored ranges vs. values we cannot estimate

This section answers the requests to “estimate” actual LockPCB current/thermal limits and target-cylinder measurements. Public evidence supports **test-fixture and characterization ranges**, but not a LockPCB setpoint or a fabricated “measured” curve. The distinction is material: external references can size the measuring instrument; they cannot identify the actual lock's demand.

### 8.1 Lock-cylinder torque and torque-angle range

A public third-party laboratory report for a named UAP Ltd ZL, 50 × 50 mm Euro-profile cylinder (samples 1–2) records EN 1303:2005 durability operation at **0.15 N·m resistive torque through 360° for 100,000 cycles**, and operation with a correct key at maximum **1.5 N·m**; it also describes tests at temperature. This is a real test record for that model/revision, not a measured torque-angle trace and not the LockPCB target. The 0.15 N·m is an imposed durability-test load, while 1.5 N·m is a pass/operation criterion; neither is the cylinder's observed everyday torque. [UAP/Exova report](https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf). The standard's scope/criteria are likewise not a datasheet curve. [EN 1303:2026 catalog entry](https://standards.iteh.ai/catalog/standards/cen/bff2e636-92e6-474b-a6e0-fa3f5c0ce3ec/en-1303-2026).

**Instrument/fixture planning estimate only:** select a calibrated bidirectional torque transducer/fixture whose usable range covers at least 0–1.5 N·m, with overload margin above that; a **0–2 N·m candidate range** is a reasonable desktop specification to request/check because ENDUTEQ lists 2 N·m maximum key-rotation torque, not because LockPCB needs 2 N·m. It must resolve the low-end 0.15 N·m region with acceptable uncertainty. With a 100 mm moment arm, 0.15 N·m corresponds to 1.5 N tangential force, 1.5 N·m to 15 N, and 2 N·m to 20 N (F=T/r). These are calculations for fixture/instrument scale, not measured lock values. A longer arm reduces force but raises key/fixture bending risk.

| Quantity | Defensible current statement | Not defensible from public data |
|---|---|---|
| Lock core / key torque | External test anchors span an imposed 0.15 N·m durability load and a 1.5 N·m operation criterion for the UAP sample; use those only for test method and instrument planning. | “LockPCB key torque is X N·m”; any actual curve shape, peak angle, backlash, spring breakaway, directional asymmetry or door-load value. |
| Angle | Public record specifies full 360° cycles for its test specimen and user Hackaday project says its European lock mechanism had to make three complete turns across its lock/unlock actuation. [Hackaday project](https://hackaday.io/project/11917-smart-lock). | The target cylinder's travel, angle zero, cam/deadbolt engagement angle or turn count. Confirm for actual lock/cylinder and door configuration. |
| Torque-angle trace | No source found publishes calibrated bidirectional torque vs angle samples for the target model under LockPCB's door/load conditions. | A synthetic curve presented as measured. |

### 8.2 Current threshold and thermal-limit estimation

There is no physically grounded way to calculate LockPCB's current trip or thermal limit from the three external smart-lock cases alone: unknown/unequal motor winding resistance, torque constant, gearbox ratio/efficiency, load curve, bridge/battery impedance, duty cycle and sensor calibration make the mapping non-identifiable. We therefore record the closest **reference scale**, not a LockPCB estimate: TI TIDA-00757 declares 4×AA 3.7–6.4 V, brushed motor, 50 mA average and 2 A peak, with motor events and protection tuned for its own design. Other application examples report about 2 A start at 6 V or a 290 mA turn-off setting on a different 3 V motor. They establish a broad precedent that peak and run current can differ by multiples, not a safe threshold interval for our board. [TI TIDA-00757](https://www.ti.com/tool/TIDA-00757); [Renesas application note](https://www.renesas.com/en/document/apn/cm-298-smart-lock-motor-driver-battery-discharge-compensation); [Hackster SLG47105 demo](https://www.hackster.io/IrynaBilyk/diy-smart-lock-motor-driver-with-voltage-regulation-e08b23).

Thus:

- **Preliminary current-measurement range:** plan instrumentation and the DRV8833 reference branch so it can safely characterize sub-amp operation through the approximately 2 A peak *reference-design scale*, while maintaining independent bench supply current limiting and a physical emergency disconnect. This is a test capability envelope only; it is not permission to apply 2 A to the target motor or a selected board current limit.
- **Current protection setting:** **TBD; do not enter a number in the BOM/schematic** before the motor's cold/hot winding resistance or vendor locked-rotor data, battery/source impedance, target cylinder load, sense-network transfer function, driver tolerances and test traces are available. A current threshold must be placed above the observed normal/start population yet below a validated damage/energy boundary; if populations overlap, current alone is not an adequate end-state detector.
- **Thermal limit:** **TBD per selected motor/driver/component specifications and measured in its mounted enclosure.** No numerical winding or case cutoff can be derived from the public smart-lock examples. At minimum, establish the weakest rated component's allowed junction/winding temperature and required margin from its datasheet; measure ambient, motor case, bridge and coupling, and use winding resistance/embedded sensor as available. Case temperature does not equal winding temperature. No LockPCB thermal run has been done.
- **Stop response:** until calibrated load traces exist, use bench-level conservative limits (current-limited source, guarded fixture, momentary/short controlled actuation, operator E-stop) as research controls. Do not translate arbitrary internet delays or trip settings into product firmware/hardware settings.

This is intentionally a “bounded unknown”, not a refusal to engineer. The next lawful engineering estimate requires motor MPN + winding resistance/inductance + Kt/gear ratio, target specimen/door, supply range and fault-current vs duration/thermal data; then calculate a provisional protection envelope, review it, and validate with guarded short-pulse testing.

### 8.3 OnMicro BLDC/H-bridge search result and supplier-name disambiguation

A fresh search of OnMicro's official site/product center found public categories for RF front ends, wireless connectivity SoCs and analog (buck/LDO/gauge) products; OM6626 is specifically a BLE/2.4 GHz SoC, and OM71353 a buck regulator. The reviewed official catalog/page did **not** disclose a 3-phase BLDC motor controller, pre-driver, MOSFET bridge, or brushed H-bridge part number. Treat this as “not found in reviewed public catalog”, not a proof the company has no unreleased/private part. [OnMicro official catalog](https://www.onmicro.com.cn/); [OM6626](https://www.onmicro.com.cn/BLE/649.html); [OM71353](https://www.onmicro.com.cn/DCDC/757.html).

Search results containing **OB6617/OB6627/OB6625** are for **On-Bright/昂宝电子**, a different company/brand, not OnMicro/昂瑞微. Those public pages describe BLDC/PMSM controllers, but that does not satisfy the user's OnMicro requirement and cannot be silently entered into the OnMicro BOM. [On-Bright OB6617 page](https://www.on-bright-gz.com/chipdetail/cid/21/id/183.shtml); [On-Bright OB6627H page](https://www.on-bright.com/index/product/detail/cid/21/id/189.shtml). If later evaluating a separate On-Bright route, treat it as a separate vendor branch with its own datasheet/sample/SDK/thermal/protection review, not as a qualified substitute or OnMicro part. No inquiry or sample request was made.

### 8.4 DRV8833 reference board approval status

**Fabrication release: NO-GO.** Repository search found no KiCad schematic/PCB, netlist, BOM-linked schematic source, Gerber or assembly outputs. Therefore there is nothing project-specific to inspect for R3/AISEN/BISEN and no layout to approve. Public TI documentation does clarify the pin functions: AISEN and BISEN are each connected to a sense resistor or ground; the TI EVM guide describes separate 0.15 Ω resistors, each setting about 1.33 A, while TIDA's BOM includes an R3 0.1 Ω part. This does not prove how TIDA's R3 maps in the design files or the correct parallel-bridge configuration for our new schematic. [DRV8833 datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf); [TI DRV8833 EVM guide](https://www.ti.com/lit/ug/slvu498/slvu498.pdf).

Required evidence before review can change this to GO: (1) acquire/checksum the revision-controlled TIDA schematic/PDF/BOM/layout; (2) make a project schematic that traces each DRV8833 bridge output and each AISEN/BISEN net to sense resistor/ground; (3) identify whether bridges are paralleled and the exact current regulation equation/reference/tolerance; (4) run ERC and generate a netlist from that schematic; (5) compare pin-to-pin schematic vs netlist and inspect shunt Kelvin returns, return paths, power-pad grounding, decoupling and copper/thermal path; (6) qualified reviewer signs the protection calculation and board release. None of those project-specific checks can honestly be marked PASS from web data alone.

**What can proceed now:** document/specification work, footprint/layout exploration and a non-fabrication schematic draft after controlled design files are locally available. **What cannot proceed now:** claiming sample-load data, claiming safety review complete, making “actual” torque-angle/current/temperature curves from online sources, or issuing Gerbers/board order. No physical fabrication or sample testing has occurred.

## 9. Parallel control/driver/motor/power/load selection — provisional decision, not measured performance

### 9.1 Control SoC comparison (host role only)

| Candidate | Public electrical/peripheral facts | Fit assessment for this prototype | Decision |
|---|---|---|---|
| OnMicro **OM6626B** | BLE 5.3, Cortex-M4 up to 64 MHz, 80 KB SRAM, up to 25 GPIO, 12-bit ADC, PWM-capable timers, 1.71–3.6 V; 1.2 µA sleep is a specific retention/clock condition. [Official](https://www.onmicro.com.cn/BLE/649.html) | Direct answer to requested local ecosystem option; incomplete board/SKD and RF review, but capabilities can implement command/telemetry. It is not a motor power IC. | Keep as **optional** controller BOM overlay, with a separate radio/control PCB and no R3-specific safety function assigned to firmware. |
| TI **CC2340R5** | BLE 5.4 wireless MCU, 48-MHz Cortex-M0+, up to 512 KB flash, 12-bit ADC (up to 1.2 Msps external reference), timers, comparator; specific CC2340R52 standby spec <710 nA with stated conditions. [TI](https://www.ti.com/product/CC2340R5) | Strongest first-party integrated path if TI driver/MCU common toolchain and low-power profile matter; does not replace bridge or sensing. Check package-specific ordering code and SDK. | Reference/control candidate for wired-first test; not frozen. |
| Nordic **nRF52832** | 64-MHz Cortex-M4F, 12-bit 200-ksps ADC, 3 PWM modules/12 outputs, 1.7–3.6 V; System OFF 0.3 µA (no RAM retention) / 0.7 µA with full 64 KB retention under the published conditions. [Product spec](https://docs.nordicsemi.com/r/bundle/ps_nrf52832/page/nrf52832_ps.html) | Mature BLE ecosystem/reference layouts; Nordic names a commercial smart-lock deployment but does not publish its motor current or load curve. [Deployment](https://www.nordicsemi.com/News/2019/03/T86-NB-Smart-Lock-use-nRF52832-to-deliver-a-secure-low-power-security-access-solution) | Qualified alternative; no cost/source advantage established in this review. |
| Silicon Labs **EFR32BG22** | BLE SoC, up to 76.8-MHz Cortex-M33, 12-bit/1-Msps or 16-bit ADC variants, timers/PWM, 1.71–3.8 V; EM2 1.4 µA under a specific 32-KB retention/RTC condition. [Silicon Labs](https://www.silabs.com/wireless/bluetooth/efr32bg22-series-2-socs) | Strong low-power peripheral set; official product positioning includes smart locks; no H-bridge is integrated. | Qualified alternative; board/RF/SDK and current measurement details need review. |

**Cross-vendor recommendation:** For the first motor power-stage proof, use an external wired test controller and keep radio SoC out of the motor-current return loop. For eventual BLE integration, carry OM6626B, CC2340R5, nRF52832 and EFR32BG22 as four controlled BOM options and select only after a common sleep-current, reset-default, PWM, ADC accuracy, RF-while-motor-runs and SDK-lifecycle comparison. No single vendor wins the motor driver role from these SoCs.

### 9.2 Motor, source and load decisions from public evidence

| System element | Provisional decision to advance | Evidence / boundary |
|---|---|---|
| Motor technology | **First EVT motor search: reversible brushed DC gearmotor** with a vendor load curve and gearbox life data. A separate BLDC alternative may be evaluated only with its dedicated 3-phase controller and rotor sensing/commutation data. | Several smart-lock motor-driver examples and TI TIDA-00757 use brushed DC; Hackaday individual logs describe servo gear failure. Nuki's 5th-generation reviews report a brushless actuator and torque modes, demonstrating product feasibility but not its motor/current internals. No source establishes that BLDC is better for our key-over geometry. [TI design](https://www.ti.com/tool/TIDA-00757), [Hackaday DIY](https://hackaday.io/project/11917-smart-lock), [ComputerBild review](https://www.computerbild.de/artikel/cb-Tests-Smart-Home-Nuki-Smart-Lock-Ultra-Pro-5-Generation-2025-Test-39129459.html) |
| Candidate motor model/gear ratio | **No MPN chosen.** Request/compare 2–3 candidates only after actual cylinder torque-angle and turn-angle are measured. Vendor data required: winding R/L, no-load/rated speed/current, torque-speed curve, stall current, allowed locked-rotor duration, thermal resistance/temperature rating, gearbox backlash/life, and output torque at specified voltage. | Online forum reports do not identify an interchangeable motor and the current is strongly source-impedance dependent. A supplier marketing range is not a measured curve. |
| Bench supply | Use a **programmable, current-limited supply** for characterization; use **3.7–6.4 V only as the TIDA-00757 four-AA comparison window**, not a frozen product battery specification. Add a controlled source-resistance condition only after wiring, resistor dissipation and E-stop are reviewed. | TI's reference documents that exact battery-window and 2-A peak for its own test design. A TI E2E user logged significant droop with aging cells and a different motor. [TI design](https://www.ti.com/tool/TIDA-00757), [TI E2E](https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/862839/drv8837-need-help-and-clarification-on-designing-for-stall-torque-and-current) |
| Load/fixture | Build the fixture to measure both directions through the full actual key/cylinder travel. A safe adjustable torque-loading instrument may be selected to observe the externally documented 0.15-N·m durability test point and to conduct a separately authorized, short operation check against the 1.5-N·m standard criterion, with a mechanical torque limiter and key-protection setup. | These are UAP ZL / EN1303 test conditions; they are not the target cylinder's expected everyday resistance or an instruction to apply 1.5 N·m to an unknown sample. Target door, lockcase, cylinder and adapter geometry remain unknown. |

### 9.3 DRV8833 current-limit resistor scenarios (design sensitivity only)

TI's current-control relation is `ICHOP = VTRIP / R_SENSE`; the DRV8833 Rev E table gives VTRIP 160–240 mV (200 mV typical) and 3.75 µs blanking. The following are nominal arithmetic examples **per bridge/sense pin**, not recommended LockPCB settings. The trip range is the VTRIP range divided by the selected ideal resistor and excludes resistor tolerance, layout, ripple and thermal effects.

| Example resistor on each used sense pin | Nominal ICHOP at 200 mV (per bridge) | Trip span from 160–240 mV (per bridge) | Status |
|---:|---:|---:|---|
| 1.0 Ω | 0.20 A | 0.16–0.24 A | Calculation only |
| 0.40 Ω | 0.50 A | 0.40–0.60 A | Calculation only |
| 0.20 Ω | 1.00 A | 0.80–1.20 A | Calculation only |
| 0.133 Ω | 1.50 A | 1.20–1.80 A | Calculation only; package, RMS current, voltage and waveform still constrain use |
| 0.10 Ω | 2.00 A | 1.60–2.40 A | Not a safe 2-A total assumption: per-bridge nominal chop is near the datasheet 2-A minimum OCP trip; parallel sum could be ~4 A peak, while PWP parallel rating is 3 A RMS / 4 A peak under stated conditions |

TI's typical application uses separate shunts for AISEN and BISEN. Its datasheet permits output/input parallel connections and gives PWP 3-A RMS / 4-A peak parallel ratings at stated conditions. If the bridges are paralleled, a first-order total is the sum of two channel currents only if the exact wiring and sharing support that assumption; do not claim an exact whole-motor trip from a single resistor value without reviewing the topology and waveforms. The current-regulation comparator and OCP shutdown are separate protections. Ratings are conditional, and TI notes lower current capability below 5 V. The resistor table is **not** a selected BOM value and **does not** determine the motor's thermal safety. It only makes the design tradeoff visible for the reviewer.

### 9.4 Project assumptions authorized for planning only

For the next design iteration, carry the following **requirements hypotheses**: (a) the target cylinder is expected to satisfy an external operation condition up to 1.5 N·m if the selected cylinder's applicable standard/version supports that criterion; (b) use 0.15 N·m as a repeatable low-load fixture point; (c) use 3.7–6.4 V as a bench-emulation window only; (d) instrument motor current across the 0–2 A reference scale without authorizing the full range; (e) keep current trip and thermal thresholds **unset** until a named motor and sample have data. This advances the plan and BOM while keeping predictions distinct from evidence.

**Partial source review (14 Dec 2026):** TI's online TIDA-00757 design page confirms Rev B schematic PDF `TIDRMQ3A`, BOM `TIDRMQ4A`, layout plot, and Gerber archive `TIDCCE8A.ZIP` are published. The extracted schematic text identifies U3's DRV8833, AISEN/BISEN, and the four bridge outputs; the BOM confirms R3 is a 0.1 Ω, 1%, 0.5 W, 1206 Stackpole CSR1206FKR100. **The extracted text does not preserve the drawing's wire geometry, and the archive/netlist was not locally acquired. Therefore this is not a completed net audit:** R3 pad nets, independent sense resistors, and exact parallel topology remain unverified. [TI design files](https://www.ti.com/tool/TIDA-00757#design-products)

**Board release remains NO-GO:** no KiCad executable is installed in the workspace and no project schematic/board/netlist exists. Manually generating unchecked KiCad/Gerber artifacts would create a false approval. Next legitimate engineering task is to acquire the exact revisioned TI design archive, derive a clean project schematic, independently netlist/check every R3/AISEN/BISEN connection, run ERC/DRC in a KiCad-capable environment, and sign the current/thermal review. Do not order/fabricate until those checks are actually complete.

## References

- TI, TIDA-00757 design guide, Rev C: https://www.ti.com/lit/ug/tidubv3c/tidubv3c.pdf
- TI, TIDA-00757 design resources: https://www.ti.com/tool/TIDA-00757#design-products
- TI, TIDA-00757 Rev B schematic PDF (listed as Rev A link on TI): https://www.ti.com/lit/pdf/TIDRMQ3A
- TI, TIDA-00757 Rev B BOM PDF (listed as Rev A link on TI): https://www.ti.com/lit/pdf/TIDRMQ4A
- TI, TIDA-00757 Gerber archive, Rev A: https://www.ti.com/lit/zip/TIDCCE8
- TI, TIDA-00757 PCB layout plot: https://www.ti.com/lit/pdf/TIDRMQ6
- TI, DRV8833 datasheet, Rev E: https://www.ti.com/lit/ds/symlink/drv8833.pdf
- UAP/Exova Warringtonfire, WIL 344846, BS EN 1303:2005 cylinder report: https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf
- GAI/DHF/GGF/MLA, Cylinder Installation Guide: https://gai.org.uk/common/Uploaded%20files/GAI/Technical/User%20Guides/Cylinder-Installation-Guide-DHFGAIGGFMLA-070923.pdf
- Yiğit Topcu, Hackaday.io Smart Lock project/logs (DIY individual account): https://hackaday.io/project/11917-smart-lock
- Adafruit DRV8833 breakout documentation (third-party board-specific explanation; not evidence for TI TIDA network): https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts
- Existing project planning/research: `docs/hardware/14-evta-prototype-workpack.md`, `docs/hardware/16-public-validation-landscape-and-evta-next-step.md`, `docs/hardware/17-evta-system-bom-and-budget-estimate.md`.
- Current 1S/2S battery, H-bridge, public-data estimate, provisional bench current setting and KiCad-runtime acquisition attempt: `docs/hardware/19-cell-topology-and-provisional-drive-decision.md`.

## 10. Follow-up decision record (2026-12-14)

- First brushed-DC bridge candidate: **DRV8833PWPR**, one bridge populated for first characterization. First test-only current setting: 0.40 Ω / 1% shunt, about 0.396–0.606 A chop range per channel (including VTRIP and resistor tolerance only); this is not the final operating/safety threshold.
- Battery work continues as two isolated paths: **1S Li-ion + direct low-voltage bridge**, and **2S Li-ion + direct only if motor rating permits, or a conditional OM71353 buck followed by a separate H-bridge**. OM71353 is not an H-bridge.
- Driver thermal review target only: estimated junction ≤125 °C at 40 °C ambient; motor winding limit remains open pending a named motor and datasheet.
- Exact TIDA R3 pad-net mapping is **not recovered**. The TIDA BOM, textual PDF extraction and independent DRV8833 EVM cannot prove its particular resistor topology. The LockPCB draft must not clone an unverified R3 net; it will use explicit separate `AISEN`/`BISEN` shunts and independent names.
- KiCad AppImage 9.0.7 was located in a public GitHub release, but both `gh release download` and GitHub API asset download redirected to `release-assets.githubusercontent.com` and failed with EOF under the sandbox egress policy. No KiCad binary or generated board artifacts are present. ERC/DRC, generated netlist, Gerber, thermal analysis, and board release remain not performed; **fabrication remains NO-GO**.
