# Stall current, cell sag and energy calculations — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Scope and source facts
- The stated motor normal current ~300 mA, stall ~2 A, PCB 14×50×1.20 mm, and 18650 3.0–4.2 V are **project/user leads**, not measured lock data or validated cell limits. No source has been supplied for motor part number, winding resistance, stall duration, cell SKU or measurement condition.
- DRV8213 operates from 1.65–11 V and integrates current sensing/regulation; TI's EVM guide explicitly states 4 A peak for **4.2 μs** for DRV8213. Do not read this as a 2 A continuous rating; the EVM guide's 2 A RMS continuous statement applies to DRV8214/DRV8234, not DRV8213 [S14,S15].
- Candidate NCR18500A reseller listing gives 3.6 V, 2040 mAh and 3.88 A maximum with listed dimensions; candidate Molicel/Tenpower 18650 documents are SKU-specific. None establishes the installed project cell or internal resistance at cold temperature [S18,S20,S22].
## Reproducible model (illustrative only)
Model cell droop with V_load = V_oc - I(R_cell + R_path); resistor and temperature are explicit sweep assumptions, not datasheet/project facts. Capacitor first-order support ΔV=I·t/C assumes constant current and no simultaneous cell contribution; use only as a bound. The included script writes CSV and a labeled SVG curve. Replace assumptions with measured pulse data before selecting limits. Torque cannot be derived without motor Kt, gearing efficiency and geometry; no numeric torque estimate is made.

## 设计师比较

| Item | Input / result | Status |
|---|---|---|
| Running motor current | 0.30 A (user lead) | Unverified; test method absent |
| Stall current | 2.0 A (user lead) | Unverified; stall duration absent |
| 18650 voltage | 3.0–4.2 V | User-provided 1S range; chemistry/SKU not confirmed |
| 18500 candidate | NCR18500A listing 3.6 V nominal, 2040 mAh, max 3.88 A | Secondary listing, not chosen project cell |
| Driver pulse | DRV8213 4 A peak for 4.2 μs | Datasheet/EVM condition; not continuous permission |
| Internal resistance / cold rise | Sweep variable only | Project-specific measurement missing |

## 缺失项

- No measured motor R, I_start, I_run, I_stall, stall duration, gearbox efficiency or output torque.
- No cell exact SKU/chemistry, DCIR test method or temperature/SOC pulse data. Resistor ranges in calc are hypothetical sensitivity bounds.
- No capacitor ESR/thermal/current design, cell protection trip curve or wire/connector resistance measurement.
- No battery temperature chamber test. 18500 voltage range is not assumed identical to 18650.

## 建议后续步骤

1. Obtain exact cell vendor datasheets and identify chosen 18500/18650 SKU for each product variant.
2. Measure current/voltage simultaneously with a current probe/shunt of known bandwidth and define stall cut-off/time; safely test at controlled SOC/temperature.
3. Fit cell+path resistance at pulse timescale; verify PCB copper, connector, protection FET and driver thermal limits; model capacitor including ESR and recharge duty.
4. Do not set firmware/overcurrent thresholds from this illustrative sweep.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
