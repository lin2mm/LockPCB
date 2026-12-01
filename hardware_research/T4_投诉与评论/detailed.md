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
