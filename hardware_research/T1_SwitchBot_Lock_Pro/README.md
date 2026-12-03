# SwitchBot Lock Pro reverse-engineering evidence

**状态：FCC内部图像逐页目视7/7页；外部附件文字标题4/4页已读但像素目视0/4；无实物拆解、尺寸校准、BOM确认或兼容测试。**

## 给设计师的结论

- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Manual mirror text:** W3500000 manual lists 4×AA 1.5 V, external dimensions 120×59×83.9 mm, indoor use and operating range −10 to 45 °C; battery alert below 20% and warns battery depletion can prevent locking/unlocking [S9]. This is a manual mirror; verify the exact FCC-hosted revision for high-assurance decisions.
- **Secondary indexed article claims, not independently verified:** Search index text associated with ReverseToBuild’s Lock Pro FCC-analysis article states 4×AA alkaline / 6 V and a *claimed* torque of 20 kgf·cm. Its explanation invokes an unspecified “high” reduction ratio; it gives no numeric ratio, test setup, load curve, uncertainty, sample count, or measured torque. Treat all as author claims, not measured teardown facts [S10,S14]. The requested `/teardown/` URL still failed direct retrieval; indexed text resolves to the no-`/teardown/` article path. The article itself explicitly describes analysis of FCC filing/specifications/mechanical theory, so it is **FCC analysis, not an article documenting a physical teardown**.
- **FCC文字层逐页标题：** 内照1–3页分别为 EUT uncover view 1–6；第4页 Main board top/RF Chip/Main board rear；第5页 Secondary board 1 top/rear；第6页 Secondary board 2 top/PCB Antenna/rear；第7页 Battery。外照附件4页列 front/rear、left/right、top/bottom、accessory。文字层标题与后续照片观察分开记录；图注本身不是元件识别；见 [FCC exhibit text view](https://fccid.io/ViewExhibitReport.cfm?id=7077761) 和 [external photos text view](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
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
| Numeric ratio, PCB dimensions/layers and driver | Not disclosed/readably identified; internal image review found board form but no calibrated measurement or BOM | TBD; do not infer from captions [S11] |
## 证据边界与缺项

- FCC internal images visually reviewed 7/7 pages; exact BLE silicon, PCB dimensions/layers and BOM remain unknown.
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- Requested page fetch failed; search-index text is secondary and not a substitute for the original. Claims may be incomplete/out of context.

## 下一步

1. Calibrate the existing annotated FCC images where a coplanar ruler can be established; inspect DVT silkscreen/component markings, and distinguish observed marking from confirmed BOM.
2. Obtain the product/manual unit and measure PCB, gear train, current profile and output torque with documented fixture if hardware testing becomes authorized.
3. Compare manual exact SKU/revision; do not reuse article claims as acceptance targets.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。FCC文件中的照片是静态来源图，未经本研究实物测量或比例校准。


## 本轮修正链接与证据等级

- 用户指定的正确链接为 [ReverseToBuild: SwitchBot Lock Pro (FCC Analysis)](https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/)。`fetch_page` 对该URL失败；检索索引返回同题文章的无`/teardown/`路径全文片段，但不可当成已读取原文。片段发布日期显示2025-12-25（页面日期不是访问日期）。
- 片段支持的仅为“作者文字声称”：4×AA alkaline/6 V、claimed 20 kgf·cm、未给数值的高减速比解释，以及variable-width finger adapter/机械传扭和回差解释。没有扭矩测试方法/曲线、实际齿比或适配器尺寸；不作为工程定值。页面免责声明把分析建立在FCC filing、规格和机械理论上，故分类为FCC分析而非实物拆解。SoC“likely Nordic”是猜测，明确排除为器件事实。
- FCC内部图像观察7/7页、仍待核验项见 [FCC人工看图清单](FCC人工看图清单.md)：图像显示板件/电机机构形态，但没有标定PCB尺寸、识别RF芯片、推断层数或证明钥匙断裂因果。


## FCC图片目视结论

已查看内部附件7页渲染图。主板/次板有环绕中心孔的板形；主板背面可读`LOCKPRO_MB_DVT-V02`/`REV:DVT2`丝印；次板图可读`LOCKPRO_KEY_DVT_V02`/`REV:DVT2 20231108`；页4标注“RF Chip”但无可靠料号，页6标注“PCB Antenna”；电机及机构可见。只属静态照片观察：无经标定尺寸/层数/BOM/扭矩/堵转/钥匙路径数据。该形态可能为环绕轴孔布局提供空间线索，同时增加天线、电机脉冲回路和结构固定的布局风险。
