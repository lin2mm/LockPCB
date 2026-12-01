# Small smart-lock PCB comparison — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence inventory
Public filing exhibit indexes and product support sources identify documents, but no competitor PCB dimensions or layer counts were extracted from calibrated images in this pass. Whole-lock dimensions are not PCB dimensions. FCC exhibit presence is not proof of board outline [S2,S23].
Project baseline is an existing 14×50 mm, 1.20 mm board-outline/thickness input recorded in the repository mechanical baseline. This is a project file/source statement, not fit validation for either cell series or housing. Research target: document known/unknown board-area, radio, motor drive, sensing and battery input on comparable exact model/version; don't estimate from product photos.

## 设计师比较

| Board | Outline/layers | Motor/radio/sensors | Evidence state |
|---|---|---|---|
| Project board | 14×50 mm, 1.20 mm stated baseline | Project architecture includes BLE/motor; fit/actual routing must be checked | Existing project input; not verified fit |
| SwitchBot Lock Pro | Not measured | FCC internal photo exhibit exists; content not analyzed | Unknown [S2,S3] |
| Nuki/August/Yale/Aqara | Not measured | Official support/manual evidence only | Unknown [S6,S8,S10,S11] |

## 缺失项

- Comparable measured PCB dimensions, layer count, component list and antenna keepout not found.
- No board photos with a verified scale or teardown measurement workflow.
- No fit comparison between project board and battery variants.

## 建议后续步骤

1. Measure only physical PCBs from specific model/revision, including thickness, flex, connectors and keepouts.
2. Record PCB dimensions separately from enclosure dimensions; identify layer count only from direct evidence.
3. Check project 14×50 outline against native CAD and cell/enclosure interfaces before claiming co-location fit.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
