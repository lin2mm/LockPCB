# Stall detection architecture comparison

**状态：部分桌面研究已整理；关键竞品/定量证据缺失，实物测试和兼容验证未完成。**

## 给设计师的结论

TI DRV8213 offers IPROPI current sense/current regulation on both packages; sensorless stall-detection output is RTE-only according to the datasheet. DSG is smaller (2×2 mm) but lacks that stall flag; RTE is 3×3 mm and adds pins/features [S14,S16]. Renesas application overview discusses current detection/overcurrent in a multi-phase motor control setting; it is architecture reference, not direct single-motor-lock proof [S17].
Hall sensing gives position/speed or endpoint evidence only with magnet/layout/mechanical coupling; current gives load evidence but can confuse inrush and friction. Microswitches provide discrete endpoints but add mechanical tolerance/wear. Encoder provides richer motion but costs area, alignment and firmware. These are engineering tradeoffs, not observed competitor implementations.

## 对比表

| Method | Strength | Main ambiguity / cost | Fit for tiny retrofit board |
|---|---|---|---|
| Current sense | Detects load changes; integrated option can save shunt area | Inrush, friction, battery droop confound; calibrate timing | Strong candidate, needs position/time corroboration |
| Hall / magnet | Motion/endpoint evidence, low contact wear | Magnet placement and missed pulses; not direct torque | Useful if mechanism allows space |
| Microswitch | Simple endpoint | Wear, assembly tolerance, mechanical package | Possible for robust discrete endpoints |
| Encoder | Position/speed rich | Area, alignment, firmware complexity | Higher observability; likely cost/space trade |
| DRV8213 RTE stall flag | Integrated sensorless flag | Requires characterize; package 3×3 mm; no inference of app logic | Candidate, not selected or validated |
| DRV8213 DSG | Small 2×2 mm and IPROPI | No stall output pin | Small board option with MCU algorithm |
`code/detection_latency.py` calculates the lower/upper detection time implied by sample rate and required consecutive samples, plus sample density per hypothetical motor revolution. Example: 10 samples at 1 kHz imply 9–10 ms window; at 50 Hz they imply 180–200 ms. These are timing arithmetic, not measured sensor performance or false-alarm rates.

## 证据边界与缺项

- No competitor teardown proves which sensing methods are used in specified commercial models.
- No motor/load waveform to establish detectability or false-positive performance.
- No footprint budget, magnet route, switch geometry or environmental life test.

## 下一步

1. Prototype current-only and current+position on identical load profiles; compare false stall and missed stall rates.
2. Select features after estimating available 14 mm board width and mechanical sensor placement, not from IC headline alone.
3. Validate jam detect under cold cell, inrush, manual override and different deadbolt friction.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
