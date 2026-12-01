# SwitchBot Lock Pro reverse-engineering evidence — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence register
- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Secondary claim only:** Reverse to Build search-index text says 4×AA/6 V and approximately 20 kgf·cm. The article itself failed this run with fetch error “Failed to fetch page”; treat both as unverified secondary claims and do not use torque for sizing [S1].
- **Missing from this pass:** component-level internal photo analysis, BLE SoC identification, motor part number, gear count/ratio/backlash, PCB dimensions/layers, capacitor value, current sensing, Hall/encoder, and connector/cable details. FCC exhibit listing labels only BLE test report as accessible here; schematics and block-diagram entries are marked metadata only on the index [S2].
- **Design inference:** A compact retrofit mechanism needs torque multiplication and a mechanical coupling; product-specific implementation is not inferable from FCC grant. Keep candidate gearbox and adapter as TBD.
- **Manual backup:** manual mirror is a lead for product dimensions and low-battery language, but verify correct revision and pages before recording numerical facts [S5].

## 设计师比较

| Evidence item | What can be stated | Confidence / design relevance |
|---|---|---|
| FCC filing | Model W3500000; BLE filing; internal photo/manual exhibit listed | High for filing metadata; no motor data |
| 4×AA, 6 V | Secondary article claim | Low pending manual page verification |
| ~20 kgf·cm | Secondary claim, test method unknown | Do not use for load design |
| Gear ratio, PCB and driver | Not found in examined content | TBD; direct teardown needed |

## 缺失项

- Original FCC internal-photo images not inspected at component level; BLE silicon and PCB outline remain unknown.
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- Secondary page fetch failed, so claims may be incomplete/out of context.

## 建议后续步骤

1. Download and annotate FCC internal-photo PDF; identify only legible markings and distinguish visual identification from confirmed BOM.
2. Obtain the product/manual unit and measure PCB, gear train, current profile and output torque with documented fixture if hardware testing becomes authorized.
3. Compare manual exact SKU/revision; do not reuse article claims as acceptance targets.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
