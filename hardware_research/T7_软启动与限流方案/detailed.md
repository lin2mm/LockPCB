# Soft start and current limiting — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence and recommendation boundary
DRV8213 supports integrated current regulation with VREF and analog IPROPI; its RTE package also has stall detection [S14]. This offers a potentially compact route compared with discrete shunt + amplifier, but must be checked against exact current range, package thermal dissipation, PCB copper and motor pulse profile. A manufacturer EVM guide clarifies the 4 A/4.2 μs DRV8213 peak; do not design for a 2 A sustained load based on that headline [S15]. Renesas RAA227063 material can inform dynamic monitoring but has multi-phase-control context [S17].
**Initial numeric values (e.g. 0.5 A soft limit, 1.0 A hardware trip, 50 mΩ shunt) are design hypotheses from project notes only.** At 0.5/1.0/2.0 A, 50 mΩ dissipates I²R = 12.5/50/200 mW respectively, before pulse duty and temperature; actual shunt tolerance/TCR and Kelvin layout matter. Integrated current mirrors avoid external shunt area but still require calibration/threshold validation. Proposed sequence: controlled ramp, short inrush blanking, current/position sampling, low-voltage-aware limits, one bounded retry only if safe; no parameter is approved for firmware or production.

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

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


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
