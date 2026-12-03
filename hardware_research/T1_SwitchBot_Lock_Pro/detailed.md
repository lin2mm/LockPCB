# SwitchBot Lock Pro reverse-engineering evidence — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence register
- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Secondary indexed text only:** the user-corrected `/teardown/` URL failed direct fetch. Search returned a full indexed excerpt associated with the same-title article at the path without `/teardown/`. It says 4×AA alkaline/6 V, *claimed* 20 kgf·cm, and gives qualitative high-reduction gearing but no numeric ratio or torque test procedure. These are author claims; not direct page retrieval, not observed teardown findings, and not usable sizing inputs [S10,S14].
- **Indexed article interpretation, not measurement:** author text describes a variable-width Universal Finger Adapter as mechanically transmitting rotation and tolerating backlash; no geometry, backlash range, load or compatibility test is supplied. Its phrase “likely a Nordic” SoC is expressly speculative and is not an identification [S14].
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

- FCC内部照片已目视7/7页；外观板形可描述，但BLE silicon、精确PCB尺寸/层数、BOM仍未知。
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- The requested page itself was not fetched. Search-index content is secondary and may be incomplete/out of context.

## 建议后续步骤

1. Download and annotate FCC internal-photo PDF; identify only legible markings and distinguish visual identification from confirmed BOM.
2. Obtain the product/manual unit and measure PCB, gear train, current profile and output torque with documented fixture if hardware testing becomes authorized.
3. Compare manual exact SKU/revision; do not reuse article claims as acceptance targets.

## 复现/检查

目录 `code/` 内含任务专属图像标尺换算器 `scale_estimate.py` 与单元测试；它只处理人工输入的像素/参考物，不读取图像或识别器件。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## 本轮 FCC exhibit 目录复核（2026-10-16）
- **F:** FCC mirror 的 internal-photo 页面将 exhibit 标为 7 页、2024-07-23 可用；external-photo 为 4 页；W3500000 manual 为 3 页 [S6–S8]。原始页面明确列出 PDF 与 SHA-256 等文件元数据。
- **M:** 此前工具只读取到 exhibit 的网页目录/元数据，没有读取 PDF 中逐页图像，因此未识别 PCB、齿轮、马达/电池连接、器件标记或外观尺寸。不能将“FCC 内部照片存在”表述成“已完成实物拆解分析”。
- **M:** Reverse to Build 原文 URL 读取失败；当前只得到索引片段，4×AA/6V、约20 kgf·cm仍是待核二手说法。用户要求的照片逐张审阅与实际 Lock Pro 传动验证未完成。


## Manual text extracted on 2026-10-16
- **F (manual mirror, medium reliability):** W3500000 mirror states 4 AA dry cells at 1.5 V each, size 120×59×83.9 mm, indoor-only use and operating temperature −10 to 45 °C. Battery warning is triggered below 20% and indicates sound/red light each lock/unlock; manual warns depleted cells can prevent locking/unlocking and advises carrying a physical key [S9]. These are operator/manual claims; do not interpret 20% as cell SOC or the pack as confirmed series wiring without schematic.
- **I:** The on-door mechanical key path and battery-depletion fallback are explicitly part of user guidance; installation removes/replaces the interior cylinder portion and uses an adaptor matched to the metal rod cross-section [S9]. This supports the importance of the manual access path but is not a measured torque/transmission design.
- **M:** The user manual contains no measured stall current, torque curve, gear ratio, motor part number or board outline. FCC internal photos were visually reviewed 7/7 pages; exact electronic/mechanical functions and measurements remain unverified.


## FCC附件文字层标题记录（较早抓取；后续已补图像复核）

已按抓取补救路径重试原始 FCC exhibit 页面，并抓取 FCC 托管附件 `ViewExhibitReport.cfm` 的文字层。文本抓取工具当时只返回标题，故以下表格单独记载文字层。之后已通过渲染页完成内部7/7页目视，观察见后文及看图清单。

|内部照片页|工具提取的图注/文本|可以确认|仍无法确认|
|---:|---|---|---|
|1|EUT uncover view 1、2|两张拆壳视图存在|器件、外形尺寸、拆解顺序|
|2|EUT uncover view 3、4|两张拆壳视图存在|同上|
|3|EUT uncover view 5、6|两张拆壳视图存在|同上|
|4|Main board top view / RF Chip / Main board rear view|主板正反面及 RF Chip 标签在图注中出现|芯片料号、PCB尺寸/层数、器件顶标|
|5|Secondary board 1 top/rear view|次板1正反面图注存在|器件与尺寸|
|6|Secondary board 2 top view / PCB Antenna / rear view|次板2及 PCB antenna 图注存在|天线位置/净空具体尺寸、电路与尺寸|
|7|Battery / blank below|电池图注存在|电芯型号、串并联、保护板、容量|

FCC 页面 exhibit 文档标题有“EXTERNAL EUT PHOTOS”字样，但附件文本主标题为“EUT INTERNAL PHOTOS”；记录为目录/附件标题不一致。文字层与图片观察分开记录；目视观察也不作为元件识别/尺寸测量。外部照片附件另有4页，提取标题为 front/rear、left/right、top/bottom 和 accessory。

**尚未完成的量测清单**：图像逐页目视已完成，但仍需标定同平面参照、记录方向/透视、估尺误差；反查任何可读芯片顶标；板厚/层数仍需文件或实板确认。`code/scale_estimate.py`仅计算人工输入后的比例，不自动识别图像。


## ReverseToBuild link correction and indexed excerpt (2026-12-03 project-clock date; see date caveat)

Requested correct URL: https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/ . Exact fetch, `www` and HTTP retries failed. Search index returned the related article under https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ with its article text; no redirect/canonical metadata was obtained from the requested page. Wayback URL calendar reports no capture for the requested path.

| Statement in indexed article | Evidence classification | What can be carried forward | What remains absent |
|---|---|---|---|
| Four AA alkaline cells / 6 V rail | Secondary author claim, indexed text | Record as claim only; compare separately against Lock Pro manual text for 4 AA cells | Actual battery wiring/configuration and measured loaded voltage from article |
| Torque “claimed 20 kgf·cm” | Explicit product/author claim; test method absent | Preserve the word “claimed”; do not size motor/gear | Min/max/typical, test fixture, voltage/SOC, duration, uncertainty, repeat count |
| High reduction ratio | Qualitative author explanation | Mechanically plausible hypothesis only | Numeric ratio, gear stages, output speed/torque curve |
| Variable-width Universal Finger Adapter transmits mechanically and accepts backlash | Secondary design interpretation | Idea for concept comparison, not a confirmed geometry | CAD, tolerance, measured backlash, materials, retention/load tests |
| Onboard SoC “likely Nordic” | Author speculation | None; do not use for sourcing/BOM | FCC top-mark/image inspection and primary identification |

The article labels itself an FCC filing analysis and its disclaimer says the analysis uses FCC filings, technical specifications and mechanical theory; it is not evidence of a physical teardown. Links to FCC exhibits: [internal photo text layer 7077761](https://fccid.io/ViewExhibitReport.cfm?id=7077761) and [external photo text layer 7077763](https://fccid.io/ViewExhibitReport.cfm?id=7077763). Pixel review is 7/7 internal pages and 0/4 external pages; no calibrated dimension measurements.


## 本轮后续工作区图像逐页复核（7/7）

在读取渲染图后，修正此前“工具无法提供像素/0页视觉审阅”的状态：内部照片现已逐页目视。结论仅限图上可见形状：第1页显示外壳、内部橙色件与电池座；第2–3页展示打开后的电机/机械构件、线束和壳体件；第4页主板呈环形开孔板并带窄小器件附板/延伸区，图注框标“RF Chip”但芯片顶标不可确认；背面可读`LOCKPRO_MB_DVT-V02`、`REV:DVT2`与日期样式`2023-11-08`。第5页显示带中心开口板件、边缘窄长副板和多根连接线；第6页板件标注“PCB Antenna”，丝印可读`LOCKPRO_KEY_DVT_V02`、`REV:DVT2 20231108`；第7页显示单节AA外形电池及尺。逐页限制、未确认项目见 [FCC人工看图清单](FCC人工看图清单.md)。

以上不是尺寸测量：图有刻度尺，但未做像素/透视校准，PCB毫米尺寸、层数、器件料号、RF指标仍待核验；看见DVT2丝印仅是照片标签，不等同量产型号确认。照片不证明钥匙断裂/卡死因果，也不证明当前设计适配或更小。像素观察对PCB小型化仅提供异形板/开孔布局的定性线索；对钥匙风险仅显示电机和机构存在，须通过堵转/断电人工操作实测。来源：[FCC附件7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)。
