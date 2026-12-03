# Small smart-lock PCB comparison

**状态：部分桌面研究已整理；关键竞品/定量证据缺失，实物测试和兼容验证未完成。**

## 给设计师的结论

Public filing exhibit indexes and product support sources identify documents, but no competitor PCB dimensions or layer counts were extracted from calibrated images in this pass. Whole-lock dimensions are not PCB dimensions. FCC exhibit presence is not proof of board outline [S2,S23].
Project baseline is an existing 14×50 mm, 1.20 mm board-outline/thickness input recorded in the repository mechanical baseline. This is a project file/source statement, not fit validation for either cell series or housing. Research target: document known/unknown board-area, radio, motor drive, sensing and battery input on comparable exact model/version; don't estimate from product photos.

## 对比表

| Board | Outline/layers | Motor/radio/sensors | Evidence state |
|---|---|---|---|
| Project board | 14×50 mm, 1.20 mm stated baseline | Project architecture includes BLE/motor; fit/actual routing must be checked | Existing project input; not verified fit |
| SwitchBot Lock Pro | Not measured | FCC internal photo exhibit exists; content not analyzed | Unknown [S2,S3] |
| Nuki/August/Yale/Aqara | Not measured | Official support/manual evidence only | Unknown [S6,S8,S10,S11] |
`code/board_envelope_audit.py` calculates gross/edge-inset area from the user-reported 14×50 mm board outline and an explicit hypothetical 0.5 mm all-edge keepout: 700 mm² gross, 637 mm² inset (91%). The keepout is an assumption only; no actual PCB placement/antenna clearance or competitor size is inferred.

## 证据边界与缺项

- Comparable measured PCB dimensions, layer count, component list and antenna keepout not found.
- No board photos with a verified scale or teardown measurement workflow.
- No fit comparison between project board and battery variants.

## 下一步

1. Measure only physical PCBs from specific model/revision, including thickness, flex, connectors and keepouts.
2. Record PCB dimensions separately from enclosure dimensions; identify layer count only from direct evidence.
3. Check project 14×50 outline against native CAD and cell/enclosure interfaces before claiming co-location fit.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
