# LockPCB — 跨模型交接总览

**用途：** 将用户多轮对话、仓库/分支状态、已有索引树、新增 Sciener/昂瑞微资料，以及明确的下一步交给另一位模型/工程师。此文件是交接摘要，不替代各个证据文件或原始 CAD/PDF。

**用户指定项目日期：** 2026-12-03（不是来源访问时间）。Arena会话日期为2026-10-16；本轮 `date -u` 运行返回 2026-12-03 06:21:10 UTC，时钟冲突无法调和。`hardware_research/ACCESS_DATE_AUDIT.md`逐条列出历史记录；sources.csv的`accessed_utc`及failed_links.csv的`attempted_utc`中无法核验的日期均标“访问日期未核”，原值分别保存在`previously_recorded_accessed_utc` / `previously_recorded_attempted_utc`，并写明冲突原因。未把网页发布日期当访问日，也未批量伪造/覆盖历史来源时间。
**仓库：** `lin2mm/LockPCB`
**当前工作分支：** `arena/3b84c22f-lockpcb`（不要改名或切换）

## 1. 先读这些索引和交接入口

- [根目录索引树](INDEX_TREE.md)：仓库文件/专题导航。
- [硬件调研索引树](hardware_research/INDEX_TREE.md)：T1–T17 状态与研究包链接。
- [当前跨模型交接](CROSS_MODEL_HANDOFF.md)：本文件。
- [原 Session Handoff](SESSION_HANDOFF.md)：原项目连续性注意事项。
- [项目状态](PROJECT_STATE.md)：PCB 与机械现状。
- [Sciener/昂瑞微 T12 研究包](hardware_research/T12_Sciener_OnMicro_reference/README.md)。
- [用户提供的赛脑主板技术手册 PDF](https://drive.google.com/file/d/1zH--lBVYl9QrjViGLL6x3ztrg9ALT6Iq/view?usp=drivesdk)（Google Drive 权限受用户分享设置控制）。
- [GitHub session branch tree](https://github.com/lin2mm/LockPCB/tree/arena/3b84c22f-lockpcb)。

## 2. 分支、GitHub 与工作区状态（本轮已对齐）

本轮先 `git fetch origin`，发现本地checkout为 `52bd23f1a57e35f30c84520347ed3915241bab5a`，远端固定分支为 `155056554fc45dc16da084128a361efb416107e3`。先把此前本地状态打包到 `/tmp/lockpcb-pre-align-20261203.tgz` 并stash保护，再仅执行 `git merge --ff-only origin/arena/3b84c22f-lockpcb` 快进对齐至1550565，随后成功恢复stash，工作区在开始本轮编辑时干净。未使用reset或force-push。

本轮编辑开始时HEAD为 `155056554fc45dc16da084128a361efb416107e3`，工作区干净。所有变更仅针对固定分支 `arena/3b84c22f-lockpcb`。本轮已重生成 `hardware_research/DELIVERY_VERBATIM_EXTRACTS.md`，核对126条来源和23条失败链接日期审计记录、T10来源ID唯一性；全部T1–T17代码目录69项单元测试通过，`git diff --check`通过。仓库CI定义为KiCad 8 ERC/DRC与结构/意图检查；当前环境没有`kicad-cli`，未能本地执行，但推送后GitHub Actions run `47050683276` 已在提交`4826d5e`上成功通过全部步骤。Actions仅提示Node.js 20弃用警告，不影响本次CI通过。此次交付仅在固定分支正常提交/推送；禁止force-push。

## 3. 产品与项目目标（历轮对话约束汇总）

- 目标是安装在现有旋钮内侧/上方的紧凑 BLE retrofit smart lock，用电机驱动既有旋钮或机械锁路径，并保留原有机械钥匙；免打孔、免新增布线。
- 重点问题：锁体/门扇导致的卡死、低温和低电量下电机无法完成动作、钥匙手动受力和损坏风险、极小 PCB 面积。
- PCB 外形线索为约 14 × 50 mm、厚 1.20 mm；两端约 Ø3.10 mm 孔/环参考。来源、坐标/单位风险、图形与实际制造特征区别见 `docs/MECHANICAL_SOURCE_BASELINE.md`。不得把图形孔位当成已批准钻孔/焊盘。
- 当前工程的板框/功能区属于工程基础状态；板上没有已完成的真实器件 footprint、焊盘、实际网络、铜区或走线；原理图是文本架构/信号意图，不是电气连接完整的原理图。
- 当前设备电机约 300 mA 运行、2 A 堵转，以及 1S 18650 3.0–4.2 V，均为用户/工程师提供的待核验线索，没有测试条件或本品实测记录。不得作成品规格。
- 以前有建议用 DRV8213 一类集成电流检测/限流的驱动器。其 4 A headline 不等于持续 4 A；来源指出 DRV8213 的 4 A peak 仅持续约 4.2 μs。持续/重复脉冲、RMS、电热、铜面积和散热需按具体数据手册与真实负载核验。
- 不刷固件、不采购、不制造、不做真实硬件测试；不声称安全、fit、量产或 fabrication readiness。保留原始 CAD/备份；未知项写 TBD。

## 4. 最新变体要求：优先于早期文档中的“第二系列延期”措辞

用户最新明确：**18500 与 18650 两个产品系列都已确认存在，目标是 PCB 尽量共用。** 这覆盖旧文件中“第二个不同尺寸系列尚未确认/延期”的描述，但不意味着它们的外壳、电池仓、电池接点、装配或电气规格兼容。

- 当前 V1 工作基线仍是用户之前明确指示的 1S 18650 形状方向；精确型号、化学体系、受保护电芯包络和保护电路 TBD。
- 用户给出的 3.0–4.2 V 只针对其 18650 输入线索，未核对 MPN/化学体系；不能直接赋给 18500。
- 两个系列共板是目标，不是已证明实现。可以共用逻辑/电机/无线电路的前提是两系列 exact cell 的电压、瞬态供电、DCIR/温度、保护限值和外设需求通过分析；电池托架/接点/外壳仍可做变体。
- 旧文档中“未来第二系列的几何尚未提供”仍适用于**尺寸/工程输入缺失**，但不再适用于“产品系列是否存在”。后续模型应保留这个区分。

## 5. 本轮 Drive + Sciener + 昂瑞微新增研究

用户指出 Google Drive 文件 `赛脑主板技术手册202304-PCB.pdf`，Sciener 官方网站，并要求主芯片以昂瑞微为优先。Drive 文件已通过已连接的 Google Drive connector 找到并成功抽取文本：24,360,255 字节。文件标识为 Hangzhou Sciener Intelligent Control Technology Co., Ltd.《智能锁主板技术手册》，目录/抽取内容包括不同 BLE 模块、酒店/公寓锁主板、NB-IoT 板、接口与板尺寸图，出现 SN-9134、SN-9243、SN-9149、SN-9161、SN-9274 等型号。

证据边界：该手册是多款产品的合集，OCR/抽取可能混合邻近列/型号。每条电压、电流、温度、尺寸数字须回 PDF 原页人工核对后再绑定到型号；本轮没有确认某一块 Sciener PCB 的元件 BOM、BLE 芯片、马达驱动、层数或测试条件。

Sciener 官方目录公开列出 BLE module SN-9243 尺寸 24.5 × 29 mm 等产品外形信息。此尺寸不等于本项目板可直接采用；全系列包含锁板、模块、门禁、指纹/酒店板，不能把功能或参数跨型号移植。

OnMicro（昂瑞微）官方网页包括：
- OM6621F：BLE 5.1；产品页给出 1.8–3.6 V 与 QFN20 3×3 mm / QFN32 4×4 mm 封装选项；资源、封装须选确切 suffix。
- OM6621P：资源较高、封装较大且电源规格依 suffix 不同；官方指纹锁方案页将该家族与指纹算法应用联系起来。
- OM6626：官方列 1.71–3.6 V、LGA28 3×3 mm 或 QFN32 4×4 mm 的产品信息；确切订货型号仍需核对。
- OnMicro 官方智能锁应用文章提到与赛脑等公司/方案商的方案合作或认可。这是供应链/生态的线索，**不证明目标 Sciener SN 型号已使用昂瑞微，更不证明使用 OM6621PW**。

选型警示：若项目最终采用满充 4.2 V 的 1S 锂离子电芯，以上所列最高 3.6 V 的 BLE SoC 变体不能未经稳压分析直接接电芯。优先确定 exact cell 与 SoC suffix，再做低静态功耗 regulator、发射瞬态、启动、ADC量测、电机噪声与 RF layout 预算。

相关资料包：`hardware_research/T12_Sciener_OnMicro_reference/`；T12 sources CSV 列有具体链接、来源类型与限制。

## 6. T1–T17 当前量化研究进度（非最终完成）

- **T1:** FCC text titles internally 7/7 and externally 4/4; image pixel review 0/11, physical teardown 0, calibrated dimensions 0. Correct ReverseToBuild link direct fetch failed; indexed secondary article passage preserved as author claims. Article is FCC analysis, not physical teardown. 20 kgf·cm remains claimed, without method; no numeric gear ratio.
- **T2:** sample-window V/I/motion classifier is code-reviewed by tests; 0 project traces and 0 validated thresholds.
- **T3:** 21 competitor matrix entries, physical teardown 0. ProBots exact URL and ordered fallback attempts are recorded.
- **T4:** 5 exploratory anecdote fragments vs minimum 100; gap 95; no representative prevalence or failure-rate inference. Metrics/conditions/failure/source/reliability table retained.
- **T5:** 3 external current/time reference cases, LockPCB measured waveforms 0.
- **T6:** detection options compared; 10-sample timing calculator yields 9–10ms at 1kHz or 180–200ms at 50Hz; no matched sensor/load false-positive study.
- **T7:** 8 driver candidate/variant entries; DRV8213 EVM guide 4A peak for ~4.2µs; DRV8214 4A peak/2A RMS; DRV8234 4.5V VM minimum does not overlap direct 1S 3.0–4.2V input. Thermal/actual waveform tests 0.
- **T8:** user-reported board envelope 14×50mm gives 700mm² gross; hypothetical 0.5mm edge inset gives 637mm², not a fitted design. Competitor calibrated PCB dimensions 0.
- **T9:** Yale external source records exist, but teardown/torque/key force measures 0; evidence gate shows only 1/7 fields present.
- **T10:** third-party catalog lead exists; confirmed geometry and fit tests 0. GlobalLockSummary reuse requires CC BY 4.0 attribution.
- **T11:** two cell series confirmed as requirements; exact selected MPNs 0. NCR18500A 3.88A max entry lacks duration/continuous definition; candidate 2.75V protector threshold is unverified. 220µF at 2A with 0.5V allowed droop yields ideal 55µs.
- **T12:** 3 OnMicro family pages and Sciener product-directory transcription; confirmed Sciener board-to-SoC BOM links 0. Catalog URL corrected to `https://sciener.com/productionCenter/hardwareProducts`.
- **T13:** 3 regulator candidates, load/efficiency/thermal tests 0.
- **T14:** 10 gates listed (5 P0, 3 P1, 2 P2); completed 0/10.
- **T15:** 4 measurement channels planned; captured project waveforms 0.
- **T16:** 7 recommendations/gates; closed 0/7.
- **T17:** 21 ledger entries; FCC captions 11/11 pages text-read, visual review 0/11, teardown 0, comparable measured data sets 0.

Overall **0/17 tasks fully closed** to evidence plus validation requirements. Detailed numeric criteria are in `hardware_research/INDEX_TREE.md`. Date provenance is in `hardware_research/ACCESS_DATE_AUDIT.md`.

## 7. 用户明确的交付、证据和执行要求

- 每个 T1–T17 任务目录含 README、detailed、sources.csv、failed_links.csv、figures/、任务专属 code/，并持续更新索引。
- 结论区分原文事实、推断、缺失；链接具体页面。工程师输入的约300 mA运行/2 A堵转、PCB尺寸、电池范围等统一标“待核验”。
- 测试/评论/案例比较列指标、min/max/typical、测试条件、观察故障/关联、来源与可靠度；没有原文数据的字段明确“未披露/未测”，不补造。
- 抓取失败依序记录重试与替代；不得虚构失败。ProBots准确目标URL已由用户提供，并在本轮按HTTPS/变体、metadata可用性、Wayback、检索缓存、转载及视频字幕顺序重试；正文/元数据不可用，完整记录在T3/T9 failed_links.csv。
- 完成度表含具体数字、目标差距；未完成项按P0/P1/P2列最小设备和步骤。
- 18500/18650均存在且目标尽量共板；V1仍为1S 18650方向，精确型号未定。18500独立核验电气/机械参数。
- 最小PCB、保护、钥匙手动路径、适配器失效安全是核心风险；不得承诺普遍兼容。

## 8. 仍未完成的优先级（继续在固定分支）

1. 对FCC原始PDF执行人工图像审阅并按清单记录11页；本轮仅读标题，视觉审阅0/11。
2. T4按预注册抽样规则补到至少100条去重评论（当前5/100，缺95）；保留指标、范围、条件、故障及来源可靠度，不推算代表性故障率。
3. T7用确切马达波形和所选PCB布局做驱动器SOA/热/重复脉冲验证（当前0组）。
4. T11确定18500/18650 exact MPN、保护IC阈值/延迟/公差/温度曲线及结构包络，再做两系列的低温、低SOC和共板验证（已批准料号0）。
5. T12回到Drive PDF原页人工核对型号参数并取得指定板BOM/清晰顶标照片；Sciener→OnMicro确切BOM关系仍为0。
6. 本轮桌面核对、69项代码测试、日期/ID/CSV审计及`git diff --check`已完成；GitHub Actions KiCad 8 ERC/DRC与结构/意图检查在提交`4826d5e`通过（run `47050683276`）。

## 9. 再次明确的免责声明

这份交接是桌面整理和工程建议，不是实物测试报告、器件批准、BOM、制造文件、FIT 报告、认证/安全结论或量产计划。任何未验证尺寸、型号和数据仍为 TBD。
