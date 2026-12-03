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


## 本轮 FCC exhibit 目录复核（2026-10-16）
- **F:** FCC mirror 的 internal-photo 页面将 exhibit 标为 7 页、2024-07-23 可用；external-photo 为 4 页；W3500000 manual 为 3 页 [S6–S8]。原始页面明确列出 PDF 与 SHA-256 等文件元数据。
- **M:** 本环境只读取到 exhibit 的网页目录/元数据，没有读取 PDF 中逐页图像，因此未识别 PCB、齿轮、马达/电池连接、器件标记或外观尺寸。不能将“FCC 内部照片存在”表述成“已完成实物拆解分析”。
- **M:** Reverse to Build 原文 URL 读取失败；当前只得到索引片段，4×AA/6V、约20 kgf·cm仍是待核二手说法。用户要求的照片逐张审阅与实际 Lock Pro 传动验证未完成。


## Manual text extracted on 2026-10-16
- **F (manual mirror, medium reliability):** W3500000 mirror states 4 AA dry cells at 1.5 V each, size 120×59×83.9 mm, indoor-only use and operating temperature −10 to 45 °C. Battery warning is triggered below 20% and indicates sound/red light each lock/unlock; manual warns depleted cells can prevent locking/unlocking and advises carrying a physical key [S9]. These are operator/manual claims; do not interpret 20% as cell SOC or the pack as confirmed series wiring without schematic.
- **I:** The on-door mechanical key path and battery-depletion fallback are explicitly part of user guidance; installation removes/replaces the interior cylinder portion and uses an adaptor matched to the metal rod cross-section [S9]. This supports the importance of the manual access path but is not a measured torque/transmission design.
- **M:** The user manual contains no measured stall current, torque curve, gear ratio, motor part number or board outline. FCC internal photo contents remain unexamined.


## FCC附件文字层逐页核对（本次访问）

已按抓取补救路径重试原始 FCC exhibit 页面，并抓取 FCC 托管附件 `ViewExhibitReport.cfm` 的文字层。附件原图像素仍无法通过该文本工具读取，故以下是**逐页标题记录，不是照片目视分析**。

|内部照片页|工具提取的图注/文本|可以确认|仍无法确认|
|---:|---|---|---|
|1|EUT uncover view 1、2|两张拆壳视图存在|器件、外形尺寸、拆解顺序|
|2|EUT uncover view 3、4|两张拆壳视图存在|同上|
|3|EUT uncover view 5、6|两张拆壳视图存在|同上|
|4|Main board top view / RF Chip / Main board rear view|主板正反面及 RF Chip 标签在图注中出现|芯片料号、PCB尺寸/层数、器件顶标|
|5|Secondary board 1 top/rear view|次板1正反面图注存在|器件与尺寸|
|6|Secondary board 2 top view / PCB Antenna / rear view|次板2及 PCB antenna 图注存在|天线位置/净空具体尺寸、电路与尺寸|
|7|Battery / blank below|电池图注存在|电芯型号、串并联、保护板、容量|

FCC 页面 exhibit 文档标题有“EXTERNAL EUT PHOTOS”字样，但附件文本主标题为“EUT INTERNAL PHOTOS”；记录为目录/附件标题不一致。没有把网页缩略图或图注当成照片内可见元件。外部照片附件另有4页，提取标题为 front/rear、left/right、top/bottom 和 accessory。

**人工操作清单（未执行）**：下载原始 PDF；按页原尺寸打开并保存截图；每张照片记录方向/遮挡；用同平面已知尺寸标尺或可靠元件封装尺寸校准像素/mm；若无比例物则尺寸留“未估”；将可读芯片顶标另行反查原厂数据手册；记录 PCB 最大轮廓、厚度、层数（层数仅从原文件/板边/实物确认，不凭照片猜）；对每项写图号、参考尺寸、像素长度、估尺误差及F/I/M。任务专属 `code/scale_estimate.py` 仅计算已知参考物下的照片比例估尺和误差，输入仍需人工量像素。
