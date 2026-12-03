# Soft start and current limiting — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence and recommendation boundary
DRV8213 supports integrated current regulation with VREF and analog IPROPI; its RTE package also has stall detection ([TI datasheet](https://www.ti.com/lit/ds/symlink/drv8213.pdf)). This offers a potentially compact route compared with discrete shunt + amplifier, but must be checked against exact current range, package thermal dissipation, PCB copper and motor pulse profile. The [TI EVM guide](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) clarifies the 4 A/4.2 μs DRV8213 peak; do not design for a 2 A sustained load based on that headline. Renesas RAA227063 material can inform dynamic monitoring but has multi-phase-control context [S17].
**Historical draft values (0.5 A soft limit, 1.0 A hardware trip, 50 mΩ shunt) are project hypotheses only, not approved settings; latest requested values are separately recalculated later in this file.** At 0.5/1.0/2.0 A, 50 mΩ dissipates I²R = 12.5/50/200 mW respectively, before pulse duty and temperature; actual shunt tolerance/TCR and Kelvin layout matter. Integrated current mirrors avoid external shunt area but still require calibration/threshold validation. Proposed sequence: controlled ramp, short inrush blanking, current/position sampling, low-voltage-aware limits, one bounded retry only if safe; no parameter is approved for firmware or production.

## 设计师比较

| Architecture | Upside | Limitation / decision |
|---|---|---|
| DRV8213 VREF current regulation | Integrated, small, 1.65 V minimum supply | Tune from exact motor data; thermal and trip boundaries TBD |
| IPROPI to MCU | load observability without large power shunt | gain/sense error, filtering and ADC timing need verification |
| Discrete 50 mΩ shunt + amp/comparator | Transparent hardware threshold and easy instrumentation | At 2 A dissipates 0.2 W; layout/offset/area and pulse ratings matter |
| PWM soft start | May reduce mechanical shock/inrush | May prolong operation in low-voltage/high-friction corner; bench-test |
| Hard current cutoff | Can bound severe overload | Must avoid nuisance cutoff during start; independent motor cutoff path required |

## 缺失项

- The 0.5 A/1.0 A/50 mΩ values are unvalidated inputs; no motor/cell waveform or thermal data supports adoption.
- DRV8213 peak vs RMS/thermal characterization for this exact layout is missing.
- No EMC, stall duration, repeated-start or cold-start test has been conducted.

## 建议后续步骤

1. Scope current and voltage across startup, nominal rotation and hard/soft jam for both battery series.
2. Evaluate driver data-sheet SOA, package thermal path and chosen copper layout; distinguish pulse and repetitive duty.
3. Tune VREF/current limit and blanking with fixed pass/fail criteria; re-evaluate 18500 high impedance and low-temp corners.

## 复现/检查

目录 `code/` 内包括软启动时序、分流器/脉冲功耗计算与任务专属驱动器电压/电流/导通损耗审计及单元测试；结果依赖输入假设，不替代SOA/热仿真和硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## 6款驱动器初筛（数据手册额定值不等于本板可持续电流）
|料号|供电/封装|电流指标（原文性质）|检测/保护|典型/最小最大说明|故障关联|来源/可靠度|
|---|---|---|---|---|---|---|
|TI DRV8213|1.65–11 V；DSG 2×2 mm或RTE 3×3 mm|4 A peak；仅约4.2 μs峰值窗口（对照其OCP deglitch）|集成电流检测/调节与堵转检测（依variant）|没有将4 A视为持续电流；必须按实际版本及脉冲热条件核验|若把微秒级peak误认为行程电流能力，可能出现限流/热关断|TI datasheet [S8/S14原记录]，高|
|TI DRV8212|1.65–11 V；2×2 mm WSON或更小SOT|4 A peak headline；280 mΩ HS+LS|OCP、UVLO、TSD；可用外部分流/ADC方案|OCP阈值/deglitch条件需与4 A peak指标区分；EVM指导建议延时条件下0.9 A RMS作热约束，具体与板/环境相关|错误按峰值选型可导致热超限|TI datasheet/EVM [S9]，高|
|TI DRV8837|VM 0–11 V、VCC 1.8–7 V；2×2 mm WSON|1.8 A输出能力；280 mΩ典型桥电阻|OCP、UVLO、TSD；无集成电流读数|产品页最大输出1.8 A；本项目热能力需按铜区/热阻计算和测量|脉冲重复率/布局决定是否过热|TI原厂页/数据手册 [S10]，高|
|TI DRV8838|同系列供电；WSON-8 2×2 mm|1.8 A系列输出能力|PH/EN接口、OCP/UVLO/TSD；无集成电流读数|1.8 A是额定能力上限，不等同于狭小板实际持续能力|低压/差散热下会更早热保护|TI原厂页 [S11]，高|
|Toshiba TC78H660FTG|2.5–16 V；QFN16 3×3 mm，双H桥|2 A最大额定，0.48 Ω典型|无外部分流的电流控制、ISD/TSD/UVLO、ERR|2 A绝对/产品标称；厂商指出通常热设计应用应降至额定70%或更低|1S低端电压可能低于2.5 V工作下限；在本项目需先判断电池电压边界|Toshiba原厂页/数据手册 [S12]，高|
|L9110（候选但暂不推荐）|2.5–12 V；常见SOP/DIP|文档声称800 mA连续、1.5–2 A峰值|内置钳位二极管；缺少精细电流反馈与现代超低功耗特性|镜像资料，不同克隆/来源差异未消除；不可靠作最终设计依据|若电机堵转超过热/电流范围可能损坏|datasheet mirror [S13]，低-中|

### 候选筛选说明
DRV8213为集成检测/限流方向优先评估；DRV8212/DRV883x更适合分别作超低睡眠、低压小板候选；TC78H660FTG工作电压下限2.5 V与单节锂电低压边界有冲突风险；L9110不宜在未核实原厂和热行为前用于可靠性决策。以上均未结合实际马达堵转波形，不能形成最终选型。

### 用户要求值的算术核验（均为待核验假设，不是选型）

|项目|最小值/下限|最大值/上限|典型/算例|条件|故障或风险关系|可靠度|
|---|---:|---:|---:|---|---|---|
|软限流候选|0.8 A|1.0 A|0.9 A算术中心|待锁定电机额定/堵转波形后调参|低于约2 A堵转线索时可能无法起动/完成行程；阈值过高则失去保护|项目假设、待实测|
|硬件保护候选|—|约3 A trip (待设)|—|比较器/驱动OCP阈值、公差、去毛刺、温度、脉冲额定均未核|误设过低可能误动作；过高可能让电机、驱动、电芯/触点超限|项目假设、待器件数据/测试|
|分流电阻|20 mΩ假设|20 mΩ假设|2 A时压降40 mV、瞬时功耗80 mW；1 A时20mV/20mW；3 A时60mV/180mW|电阻公差、TCR、脉冲持续时间、铜箔/Kelvin路径未核|若2 A持续50 ms，理想电阻脉冲能量4mJ；是否安全须看电阻pulse curve/重复率|算术准确；参数未经批准|
|PWM启动|30%|85%|20ms线性步进（1ms）|不替代50ms inrush blanking；线性占空比不代表线性转矩/电流|低电量/低温时加速变慢，锁舌可能卡在行程中；须设总动作超时和有限重试|软件候选，台架验证待做|

`code/soft_start_profile.py` 生成30%→85%/20ms的测试调度；`code/limit_calc.py`计算I²R、shunt阈值与脉冲能量。50ms blanking、保护trip和retry backoff尚未通过本项目硬件状态机/波形验证，因此不能称为已实现控制方案。


## DRV8213 / DRV8214 / DRV8234 电源与负载交叉筛查（2026-12-03项目钟日期；仅资料筛查）

| Item | min / max / typical | Test condition / source statement | Engineering relation / fault | Classification and reliability |
|---|---|---|---|---|
| DRV8213 VM | 1.65–11 V | TI datasheet [S14] | The 3.0–4.2 V user lead lies in the voltage range, but no exact cell transient/thermal proof | Manufacturer datasheet fact; high |
| DRV8213 peak | 4 A for ~4.2 µs per TI EVM guide [S15] | Short peak statement, not a motor actuation waveform | Does not support assuming 2 A continuous/stall performance; pulse and repetitive limits need independent verification | Manufacturer guide fact; high for stated duration |
| DRV8214 VM / motor current | 1.65–11 V; 4 A peak / 2 A RMS; 240 mΩ typical HS+LS | TI product datasheet [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) | 2 A project stall lead equals the RMS number, so arithmetic margin is zero before thermal derating. At 2 A the simplified bridge conduction estimate is 2²×0.24=0.96 W, excluding switching, deadtime, PWM waveform, temperature and board heat spreading | Manufacturer facts high; application inference conditional |
| DRV8234 VM / motor current | 4.5–38 V; 3.7 A peak / 2 A RMS; 600 mΩ typical HS+LS | TI datasheet [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) | Does not overlap direct 1S 3.0–4.2 V user range. At 2 A simplified 2²×0.60=2.4 W, but this arithmetic does not make it valid at a below-minimum VM | Manufacturer facts high; screen only |
| DRV8214/8234 functions | IPROPI/current regulation, sensorless ripple counting, stall reporting; soft-start/stop as described in datasheet | Feature list, not a guarantee of jam classification on this gearbox/motor | Ripple amplitude/filter/tuning and startup/stall windows may produce misses or false trips; compare to encoder/current traces | Manufacturer feature facts high; project performance untested |

**Decision rule:** treat the ~300 mA nominal/~2 A stall values as user/engineer hypotheses, not lab results. For the 1S design, DRV8214 merits a bench candidate because VM range overlaps the 18650 lead; it has no numerical margin against a 2 A RMS hypothesis. DRV8213 remains a sensing/integration candidate only after motor-pulse and thermal qualification; its 4 A peak duration is not a continuous rating. DRV8234 is not compatible with direct 1S supply. No device is selected.
