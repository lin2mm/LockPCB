# SwitchBot Lock Pro reverse-engineering evidence

**状态：桌面证据更新；FCC附件文字层内部7/7页、外部4/4页标题已读，图像像素人工审阅0/11页；无实物拆解、尺寸校准或兼容测试。**

## 给设计师的结论

- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Manual mirror text:** W3500000 manual lists 4×AA 1.5 V, external dimensions 120×59×83.9 mm, indoor use and operating range −10 to 45 °C; battery alert below 20% and warns battery depletion can prevent locking/unlocking [S9]. This is a manual mirror; verify the exact FCC-hosted revision for high-assurance decisions.
- **Secondary indexed article claims, not independently verified:** Search index text associated with ReverseToBuild’s Lock Pro FCC-analysis article states 4×AA alkaline / 6 V and a *claimed* torque of 20 kgf·cm. Its explanation invokes an unspecified “high” reduction ratio; it gives no numeric ratio, test setup, load curve, uncertainty, sample count, or measured torque. Treat all as author claims, not measured teardown facts [S10,S14]. The requested `/teardown/` URL still failed direct retrieval; indexed text resolves to the no-`/teardown/` article path. The article itself explicitly describes analysis of FCC filing/specifications/mechanical theory, so it is **FCC analysis, not an article documenting a physical teardown**.
- **FCC文字层逐页标题：** 内照1–3页分别为 EUT uncover view 1–6；第4页 Main board top/RF Chip/Main board rear；第5页 Secondary board 1 top/rear；第6页 Secondary board 2 top/PCB Antenna/rear；第7页 Battery。外照附件4页列 front/rear、left/right、top/bottom、accessory。工具没有读取照片像素，因此这些只是图注，不是已识别的实物元件；见 [FCC exhibit text view](https://fccid.io/ViewExhibitReport.cfm?id=7077761) 和 [external photos text view](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
- **Secondary article interpretation:** the indexed article describes a variable-width “Universal Finger Adapter” as mechanically engaging rather than relying only on friction and accommodating backlash/misalignment. This is author explanation/inference, not a measured geometry, force, backlash value, or validated fit result [S10,S14]. The article says the RF SoC is “likely Nordic”; this is explicitly speculation and is not a component identification [S14].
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
| Numeric ratio, PCB and driver | Numeric gear ratio/board electrical implementation not disclosed by text layer; no visual review | TBD; do not infer from FCC captions [S11] |
## 证据边界与缺项

- Original FCC internal-photo images not inspected at component level; BLE silicon and PCB outline remain unknown.
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- Requested page fetch failed; search-index text is secondary and not a substitute for the original. Claims may be incomplete/out of context.

## 下一步

1. Download and annotate FCC internal-photo PDF; identify only legible markings and distinguish visual identification from confirmed BOM.
2. Obtain the product/manual unit and measure PCB, gear train, current profile and output torque with documented fixture if hardware testing becomes authorized.
3. Compare manual exact SKU/revision; do not reuse article claims as acceptance targets.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。


## 本轮修正链接与证据等级

- 用户指定的正确链接为 [ReverseToBuild: SwitchBot Lock Pro (FCC Analysis)](https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/)。`fetch_page` 对该URL失败；检索索引返回同题文章的无`/teardown/`路径全文片段，但不可当成已读取原文。片段发布日期显示2025-12-25（页面日期不是访问日期）。
- 片段支持的仅为“作者文字声称”：4×AA alkaline/6 V、claimed 20 kgf·cm、未给数值的高减速比解释，以及variable-width finger adapter/机械传扭和回差解释。没有扭矩测试方法/曲线、实际齿比或适配器尺寸；不作为工程定值。页面免责声明把分析建立在FCC filing、规格和机械理论上，故分类为FCC分析而非实物拆解。SoC“likely Nordic”是猜测，明确排除为器件事实。
- FCC文字层页标题清单与待人工操作逐页表见 [FCC人工看图清单](FCC人工看图清单.md)。
