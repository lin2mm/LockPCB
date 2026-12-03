# User reports and complaint evidence — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Scope and method
This is a source-mapping deliverable, not a statistically representative review study. Manufacturer support content establishes known troubleshooting categories, not incident prevalence. Nuki names stiff door/obstruction and battery check; August names adapter mismatch, mechanical freedom and recalibration [S6,S8].
No denominator-based sample of Reddit/Amazon/Home Assistant complaints was collected in this pass. Consequently no frequency, cold-weather incidence, key-damage rate or comparative reliability ranking is reported. User anecdote cannot establish root cause; record model, region, date, cell type, temperature and whether manual movement was stiff before coding a complaint.


## 设计师比较

| Theme to code | Evidence in this pass | Frequency conclusion |
|---|---|---|
| Mechanical binding / alignment | Explicit OEM troubleshooting themes for Nuki and August [S6,S8] | Prevalence unknown |
| Low battery / warning | Nuki FAQ and other manual leads [S7,S12,S13] | Cross-brand thresholds not comparable |
| Cold conditions | Lockin manual snippet mentions temperature caveat on reserve estimate [S13] | No controlled cold complaint corpus |
| Key torque / breakage | No verified complaint dataset | Missing |
| Battery chemistry/cell | Candidate cell docs are not competitor usage evidence | Missing |

## 缺失项

- No review corpus, date window, sampling rule or denominator collected.
- No verified user reports linking key force to a specific product failure.
- User report retrieval and quote permission/attribution rules remain to define.

## 建议后续步骤

1. Collect dated, model-specific public reports; de-duplicate reposts and preserve source URLs.
2. Use a fixed codebook (symptom, trigger, load state, temperature, manual key unaffected, remediation, confidence).
3. Report counts only as sampled corpus counts, never population prevalence.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## Exploratory manually coded anecdote units (not 100-review sample)
Coding status: **5 narrative fragments** identified from two indexed public threads; full comment URLs/content and user context are incomplete, so these are low-confidence examples and excluded from prevalence statistics. No evidence that each represents an independent confirmed failure.

|fragment|product/context|coded symptom|candidate trigger|reported remediation/outcome|key-force evidence|confidence/source|
|---|---|---|---|---|---|---|
|A1|SwitchBot Lock thread|Repeated jam/overturn, recalibration needed|User speculates cells may read high unloaded but sag under motor load|Recalibrate; later fresh cells reportedly improved for several days|Not stated|Low; user allegation, S14|
|A2|SwitchBot Lock thread|Unlocking jam despite app battery display high|Possible battery impedance (author hypothesis; not load-tested)|Changed cells; short-term improvement reported|Not stated|Low; S14|
|A3|SwitchBot Lock thread|Lock sometimes does nothing/position calibration issue|Someone operates with mechanical key is proposed by poster|Recalibrate|Not stated|Low; S14|
|A4|Nuki Ultra thread|Motor blocked/motor noise and intermittent lock movement|User reports bolt/door mechanics and firmware possibilities, no independent diagnosis|Recalibration/firmware/support replacement discussed|User reports physical key available in one case; no measured force|Low; S15|
|A5|Nuki Ultra thread|Physical control button reportedly jammed and device unavailable|Reported after repeated use; root cause not established|Support ticket/replacement reported|No key damage measurement|Low; S15|

This is not an acceptable T4 deliverable: 5 narrative units vs **minimum 100 distinct, de-duplicated, model/date-specific reviews**; no double-coder agreement, sampling frame, region/temperature/cell metadata, or source archive. Do not compute percentages or claim these represent product reliability. The minimum-vs-maximum-vs-failure comparison cannot be made from anecdotes because no measurable current, temperature, torque or voltage values accompany the reports.

## Unified case table (values absent from each anecdote are explicitly unreported)

|Indicator|Minimum|Maximum|Typical|Test conditions (temperature/voltage/cell/door-load)|Observed failure|Numeric relation to failure|Specific source|Reliability|
|---|---|---|---|---|---|---|---|---|
|A1 report values|未报告|未报告|未报告|temperature/voltage/SOC/cell chemistry/door load all unreported; only poster hypothesis of loaded sag|Repeated jam/overturn; calibration issue|No paired measurement; causal relation unknown|[SwitchBot public thread](https://www.reddit.com/r/TrySwitchBot/comments/19dnrol/Switchbot_Lock_jamming_battery_issue/)|User allegation, low|
|A2 report values|未报告|未报告|未报告|temperature/voltage/SOC/cell chemistry/door load unreported|Reported jam despite app showing high battery|No loaded voltage measured; cause unknown|[SwitchBot public thread](https://www.reddit.com/r/TrySwitchBot/comments/19dnrol/Switchbot_Lock_jamming_battery_issue/)|User allegation, low|
|A3 report values|未报告|未报告|未报告|temperature/voltage/SOC/cell chemistry/door load unreported|Position/calibration issue|No numerical data; key operation is only proposed context|[SwitchBot public thread](https://www.reddit.com/r/TrySwitchBot_Lock_jamming_battery_issue/)|User allegation, low|
|A4 report values|未报告|未报告|未报告|temperature/voltage/SOC/cell chemistry/door load unreported|Motor blocked/noise/intermittent motion|No torque/current/temperature pair; multiple possible causes|[Nuki public thread](https://www.reddit.com/r/Nuki/comments/1u01hsg/Motor_Blocked_Again_a_nightmare/)|User allegation, low|
|A5 report values|未报告|未报告|未报告|temperature/voltage/SOC/cell chemistry/door load unreported|Button/device reportedly unavailable|No numeric measurements or verified key breakage|[Nuki public thread](https://www.reddit.com/r/Nuki/comments/1u01hsg/Motor_Blocked_Again_a_nightmare/)|User allegation, low|

These are five short exploratory narrative summaries already in the local research packet, not verbatim comment text. The corpus has no 50 or 100 source-backed quote records; exact first-50-comment return is therefore unavailable and must not be fabricated.
