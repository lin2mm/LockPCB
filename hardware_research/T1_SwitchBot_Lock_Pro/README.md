# SwitchBot Lock Pro reverse-engineering evidence

**状态：首轮证据包；本轮核到手册文字与 FCC exhibit 元数据，FCC 照片逐页/器件级分析、实物测试和兼容验证未完成。**

## 给设计师的结论

- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Manual mirror text:** W3500000 manual lists 4×AA 1.5 V, external dimensions 120×59×83.9 mm, indoor use and operating range −10 to 45 °C; battery alert below 20% and warns battery depletion can prevent locking/unlocking [S9]. This is a manual mirror; verify the exact FCC-hosted revision for high-assurance decisions.
- **Secondary claim only:** Reverse to Build search-index text says 4×AA/6 V and approximately 20 kgf·cm. Direct article fetch failed; 20 kgf·cm is unverified and has no disclosed test method, so do not use it for sizing [S1,S10].
- **FCC文字层逐页标题：** 内照1–3页分别为 EUT uncover view 1–6；第4页 Main board top/RF Chip/Main board rear；第5页 Secondary board 1 top/rear；第6页 Secondary board 2 top/PCB Antenna/rear；第7页 Battery。外照附件4页列 front/rear、left/right、top/bottom、accessory。工具没有读取照片像素，因此这些只是图注，不是已识别的实物元件；见 [FCC exhibit text view](https://fccid.io/ViewExhibitReport.cfm?id=7077761) 和 [external photos text view](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
- **Missing from this pass:** component-level internal photo analysis, BLE SoC identification, motor part number, gear count/ratio/backlash, PCB dimensions/layers, capacitor value, current sensing, Hall/encoder, and connector/cable details. FCC image pages have not been visually inspected. FCC exhibit index lists BLE test report and metadata-only schematic/block-diagram entries [S2].
- **Design inference:** A compact retrofit mechanism needs torque multiplication and a mechanical coupling; product-specific implementation is not inferable from FCC grant. Keep candidate gearbox and adapter as TBD.
- **Manual backup:** manual mirror is a lead for product dimensions and low-battery language, but verify correct revision and pages before recording numerical facts [S5].

## 对比表

| Evidence item | What can be stated | Confidence / design relevance |
|---|---|---|
| FCC filing | Model W3500000; BLE filing; internal photo/manual exhibit listed | High for filing metadata; no motor data |
| 4×AA × 1.5 V | Manual mirror states 4 AA; at nominal label total is 6 V, series wiring not independently traced | Medium; cross-check FCC-hosted manual revision [S9] |
| <20% low-battery warning | Manual mirror text, red light/sound on each lock/unlock | Medium; product UI threshold, not cell cutoff [S9] |
| 120×59×83.9 mm; −10 to 45 °C | Manual mirror specifications | Medium; external envelope not PCB dimension [S9] |
| ~20 kgf·cm | Secondary commentary, test method/sample unknown | Low; not load-design evidence [S10] |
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
