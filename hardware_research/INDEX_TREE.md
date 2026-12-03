# Hardware Research Index Tree — T1–T17

**Status (desktop research only):** All T1–T17 folders exist; no task is fully closed to the user's evidence + validation standard (**0/17 fully closed**). This pass expanded T1/T3/T7/T11/T17 evidence logs and task-specific calculations; no LockPCB hardware, fit, battery, thermal, firmware or production validation was performed. Counted sources/rows are not closure. The ProBots target URL has been retried; status/results are in T3/T9 `failed_links.csv`. See [`../CROSS_MODEL_HANDOFF.md`](../CROSS_MODEL_HANDOFF.md) for date and branch provenance.

## Root question

- [T0 根问题与证据链：钥匙卡死/折断和PCB空间约束](./T0_根问题与证据链.md) — 归纳已知事实/推断/缺失、可能对策、风险和验证门；产品级根因尚未确认。

## Task tree and current status

- [Verbatim delivery extracts: index, all task README conclusions/gaps, T7/T11 tables, failed-link logs](./DELIVERY_VERBATIM_EXTRACTS.md)
- [Source and failed-link date audit (149 rows)](./ACCESS_DATE_AUDIT.md)

| Order | Topic | Status | Deliverable links |
|---|---|---|---|
| T1 | SwitchBot Lock Pro reverse-engineering evidence | FCC内部图像目视7/7；外部文字标题4/4、像素0/4；ReverseToBuild正确链接抓取失败，旧路径索引文本仅为二手 | [README](./T1_SwitchBot_Lock_Pro/README.md) · [详细证据](./T1_SwitchBot_Lock_Pro/detailed.md) · [sources](./T1_SwitchBot_Lock_Pro/sources.csv) · [failed links](./T1_SwitchBot_Lock_Pro/failed_links.csv) · [人工看图清单](./T1_SwitchBot_Lock_Pro/FCC人工看图清单.md) · [figures/code](./T1_SwitchBot_Lock_Pro/figures/) / [code](./T1_SwitchBot_Lock_Pro/code/) |
| T2 | Jam and low-battery diagnosis | 任务专属同步V/I/运动窗口分类器已实现；实测阈值0组 | [README](./T2_卡住与低电量判别/README.md) · [详细证据](./T2_卡住与低电量判别/detailed.md) · [sources](./T2_卡住与低电量判别/sources.csv) · [failed links](./T2_卡住与低电量判别/failed_links.csv) · [figures/code](./T2_卡住与低电量判别/figures/) / [code](./T2_卡住与低电量判别/code/) |
| T3 | Competitor teardown and FCC records | 22项矩阵；实拆0款；ReverseToBuild为FCC分析，不计实拆 | [README](./T3_竞品拆解与FCC/README.md) · [详细证据](./T3_竞品拆解与FCC/detailed.md) · [sources](./T3_竞品拆解与FCC/sources.csv) · [failed links](./T3_竞品拆解与FCC/failed_links.csv) · [figures/code](./T3_竞品拆解与FCC/figures/) / [code](./T3_竞品拆解与FCC/code/) |
| T4 | User reports and complaint evidence | 5条探索样本/100；缺95 | [README](./T4_投诉与评论/README.md) · [详细证据](./T4_投诉与评论/detailed.md) · [sources](./T4_投诉与评论/sources.csv) · [failed links](./T4_投诉与评论/failed_links.csv) · [figures/code](./T4_投诉与评论/figures/) / [code](./T4_投诉与评论/code/) |
| T5 | Stall current, cell sag and energy calculations | 3个外部案例；非本品实测 | [README](./T5_堵转与电流数据/README.md) · [详细证据](./T5_堵转与电流数据/detailed.md) · [sources](./T5_堵转与电流数据/sources.csv) · [failed links](./T5_堵转与电流数据/failed_links.csv) · [figures/code](./T5_堵转与电流数据/figures/) / [code](./T5_堵转与电流数据/code/) · [calc](./T5_堵转与电流数据/calc/) |
| T6 | Stall detection architecture comparison | 架构对照+采样窗口时延计算已实现；匹配实测0组 | [README](./T6_堵转检测方案比较/README.md) · [详细证据](./T6_堵转检测方案比较/detailed.md) · [sources](./T6_堵转检测方案比较/sources.csv) · [failed links](./T6_堵转检测方案比较/failed_links.csv) · [figures/code](./T6_堵转检测方案比较/figures/) / [code](./T6_堵转检测方案比较/code/) |
| T7 | Soft start and current limiting | 8项驱动候选规格初筛；DRV8213 4A/4.2µs，DRV8214/8234边界已补；无热验证 | [README](./T7_软启动与限流方案/README.md) · [详细证据](./T7_软启动与限流方案/detailed.md) · [sources](./T7_软启动与限流方案/sources.csv) · [failed links](./T7_软启动与限流方案/failed_links.csv) · [figures/code](./T7_软启动与限流方案/figures/) / [code](./T7_软启动与限流方案/code/) |
| T8 | Small smart-lock PCB comparison | 明确输入包络面积/边缘假设审计已实现；竞品标定尺寸0项 | [README](./T8_最小智能锁PCB比较/README.md) · [详细证据](./T8_最小智能锁PCB比较/detailed.md) · [sources](./T8_最小智能锁PCB比较/sources.csv) · [failed links](./T8_最小智能锁PCB比较/failed_links.csv) · [figures/code](./T8_最小智能锁PCB比较/figures/) / [code](./T8_最小智能锁PCB比较/code/) |
| T9 | Yale retrofit mechanical behavior | 原厂外形资料+证据字段审计；机制/钥匙/扭矩字段缺6/7 | [README](./T9_Yale机械结构/README.md) · [详细证据](./T9_Yale机械结构/detailed.md) · [sources](./T9_Yale机械结构/sources.csv) · [failed links](./T9_Yale机械结构/failed_links.csv) · [figures/code](./T9_Yale机械结构/figures/) / [code](./T9_Yale机械结构/code/) |
| T10 | Universal clamping finger adapter concept | CC BY catalog线索+夹紧力/力矩场景计算；实测几何0项 | [README](./T10_万向拨指夹紧适配器/README.md) · [详细证据](./T10_万向拨指夹紧适配器/detailed.md) · [sources](./T10_万向拨指夹紧适配器/sources.csv) · [failed links](./T10_万向拨指夹紧适配器/failed_links.csv) · [figures/code](./T10_万向拨指夹紧适配器/figures/) / [code](./T10_万向拨指夹紧适配器/code/) |
| T11 | 18500 and 18650 shared-PCB power architecture | 候选电芯与内阻/电容灵敏度计算已补；exact MPN、保护与共板未验证 | [README](./T11_18500_18650共板电源/README.md) · [详细证据](./T11_18500_18650共板电源/detailed.md) · [sources](./T11_18500_18650共板电源/sources.csv) · [failed links](./T11_18500_18650共板电源/failed_links.csv) · [figures/code](./T11_18500_18650共板电源/figures/) / [code](./T11_18500_18650共板电源/code/) |
| T12 | Sciener PCBA catalog and OnMicro BLE SoC reference | 3个OnMicro家族页/1本Sciener手册OCR/官网目录文本转录；目标板BOM对应0项 | [README](./T12_Sciener_OnMicro_reference/README.md) · [详细证据](./T12_Sciener_OnMicro_reference/detailed.md) · [sources](./T12_Sciener_OnMicro_reference/sources.csv) · [failed links](./T12_Sciener_OnMicro_reference/failed_links.csv) · [figures/code](./T12_Sciener_OnMicro_reference/figures/) / [code](./T12_Sciener_OnMicro_reference/code/) |
| T13 | 分域稳压/电源树 | 3款稳压候选规格及能耗计算；负载/热测量0项 | [README](./T13_分域稳压/README.md) · [详细](./T13_分域稳压/detailed.md) · [sources](./T13_分域稳压/sources.csv) · [failed](./T13_分域稳压/failed_links.csv) · [figures](./T13_分域稳压/figures/) · [code](./T13_分域稳压/code/) |
| T14 | P0/P1/P2待验证项 | 10项门槛（5 P0/3 P1/2 P2）；完成0/10 | [README](./T14_待验证项/README.md) · [详细](./T14_待验证项/detailed.md) · [sources](./T14_待验证项/sources.csv) · [failed](./T14_待验证项/failed_links.csv) · [figures](./T14_待验证项/figures/) · [code](./T14_待验证项/code/) |
| T15 | 示波器测试方案 | 4个主测量通道；实测波形0组 | [README](./T15_示波器验证方案/README.md) · [详细](./T15_示波器验证方案/detailed.md) · [sources](./T15_示波器验证方案/sources.csv) · [failed](./T15_示波器验证方案/failed_links.csv) · [figures](./T15_示波器验证方案/figures/) · [code](./T15_示波器验证方案/code/) |
| T16 | 工程建议落实 | 7项证据门；闭环0/7，未冻结器件/CAD | [README](./T16_工程建议/README.md) · [详细](./T16_工程建议/detailed.md) · [sources](./T16_工程建议/sources.csv) · [failed](./T16_工程建议/failed_links.csv) · [figures](./T16_工程建议/figures/) · [code](./T16_工程建议/code/) |
| T17 | 竞品全网采集与拆解矩阵 | 22项台账；FCC标题文本11/11页已读、内部图像目视7/7、外部目视0/4；实拆0、可比实测0；ProBots重试已记 | [README](./T17_竞品采集与拆解矩阵/README.md) · [详细记录](./T17_竞品采集与拆解矩阵/detailed.md) · [矩阵](./T17_竞品采集与拆解矩阵/competitor_matrix.csv) · [sources](./T17_竞品采集与拆解矩阵/sources.csv) · [failed links](./T17_竞品采集与拆解矩阵/failed_links.csv) · [figure](./T17_竞品采集与拆解矩阵/figures/evidence_map.svg) · [专用审计代码](./T17_竞品采集与拆解矩阵/code/) |

## Quantified completion snapshot (updated desktop pass; source dates retain their own provenance)

| Task | Concrete work completed / count | Target or accepted metric | Explicit gap / validation status |
|---|---|---|---|
| T1 | FCC text titles 7/7 internal + 4/4 external pages; direct article text 0; indexed secondary passage 1 | 11 image pages are the review target | Internal image review 7/7; external 0/4; physical teardown 0; calibrated measurements 0; torque protocol/ratio unavailable |
| T2 | Diagnostic evidence packet exists; validated threshold sets 0 | Validated low-battery/jam thresholds | 0 project motor traces; 0 confirmed thresholds/state transitions |
| T3 | Competitor matrix 22 rows; candidate teardown/FCC records 4 legacy set | At least 5 comparable source-backed candidates | 0 physical teardowns; no comparative component/BOM analysis |
| T4 | 5 exploratory report fragments | ≥100 unique, deduplicated reports | 5/100; minimum gap 95; 0 prevalence/failure-rate estimates |
| T5 | 3 external current/time reference cases | Cross-checked references plus project traces | Project traces 0; no user-lock current measurement |
| T6 | Detection architectures qualitatively listed; matched tests 0 | Compare signal/latency/false-positive performance | Matched load profiles 0; validated thresholds 0 |
| T7 | 8 driver candidate/variant entries (including DRV8213/8214/8234); task-specific driver and shunt arithmetic + tests | ≥5 initial candidates (source count met) | Motor waveform/thermal/SOA validation 0; selected devices 0 |
| T8 | PCB source/board candidates recorded; competitor calibrated board-size records 0 | At least measured board outlines / layers | Calibrated dimensions/layer observations 0; fit check 0 |
| T9 | Yale L2 exterior manufacturer source set 1 | Internal drivetrain/key/adapter evidence | Teardowns 0; measured torque/key force 0 |
| T10 | Third-party catalog source lead 1 | Adapter dimensions/tolerance/torque validation | Confirmed geometry 0; fit/load tests 0 |
| T11 | 2 cell families confirmed as project scope; 4 candidate records retained; 1 independent NCR18500A report + conditional calculator/tests | Exact 18500/18650 SKU and common power envelope | Approved MPN 0; protector trip/delay source 0; cold/current/fit tests 0 |
| T12 | OnMicro product-family pages 3; Sciener catalog transcription 1 | Exact Sciener board ↔ chip BOM mapping | Confirmed board/SoC BOM links 0; physical top-mark checks 0 |
| T13 | Regulator candidates 3; supply-domain calculations/audit exist | Initial 3-way selection | Load/efficiency/thermal/noise measurements 0 |
| T14 | Validation gates 10 (5 P0 + 3 P1 + 2 P2) | Execute gates | Completed gates 0/10 |
| T15 | Measurement plan 4 principal channels | Synchronized project traces | Measured waveform sets 0 |
| T16 | Recommendations 7 | Evidence closure and CAD/BOM decision gates | Approved BOM/CAD freeze 0; closed recommendation gates 0/7 |
| T17 | Competitor ledger 22; FCC text headings 11 pages | Board/teardown comparison coverage | Teardown 0; comparable measured data sets 0; internal visual review 7/7; external 0/4 |

Task-level closure count: **0/17 fully closed**. The numbers above are scope-specific counts, not an invented percentage.

## Global design inputs and boundaries

- Product intent: knob-mounted retrofit BLE lock, actuates existing interior knob and preserves mechanical key.
- Two battery product series, 18650 and 18500, confirmed as project requirements; a common PCB is a target only. No cell holder, housing, contacts, voltage or assembly compatibility is inferred.
- User/project leads requiring verification: PCB 14×50 mm, 1.20 mm; motor ~300 mA nominal/~2 A stall; 1S 18650 3.0–4.2 V. Conditions and source data absent; not measured. 18500 voltage range is not generalized from 18650.
- DRV8213 EVM guide states 4 A peak for 4.2 µs; do not infer continuous 2 A. DRV8214 is 4 A peak / 2 A RMS at 1.65–11 V; 2 A user stall lead leaves zero numerical margin. DRV8234 is 4.5–38 V and not direct 1S 3.0–4.2 V. All need exact motor/thermal validation [T7].
- Correct ReverseToBuild URL is https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/; the direct fetch failed, indexed text for same-title article at the no-`/teardown/` path is secondary and described in T1. ProBots exact URL retries and fallback results are enumerated in T3 failed_links.csv. Never treat unavailable metadata as empty metadata.

## Completion matrix (concrete current counts)

| T | Desktop output count | Task-specific code/calculation/audit | Validation complete / target |
|---|---|---|---|
| T1 | FCC text labels 11/11 pages; internal image review 7/7 and external 0/4 | Photo calibration estimator; pixel inputs still human-provided | calibrated dimensions 0; teardown 0 |
| T2 | Evidence packet present; validated threshold sets 0 | Diagnosis/state logic is a proposal, not a validated classifier | project waveforms 0; threshold validation 0 |
| T3 | Matrix 22 rows; physical teardown 0 | T17 matrix coverage audit | dimensioned PCBs 0; BOM-confirmed competitors 0 |
| T4 | 5 report fragments / 100 target | Deduplication and coded-report metric analysis | unique reports 5/100; representative prevalence 0 |
| T5 | 3 external cases | Cell sag/capacitor sensitivity model | product waveforms 0 |
| T6 | Architecture options listed; matched profiles 0 | Candidate detection timing/threshold comparison (desktop only) | false-positive/negative data 0 |
| T7 | 8 driver candidate/variant entries | Soft-start profile, shunt calculator and exact driver voltage/RMS/ideal-loss screen | lab traces/thermal runs 0 |
| T8 | Candidate sources; calibrated board records 0 | Envelope/area fit audit only with explicit dimensions | calibrated outlines 0; fit tests 0 |
| T9 | Exterior-source package 1 | Mechanism/door-fit evidence gate audit | teardown/force tests 0 |
| T10 | Catalog lead 1 | Adapter friction/clearance/torque scenario calculator | measured geometry and load tests 0 |
| T11 | 2 project series; 4 cell candidate records; 1 independent report | Cell rating-definition screen + sag/cutoff/capacitor calculation | selected MPNs 0; protector curves 0; pack tests 0 |
| T12 | 3 OnMicro pages + 1 catalog transcript | Catalog/source audit | target board-BOM proof 0 |
| T13 | 3 regulator candidates | Rail/domain and energy calculations | load/thermal/noise tests 0 |
| T14 | 10 gates | Priority/evidence gate audit | completed gates 0/10 |
| T15 | 4 measurement channels | Trace-event metric analysis | captured traces 0 |
| T16 | 7 recommendations | Evidence-gate closure audit | gates closed 0/7 |
| T17 | 22 competitor rows; FCC labels 11 pages; internal visual review 7/7, external 0/4 | Matrix missing-field audit | teardown 0; measured comparable sets 0 |

## Sources added in the earlier pass (recorded date 2026-10-16; access date now marked unverified)

- [Sciener smart-lock PCBA catalog](https://sciener.com/productionCenter/hardwareProducts) lists board/module models and selected outer dimensions; not board-level BOM or fit proof.
- [OnMicro OM6621F](https://www.onmicro.com.cn/enBLE/86.html), [OM6621P](https://www.onmicro.com.cn/BLE/643.html), [OM6626](https://www.onmicro.com.cn/enBLE/406.html), and the [fingerprint-lock application page](https://www.onmicro.com.cn/cpbd/162.html) are manufacturer reference pages. Particular chip variants have particular supply/package specs; don't generalize the family.
- Google Drive document [`赛脑主板技术手册202304-PCB.pdf`](https://drive.google.com/file/d/1zH--lBVYl9QrjViGLL6x3ztrg9ALT6Iq/view?usp=drivesdk) was found and text extraction succeeded. Per-model voltage/current/dimensions require PDF page-image verification; OCR alone can mingle columns.

## New access log and date provenance

- User-specified project date: **2026-12-03** (requirement/target date, not a source timestamp).
- The earlier handoff recorded a sandbox UTC clock of `2026-12-03 05:21:02 UTC`; the initial synchronization tool in this continuation returned `2026-12-03 06:21:10 UTC`; the current session system date is **2026-10-16**, so the date sources conflict. The Sciener catalog and FCC exhibit pages were fetched in earlier work; in the current pass, FCC 7077761 and 7077763 text layers were re-read. Each unverifiable source access or failed-link attempt date is marked `访问日期未核`; old values are preserved in `previously_recorded_accessed_utc` or `previously_recorded_attempted_utc` with per-row explanations. No page server timestamp was used as access date.
- FCC 7077761/7077763 text layers confirm headings only; internal 7/7 and external 4/4 headings transcribed; internal pixel review 7/7; external pixel review 0/4. See T1/T17 and the manual review checklist.
- Sciener product page retry succeeded by resolving `sciener.cn` path to `https://sciener.com/productionCenter/hardwareProducts`; verbatim model/size capture is in T12 `sciener_catalog_capture.md`.
- “昂瑞微优先” is the user's chip sourcing preference, not approval or identification of an installed Sciener chip. No exact Sciener PCBA → OnMicro MPN relationship is proven.

## Source date audit

Early 2026-10-16 and prior 2026-12-03 source-access and failed-link attempt date values were individually checked. Where no raw timestamp was available, `accessed_utc`/`attempted_utc` is marked `访问日期未核`, while the prior value remains in a separate field. See [row-by-row audit](./ACCESS_DATE_AUDIT.md). User/project date 2026-12-03 and Arena date 2026-10-16 conflict; no page publication date was substituted.

## Common caveats

All cited manufacturer/third-party text is scoped to exact page/model where available. Search snippets or mirrors are explicitly labeled secondary/unverified. No claim of actual teardown measurement, product compatibility, safety, fit, production readiness, procurement, fabrication, or firmware completion is made. Stage status is a first-pass research package; incomplete primary-source extraction and task-specific validation are itemized in each directory.
