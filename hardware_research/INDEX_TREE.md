# Hardware Research Index Tree — T1–T11

**Status:** Stage 0 index plus first-pass desktop evidence packets for T1–T11 are now present. This is not product validation: no hardware, fit, battery, thermal, firmware or production tests were performed. Each row links to its task README, detailed evidence, sources, failed links and diagrams/code.

## Task tree and current status

| Order | Topic | Status | Deliverable links |
|---|---|---|---|
| T1 | SwitchBot Lock Pro reverse-engineering evidence | 桌面证据包完成；验证未做 | [README](./T1_SwitchBot_Lock_Pro/README.md) · [详细证据](./T1_SwitchBot_Lock_Pro/detailed.md) · [sources](./T1_SwitchBot_Lock_Pro/sources.csv) · [failed links](./T1_SwitchBot_Lock_Pro/failed_links.csv) · [figures/code](./T1_SwitchBot_Lock_Pro/figures/) / [code](./T1_SwitchBot_Lock_Pro/code/) |
| T2 | Jam and low-battery diagnosis | 桌面证据包完成；验证未做 | [README](./T2_卡住与低电量判别/README.md) · [详细证据](./T2_卡住与低电量判别/detailed.md) · [sources](./T2_卡住与低电量判别/sources.csv) · [failed links](./T2_卡住与低电量判别/failed_links.csv) · [figures/code](./T2_卡住与低电量判别/figures/) / [code](./T2_卡住与低电量判别/code/) |
| T3 | Competitor teardown and FCC records | 桌面证据包完成；验证未做 | [README](./T3_竞品拆解与FCC/README.md) · [详细证据](./T3_竞品拆解与FCC/detailed.md) · [sources](./T3_竞品拆解与FCC/sources.csv) · [failed links](./T3_竞品拆解与FCC/failed_links.csv) · [figures/code](./T3_竞品拆解与FCC/figures/) / [code](./T3_竞品拆解与FCC/code/) |
| T4 | User reports and complaint evidence | 桌面证据包完成；验证未做 | [README](./T4_投诉与评论/README.md) · [详细证据](./T4_投诉与评论/detailed.md) · [sources](./T4_投诉与评论/sources.csv) · [failed links](./T4_投诉与评论/failed_links.csv) · [figures/code](./T4_投诉与评论/figures/) / [code](./T4_投诉与评论/code/) |
| T5 | Stall current, cell sag and energy calculations | 桌面证据包完成；验证未做 | [README](./T5_堵转与电流数据/README.md) · [详细证据](./T5_堵转与电流数据/detailed.md) · [sources](./T5_堵转与电流数据/sources.csv) · [failed links](./T5_堵转与电流数据/failed_links.csv) · [figures/code](./T5_堵转与电流数据/figures/) / [code](./T5_堵转与电流数据/code/) · [calc](./T5_堵转与电流数据/calc/) |
| T6 | Stall detection architecture comparison | 桌面证据包完成；验证未做 | [README](./T6_堵转检测方案比较/README.md) · [详细证据](./T6_堵转检测方案比较/detailed.md) · [sources](./T6_堵转检测方案比较/sources.csv) · [failed links](./T6_堵转检测方案比较/failed_links.csv) · [figures/code](./T6_堵转检测方案比较/figures/) / [code](./T6_堵转检测方案比较/code/) |
| T7 | Soft start and current limiting | 桌面证据包完成；验证未做 | [README](./T7_软启动与限流方案/README.md) · [详细证据](./T7_软启动与限流方案/detailed.md) · [sources](./T7_软启动与限流方案/sources.csv) · [failed links](./T7_软启动与限流方案/failed_links.csv) · [figures/code](./T7_软启动与限流方案/figures/) / [code](./T7_软启动与限流方案/code/) |
| T8 | Small smart-lock PCB comparison | 桌面证据包完成；验证未做 | [README](./T8_最小智能锁PCB比较/README.md) · [详细证据](./T8_最小智能锁PCB比较/detailed.md) · [sources](./T8_最小智能锁PCB比较/sources.csv) · [failed links](./T8_最小智能锁PCB比较/failed_links.csv) · [figures/code](./T8_最小智能锁PCB比较/figures/) / [code](./T8_最小智能锁PCB比较/code/) |
| T9 | Yale retrofit mechanical behavior | 桌面证据包完成；验证未做 | [README](./T9_Yale机械结构/README.md) · [详细证据](./T9_Yale机械结构/detailed.md) · [sources](./T9_Yale机械结构/sources.csv) · [failed links](./T9_Yale机械结构/failed_links.csv) · [figures/code](./T9_Yale机械结构/figures/) / [code](./T9_Yale机械结构/code/) |
| T10 | Universal clamping finger adapter concept | 桌面证据包完成；验证未做 | [README](./T10_万向拨指夹紧适配器/README.md) · [详细证据](./T10_万向拨指夹紧适配器/detailed.md) · [sources](./T10_万向拨指夹紧适配器/sources.csv) · [failed links](./T10_万向拨指夹紧适配器/failed_links.csv) · [figures/code](./T10_万向拨指夹紧适配器/figures/) / [code](./T10_万向拨指夹紧适配器/code/) |
| T11 | 18500 and 18650 shared-PCB power architecture | 桌面证据包完成；验证未做 | [README](./T11_18500_18650共板电源/README.md) · [详细证据](./T11_18500_18650共板电源/detailed.md) · [sources](./T11_18500_18650共板电源/sources.csv) · [failed links](./T11_18500_18650共板电源/failed_links.csv) · [figures/code](./T11_18500_18650共板电源/figures/) / [code](./T11_18500_18650共板电源/code/) |

## Global design inputs and boundaries

- Product intent: knob-mounted retrofit BLE lock, actuates existing interior knob and preserves mechanical key.
- Two battery product series, 18650 and 18500, confirmed as project requirements; a common PCB is a target only. No cell holder, housing, contacts, voltage or assembly compatibility is inferred.
- User/project leads requiring verification: PCB 14×50 mm, 1.20 mm; motor ~300 mA nominal/~2 A stall; 1S 18650 3.0–4.2 V. Conditions and source data absent; not measured. 18500 voltage range is not generalized from 18650.
- DRV8213 distinction: datasheet headline 4 A peak; EVM guide states 4 A for 4.2 µs. Do not infer continuous 2 A; separate driver part/package, thermal conditions and duty cycle [T5 detailed].
- Source classifications and access dates are per-task CSV. A failed page fetch is recorded only when actually attempted; user-reported ProBots tutorial failure remains un-retested and is not asserted as a reproduced error.

## Completion matrix

| T | Desktop evidence package | Code/tests | Calculation/simulation | Hardware/fit validation outstanding |
|---|---|---|---|---|
| T1 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T2 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T3 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T4 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T5 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | sag/capacitance sweeps (assumed inputs) | yes; see task README |
| T6 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T7 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T8 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T9 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T10 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |
| T11 | first-pass done; gaps in README | Python packaging smoke test + C illustrative snippet | not applicable / qualitative | yes; see task README |

## Common caveats

All cited manufacturer/third-party text is scoped to exact page/model where available. Search snippets or mirrors are explicitly labeled secondary/unverified. No claim of actual teardown measurement, product compatibility, safety, fit, production readiness, procurement, fabrication, or firmware completion is made. Stage status is a first-pass research package; incomplete primary-source extraction and task-specific validation are itemized in each directory.
