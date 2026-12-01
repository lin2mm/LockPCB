# SwitchBot Lock Pro reverse-engineering evidence

**状态：桌面研究/证据整理完成（本轮）；实物测试和兼容验证未完成。**

## 给设计师的结论

- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Secondary claim only:** Reverse to Build search-index text says 4×AA/6 V and approximately 20 kgf·cm. The article itself failed this run with fetch error “Failed to fetch page”; treat both as unverified secondary claims and do not use torque for sizing [S1].
- **Missing from this pass:** component-level internal photo analysis, BLE SoC identification, motor part number, gear count/ratio/backlash, PCB dimensions/layers, capacitor value, current sensing, Hall/encoder, and connector/cable details. FCC exhibit listing labels only BLE test report as accessible here; schematics and block-diagram entries are marked metadata only on the index [S2].
- **Design inference:** A compact retrofit mechanism needs torque multiplication and a mechanical coupling; product-specific implementation is not inferable from FCC grant. Keep candidate gearbox and adapter as TBD.
- **Manual backup:** manual mirror is a lead for product dimensions and low-battery language, but verify correct revision and pages before recording numerical facts [S5].

## 对比表

| Evidence item | What can be stated | Confidence / design relevance |
|---|---|---|
| FCC filing | Model W3500000; BLE filing; internal photo/manual exhibit listed | High for filing metadata; no motor data |
| 4×AA, 6 V | Secondary article claim | Low pending manual page verification |
| ~20 kgf·cm | Secondary claim, test method unknown | Do not use for load design |
| Gear ratio, PCB and driver | Not found in examined content | TBD; direct teardown needed |
## 证据边界与缺项

- Original FCC internal-photo images not inspected at component level; BLE silicon and PCB outline remain unknown.
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- Secondary page fetch failed, so claims may be incomplete/out of context.

## 下一步

1. Download and annotate FCC internal-photo PDF; identify only legible markings and distinguish visual identification from confirmed BOM.
2. Obtain the product/manual unit and measure PCB, gear train, current profile and output torque with documented fixture if hardware testing becomes authorized.
3. Compare manual exact SKU/revision; do not reuse article claims as acceptance targets.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
