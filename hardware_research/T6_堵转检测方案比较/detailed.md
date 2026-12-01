# Stall detection architecture comparison — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence versus design interpretation
TI DRV8213 offers IPROPI current sense/current regulation on both packages; sensorless stall-detection output is RTE-only according to the datasheet. DSG is smaller (2×2 mm) but lacks that stall flag; RTE is 3×3 mm and adds pins/features [S14,S16]. Renesas application overview discusses current detection/overcurrent in a multi-phase motor control setting; it is architecture reference, not direct single-motor-lock proof [S17].
Hall sensing gives position/speed or endpoint evidence only with magnet/layout/mechanical coupling; current gives load evidence but can confuse inrush and friction. Microswitches provide discrete endpoints but add mechanical tolerance/wear. Encoder provides richer motion but costs area, alignment and firmware. These are engineering tradeoffs, not observed competitor implementations.

## 设计师比较

| Method | Strength | Main ambiguity / cost | Fit for tiny retrofit board |
|---|---|---|---|
| Current sense | Detects load changes; integrated option can save shunt area | Inrush, friction, battery droop confound; calibrate timing | Strong candidate, needs position/time corroboration |
| Hall / magnet | Motion/endpoint evidence, low contact wear | Magnet placement and missed pulses; not direct torque | Useful if mechanism allows space |
| Microswitch | Simple endpoint | Wear, assembly tolerance, mechanical package | Possible for robust discrete endpoints |
| Encoder | Position/speed rich | Area, alignment, firmware complexity | Higher observability; likely cost/space trade |
| DRV8213 RTE stall flag | Integrated sensorless flag | Requires characterize; package 3×3 mm; no inference of app logic | Candidate, not selected or validated |
| DRV8213 DSG | Small 2×2 mm and IPROPI | No stall output pin | Small board option with MCU algorithm |

## 缺失项

- No competitor teardown proves which sensing methods are used in specified commercial models.
- No motor/load waveform to establish detectability or false-positive performance.
- No footprint budget, magnet route, switch geometry or environmental life test.

## 建议后续步骤

1. Prototype current-only and current+position on identical load profiles; compare false stall and missed stall rates.
2. Select features after estimating available 14 mm board width and mechanical sensor placement, not from IC headline alone.
3. Validate jam detect under cold cell, inrush, manual override and different deadbolt friction.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
