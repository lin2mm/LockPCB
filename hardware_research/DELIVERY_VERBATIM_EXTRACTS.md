# T1–T17 verbatim delivery extracts

**This appendix preserves the current hardware research index and each task README conclusion/gap or decision sections verbatim.** It also copies T7/T11 comparison tables and every non-empty failed-link CSV. When no conclusion/gap heading is present, the closest decision/validation sections or the full README are copied unchanged. Added headings and code fences only delimit excerpts. Git commit/push metadata is reported in the final handoff, not inserted into excerpts.

## A. Hardware research index — verbatim

```markdown
# Hardware Research Index Tree — T1–T17

**Status (desktop research only):** All T1–T17 folders exist; no task is fully closed to the user's evidence + validation standard (**0/17 fully closed**). This pass expanded T1/T3/T7/T11/T17 evidence logs and task-specific calculations; no LockPCB hardware, fit, battery, thermal, firmware or production validation was performed. Counted sources/rows are not closure. The ProBots target URL has been retried; status/results are in T3/T9 `failed_links.csv`. See [`../CROSS_MODEL_HANDOFF.md`](../CROSS_MODEL_HANDOFF.md) for date and branch provenance.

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
```

## A2. Source and failed-link date audit

See [ACCESS_DATE_AUDIT.md](ACCESS_DATE_AUDIT.md), which lists source rows and failed-link attempt rows individually. Unverifiable dates are marked `访问日期未核`; prior values are retained.

## A3. README conclusion, gap, or decision sections — verbatim

### T10_万向拨指夹紧适配器

```markdown
## 给设计师的结论

A clamping adapter should transmit motor torque to a knob/tailpiece while retaining manual-key path and avoiding damaging torque. The third-party [GlobalLockSummary catalog](https://globallocksummary.pages.dev/data/catalog.json) declares CC BY 4.0; any reuse of its data/graphics must attribute GlobalLockSummary, link the source and note modifications. Its dimensions remain leads, not project measurements. No verified SwitchBot/August/Yale dimensions, tolerance stack or material grade are available in this evidence set; the proposal is a design-study concept only. A symmetric split clamp with replaceable contact insert, compliant/preload feature and a deliberately weak replaceable shear feature can be evaluated. This does not claim universal compatibility or a safe breakaway force.
Material choice (POM vs glass-filled nylon), moisture/creep, friction, temperature and molding tolerances must be based on exact grade supplier data. Fit requires interface geometry and clearance inspection; torque needs a fixture and go/no-go criteria defined from lock/key limits. The current drawing is a labeled conceptual SVG, not production CAD.
```

```markdown
## 证据边界与缺项

- No measured knob/tailpiece sample library or tolerance distributions.
- No selected resin grade supplier datasheet, friction, creep or low-temperature strength evidence.
- No safe max torque, jam torque or key-break threshold from user product tests.
- No fit check or physical prototype; dimensions deliberately omitted.
```


### T11_18500_18650共板电源

```markdown
## 给设计师的结论

Both 18500 and 18650 series are confirmed project variants; shared PCB is a target, not a fit or electrical compatibility finding. User input gives one 18650 cell as 3.0–4.2 V; chemistry and exact SKU are not confirmed, and this range must not be assigned to 18500 without its own cell spec. Candidate NCR18500A records include 3.6/3.7 V nominal, 2040 mAh typical/1940 mAh minimum under specified test, and a 3.88 A maximum-discharge entry whose duration/continuous meaning is not defined in the reviewed spec text. Treat it as a candidate-specific value, not a continuous rating or approved-cell limit [S18](https://www.keeppower.com.cn/products_detail.php?id=534), [S26](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf), [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf). Molicel 18650 P28A and Tenpower 32HE PDFs are candidate-specific source leads only [S20,S22].
A common PCB concept should isolate common electronics from variant-specific cell holder/contact geometry, retain common regulated/driver interface only if both cell voltage/discharge curves support it, and have no assumption that housings, contacts or assembly interchange. Verify voltage minimum/maximum including protection cutoff, pulse current, DCIR across SOC/temperature, connector/contact drop, physical envelope, polarity and protection scheme independently for each SKU. Board can be electrically common while battery carrier/enclosure differs.
```

```markdown
## 证据边界与缺项

- Exact chosen SKU/chemistry per series; 18500 voltage and protection limits unknown.
- Cell holder/contact/housing mapping, polarity, pack protection, maximum pulse current and cold DCIR not verified.
- Current project PCB fit and assembly compatibility across two housings not demonstrated.
```


### T12_Sciener_OnMicro_reference

```markdown
## 给设计师的结论

1. Sciener 的主板技术手册确实是与本项目高度相关的参考资料：它是 Hangzhou Sciener Intelligent Control Technology Co., Ltd.《智能锁主板技术手册》，覆盖多款 BLE/酒店/公寓锁板、模块、接口和尺寸图。用户提供的 Drive 文件链接在本目录 `sources.csv`。OCR/文本提取结果包含不同型号的电压、电流、接口及尺寸信息，但必须回到 PDF 对应型号页核对，不能跨型号抽取。
2. Sciener 官网产品目录在本轮重抓成功（sciener.cn 路径解析到 sciener.com），列 BLE module **SN-9243，24.5×29 mm** 及多款PCBA标题/尺寸。完整目录页文字抄录及未证实边界见 [`sciener_catalog_capture.md`](sciener_catalog_capture.md)；不代表PCB内部线路/BOM，也不表示可用于14×50mm项目板或retrofit锁。
3. OnMicro 官方资料显示其 OM6621 系列覆盖低功耗 BLE SoC；OM6621F 页面列出 QFN20 3×3 mm / QFN32 4×4 mm、1.8–3.6 V；OM6621P 更高资源版本有 QFN48 6×6 mm、QFN64 7.5×7.5 mm 等型号，具体可供电范围依型号不同。官方智能指纹锁方案页称 OM6621PW 可承载第三方指纹算法，并提到与赛脑等厂商/方案商的认可合作。但这**不能证明**任何一块 Sciener 指定 PCBA 装有 OM6621PW。
4. 用户将“主芯片优先昂瑞微”定为当前器件调研方向。它是选型偏好，不是已批准 MPN。现有项目的 1S 锂电输入线索最高可到 4.2 V，而上述 BLE SoC 资料列出的供电上限为 3.6 V；所以若所选电芯确为 1S Li-ion，不能未经电源方案核验就把电芯直连这些芯片，须评估稳压、静态电流、发射瞬态和低电量边界。
```

```markdown
## 缺项与下一步

- 把 Drive PDF 中每个目标型号（例如 SN-9243、SN-9134、SN-9149 等）的页面截图/页码、型号、尺寸、电池和电机参数逐项校核；OCR 不能代替原页。
- 联系供应方或取得可公开拆解板：读取 BLE SoC 顶标、驱动器、晶振/天线网络、电源器件和 PCB 厚度；记录“丝印观察”与“BOM 确认”的证据等级。
- 明确用户重点要对标的 Sciener 锁类/板型，而不是把其所有酒店、指纹、门禁和挂锁产品混为同一设计。
- 对昂瑞微器件逐个 suffix 核对 datasheet、硬件指南、SDK/蓝牙认证、供货与开发环境；先做功耗/IO/封装/供电差异表，再决定是 SoC、模块还是现有 BLE 模组。
- 由于此产品目前是 BLE + 电机的小板，建议先比较紧凑型 SoC（如 OM6621F 的实际可用型号）与已认证模块的总面积/外围件/RF 风险，而不是只比较裸芯片面积。

细节见 [`detailed.md`](detailed.md)，来源和访问路径见 [`sources.csv`](sources.csv)。Sciener目录页本轮成功；赛脑PDF仍仅有聚合OCR文本，未完成原PDF逐页图像对照；不得称为“型号-尺寸-芯片逐页确认表”。示意图不是 Sciener 原理图/PCB 图；`code/audit_catalog.py`只核验目录抄录项和不误称芯片，不能替代手册原页人工校验。
```


### T13_分域稳压

```markdown
## 结论（事实 / 推断 / 缺失）
- **原文事实：** TI TPS7A02 输入范围 1.5–6.0 V、200 mA、典型静态电流 25 nA；TLV755P 输入 1.45–5.5 V、500 mA、典型 IQ 25 μA；TPS62840 输入 1.8–6.5 V、750 mA、空载工作 IQ 典型 60 nA（切换条件与输出状态见数据手册）。见 sources.csv。
- **工程推断：** 1S Li-ion 满充 4.2 V 可进入上述输入额定范围，但是否满足 SoC 的瞬态、电流、最低输入和 RF 噪声要求必须看负载曲线、效率、掉压/热和电源环路；极低 IQ 不是唯一选型指标。把马达回路与逻辑/RF 回路分区、在驱动器近端提供脉冲储能并在 PCB 上分别测量，是合理的验证方向。
- **缺失：** 尚无确定电芯/保护板、SoC/模组、无线峰值、传感器负载、休眠电流预算及实测电机波形，因此没有批准的稳压拓扑或器件。
```


### T14_待验证项

```markdown
# T14 — 待验证项 P0/P1/P2

此清单汇总当前研究中会阻止定型的关键假设。优先级表示风险/决策顺序，不表示已验证。

|级别|待验证项|最小设备|步骤/判据|状态|
|---|---|---|---|---|
|P0|18650与18500 exact SKU、化学体系、保护、额定电压/脉冲能力|原厂规格书、卡尺、四线毫欧计/电池测试仪|各自录入MPN/批次；核对最大尺寸、满充/截止、电流、DCIR方法；严禁互推电压|未完成|
|P0|真实电机启动/行程/堵转电流与电池压降|可调限流电源、示波器、电流探头/低阻分流器、温度探头|开门/夹具轻载/错位/堵转，每工况≥10次；同步采样电池端、马达端、逻辑电源；短时堵转|未完成|
|P0|卡住 vs 低电量判别可分性|示波器、可编程电源、力矩/位移夹具|跨电压、温度、门负载收集正常/卡滞分布；明确误判率和安全停止时间|未完成|
|P0|旋钮/钥匙手动操作、脱开和适配件失效安全|扭矩计、原型适配件、代表锁型|测基线手动扭矩；电动/断电/适配器失效时验证钥匙路径和不会锁死|未完成|
|P0|PCB/电芯/壳体 fit、爬电/绝缘和热|实物样件、卡尺、CAD、温度计|按真实CAD revision做公差链和装配试验；验证不干涉天线/电机与电池|未完成|
|P1|BLE SoC/模组选型和RF表现|目标板、BLE测试手机/分析仪、金属门环境|确认MPN、SDK/认证；完整装机并在电机动作时测连接/RSSI|未完成|
|P1|稳压器分域、睡眠电流及复位裕量|SMU/功率分析仪、示波器|测休眠和动态负载；验证brownout和低电压动作边界|未完成|
|P1|驱动器短脉冲、持续热、电流检测|目标PCB/驱动EVM、热电偶、电子负载|按实际脉冲宽度、重复率、环境温度核查RMS/热阻和过流保护|未完成|
|P2|装配/制造容差、寿命和长期磨损|循环台、锁具样本、尺寸量具|多个门/锁族、老化与循环后复测回差、夹持磨损、松脱|未完成|
|P2|竞品评论代表性与地域/版本分层|平台导出/网页存档|建立≥100条去重评论集、编码手册、双人抽样一致性和时间/型号分层|未完成|

最低入门设备：带限流的台式电源、四通道示波器+差分探头/电流探头、万用表、卡尺、温度探头、代表锁具/加载夹具。电池短路和堵转试验须由具备电池安全条件的人员执行。
```


### T15_示波器验证方案

```markdown
# T15 — 示波器与电源验证方案

**状态：测试程序设计完成（桌面方案），未执行实测。** 所有测试均需用目标电机、目标电池/模拟器和代表性机械机构；现阶段不填造测量数据。

## 测量点与同步采样
- CH1：电池/电源入口（靠近输入连接器，短地弹簧或差分探头）。
- CH2：H桥 VM 与本地 GND。
- CH3：MCU/SoC 稳压输出。
- CH4：马达电流（电流探头或 Kelvin 四线分流器；分流电阻压降计入供电）。
- 可选：电机端差分电压、nRESET/BOR GPIO、位置传感器、逻辑分析仪触发。
- 初始建议采样率 ≥1 MS/s、带宽限值/探头按 PWM 与瞬态调节；高带宽原始波形与带限结果都存档。采样配置是测试建议，不是器件规格。

## 工况矩阵
|运行|机械条件|电源条件|记录数据|
|---|---|---|---|
|正常解锁/上锁|门开、对中|满充、标称、低电压边界|启动峰、运行电流、行程时间、最低VBAT/Vlogic、端点波形|
|高摩擦|逐级增加侧载/偏心|每个电压点|成功/超时、峰值与RMS电流、位置反馈、温升|
|真实堵转|安全夹具限时|逐步降压|过流响应时间、峰值/持续电流、逻辑复位、故障状态|
|无线并发|连接/广播、BLE TX|同上|电源纹波、重试/断连、RSSI变化|
|冷态/老化|冷浸或串联电阻模拟电芯DCIR|实际/模拟电池|电压跌落与动作成功边界|

## 操作与安全
1. 先用限流电源、无锁负载低电流验证探头极性、触发和接线；确认电机驱动方向及急停。
2. 逐步提高载荷和电压，堵转设置硬件限流与软件最大通电时间；异常温升、鼓包、异味或电芯保护动作立即停止。
3. 每个条件至少 10 次作为初筛；记录所有失败，不删异常值。后续可靠性样本量需基于目标失效率统计设计。
4. 每次保存示波器原始波形、setup、固件版本、板号、负载、环境温度、电池批次/SOC、测试操作者及 CSV 摘要。
5. 计算每次事件峰值、RMS窗口、最低输入/逻辑电压、最大VDS/电机端电压、持续时间、能量积分、启动至端点时间。报告最小/最大/典型，明确测试条件并链接每条记录。

安全提示：锂电池高电流短路有起火风险；用防护夹具、限流及合适保险，不能将台式电源测试结果冒充真实电池内阻表现。
```


### T16_工程建议

```markdown
## 当前可执行决定（不构成器件批准）
1. **维持电池变体边界：** V1 18650 与第二系列 18500 均真实存在且目标尽可能共板；电压/化学体系/保护/尺寸分别待确认。V1 18650 仍是 1S 设计方向；3.0–4.2 V 只是待核线索，不向 18500 外推。
2. **驱动候选按热限制选，不看峰值标语：** DRV8212/DRV8213、DRV8837 等只作为候选；对照短峰值保护时间、RDS(on)、封装热阻、实际脉冲RMS和PCB铜区。实际电机堵转电流/持续时间未测，暂不冻结。
3. **堵转状态策略建议：** 上电预检查；动作过程观测电池电压、马达电流及位置/时间；确认端点再报告目标状态；超时/异常进入“位置未知/故障”，限制重试并保留机械钥匙路径。阈值待测试集校准。
4. **电源分域：** 电机脉冲回路与 BLE/MCU 逻辑/RF 区分开；实测电池端、驱动VM、逻辑稳压器的瞬态与射频影响后再确认滤波/储能设计。
5. **旋钮机械适配：** 不声称普遍兼容；设计可更换衬套/夹爪、正向限矩/可脱开结构，并保持钥匙手动通路。要通过代表锁族与失效状态试验。
6. **小板可制造性：** 14×50 mm 线索不是已批准板框。先做系统分区和实际封装/天线/连接器/电芯公差布局，再决定层数和尺寸；2层优先作为原型评估而不是硬约束。
7. **SoC方向：** 昂瑞微优先属于用户偏好；必须落实完整料号、供电、SDK、认证、量产供货和射频参考布局。没有目标 Sciener 板BOM证据。
```

```markdown
## 状态
以上均为建议与风险控制，不是已完成电路、CAD或安全认证。证据、待验证项见 T1/T2/T5/T7/T10/T11/T12/T14/T15。
```


### T17_竞品采集与拆解矩阵

```markdown
## 结论

- 用户要求的竞争产品清单已按型号展开至 `competitor_matrix.csv`（共 21 条待调查项，按明确型号/系列合并项计）；绝大多数机械、PCB、电池和电气字段仍为 `未采集`。
- Lock Pro FCC ID `2AKXB-W3500000` 内照附件7077761文字层标题逐页抽取7/7：拆壳视图、主板正反面/RF Chip标题、两块次板正反面/PCB Antenna标题、电池标题。可核查原始附件：[FCC-hosted 7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)；索引镜像：[fccid.io文字视图](https://fccid.io/ViewExhibitReport.cfm?id=7077761)。图注只确认标签，不确认芯片料号、PCB尺寸/层数、元件或电池配置。
- 外照附件7077763文字层标题逐页抽取4/4：front/rear、left/right、top/bottom、accessory；没有比例尺与校准尺寸，不能量板或外形：[FCC-hosted 7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763) / [文本视图](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
- 竞品尺寸/电流/扭矩/温度等可比实测仍为0组；22个台账行不等于已完成22项研究。
```

```markdown
## 缺口 / 下一步

1. 对矩阵每个型号补 FCC ID、可公开拆解/专利/评测/评论/规格页，并保存网页和抓取日期；未知字段逐个填写 `未找到`，不能留作暗示性空白。
2. 取得原始 FCC PDF 和清晰照片后逐页人工检查：标尺/已知物体比例校准、组件丝印、板框、天线、线束、电池接点；记录图号、图像方向、估尺误差与证据等级。厂商图无标尺时不得声称尺寸实测。
3. 拆实体机时记录型号、硬件/固件修订、PCB 长宽厚与层数、元件顶标、电芯及保护板、机械限位/离合/钥匙直通、电机条件；每次测量至少重复 3 次并报告最小/最大/典型及环境。
4. 仅当“同型号、可追溯来源、测量条件相同”时比较最小值/最大值/故障；评论和营销值单独标注，不混入规格书或实测统计。

详细字段与限制见 [`detailed.md`](detailed.md)；逐型号登记表见 [`competitor_matrix.csv`](competitor_matrix.csv)；可复核来源见 [`sources.csv`](sources.csv)；尝试失败记录见 [`failed_links.csv`](failed_links.csv)；证据状态图在 [`figures/evidence_map.svg`](figures/evidence_map.svg)。
```

```markdown
## 新增明确缺口 / ProBots补抓状态

用户给出的ProBots Yale/Philips准确目标链接已实际重试；HTTPS、www、HTTP、主页、WP REST、Wayback、exact-path/title/site查询与YouTube/字幕线索均无文章正文/归档/转载/匹配视频。正文不可用，因此meta/canonical/alternate/Open Graph字段是“无法读取”，不是空字段或否定证据。逐项结果见 [`failed_links.csv`](failed_links.csv)。

ReverseToBuild文章由用户更正的路径是 `/teardown/switchbot-lock-pro-teardown-fcc-analysis/`；它的直接访问失败，本轮搜索索引提供不带`/teardown/`路径的文章片段。该文章自述基于FCC资料与工程分析，归类为FCC分析，不计入实物拆解。具体说法及证据边界在T1 README/detailed中。

人工看图列表及完成数字见 [T1 FCC人工看图清单](../T1_SwitchBot_Lock_Pro/FCC人工看图清单.md)：内部7/7、外部4/4仅完成文本标题核对；图像内部像素审阅7/7、外部像素0/4。
```


### T1_SwitchBot_Lock_Pro

```markdown
## 给设计师的结论

- **Filing fact:** FCC mirror identifies product as SwitchBot Lock Pro, model W3500000, grant/application date 2024-01-25, BLE band 2402–2480 MHz, and an internal-photo exhibit plus user manual. This proves exhibits exist, not their contents or PCB electrical design [S2].
- **Manual mirror text:** W3500000 manual lists 4×AA 1.5 V, external dimensions 120×59×83.9 mm, indoor use and operating range −10 to 45 °C; battery alert below 20% and warns battery depletion can prevent locking/unlocking [S9]. This is a manual mirror; verify the exact FCC-hosted revision for high-assurance decisions.
- **Secondary indexed article claims, not independently verified:** Search index text associated with ReverseToBuild’s Lock Pro FCC-analysis article states 4×AA alkaline / 6 V and a *claimed* torque of 20 kgf·cm. Its explanation invokes an unspecified “high” reduction ratio; it gives no numeric ratio, test setup, load curve, uncertainty, sample count, or measured torque. Treat all as author claims, not measured teardown facts [S10,S14]. The requested `/teardown/` URL still failed direct retrieval; indexed text resolves to the no-`/teardown/` article path. The article itself explicitly describes analysis of FCC filing/specifications/mechanical theory, so it is **FCC analysis, not an article documenting a physical teardown**.
- **FCC文字层逐页标题：** 内照1–3页分别为 EUT uncover view 1–6；第4页 Main board top/RF Chip/Main board rear；第5页 Secondary board 1 top/rear；第6页 Secondary board 2 top/PCB Antenna/rear；第7页 Battery。外照附件4页列 front/rear、left/right、top/bottom、accessory。工具没有读取照片像素，因此这些只是图注，不是已识别的实物元件；见 [FCC exhibit text view](https://fccid.io/ViewExhibitReport.cfm?id=7077761) 和 [external photos text view](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
- **Secondary article interpretation:** the indexed article describes a variable-width “Universal Finger Adapter” as mechanically engaging rather than relying only on friction and accommodating backlash/misalignment. This is author explanation/inference, not a measured geometry, force, backlash value, or validated fit result [S10,S14]. The article says the RF SoC is “likely Nordic”; this is explicitly speculation and is not a component identification [S14].
- **Design inference:** A compact retrofit mechanism needs torque multiplication and a mechanical coupling; product-specific implementation is not inferable from FCC grant. Keep candidate gearbox and adapter as TBD.
- **Manual backup:** manual mirror is a lead for product dimensions and low-battery language, but verify correct revision and pages before recording numerical facts [S5].
```

```markdown
## 证据边界与缺项

- FCC internal images visually reviewed 7/7 pages; exact BLE silicon, PCB dimensions/layers and BOM remain unknown.
- No primary manufacturer torque or motor-current spec located.
- No measured backlash/gear ratio, adapter dimensions, or manual-key torque.
- Requested page fetch failed; search-index text is secondary and not a substitute for the original. Claims may be incomplete/out of context.
```


### T2_卡住与低电量判别

```markdown
## 给设计师的结论

- Nuki calls “motor blocked” a failure to turn the key/tailpiece and cites obstacles/stiff doors; it advises checking battery and whether the door can be operated manually [S6]. This supports separating mechanical resistance from electrical low supply, not a claim about how its firmware computes the fault.
- August's official support directs users to verify correct tailpiece adapter, free rotation off the door, recalibration, and motor reset [S8]. It treats physical binding/alignment as an actionable cause.
- Search result for Nuki FAQ gives a below-20% notification threshold; Aqara FAQ mirror gives below-20% alert and approximate two weeks, Lockin manual search result gives <10% and approx. seven days. These are model-specific user-facing claims, not transferable battery chemistry thresholds [S7,S12,S13].
- **Proposal (not validated):** preflight voltage under load plus temperature; measure motor current and position/endpoint sensor; classify undervoltage separately from stalled motion. A voltage-only decision cannot distinguish depleted/high-impedance cell from mechanical jam. A current-only rule confounds cold grease, initial inrush and obstruction.
- Task-specific `code/diagnostic_window.py` evaluates synchronized V/I/motion samples using explicit voltage/current/motion thresholds and consecutive-sample window; tests cover current spikes, persistent jam candidate and low-voltage overlap. It is a proposed classifier, not calibrated firmware or a validated threshold set.
```

```markdown
## 证据边界与缺项

- No lock-specific motor current traces or OEM numeric jam thresholds were found.
- Temperature thresholds, voltage-at-load, debounce, stall time and retry count are engineering hypotheses, not manufacturer values.
- No tests at 0°C, low SOC, misaligned bolt or key force were performed; no verified fixture/test protocol yet.
```


### T3_竞品拆解与FCC

```markdown
## 给设计师的结论

- SwitchBot W3500000 FCC index enumerates internal/external photos, manual, RF test report and metadata-only schematic/block diagram [S2]. This is a traceable FCC photo-document route only; it does not establish that a physical teardown was performed here. Picture pixels remain unreviewed; dimensions and component IDs are unconfirmed.
- FCC is useful for RF identity/exhibit metadata, not a complete product BOM or mechanical validation [S23]. A filing document title must not be promoted to evidence of a component value unless the exhibit itself is inspected.
- Product support pages offer operational clues for Nuki and August (stiff door, jam, recalibration) but do not reveal their PCBs or motor current [S6,S8].
- ProBots 目标文章已有用户给定准确URL；本轮实际重试HTTPS、www、HTTP、根页及WP REST均失败。Wayback报告未归档；exact-path/title/site/video搜索无目标结果。由于目标HTML无法取得，canonical/alternate/OG等元数据不可读取（不是“字段为空”）。逐阶段记录见 `failed_links.csv`。
```

```markdown
## 证据边界与缺项

- Exact model-specific PCB dimensions, layer count, SoC, H-bridge and sensing parts not found for all competitors.
- No reliable measured internal photos or component-level teardown extracted.
- ProBots Yale/Philips target URL is supplied and retried; no page/article text, archive, repost or matching video recovered. This does **not** imply the article is nonexistent; its content is unavailable in this research pass. See `failed_links.csv` for the full attempt sequence.
```


### T4_投诉与评论

```markdown
## 给设计师的结论

This is a source-mapping deliverable, not a statistically representative review study. Manufacturer support content establishes known troubleshooting categories, not incident prevalence. Nuki names stiff door/obstruction and battery check; August names adapter mismatch, mechanical freedom and recalibration [S6,S8].
No denominator-based sample of Reddit/Amazon/Home Assistant complaints was collected in this pass. Consequently no frequency, cold-weather incidence, key-damage rate or comparative reliability ranking is reported. User anecdote cannot establish root cause; record model, region, date, cell type, temperature and whether manual movement was stiff before coding a complaint.
```

```markdown
## 证据边界与缺项

- No review corpus, date window, sampling rule or denominator collected.
- No verified user reports linking key force to a specific product failure.
- User report retrieval and quote permission/attribution rules remain to define.
```


### T5_堵转与电流数据

```markdown
## 给设计师的结论

- The stated motor normal current ~300 mA, stall ~2 A, PCB 14×50×1.20 mm, and 18650 3.0–4.2 V are **project/user leads**, not measured lock data or validated cell limits. No source has been supplied for motor part number, winding resistance, stall duration, cell SKU or measurement condition.
- DRV8213 operates from 1.65–11 V and integrates current sensing/regulation; TI's EVM guide explicitly states 4 A peak for **4.2 μs** for DRV8213. Do not read this as a 2 A continuous rating; the EVM guide's 2 A RMS continuous statement applies to DRV8214/DRV8234, not DRV8213 [S14,S15].
- Candidate NCR18500A reseller listing gives 3.6 V, 2040 mAh and 3.88 A maximum with listed dimensions; candidate Molicel/Tenpower 18650 documents are SKU-specific. None establishes the installed project cell or internal resistance at cold temperature [S18,S20,S22].
```

```markdown
## 证据边界与缺项

- No measured motor R, I_start, I_run, I_stall, stall duration, gearbox efficiency or output torque.
- No cell exact SKU/chemistry, DCIR test method or temperature/SOC pulse data. Resistor ranges in calc are hypothetical sensitivity bounds.
- No capacitor ESR/thermal/current design, cell protection trip curve or wire/connector resistance measurement.
- No battery temperature chamber test. 18500 voltage range is not assumed identical to 18650.
```


### T6_堵转检测方案比较

```markdown
## 给设计师的结论

TI DRV8213 offers IPROPI current sense/current regulation on both packages; sensorless stall-detection output is RTE-only according to the datasheet. DSG is smaller (2×2 mm) but lacks that stall flag; RTE is 3×3 mm and adds pins/features [S14,S16]. Renesas application overview discusses current detection/overcurrent in a multi-phase motor control setting; it is architecture reference, not direct single-motor-lock proof [S17].
Hall sensing gives position/speed or endpoint evidence only with magnet/layout/mechanical coupling; current gives load evidence but can confuse inrush and friction. Microswitches provide discrete endpoints but add mechanical tolerance/wear. Encoder provides richer motion but costs area, alignment and firmware. These are engineering tradeoffs, not observed competitor implementations.
```

```markdown
## 证据边界与缺项

- No competitor teardown proves which sensing methods are used in specified commercial models.
- No motor/load waveform to establish detectability or false-positive performance.
- No footprint budget, magnet route, switch geometry or environmental life test.
```


### T7_软启动与限流方案

```markdown
## 给设计师的结论

DRV8213 supports integrated current regulation with VREF and analog IPROPI; its RTE package also has stall detection ([TI datasheet](https://www.ti.com/lit/ds/symlink/drv8213.pdf)). This offers a potentially compact route compared with discrete shunt + amplifier, but must be checked against exact current range, package thermal dissipation, PCB copper and motor pulse profile. The [TI EVM guide](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) clarifies the 4 A/4.2 μs DRV8213 peak; do not design for a 2 A sustained load based on that headline. Renesas RAA227063 material can inform dynamic monitoring but has multi-phase-control context [S17].
**Earlier draft values (0.5 A soft limit, 1.0 A hardware trip, 50 mΩ shunt) are historical project hypotheses, not approved settings.** The latest user-requested scenarios (0.8–1.0 A soft limit, ~3 A hardware trip, 20 mΩ shunt) are recalculated in detailed.md; they are also hypotheses pending motor/electrical validation. For the older 50 mΩ draft, 0.5/1.0/2.0 A gives I²R = 12.5/50/200 mW before pulse duty and temperature; actual shunt tolerance/TCR and Kelvin layout matter. Integrated current mirrors avoid external shunt area but still require calibration/threshold validation. Proposed sequence: controlled ramp, short inrush blanking, current/position sampling, low-voltage-aware limits, one bounded retry only if safe; no parameter is approved for firmware or production.
```

```markdown
## 证据边界与缺项

- Both the historical 0.5 A/1.0 A/50 mΩ draft and latest 0.8–1.0 A soft / ~3 A hardware / 20 mΩ scenario are unvalidated; no motor/cell waveform or thermal data supports adoption.
- DRV8213 peak vs RMS/thermal characterization for this exact layout is missing.
- No EMC, stall duration, repeated-start or cold-start test has been conducted.
```


### T8_最小智能锁PCB比较

```markdown
## 给设计师的结论

Public filing exhibit indexes and product support sources identify documents, but no competitor PCB dimensions or layer counts were extracted from calibrated images in this pass. Whole-lock dimensions are not PCB dimensions. FCC exhibit presence is not proof of board outline [S2,S23].
Project baseline is an existing 14×50 mm, 1.20 mm board-outline/thickness input recorded in the repository mechanical baseline. This is a project file/source statement, not fit validation for either cell series or housing. Research target: document known/unknown board-area, radio, motor drive, sensing and battery input on comparable exact model/version; don't estimate from product photos.
```

```markdown
## 证据边界与缺项

- Comparable measured PCB dimensions, layer count, component list and antenna keepout not found.
- No board photos with a verified scale or teardown measurement workflow.
- No fit comparison between project board and battery variants.
```


### T9_Yale机械结构

```markdown
## 给设计师的结论

Yale Assure Lock 2 manual mirror is a user-facing source for installation and troubleshooting, including jam/low-battery guidance [S10]. It does not provide a dimensional transmission section, lock-cylinder torque curve, clutch internals or key torque in the material examined. August and Nuki support instructions are useful retrofit analogues: free movement/manual stiffness and adapter alignment matter [S6,S8], but must not be attributed to Yale.
Mechanical path for a retrofit is conceptually key/tailpiece → interior coupling/adapter → actuator, while retaining exterior key access is a product requirement, not proof that every Yale model allows simultaneous key and interior drive. Confirm exact cylinder/deadbolt type and whether clutch/dual-clutch is present before designing a universal coupling.
```

```markdown
## 证据边界与缺项

- Exact Yale model, lock family, cylinder/tailpiece dimensions and key/bypass behavior unspecified.
- No primary mechanical section drawing, clutch construction, torque or backlash measurements.
- ProBots Yale/Philips target URL was supplied and retried; body/metadata were unavailable. Exact HTTPS, www, HTTP, root, WP REST, archive, path/title/site and video searches are documented in T3 `failed_links.csv`; no ProBots content is claimed.
```


## B. T7/T11 comparison tables — verbatim

### T7_软启动与限流方案

#### README.md tables

```markdown
| Architecture | Upside | Limitation / decision |
|---|---|---|
| DRV8213 VREF/IPROPI | Integrated; 1.65–11 V; 4 A peak only 4.2 µs | Not a sustained 2 A solution by the peak headline; confirm variant, pulse and thermal [S14](https://www.ti.com/lit/ds/symlink/drv8213.pdf), [S15](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) |
| DRV8214 | 1.65–11 V; 4 A peak / 2 A RMS; current sense/regulation, ripple count and stall detection | 2 A project stall lead equals RMS figure with zero nominal margin; verify die/PCB heat, trip threshold, motor waveform and margin [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) |
| DRV8234 | 4.5–38 V; 3.7 A peak / 2 A RMS; sensorless functions | 1S 3.0–4.2 V lead is below VM minimum; not direct-drive candidate [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) |
| IPROPI to MCU | load observability without large power shunt | gain/sense error, filtering and ADC timing need verification |
| Discrete 50 mΩ shunt + amp/comparator | Transparent hardware threshold and easy instrumentation | At 2 A dissipates 0.2 W; layout/offset/area and pulse ratings matter |
| PWM soft start | May reduce mechanical shock/inrush | May prolong operation in low-voltage/high-friction corner; bench-test |
| Hard current cutoff | Can bound severe overload | Must avoid nuisance cutoff during start; independent motor cutoff path required |
```

```markdown
| 料号 | 供电/电流规格 | 典型/最小/最大与条件 | 与故障场景的关系 | 证据等级 |
|---|---|---|---|---|
| DRV8213 | 1.65–11 V；EVM guide表述4 A peak、持续约4.2 µs | 4 A不是行程电流或持续能力；没有在此将其推成2 A RMS | 若按4 A headline设计，可能把微秒瞬态误当堵转处理能力 | TI数据手册+EVM guide，高 [S14](https://www.ti.com/lit/ds/symlink/drv8213.pdf), [S15](https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf) |
| DRV8214 | 1.65–11 V；4 A peak、2 A RMS；240 mΩ典型HS+LS | TI资料的器件级额定/典型导通电阻；封装、铜区、结温及工作波形未绑定本项目 | 与约2 A堵转工程线索数值相等，零额定余量；堵转降额/动作时间未测 | TI原厂，高 [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) |
| DRV8234 | 4.5–38 V；3.7 A peak、2 A RMS；600 mΩ典型HS+LS | 低端供电下限高于3.0–4.2 V单节线索 | 不能直接从该1S电芯供电；仅在改变系统电源架构后另评 | TI原厂，高 [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) |
```

#### detailed.md tables

```markdown
| Architecture | Upside | Limitation / decision |
|---|---|---|
| DRV8213 VREF current regulation | Integrated, small, 1.65 V minimum supply | Tune from exact motor data; thermal and trip boundaries TBD |
| IPROPI to MCU | load observability without large power shunt | gain/sense error, filtering and ADC timing need verification |
| Discrete 50 mΩ shunt + amp/comparator | Transparent hardware threshold and easy instrumentation | At 2 A dissipates 0.2 W; layout/offset/area and pulse ratings matter |
| PWM soft start | May reduce mechanical shock/inrush | May prolong operation in low-voltage/high-friction corner; bench-test |
| Hard current cutoff | Can bound severe overload | Must avoid nuisance cutoff during start; independent motor cutoff path required |
```

```markdown
|料号|供电/封装|电流指标（原文性质）|检测/保护|典型/最小最大说明|故障关联|来源/可靠度|
|---|---|---|---|---|---|---|
|TI DRV8213|1.65–11 V；DSG 2×2 mm或RTE 3×3 mm|4 A peak；仅约4.2 μs峰值窗口（对照其OCP deglitch）|集成电流检测/调节与堵转检测（依variant）|没有将4 A视为持续电流；必须按实际版本及脉冲热条件核验|若把微秒级peak误认为行程电流能力，可能出现限流/热关断|TI datasheet [S8/S14原记录]，高|
|TI DRV8212|1.65–11 V；2×2 mm WSON或更小SOT|4 A peak headline；280 mΩ HS+LS|OCP、UVLO、TSD；可用外部分流/ADC方案|OCP阈值/deglitch条件需与4 A peak指标区分；EVM指导建议延时条件下0.9 A RMS作热约束，具体与板/环境相关|错误按峰值选型可导致热超限|TI datasheet/EVM [S9]，高|
|TI DRV8837|VM 0–11 V、VCC 1.8–7 V；2×2 mm WSON|1.8 A输出能力；280 mΩ典型桥电阻|OCP、UVLO、TSD；无集成电流读数|产品页最大输出1.8 A；本项目热能力需按铜区/热阻计算和测量|脉冲重复率/布局决定是否过热|TI原厂页/数据手册 [S10]，高|
|TI DRV8838|同系列供电；WSON-8 2×2 mm|1.8 A系列输出能力|PH/EN接口、OCP/UVLO/TSD；无集成电流读数|1.8 A是额定能力上限，不等同于狭小板实际持续能力|低压/差散热下会更早热保护|TI原厂页 [S11]，高|
|Toshiba TC78H660FTG|2.5–16 V；QFN16 3×3 mm，双H桥|2 A最大额定，0.48 Ω典型|无外部分流的电流控制、ISD/TSD/UVLO、ERR|2 A绝对/产品标称；厂商指出通常热设计应用应降至额定70%或更低|1S低端电压可能低于2.5 V工作下限；在本项目需先判断电池电压边界|Toshiba原厂页/数据手册 [S12]，高|
|L9110（候选但暂不推荐）|2.5–12 V；常见SOP/DIP|文档声称800 mA连续、1.5–2 A峰值|内置钳位二极管；缺少精细电流反馈与现代超低功耗特性|镜像资料，不同克隆/来源差异未消除；不可靠作最终设计依据|若电机堵转超过热/电流范围可能损坏|datasheet mirror [S13]，低-中|
```

```markdown
|项目|最小值/下限|最大值/上限|典型/算例|条件|故障或风险关系|可靠度|
|---|---:|---:|---:|---|---|---|
|软限流候选|0.8 A|1.0 A|0.9 A算术中心|待锁定电机额定/堵转波形后调参|低于约2 A堵转线索时可能无法起动/完成行程；阈值过高则失去保护|项目假设、待实测|
|硬件保护候选|—|约3 A trip (待设)|—|比较器/驱动OCP阈值、公差、去毛刺、温度、脉冲额定均未核|误设过低可能误动作；过高可能让电机、驱动、电芯/触点超限|项目假设、待器件数据/测试|
|分流电阻|20 mΩ假设|20 mΩ假设|2 A时压降40 mV、瞬时功耗80 mW；1 A时20mV/20mW；3 A时60mV/180mW|电阻公差、TCR、脉冲持续时间、铜箔/Kelvin路径未核|若2 A持续50 ms，理想电阻脉冲能量4mJ；是否安全须看电阻pulse curve/重复率|算术准确；参数未经批准|
|PWM启动|30%|85%|20ms线性步进（1ms）|不替代50ms inrush blanking；线性占空比不代表线性转矩/电流|低电量/低温时加速变慢，锁舌可能卡在行程中；须设总动作超时和有限重试|软件候选，台架验证待做|
```

```markdown
| Item | min / max / typical | Test condition / source statement | Engineering relation / fault | Classification and reliability |
|---|---|---|---|---|
| DRV8213 VM | 1.65–11 V | TI datasheet [S14] | The 3.0–4.2 V user lead lies in the voltage range, but no exact cell transient/thermal proof | Manufacturer datasheet fact; high |
| DRV8213 peak | 4 A for ~4.2 µs per TI EVM guide [S15] | Short peak statement, not a motor actuation waveform | Does not support assuming 2 A continuous/stall performance; pulse and repetitive limits need independent verification | Manufacturer guide fact; high for stated duration |
| DRV8214 VM / motor current | 1.65–11 V; 4 A peak / 2 A RMS; 240 mΩ typical HS+LS | TI product datasheet [S18](https://www.ti.com/lit/ds/symlink/drv8214.pdf) | 2 A project stall lead equals the RMS number, so arithmetic margin is zero before thermal derating. At 2 A the simplified bridge conduction estimate is 2²×0.24=0.96 W, excluding switching, deadtime, PWM waveform, temperature and board heat spreading | Manufacturer facts high; application inference conditional |
| DRV8234 VM / motor current | 4.5–38 V; 3.7 A peak / 2 A RMS; 600 mΩ typical HS+LS | TI datasheet [S19](https://www.ti.com/lit/ds/symlink/drv8234.pdf) | Does not overlap direct 1S 3.0–4.2 V user range. At 2 A simplified 2²×0.60=2.4 W, but this arithmetic does not make it valid at a below-minimum VM | Manufacturer facts high; screen only |
| DRV8214/8234 functions | IPROPI/current regulation, sensorless ripple counting, stall reporting; soft-start/stop as described in datasheet | Feature list, not a guarantee of jam classification on this gearbox/motor | Ripple amplitude/filter/tuning and startup/stall windows may produce misses or false trips; compare to encoder/current traces | Manufacturer feature facts high; project performance untested |
```

### T11_18500_18650共板电源

#### README.md tables

```markdown
| Dimension | 18650 series | 18500 series | Shared-PCB decision now |
|---|---|---|---|
| Product existence | Confirmed by user | Confirmed by user | Source is project instruction |
| Exact SKU/chemistry | Missing; user voltage lead 3.0–4.2 V only for 18650 | Missing; do not infer range | No final electrical commonality claim |
| Candidate spec | P28A / 32HE manufacturer PDFs are leads [S20,S22] | NCR18500A reseller listing [S18] | Candidates not actual BOM |
| Pack envelope/contacts | Need variant CAD/measurement | Need variant CAD/measurement | Must not assume common mechanical fit |
| PCB target | Common where feasible | Common where feasible | Electrical and mechanical verification outstanding |
```

#### detailed.md tables

```markdown
| Dimension | 18650 series | 18500 series | Shared-PCB decision now |
|---|---|---|---|
| Product existence | Confirmed by user | Confirmed by user | Source is project instruction |
| Exact SKU/chemistry | Missing; user voltage lead 3.0–4.2 V only for 18650 | Missing; do not infer range | No final electrical commonality claim |
| Candidate spec | P28A / 32HE manufacturer PDFs are leads [S20,S22] | NCR18500A reseller listing [S18] | Candidates not actual BOM |
| Pack envelope/contacts | Need variant CAD/measurement | Need variant CAD/measurement | Must not assume common mechanical fit |
| PCB target | Common where feasible | Common where feasible | Electrical and mechanical verification outstanding |
```

```markdown
|候选/来源|规格或测试数据|最小/最大/典型|条件|故障关联|可靠度/边界|
|---|---|---|---|---|---|
|NCR18500A specification mirror [S26]|典型容量2040 mAh、最低1940 mAh；3.6/3.7 V nominal；4.2 V charge、2.5 V cutoff；最大放电3.88 A|capacity min 1940 / typical 2040 mAh；最大电流3.88 A是规格上限，未代表实际项目可持续输出|容量测试标称0.388 A、25°C；放电最大值的温度/连续定义须回原版规格书|电芯压降、保护和端子阻抗可能导致马达启动欠压|规格镜像，中；待核制造商原始PDF与批次|
|NCR18500A独立测试 [S27]|0.39 A、2 A、4 A测试；约23–24.5°C；重复≥2次（通常3–4次）；文中报告2 A约1981 mAh、4 A约1940 mAh|报道点不是样本总体min/max/typical；测试样本的容量点仅代表该样品|ZKETECH EBC-A20，独立持架，休息1–1.5 h；具体cutoff见原文|较大负载下能量下降与电压曲线变化需结合本品门限测量|独立实验，中；不是本项目采购批次|
|Keeppower 18500-A3 [S28]|卖家列2C 4.5 A continuous、约3C 6.75 A/3 s pulse|页面给额定/单脉冲条件，不提供当前项目批次min/max分布|卖家规格页；未取得原厂datasheet确认完整温度/保护条件|若脉冲条件/保护板能力错配可能导致掉压、保护切断|二手/低-中；不作为定型依据|
|Keeppower P1850C3 [S29]|保护型按钮顶端18500，最大外形约18.5×52.4 mm，卖家列4 A|页面容量典型/最小需对具体SKU复核；保护板型号及trip曲线未知|商家产品页，保护板集成|外形超出裸电芯名义尺寸、保护电路可能在马达峰值切断|二手/低-中；只作外形和规格线索|
```

```markdown
| Metric | Min / max / typical | Test condition | Failure relation / value-to-fault | Source / confidence |
|---|---|---|---|---|
| Capacity spec mirror | minimum 1940 mAh at 0.388 A; typical 2040 mAh listed in model title/secondary listings | Spec mirror states 25°C and 2.5 V endpoint for capacity tests [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | Capacity cannot be equated with motor pulse capability; low SOC/cold resistance may cause MCU reset or driver UVLO | Candidate-spec mirror; medium, exact original revision unverified |
| Nominal / charge / cutoff voltage | 3.7 V nominal / 4.2 V charge / 2.5 V cell discharge cutoff | NCR18500A spec text [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | 2.5 V is cell test cutoff, not a verified product protector threshold | Mirror text; medium |
| Max discharge entry | 3.88 A | The spec’s line says max discharge; duration, temperature/SOC, and continuous/pulse meaning are not given in that line | Must not claim 3.88 A continuous. Motor leads ~2 A stall are also unmeasured; system pulses still require exact cell and protection validation | Ambiguous source field; medium-low |
| Cycle-life test current | 1.94 A continuous to 2.5 V, at 25°C, with ≥54 min criterion | Explicit test statement in same mirror [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | This supports only that specified cycle-life test condition; not a 3.88 A continuous rating | Spec mirror; medium |
| Independent capacity points | At 0.39 A near 2100 mAh; 2 A: ~1981 mAh/6.9 Wh; 4 A: ~1940 mAh/6.5 Wh | One reviewer’s sample, EBC-A20, self-made holder; charged per stated spec; rest 1–1.5 h; 23.0–24.5°C; each test at least twice, usually 3–5 repetitions [S31](https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/) | No published population range/lot traceability; capacity results do not prove safe pulse temperature or PCB operation | Independent test/review; medium for that sample, low generalization |
| Internal resistance | Reviewer reports ~38±1 mΩ at 1.94 A fully charged; spec mirror OCR shows “≥100 mΩ” AC 1 kHz at 50% SOC | Different methods/conditions and potential OCR/identity issue [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf), [S31](https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/) | Conflict makes resistance unsuitable as a design limit; use 38mΩ and 100mΩ only as sensitivity points | Conflicting secondary/spec mirror; low-medium |
| Protection threshold scenario | 2.75 V assumed only | No exact BMS/protection IC or trip delay/tolerance evidence found | At OCV 3.0 V, I=2 A, R=38mΩ ideal sag 76mV, load 2.924V (174mV over hypothetical 2.75V); at R=100mΩ load 2.800V (50mV over). Contacts/temp/aging can consume margin | Arithmetic exact under assumptions; threshold unverified |
| Bulk capacitance | 220µF user scenario | Constant 2 A, permitted droop 0.5 V, ideal C only | `t=CΔV/I=55µs`; excludes ESR/ESL/tolerance and is too short to bridge a millisecond-scale motor event | Conditional calculation; not device measurement |
```


## C. Failed-link CSV logs — verbatim

### T10_万向拨指夹紧适配器

```csv
url,attempted_utc,tool,error,replacement_or_followup,previously_recorded_attempted_utc,attempt_date_audit
https://globallocksummary.pages.dev/catalog.json,访问日期未核,fetch_page,"Root-path URL failed; llms.txt indicated /data/catalog.json, which loaded successfully. No data recovery failure remains at the corrected endpoint.",https://globallocksummary.pages.dev/data/catalog.json,2026-10-16,早期尝试日志原记录2026-10-16；原始时间戳不可独立核验，原值保留。
```

### T1_SwitchBot_Lock_Pro

```csv
url,attempted_utc,tool,error,replacement_or_followup,previously_recorded_attempted_utc,attempt_date_audit
https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page,Failed to fetch page; web search returned indexed snippet only.,FCC exhibit index and internal photo exhibit S2/S3; SwitchBot manual exhibit S4,2026-10-16,早期尝试日志原记录2026-10-16；原始时间戳不可独立核验，原值保留。
https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page,Repeated exact URL and www URL fetch failed; web search returned indexed article excerpt; archive search did not locate an applicable snapshot; manual mirror and FCC exhibits used as partial replacements.,https://manuals.plus/switchbot/lock-pro-smart-digital-door-lock-for-keyless-entry-manual; https://fccid.io/2AKXB-W3500000,2026-10-16,早期尝试日志原记录2026-10-16；原始时间戳不可独立核验，原值保留。
https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page,Failed to fetch page on exact-URL retry during this turn.,"FCC exhibit 7077761 text captions (not image pixels), manual mirror and prior indexed search excerpt only; no 20 kgf-cm claim treated as verified.",2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page,Correct user-specified URL failed; www-prefixed and http exact-path retries also failed. Search query restricted to exact path returned no results. Search query for article title/phrase returned indexed full-text excerpt associated with canonical-looking no-/teardown/ URL; no redirect/canonical metadata was obtained from the unavailable requested page.,Treat excerpt as secondary only; see S14. No actual torque test/ratio or photographed teardown evidence.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://web.archive.org/web/*/https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page,Wayback calendar page explicitly reports URL not archived.,No archived page recovered; retain FCC text-layer captions only; photo pixels unreviewed.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
```

### T3_竞品拆解与FCC

```csv
url,attempted_utc,tool,error,replacement_or_followup,previously_recorded_attempted_utc,attempt_date_audit
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,fetch_page,Exact HTTPS article URL returned Failed to fetch page on initial and repeat requests.,No article text available; do not infer teardown contents.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://www.tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,fetch_page,www-prefixed exact URL returned Failed to fetch page.,No alternate host content recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
http://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,fetch_page,HTTP exact URL returned Failed to fetch page.,No protocol alternate content recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/?amp=1,访问日期未核,fetch_page,AMP query retry returned Failed to fetch page.,No alternate article representation recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/amp/,访问日期未核,fetch_page,AMP path retry returned Failed to fetch page.,No alternate article representation recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/?output=1,访问日期未核,fetch_page,Output query retry returned Failed to fetch page.,No alternate article representation recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/,访问日期未核,fetch_page,Domain homepage returned Failed to fetch page.,No site navigation/index available.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/wp-json/,访问日期未核,fetch_page,WordPress REST root returned Failed to fetch page.,No API metadata/search results available.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,metadata inspection,"No response HTML available; meta description, canonical, alternate, Open Graph, redirect target and link references cannot be extracted.","Metadata is unavailable, not empty; no canonical or mirror URL could be recovered from page markup.",2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://web.archive.org/web/*/https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,fetch_page,Wayback Machine explicitly reports this URL has not been archived.,No archive capture recovered.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
site:tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,web_search,Exact-path query returned no results.,No indexed exact article/cached text found.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
"""diy-smart-lock-yale-philips-teardown""",访问日期未核,web_search,"Exact slug query returned unrelated Yale removal/how-to guides, not the target article.",Search output is not target article content.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
"""DIY Smart Lock Yale Philips Teardown"" ProBots",访问日期未核,web_search,Phrase query returned unrelated smart-lock removal/how-to material; no exact ProBots target.,No identifiable repost/mirror found in results.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
site:youtube.com ProBots Yale Philips smart lock teardown,访问日期未核,web_search,Video query returned unrelated Yale support/removal/install videos; no matching ProBots video or subtitle result.,No video/subtitle substitute found.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,fetch_page + web_search + archive,Corrected URL direct fetch failed; exact-path search returned no results; search index returned a same-title article under the no-/teardown/ path; Wayback reports no capture.,"See T1 failed_links.csv/sources.csv. Indexed text is secondary; article is FCC analysis, not physical teardown.",2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/,访问日期未核,web_search indexed result,Search index returned article content associated with this URL. Direct page fetch was not performed in this pass.,Secondary indexed text only; claims and limits in T1.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
```

### T9_Yale机械结构

```csv
url,attempted_utc,tool,error,replacement_or_followup,previously_recorded_attempted_utc,attempt_date_audit
https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/,访问日期未核,multi-step retry log,"Exact HTTPS, www, HTTP, root, WP REST, Wayback, exact-path/title search and video search retried; no article/archive/repost/video recovered. Metadata unavailable because no page HTML.",See T3 failed_links.csv for per-step results. No ProBots content claimed.,2026-12-03,原记录2026-12-03基于项目/沙箱时钟；Arena会话日期2026-10-16冲突，原始时间戳不可独立核验，原值保留。
```
