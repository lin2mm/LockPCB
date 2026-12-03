# Soft start and current limiting

**状态：桌面证据包更新；8个驱动候选/系列项已作资料筛查，任务专属电流/电压/理想导通损耗审计可复现；电机参数、SOA/热验证、实物兼容与固件验证未完成。**

## 给设计师的结论

DRV8213 supports integrated current regulation with VREF and analog IPROPI; its RTE package also has stall detection ([TI datasheet](https://www.ti.com/lit/ds/symlink/drv8213.pdf)). This offers a potentially compact route compared with discrete shunt + amplifier, but must be checked against exact current range, package thermal dissipation, PCB copper and motor pulse profile. The [TI EVM guide](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) clarifies the 4 A/4.2 μs DRV8213 peak; do not design for a 2 A sustained load based on that headline. Renesas RAA227063 material can inform dynamic monitoring but has multi-phase-control context [S17].
**Earlier draft values (0.5 A soft limit, 1.0 A hardware trip, 50 mΩ shunt) are historical project hypotheses, not approved settings.** The latest user-requested scenarios (0.8–1.0 A soft limit, ~3 A hardware trip, 20 mΩ shunt) are recalculated in detailed.md; they are also hypotheses pending motor/electrical validation. For the older 50 mΩ draft, 0.5/1.0/2.0 A gives I²R = 12.5/50/200 mW before pulse duty and temperature; actual shunt tolerance/TCR and Kelvin layout matter. Integrated current mirrors avoid external shunt area but still require calibration/threshold validation. Proposed sequence: controlled ramp, short inrush blanking, current/position sampling, low-voltage-aware limits, one bounded retry only if safe; no parameter is approved for firmware or production.

## 对比表

| Architecture | Upside | Limitation / decision |
|---|---|---|
| DRV8213 VREF/IPROPI | Integrated; 1.65–11 V; 4 A peak only 4.2 µs | Not a sustained 2 A solution by the peak headline; confirm variant, pulse and thermal [S14](https://www.ti.com/lit/ds/symlink/drv8213.pdf), [S15](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) |
| DRV8214 | 1.65–11 V; 4 A peak / 2 A RMS; current sense/regulation, ripple count and stall detection | 2 A project stall lead equals RMS figure with zero nominal margin; verify die/PCB heat, trip threshold, motor waveform and margin [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) |
| DRV8234 | 4.5–38 V; 3.7 A peak / 2 A RMS; sensorless functions | 1S 3.0–4.2 V lead is below VM minimum; not direct-drive candidate [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) |
| IPROPI to MCU | load observability without large power shunt | gain/sense error, filtering and ADC timing need verification |
| Discrete 50 mΩ shunt + amp/comparator | Transparent hardware threshold and easy instrumentation | At 2 A dissipates 0.2 W; layout/offset/area and pulse ratings matter |
| PWM soft start | May reduce mechanical shock/inrush | May prolong operation in low-voltage/high-friction corner; bench-test |
| Hard current cutoff | Can bound severe overload | Must avoid nuisance cutoff during start; independent motor cutoff path required |
## 证据边界与缺项

- Both the historical 0.5 A/1.0 A/50 mΩ draft and latest 0.8–1.0 A soft / ~3 A hardware / 20 mΩ scenario are unvalidated; no motor/cell waveform or thermal data supports adoption.
- DRV8213 peak vs RMS/thermal characterization for this exact layout is missing.
- No EMC, stall duration, repeated-start or cold-start test has been conducted.

## 下一步

1. Scope current and voltage across startup, nominal rotation and hard/soft jam for both battery series.
2. Evaluate driver data-sheet SOA, package thermal path and chosen copper layout; distinguish pulse and repetitive duty.
3. Tune VREF/current limit and blanking with fixed pass/fail criteria; re-evaluate 18500 high impedance and low-temp corners.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。


### 本轮补充的驱动器对照（官方资料；数值不可越界）

| 料号 | 供电/电流规格 | 典型/最小/最大与条件 | 与故障场景的关系 | 证据等级 |
|---|---|---|---|---|
| DRV8213 | 1.65–11 V；EVM guide表述4 A peak、持续约4.2 µs | 4 A不是行程电流或持续能力；没有在此将其推成2 A RMS | 若按4 A headline设计，可能把微秒瞬态误当堵转处理能力 | TI数据手册+EVM guide，高 [S14](https://www.ti.com/lit/ds/symlink/drv8213.pdf), [S15](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) |
| DRV8214 | 1.65–11 V；4 A peak、2 A RMS；240 mΩ典型HS+LS | TI资料的器件级额定/典型导通电阻；封装、铜区、结温及工作波形未绑定本项目 | 与约2 A堵转工程线索数值相等，零额定余量；堵转降额/动作时间未测 | TI原厂，高 [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) |
| DRV8234 | 4.5–38 V；3.7 A peak、2 A RMS；600 mΩ典型HS+LS | 低端供电下限高于3.0–4.2 V单节线索 | 不能直接从该1S电芯供电；仅在改变系统电源架构后另评 | TI原厂，高 [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) |

任务专属代码 `code/driver_decision_audit.py` 对给定供电包络、马达名义/堵转线索和器件数据计算电压重叠、RMS数值余量及理想 I²R 导通损耗。算例（V=3.0–4.2 V、Istall=2 A、RDS(on)=datasheet typical）得到DRV8213没有可用的RMS值、DRV8214 0 A数值余量/约0.96 W桥路理想导通损耗、DRV8234无供电重叠/约2.4 W理论数值；这些不是实测热量、SOA判断或选型结论。
