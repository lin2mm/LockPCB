# T12 — Sciener/TTLock PCBA catalog and OnMicro BLE SoC reference

**首轮桌面证据包。** 资料来源包括用户指定的 Google Drive PDF、Sciener 官网和 OnMicro 官网。没有拆解 Sciener 实物 PCB，也没有证明某个 Sciener 型号使用昂瑞微具体芯片。

## 给设计师的结论

1. Sciener 的主板技术手册确实是与本项目高度相关的参考资料：它是 Hangzhou Sciener Intelligent Control Technology Co., Ltd.《智能锁主板技术手册》，覆盖多款 BLE/酒店/公寓锁板、模块、接口和尺寸图。用户提供的 Drive 文件链接在本目录 `sources.csv`。OCR/文本提取结果包含不同型号的电压、电流、接口及尺寸信息，但必须回到 PDF 对应型号页核对，不能跨型号抽取。
2. Sciener 官网产品目录在本轮重抓成功（sciener.cn 路径解析到 sciener.com），列 BLE module **SN-9243，24.5×29 mm** 及多款PCBA标题/尺寸。完整目录页文字抄录及未证实边界见 [`sciener_catalog_capture.md`](sciener_catalog_capture.md)；不代表PCB内部线路/BOM，也不表示可用于14×50mm项目板或retrofit锁。
3. OnMicro 官方资料显示其 OM6621 系列覆盖低功耗 BLE SoC；OM6621F 页面列出 QFN20 3×3 mm / QFN32 4×4 mm、1.8–3.6 V；OM6621P 更高资源版本有 QFN48 6×6 mm、QFN64 7.5×7.5 mm 等型号，具体可供电范围依型号不同。官方智能指纹锁方案页称 OM6621PW 可承载第三方指纹算法，并提到与赛脑等厂商/方案商的认可合作。但这**不能证明**任何一块 Sciener 指定 PCBA 装有 OM6621PW。
4. 用户将“主芯片优先昂瑞微”定为当前器件调研方向。它是选型偏好，不是已批准 MPN。现有项目的 1S 锂电输入线索最高可到 4.2 V，而上述 BLE SoC 资料列出的供电上限为 3.6 V；所以若所选电芯确为 1S Li-ion，不能未经电源方案核验就把电芯直连这些芯片，须评估稳压、静态电流、发射瞬态和低电量边界。

## 快速对比

| 项目 | 官方/资料记载 | 对本项目的意义 | 边界 |
|---|---|---|---|
| Sciener BLE module SN-9243 | 官网列 24.5×29 mm | 仅作面积/外形比较参考 | 不是 Sciener 样板拆解尺寸；不等于完整 14×50 项目板适配 |
| OnMicro OM6621F | BLE 5.1；1.8–3.6 V；QFN20 3×3 / QFN32 4×4 mm | 值得纳入低面积候选清单 | 实际 variant、引脚、外部 flash、SDK/认证、RF 及功耗需要核对 |
| OnMicro OM6621P | 高资源 BLE SoC；封装与供电依具体 suffix | 适合功能/算力需求更高的比较 | 体积与项目需求可能不匹配；不能不分 suffix 套用同一电压范围 |
| Sciener 202304 PCB 技术手册 | 多产品系列、接口图、电气参数及尺寸标注 | 建立竞品参数索引/查型号用 | OCR 会混页、表格顺序可能错乱；回查原 PDF 页图 |
| Sciener ↔ OnMicro | OnMicro 智能锁应用文章提到赛脑认可其方案 | 可作为行业方案合作线索 | 不证明当前目标 PCBA 使用昂瑞微某具体芯片 |

## 缺项与下一步

- 把 Drive PDF 中每个目标型号（例如 SN-9243、SN-9134、SN-9149 等）的页面截图/页码、型号、尺寸、电池和电机参数逐项校核；OCR 不能代替原页。
- 联系供应方或取得可公开拆解板：读取 BLE SoC 顶标、驱动器、晶振/天线网络、电源器件和 PCB 厚度；记录“丝印观察”与“BOM 确认”的证据等级。
- 明确用户重点要对标的 Sciener 锁类/板型，而不是把其所有酒店、指纹、门禁和挂锁产品混为同一设计。
- 对昂瑞微器件逐个 suffix 核对 datasheet、硬件指南、SDK/蓝牙认证、供货与开发环境；先做功耗/IO/封装/供电差异表，再决定是 SoC、模块还是现有 BLE 模组。
- 由于此产品目前是 BLE + 电机的小板，建议先比较紧凑型 SoC（如 OM6621F 的实际可用型号）与已认证模块的总面积/外围件/RF 风险，而不是只比较裸芯片面积。

细节见 [`detailed.md`](detailed.md)，来源和访问路径见 [`sources.csv`](sources.csv)。Sciener目录页本轮成功；赛脑PDF仍仅有聚合OCR文本，未完成原PDF逐页图像对照；不得称为“型号-尺寸-芯片逐页确认表”。示意图不是 Sciener 原理图/PCB 图；`code/audit_catalog.py`只核验目录抄录项和不误称芯片，不能替代手册原页人工校验。
