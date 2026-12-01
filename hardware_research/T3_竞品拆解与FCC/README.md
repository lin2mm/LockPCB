# Competitor teardown and FCC records

**状态：桌面研究/证据整理完成（本轮）；实物测试和兼容验证未完成。**

## 给设计师的结论

- SwitchBot W3500000 FCC index enumerates internal/external photos, manual, RF test report and metadata-only schematic/block diagram [S2]. This is a traceable teardown route, but pictures have not been dimensioned or component IDs confirmed.
- FCC is useful for RF identity/exhibit metadata, not a complete product BOM or mechanical validation [S23]. A filing document title must not be promoted to evidence of a component value unless the exhibit itself is inspected.
- Product support pages offer operational clues for Nuki and August (stiff door, jam, recalibration) but do not reveal their PCBs or motor current [S6,S8].
- The user-reported ProBots Yale/Philips fetch issue has not been reproduced in this pass; therefore it is not logged as an actual failed fetch. SwitchBot article fetch did fail and is recorded in this task's failed-links CSV.

## 对比表

| Platform | Direct evidence found | Teardown facts available now |
|---|---|---|
| SwitchBot Lock Pro | FCC mirror exhibits and support leads | Filing metadata; internal images not analyzed |
| Nuki | Manufacturer jam support | No PCB/BOM dimensions found |
| August | Manufacturer jam support | No PCB/BOM dimensions found |
| Yale | Assure Lock 2 manual mirror | No teardown image analysis |
| Aqara U200 | Manual archive and FAQ mirror | No PCB dimensions/component IDs |
| TTLock class | No model-specific primary teardown captured | Missing; avoid family-level generalization |
## 证据边界与缺项

- Exact model-specific PCB dimensions, layer count, SoC, H-bridge and sensing parts not found for all competitors.
- No reliable measured internal photos or component-level teardown extracted.
- ProBots Yale/Philips URL and exact error were not supplied/retested; no fabricated failure record.

## 下一步

1. Capture exact URLs/model IDs and retrieve FCC exhibits / official manuals for each chosen competitor.
2. Preserve PDFs, page numbers and marked image measurements; use calibrated reference dimension before measuring board geometry.
3. Separate verified text/visual facts from inferences, and populate competitor rows only with same evidence granularity.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
