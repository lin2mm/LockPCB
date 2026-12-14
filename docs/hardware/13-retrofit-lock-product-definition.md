# Retrofit Smart Lock — 产品定义与 EVT 产品化路线

- 日期：2026-12-14
- 状态：产品级概念基线 / 内部工程计划；用于从电机控制板扩展到整机后装锁。不是已确认的客户需求、成品规格、认证结论或量产 BOM。
- 上游/下一阶段工件：`01-requirements.md`、`06-system-decomposition.md`、`09-reference-derived-inputs.md`、`11-bom-decision-tree.md`、`12-multi-vendor-chip-landscape.md`；EVT-A 台架工作包与采数工具见 `14-evta-prototype-workpack.md`
- 商业边界：首年投入低于 US$100k 等值；欧洲作为首个试点区域，但国家跟随首个合格 OEM/ODM 机会；美国、中国及全球作为后续对照。继续做桌面研究与内部工程验证，不访谈、不联系客户。

## 1. 成品方向：先定一个“可装到门上”的具体产品

### V1 建议概念 — 室内侧钥匙驱动型 retrofit actuator

一个安装在门内侧的电池智能执行器，夹持/固定在现有锁芯/钥匙区域，通过适配器转动现有钥匙或内侧旋钮；门外机械钥匙与现有锁体继续工作。第一款样机优先聚焦**一种明确地区/锁具族的接口**，而非宣称 universal。

V1 首选研究“室内侧覆盖现有钥匙”的欧规 Euro-profile cylinder 路线，理由是可最大限度保留原锁芯与门外机械钥匙，且有公开竞品安装/兼容资料可作为工程对照。此只是原型产品定义，不代表欧洲所有门都用该规格或该方案一定可行。

**机械安全前提：**若内侧插入钥匙后会阻止门外钥匙操作，则必须把 cylinder 的 emergency/danger function（另一侧有钥匙时仍能操作）设为兼容门槛，或另外设计经过验证的机械旁路。安装前必须验证门内外两侧、门未关/门已关、执行器断电/失效等状态下的手动操作路径。

### 竞品资料只作为“约束样本”，不照抄为本产品规格

- Nuki 的公开兼容指南说明其室内侧覆盖现有钥匙，限制包括钥匙厚度/突出长度、锁孔至门框/把手间隙、室内使用及 cylinder emergency function；指南给出的数值因产品型号而异。这些用于建立竞品对照量规，不是 LockPCB V1 的承诺值。
- SwitchBot Lock Pro 的公开手册/商品资料示例采用北美 single-cylinder deadbolt 内侧执行器，并通过多种 cylinder adapter/安装板适配。其用户手册也说明适配和安装步骤。北美 deadbolt 与欧规 cylinder 的安装界面不同，建议作为后续地区 SKU 分支，不混进 V1 欧规机械基线。
- 这些资料显示 retrofit 的第一性挑战是机械兼容和安装可靠性；不能仅凭电机/驱动器参数判断产品成败。

## 2. SKU / 架构分枝与本轮选择

| 路线 | 机械连接方式 | 好处 | 关键代价/风险 | 建议阶段 |
|---|---|---|---|---|
| **A. 覆盖现有钥匙（V1 候选）** | 底座固定在门内侧，对准现有钥匙；不同钥匙/门距用可换 adapter、spacer 或安装板 | 尽量不换锁芯、保留门外钥匙；对租住环境友好；可先做单门架验证 | 钥匙头形状/尺寸、伸出量、锁芯突出量、门框间隙、钥匙转矩、紧急功能决定兼容；胶贴/夹持保持力和长期蠕变需验证 | 先做欧洲兼容矩阵 EVT；若门型覆盖不足则缩窄适配范围，不扩大口号 |
| **B. 内侧 thumbturn 替换** | 拆下内侧旋钮，用 spindle/方轴/异形接口 adapter 传动，执行器固定于门面 | 不被钥匙头尺寸限制；可以形成较紧凑的驱动接口 | 需用户拆除现有五金；轴形/直径/长度复杂；装配错误和退租恢复风险更高；仍须保证断电时人手可操作 | V1 后候选：先收集样件并做 adapter feasibility，不与 A 共用强行通配机构 |
| **C. 专用智能锁芯/换芯** | 换成自带 motorized/electronic cylinder 的完整锁芯组件 | 执行器与锁芯可作为一个经过配对的系统设计；机械接口可控 | 不再是真正“不换锁芯”型 retrofit；钥匙、安全等级、尺寸、供货和售后范围变化大 | 不作为本轮主 SKU；若 V1 兼容率不足再作新产品路线评审 |
| **D. 北美 single-cylinder deadbolt** | 对内侧 deadbolt thumbturn 安装模块和支架 | 与美国 retrofit 生态和现有 deadbolt 接口相匹配 | 不适用于欧规 cylinder；门框、thumbturn 尺寸、螺丝间距及锁体品牌/型式形成独立矩阵 | 美国市场独立机械分枝；不承诺同一外壳/支架适配欧洲 SKU |

**本轮选择：**以 A 作为第一套可运行产品原型，B 作为 adapter 对照，C/D 暂不实现整机。第一版外观/壳体不做量产模具，采用可改的 CNC/3D 打印/机加工外壳及刚性测试夹具；关键受力支架须用具备可重复性的材料与紧固方式，不以脆弱装饰打印件进行寿命结论。

## 3. 产品系统边界（V1 产品，而非仅一块驱动板）

```text
用户手机（BLE 本地设置/授权命令）
           ↕
室内侧智能执行器
  ├─ 安全 MCU / BLE radio / secure boot 与固件更新策略
  ├─ 低功耗电源 + 电池/电量监测 + 可换电/充电方案（待选）
  ├─ 电机/减速箱 + 传动/离合/限位机构
  ├─ 位置/转数/电流观测 + door-open sensor（可选，但须明确是否需要）
  ├─ 机械底座 / cylinder-key adapter / 外壳 / 防拆与安装结构
  └─ 人机界面：本地按钮、状态灯/蜂鸣提示、配对/复位

可选附件（第二阶段）：外部 keypad / NFC / bridge / Matter 或智能家居接入
门外侧：保留原机械锁芯与钥匙；无用户确认前不加装门外电子部件
```

### V1 功能范围建议

| 功能 | V1 处理建议 | 需要验证/冻结的条件 |
|---|---|---|
| 上锁/解锁 | 手机 BLE 本地发命令；执行器做受限行程，返回成功/失败/不确定，不把“电机转了”直接等同“锁已安全锁好” | 锁芯旋转次数、方向、机械 stop、锁舌端点检测；开门/关门状态与锁芯状态分开处理 |
| 手动/紧急操作 | 门内侧尽可能保留手动旋转路径；门外仍用原钥匙。无电/电机卡滞须有无需 app 的可操作方案 | 机械旁路、离合/回驱转矩、钥匙 emergency function、故障注入测试 |
| 自动校准 | 首次安装/更换门后执行校准，保存方向、动作范围、机械端点特征；异常重复时重新校准 | 不应通过无限加大转矩或多次冲击来“强行校准” |
| 状态反馈 | 至少区分 command accepted / motion / completed / stalled / low battery / unknown；有独立门磁时区分 door open 与 locked | 传感真值对照；电流特征需跨锁芯/温度验证 |
| 电池管理 | EVT 同时测 4×AA 参考包络与一个可充电包络，但不在本文件冻结化学体系 | 满充/截止/低温/老化内阻、动作次数、漏电、充电安全和包装约束 |
| 连接 | 第一 EVT 采用 BLE 近场；不要求云端/桥接器才能本地开锁。远程访问和多生态接入放到后续决策 | 配对权限、owner transfer、丢手机恢复、offline 行为、OTA 安全/回滚 |
| 门状态 | 至少给外部磁簧/霍尔门磁预留安装位置与接口；是否随盒装入待成本/安装测试 | 门框材料/缝隙/磁场、安装偏差、误报率、低功耗和更换电池 |
| 防拆/恢复 | 配对期间可按物理键触发；复位需要本机物理动作并清除授权密钥 | 防误复位、二手转让、账户解绑、设备所有权证明与日志策略 |
| 耐用性/环境 | 室内安装作为 V1 假设，不声称室外、耐水或消防门适用 | 工作温度、湿度、跌落、静电、门震动、清洁剂/胶带老化与循环寿命须由目标地区/客户定义 |

**无线决策：**BLE-only 是 EVT 控制范围的建议，不是合规豁免判断。若设备通过手机/网关间接上网，产品组合可能落入相应 radio/cybersecurity 适用范围；最终需按销售 SKU、radio 模组、云/桥架构和投放日期由合规实验室/法务确认。Remote access、Matter、Wi-Fi、指纹/键盘不作为 EVT-0 的前置依赖。

## 4. 可测的产品化门槛（分开定义证据，不填虚构成绩）

| Gate | 证明对象 | 测试工件/量化采集 | 通过规则状态 |
|---|---|---|---|
| **P0 — 目标门/锁芯范围** | V1 到底适配哪类门、锁芯、钥匙 | 兼容检查清单；门/锁芯/钥匙量规；每个样件照片和尺寸；记录 cylinder function、门开启方向、把手/门框间隙、旋转圈数 | 需先挑选并冻结“目标锁具家族”；适配范围不得写成大而泛的“适用绝大多数门” |
| **P1 — 机械台架** | 执行器能否可靠转动真实锁芯而不卡死/损坏 | 可调转矩台、锁芯样本、转矩/角度/电流同步记录；寿命后检查松脱、磨损、回驱 | 转矩上/下限、卡滞保护、允许磨损、寿命循环数待规格/风险评审；先画样本分布再定门槛 |
| **P2 — 安装/拆除** | 普通安装者是否能无损完成并重复装对 | 固定脚本、不访谈；安装用时、错误率、安装后保持力、校准失败率；记录手/工具/螺钉/胶粘件使用 | 建议内部目标：在预先定义样件矩阵上，达到一次安装成功率 ≥90%、中位安装时间 ≤10 分钟；这是工程目标提案，不是市场承诺，需在下一次评审批准 |
| **P3 — 安全失效路径** | 电池耗尽、堵转、BLE 丢失、固件复位、传感器故障时，门不会陷入不可恢复状态 | 低电压边界、断电、卡滞、断线、brownout、升级中断等故障注入；逐一验证门内/外机械开锁 | 机械手动路径、钥匙功能和失败提示均需通过；失效安全产品定义待法规/客户风险评审 |
| **P4 — 电气/热/续航** | 电池与 motor driver 在完整锁动作中工作可靠、待机预算可行 | 真实锁芯负载与可调扭矩；新/中/末端电池、内阻/低温模拟、浪涌、关机电流、壳温/器件温度、动作电量；跨多个驱动枝对比 | 真实锁芯/电池尚未知，不写续航年数、电流限值或 IC 定型；按 09/11/12 台架矩阵 PASS/FAIL/N/V 记录 |
| **P5 — App/授权/固件** | 未授权手机无法开锁，拥有权可恢复，更新失败不砖机 | threat model、配对/转移、丢失账号、BLE 重放/距离误操作、密钥储存、签名固件与回滚、日志/数据最少化测试 | 安全要求和云服务边界待系统安全评审；不是仅靠 BLE 加密即可宣称“secure” |
| **P6 — EVT 产品机** | 多个整机样机可重复装配并跨机械、电气、固件门槛 | 至少 5 台同版整机工程样机；BOM/料号/固件/校准工具版本锁定；每台追踪装配与测试结果 | 达成后才考虑 DVT；并不表示认证或量产 BOM 已完成 |
| **P7 — DVT/PVT/上市** | 适用地区合规、制造和售后准备 | 认证实验室计划、DFMEA/PFMEA、IQC/ICT/FCT、维修与返修、包装/运输、电池法规和更新支持年限 | 实验室确认适用标准/测试范围、客户/市场选型和 unit economics 通过后另开审批 |

## 5. 机械兼容矩阵：EVT 现在就建，不等真实客户

先买/借合规的锁芯、钥匙、锁体和门板样件（只为内部测试，不联系潜客）。样本不是“市场份额代表性抽样”，而是为了发现接口 failure modes。

| 维度 | 第一轮样本/测量 | 风险与记录项 |
|---|---|---|
| V1 目标锁芯 | 2–3 种 Euro-profile cylinder 家族；标准双钥匙、带 knob、带/不带 emergency/danger function；不同室内突出量 | 实测外形、cam/turn 数、插钥匙后外侧操作结果；每种版本/批次追溯 |
| 钥匙/adapter | 直头/大塑料头/窄头、厚度/长度变化、不同 keyway orientation | 适配插入深度、夹持滑移、钥匙折弯/损伤、拔钥匙可用性；避免在未知材料上夹伤用户钥匙 |
| 门/五金几何 | 门板厚度、面板/玫瑰、把手/门框间隙、门向内/外开、邻近墙面 | 按关键点做 3D 量规；标注可装空间、安装面平整度、手动旋转空间 |
| 多点锁/动作复杂度 | 单锁舌、需多圈转动、多点锁/抬把手后锁定、反向开门 | 记录每次行程/时间/负载、用户是否需抬把手；第一代建议暂不覆盖需要手动抬把手才能锁门的配置，待独立验证 |
| 挂载方式 | 柱面夹具、门面支架、可移除胶贴两路线分别试 | 初始保持力、循环后位移、温湿老化、拆除残胶/漆面损伤；无试验数据不承诺无痕拆除 |
| 北美后续样本 | single-cylinder deadbolt，记录 thumbturn 形状、轴/螺丝孔距、把手/门框间隙 | 独立建立美国 SKU 接口量规，不能用欧洲锁芯矩阵替代 |
| 中国后续样本 | 常见智能锁内置锁体/电机接口及门体，不假设外置 retrofit 需求相同 | 先做市场/渠道桌面证据；进入产品样机前另做本地锁体适配和法规审查 |

竞品公布的尺寸只用于建立初始对比模板。EVT 的量规数值应由自家壳体/支架包络、真实装配公差、用户手动路径与测试样本决定；不能复制别家 30/40 mm 或 key length 数字当自家兼容宣称。

## 6. EVT 成品样机建议结构（先功能、后外观）

### EVT-A：台架 actuator

- 驱动板：从 `11-bom-decision-tree.md` 选择 2–3 个通过电压硬门的代表枝；各自留测试点和独立可换板，不共用错误的电流额定假设。
- 传动：12 V 或低压减速电机只是试验件候选，最终电机电压/电流由实测锁芯扭矩、效率、动作时间共同确定；同步记录驱动轴角度与锁芯角度。
- 电流/位置：外置分流/功率分析仪 + 角度编码器作真值；板载霍尔/电流特征算法先记日志，不一开始把单一信号用作安全判断。
- 机械：刚性 baseplate + 可替换 key/cylinder coupling；至少一种夹持固定和一种门面支撑方案；离合器/扭矩限制器可选，先以 bench test 评估是否需机械限扭。
- 控制：外部 MCU/逻辑分析仪可快速变更固件；完成正反转、受限行程、校准、限时、堵转、低电压和故障日志。

### EVT-B：封装与手机闭环

- 加入 BLE MCU/radio、物理配对按钮、状态 LED/蜂鸣器、电池包、外壳、安装件、门磁接口；手机可在近场完成 add / calibrate / lock / unlock / status。
- 设置“Door open / Door closed”与“Lock locked / unlocked / unknown”两个正交状态；没有门磁时锁舌可能已转但门开着，不能显示确定的“已安全锁门”。
- 加入防误触/短时操作/儿童误触策略，以及当地法规允许范围内的响铃和状态提示；门锁操作不依赖 cloud server。
- 保留 USB/UART/SWD 工程口但成品须锁定 debug access；生产密钥 provisioning、恢复和更新流程从 EVT 设计中一并考虑。

### EVT-C：小批可安装样机

- 固定同一版 3D/CNC 外壳、baseplate、adapter kit 和 BOM；做 5 台 build，追踪装配步骤、螺丝扭矩、胶贴批次和关键尺寸。
- 完成安装脚本、包装内兼容检查卡、QR 快速指南、异常/恢复说明；安装前告知不兼容门型，避免要求用户拆门/切削锁芯。
- 只有 P0–P5 通过后，才冻结壳体外观并决定 DVT 模具。未过项列表明确标风险和负责人，不通过软件掩盖机械接口错误。

## 7. 整机低功耗及商业设计权衡

| 选择 | 续航影响 | 成本/安装影响 | 当前建议 |
|---|---|---|---|
| 可更换 AA 电池组 | 易服务但体积较大；负载脉冲和电池化学/低温内阻需试验 | 盒体/电池门和更换动作增加体积；电芯用户自购或随箱决定物流规则 | EVT 作为 4×AA 公开参考对照，不先写电池寿命承诺 |
| 内置可充电锂电池 | 体积和外观可优化；长期自放电、充电周期和低温能力要评估 | 需 USB/磁吸充电口、防误插/进水、充电电子与运输要求；用户需要定期充电 | EVT 用安全的电池评估模块观察体积与续航 trade-off，不自制 cell pack |
| 无 Wi-Fi、BLE 本地控制 | 减少在线常驻耗电与云依赖，但用户需要近场 phone/备选凭证 | 首 BOM/软件/认证范围可能较小，但须完成 radio 适用性评估 | V1 推荐，支持本地人工钥匙；不可默认等于“免认证” |
| 内置 Wi-Fi / 远程开锁 | 连接和维护可能增加功耗 | 云、凭证恢复、安全更新、隐私和认证投入增大 | V1 暂不内置；如客户要求则重新做架构/续航和安全 gate |
| 随盒含 keypad | 可覆盖无手机/访客，但键盘自身电池/防水/安装增加问题 | SKU、库存、安装和认证复杂 | 第二阶段独立附件；V1 先证明机械执行和手机闭环 |

单位经济采用公式，不凭当前资料造 BOM 价：

`净出厂收入/台 – (机械件 + 电机/减速箱 + PCBA/radio + 电池/充电 + 装配/测试 + 包装/物流 + 退货/质保预提) = 单位贡献`

`可接受整机成本上限 = 目标净出厂价 × (1 – 目标毛利率) – 非 BOM 单位成本`

等目标净出厂价、毛利要求、年度量、渠道和地区认证费用有可追溯依据后，再把 A/B/C 芯片供应链及不同机械 SKU 纳入 03 市场经济模型。首年 < US$100k 预算内建议只做一种 V1 机械接口和有限小批试产，避免同时负担欧规、北美与中国三套模具/认证/库存。

## 8. 法规/产品安全工作流（先确定分类，不把标准名当“已合规”）

- **EU RED / radio cybersecurity：**若 V1 含 BLE 等 radio，确认无线设备 RED 适用范围、频谱、EMC/安全及按产品组合适用的 cybersecurity 要求。委员会网页说明 RED 2014/53/EU 与 Delegated Regulation (EU) 2022/30 对特定 radio equipment 类别的网络/个人数据要求；该法规适用日期为 2025-08-01。2026 年网页亦说明 (EU) 2026/339 将自 2027-12-11 起废止 2022/30，CRA 主要义务适用时间也在 2027-12-11；具体 SKU 跨期上市时须按投放日期重新核对法规与过渡条款。
- **EN 18031：**欧委会 OJ 发布 EN 18031-1/-2/-3 的协调标准引用并带有限制/例外；产品需要威胁分析、身份与授权、凭证/隐私、签名更新、安全储存和漏洞处理计划。让测试实验室评估具体 smart-lock + app + hub/cloud 组合是否在范围内以及受限条款，不自行宣称合规。
- **电机锁具性能：**EN 14846 涉及建筑用机电锁/电扣的耐久、强度、安全和功能要求，但本产品是 retrofit actuator，是否直接落入、与现有门锁/逃生系统如何划界需要实验室/法规专家按 V1 配置书面分类；不能以某竞品证书或现有锁芯证书覆盖整套装置。
- **机械锁芯/门体：**如果产品不改锁芯，不把本产品的测试与原锁芯 EN 1303/DIN 18252 认证混同；任何改装/夹具接触、消防门、逃生路径/ panic hardware 都需专项确认。
- **美国/加拿大后续 SKU：**按实际销售形态、无线模块和安装环境做 FCC/ISED radio、consumer product safety 和可能的 UL/BHMA/建筑规范范围判定；UL 294/UL 1034 不是所有住宅智能锁自动适用的一张通用证书。
- **电池/运输/电子废弃物：**确定可换电/可充电架构后，再做适用电芯、电池包安全/运输、包装标识、WEEE/电池法规/生产者责任和回收的国家映射。

**注意：**以上是法规任务清单，不是法律意见、标准符合性判断或证书计划承诺。产品销售形态、安装说明、radio/cloud 边界、门用途（住宅/公共/防火/逃生）决定测试范围。

## 9. 从当前工程状态到商品的 Gate Roadmap

| 阶段 | 工作/交付 | Exit evidence | 失败分流 |
|---|---|---|---|
| **现在 — Product definition** | 确认 V1 A 路线边界；创建门/锁芯/钥匙兼容量规；拉通 mechanic/electronics/firmware/app/compliance workstream | V1 产品边界、P0 样件矩阵、风险清单、第一版整机 BOM skeleton | 若欧规钥匙方案覆盖面/机械限制无法接受，转 B thumbturn adapter 或把地区范围缩小 |
| **EVT-A / 0–6 周（规划假设）** | 做台架锁芯夹具、2–3 枝电机驱动/执行器、可换 coupling；测转矩、行程、电流、卡滞、温升、低电压 | 单个代表性锁芯达到重复往返测试；测量日志/实物剖面；不夸大到门或用户现场 | 先重做机械传动/电机/扭矩控制，不急着加无线/云/新 IC |
| **EVT-B / 6–12 周（规划假设）** | BLE 板 + 电池包 + 快速外壳 + app 闭环；设备可配对、校准、动作、报告状态；整机安全故障测试 | P2 安装目标初测、P3 手动/断电路径、P4 电气/热证据、P5 安全基本威胁模型 | 机械接口或手动开锁失败时禁止客户试用；先调整硬件 |
| **EVT-C / 12–20 周（规划假设）** | 5 台统一版本产品样机；安装套件/包装/说明；多个门/锁芯兼容样本；初版制造测试治具 | P0–P6 证据包、可追溯 BOM/固件/测试、安装失败归因与成本报价假设 | 无稳定兼容范围、安装成功低或制造成本越界则暂停 DVT/开模 |
| **DVT** | 设计验证：目标地区环境、ESD/EMI、耐久/机械、radio、软件安全、包装运输和误用 | 实验室/工程报告、风险关闭、DFMEA/PFMEA、法规分类确认 | 不通过则改型/缩 SKU；没有测试报告不称 certified |
| **PVT / 首个试点** | 受控小批生产；批次追溯、FCT/校准、工艺能力、售后返修与固件支持 | 量产良率、安装退货、单位经济和客户试点验收均满足预先签字门槛 | 单位经济或售后负担不达标时停产，不用未收回市场/库存预算扩张 |

时间仅为草案规划窗口，不是对项目周期/客户交付的承诺。外壳、测试、认证、App 和电池设计会改变路径；先完成 EVT-A 验证再批准下一阶段预算。

## 10. 接下来立即做的 8 项内部工作（无客户联络依赖）

1. 从公开产品兼容指南整理一张不含竞品私有信息的通用门/锁芯测量表，注明本产品字段与竞品数值分列。
2. 采购/借用 2–3 种可追溯 Euro-profile cylinder + key + thumbturn 样本，其中至少包含 emergency/danger function 对照件；所有测试只在内部夹具进行。
3. 制作锁芯固定台和可调输出扭矩夹具；装一个编码器测锁芯轴角，固定电流、电池 VM 与角度的同步采集。
4. 定义可换 key adapter 的接口草图和 3D 打印尺寸快速迭代计划；先测滑移/弯矩/损伤，后做外观。
5. 以不同电机/减速比扫描锁芯锁止、解锁行程；driver 候选由 11/12 文件的 VM gate 选择，而不是挑最大安培值。
6. 做电池方案外形样块：4×AA baseline vs 可充电模组；记录体积/重量/维护流程，不提前定 cell chemistry。
7. 建立 BLE 状态机/安全需求草图：lock state/door state 分离、命令幂等、动作超时、本地手动优先、凭证添加/撤销和安全升级。
8. 向内部成本模型交付 BOM skeleton、3D 包络、测试/认证费用栏目和材料来源；价格等待可追溯正式渠道快照，不把网络价当量产报价。

任何外部样件购买仅是公开市场商品采购，不联系客户、不邀请访谈、不分享项目资料。下一轮应以 EVT-A 的实际锁芯/扭矩/电流数据写入 09/11/12，而不是先生成未经验证的量产原理图。

## 11. Sources (consulted 2026-12-14)

### Manufacturer/product fit documentation

1. Nuki Smart Lock Pro compatibility guide: https://nuki.io/en/products/product-details/smart-lock-pro-compatibility-guide
2. Nuki Smart Lock Go compatibility guide: https://nuki.io/en/products/product-details/smart-lock-go-compatibility-guide
3. Nuki Smart Lock Pro product page / installation and battery details: https://nuki.io/en/products/smart-lock-pro-5th-gen
4. SwitchBot Lock Pro official product and compatibility page: https://www.switch-bot.com/pages/switchbot-lock-pro
5. SwitchBot Lock Pro official US compatibility guide: https://us.switch-bot.com/pages/switchbot-lock-pro-compatibility
6. SwitchBot Lock Pro official angle support article: https://support.switch-bot.com/hc/en-us/articles/19289764991895-The-Lock-and-Unlock-Angles-That-SwitchBot-Lock-Pro-Can-Support

### Regulatory / standards scope references

7. European Commission, Radio Equipment Directive: https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/radio-equipment-directive-red_en
8. EUR-Lex, consolidated Commission Delegated Regulation (EU) 2022/30: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02022R0030-20231027
9. European Commission OJ summary, harmonised EN 18031 standards and restrictions: https://webgate.ec.europa.eu/circabc-ewpp/rest/download/069efbbf-0d53-4158-acf6-68f71f44b3c9
10. EN 14846 scope summary (Intertek): https://www.intertek.com/building/standards/en-14846/
11. UL Solutions standards category/application summary: https://www.ul.com/news/proper-application-ul-standards-controlled-or-delayed-egress-locking-devices-ul-294-1034

Sources describe named products and legal/standards scope, not LockPCB specifications. Verify live revisions and the applicable harmonised-standard list with a qualified lab before design freeze or market placement.
