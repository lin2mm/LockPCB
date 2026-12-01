# Competitor teardown and FCC records — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence
- SwitchBot W3500000 FCC index enumerates internal/external photos, manual, RF test report and metadata-only schematic/block diagram [S2]. This is a traceable teardown route, but pictures have not been dimensioned or component IDs confirmed.
- FCC is useful for RF identity/exhibit metadata, not a complete product BOM or mechanical validation [S23]. A filing document title must not be promoted to evidence of a component value unless the exhibit itself is inspected.
- Product support pages offer operational clues for Nuki and August (stiff door, jam, recalibration) but do not reveal their PCBs or motor current [S6,S8].
- The user-reported ProBots Yale/Philips fetch issue has not been reproduced in this pass; therefore it is not logged as an actual failed fetch. SwitchBot article fetch did fail and is recorded in this task's failed-links CSV.

## 设计师比较

| Platform | Direct evidence found | Teardown facts available now |
|---|---|---|
| SwitchBot Lock Pro | FCC mirror exhibits and support leads | Filing metadata; internal images not analyzed |
| Nuki | Manufacturer jam support | No PCB/BOM dimensions found |
| August | Manufacturer jam support | No PCB/BOM dimensions found |
| Yale | Assure Lock 2 manual mirror | No teardown image analysis |
| Aqara U200 | Manual archive and FAQ mirror | No PCB dimensions/component IDs |
| TTLock class | No model-specific primary teardown captured | Missing; avoid family-level generalization |

## 缺失项

- Exact model-specific PCB dimensions, layer count, SoC, H-bridge and sensing parts not found for all competitors.
- No reliable measured internal photos or component-level teardown extracted.
- ProBots Yale/Philips URL and exact error were not supplied/retested; no fabricated failure record.

## 建议后续步骤

1. Capture exact URLs/model IDs and retrieve FCC exhibits / official manuals for each chosen competitor.
2. Preserve PDFs, page numbers and marked image measurements; use calibrated reference dimension before measuring board geometry.
3. Separate verified text/visual facts from inferences, and populate competitor rows only with same evidence granularity.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
