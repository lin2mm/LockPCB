# Soft start and current limiting

**状态：桌面研究/证据整理完成（本轮）；实物测试和兼容验证未完成。**

## 给设计师的结论

DRV8213 supports integrated current regulation with VREF and analog IPROPI; its RTE package also has stall detection [S14]. This offers a potentially compact route compared with discrete shunt + amplifier, but must be checked against exact current range, package thermal dissipation, PCB copper and motor pulse profile. A manufacturer EVM guide clarifies the 4 A/4.2 μs DRV8213 peak; do not design for a 2 A sustained load based on that headline [S15]. Renesas RAA227063 material can inform dynamic monitoring but has multi-phase-control context [S17].
**Earlier draft values (0.5 A soft limit, 1.0 A hardware trip, 50 mΩ shunt) are historical project hypotheses, not approved settings.** The latest user-requested scenarios (0.8–1.0 A soft limit, ~3 A hardware trip, 20 mΩ shunt) are recalculated in detailed.md; they are also hypotheses pending motor/electrical validation. For the older 50 mΩ draft, 0.5/1.0/2.0 A gives I²R = 12.5/50/200 mW before pulse duty and temperature; actual shunt tolerance/TCR and Kelvin layout matter. Integrated current mirrors avoid external shunt area but still require calibration/threshold validation. Proposed sequence: controlled ramp, short inrush blanking, current/position sampling, low-voltage-aware limits, one bounded retry only if safe; no parameter is approved for firmware or production.

## 对比表

| Architecture | Upside | Limitation / decision |
|---|---|---|
| DRV8213 VREF current regulation | Integrated, small, 1.65 V minimum supply | Tune from exact motor data; thermal and trip boundaries TBD |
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
