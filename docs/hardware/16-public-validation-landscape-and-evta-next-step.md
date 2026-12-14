# Retrofit Lock — 公网实测核验、样件选择、OEM/供应商筛选与下一步

- 研究日期：2026-12-14
- 目的：按公开资料与内部工程判断，选择首个 Euro-profile key-over 台架样件；对网友/评测者公开实测逐项判证据；据公开资料筛选客户与供应商候选；把下一步落到 14 号 EVT-A 工作包。
- 状态：桌面研究和内部工程建议。**没有本项目锁芯/钥匙/电机/电池样件、没有采购、没有联系或访谈客户/供应商、没有本项目 bench data。**公开数据与本项目实测严格区分。
- 关联：`13-retrofit-lock-product-definition.md`、`14-evta-prototype-workpack.md`、`15-public-field-evidence-and-recommendation.md`、`docs/hardware/templates/evta-run-template.csv`、`scripts/analyze_evta_trace.py`、`17-evta-system-bom-and-budget-estimate.md`、`18-manual-torque-to-drive-board-gates.md`（手动 torque-angle / travel、motor selection、energy/current safety gates 与 DRV8833 R3/AISEN/BISEN 审核流程）

## 一、样件选择：首个 Euro-profile key-over 台架基准

### 推荐：ABUS EC550，30/30 mm，双侧钥匙圆柱，带 emergency/danger function（N+G）

公开零售目录当前列出具体变体：ABUS EC550 / 30-30 / VS / N+G，型号 10043493-01，货号 126346，报价 €26.08（含 VAT，不含运费），网页列配送 1–2 个工作日。页面同时列出 double cylinder、30/30 mm 和 emergency/danger function；其说明为另一侧插着钥匙时仍可从另一侧操作。作为**一种可追溯、可重复购买的台架锁芯**，这是当前最适合的 first specimen。

| 选择维度 | 公开事实 | 工程判断 / 选择理由 |
|---|---|---|
| 机械接口 | 欧规 profile double cylinder；具体 30/30 变体；零售页面给出两侧尺寸、N+G 功能 | 把工作量缩到一种真实 Euro-profile cylinder，不把“欧洲门”当作一个机构 |
| 紧急/手动备援 | N+G 型号标注另一侧插钥匙时仍可操作；需到样后用第二把钥匙做实体确认 | 对 key-over 方案是安全前置门；不能只信零售标注，样件登记时独立复核 |
| 可获得性 / 成本 | 公开店铺有具体 SKU/条码/价格/交付信息；该快照不是量产价或长期库存承诺 | 适合低成本 EVT 购样参考；文件只推荐型号，不代表已下单 |
| 钥匙/驱动适配 | 公开资料未给出本项目的 key-head adapter compatibility，也没有 Nuki/Tedee 在此具体 SKU 上的兼容结论 | **待试配，不视为兼容承诺。**先测钥匙厚度、头部轮廓、插入余量和 adapter 滑移；若形状不适合，仍保留同一个 cylinder 家族做轴/夹具测试，再评估 key-over adapter |
| 安全/市场代表性 | 属于公开销售的一个 Euro-profile 样件；没有市场占有率或欧洲覆盖率数据 | 这是 EVT 单样件基线，不是统计代表样本，也不是最终产品的目标门/锁芯范围 |

**取舍说明：**选择 EC550 的理由是具体 SKU、N+G 属性、价格和供应信息公开且便于复购；不是因为它已被证明适配本项目执行器，也不是说 dimple/reversible key 代表全部用户钥匙。它解决的是“第一只可测真实锁芯”的缺口，不解决兼容矩阵。钥匙外形不合 key-over 接口时，不允许锉削用户钥匙来制造表面兼容；应将它记录为 adapter 几何限制并另用可更换测试 coupling。

**现在的建议分支：**购买/领取 3 只同 SKU 做首轮样件（1 只静态基线、1 只 coupling/单次驱动、1 只保留对照）；如成本或供应限制只允许 2 只，则 1 只工作、1 只保留。第一轮不混入其他锁芯家族；完成 A0/A1/A2 后再补一只同家族不同尺寸，且不把 30/30 误当最终门型尺寸要求。没有实际采购授权前，不执行订单。

## 二、全网公开“实测”核验：扭矩、手动状态同步、Door/Lock 状态、Wh

证据标签：**A**=原厂数据/官方支持；**B**=具名媒体或实测作者的单品实测；**C**=个体论坛/消费者报告；**D**=宣传/聚合二手。等级表达“可支持的结论类型”，不表示所有数字都可横向比较。

| 问题 | 公网上可核实的实测/报告 | 能得出的结论 | 不能得出的结论 / EVT-A 应用 |
|---|---|---|---|
| 机械最大扭矩 | COMPUTER BILD 对 Nuki Smart Lock Pro 第 5 代测得约 **1.21 N·m**（Standard/Gentle）；Ultra 约 **1.28 N·m**（Standard/Gentle），高速 Insane 模式约 **0.90 N·m**。该文有具名测试、模式和数值，但未公开足够的测量夹具/不确定度细节。 | **B：独立评测中量到的执行器输出表现**，表明模式变化可改变扭矩，不是“速度越快就一定越有力”。 | 不是电流限流阈值、不是过载释放阈值、不是钥匙/芯体安全破坏值；不同量具/夹具与门锁条件未知，不能直接设为本项目 motor torque limit。用作 EVT 对照数值，自己仍须以标定扭矩传感器测锁芯/耦合端。 |
| 产品宣称扭矩与限扭不是一回事 | Tedee GO2 官方公开标称 1.6 N·m；Nuki 支持页公开说其 Smart Lock“works with a torque of 2 Nm”；这类数据均是**原厂规格/能力介绍**。旧一代 Tedee GO 有公开钥匙受力/断裂风险报道及降低驱动作用力的 firmware 更新报道；不能外推到 GO2。 | **A/C：**高扭矩是设备能够施加的力矩能力；存在钥匙/夹具风险时，扭矩需要受控，而不能只为“转得动”加大。 | 未找到可复核的公开第三方试验，测得某竞品实际 clutch/slip 的**释放转矩阈值**、钥匙塑性损伤起点或卡滞电流切断值。下文的 P0 限矩/停机都是我们的设计要求，不是用户已经实测验证。 |
| 手动内旋钮 / 外钥匙后状态同步 | Nuki 官方支持文档明确：门变涩/调整、或手动钥匙使用后，如果内外钥匙不是同步转动，可能丢失位置，需要重新校准；官方还警告极少数情况下丢位置后的校正动作会反方向转动，建议只在有人能现场核验时校正。SwitchBot 用户多次发帖称手动旋钮或外钥匙使用后失去校准；帖子固件/门型各异。 | **A + C：**手动操作可能打破“app 曾发出命令 = 当前锁位”的假设；至少需要测试人工改变之后的 state reconciliation。 | 不说明所有锁/型号/固件都有该问题，也不能把社区帖按帖数换算故障率。EVT 加“motor 部分行程 → 内侧手动转动 → 外钥匙操作（仅经 N+G 核验）→ 再发命令”交叉序列，要求状态无法证实时给 `unknown`。 |
| Door state 与 Lock state | Tedee Door Sensor 官方手册明确将“door open/closed”和“lock locked/unlocked”分开显示，并说明门磁用于抑制门开时自动锁定、门关后触发锁定。Nuki 官方也把 Door Sensor 作为独立门开闭信息。 | **A：**门是否关上与锁舌是否转到锁定位是两个不同物理事实，应独立表达。 | 门磁不能证明锁舌伸出或锁住；电机完成命令也不能证明门闭合。EVT 加四态组合 `door open/closed × lock locked/unlocked/unknown`，独立用目视/机械位置核验。 |
| Door Sensor 的延迟/错误 | Nuki 开发者论坛有 Nuki 4 + Bridge 用户报告连续开/关事件后状态滞后或保留旧值；维护者指出 App 轮询频率可能让 UI 看起来滞后，另有 beta firmware 修复讨论。 | **C：**传感、通信、应用 UI 与日志可能有不同更新时序，得记录事件时间和 source。 | 单一用户/特定固件/桥接组合，不能当作当前普遍故障；本项目要做开、闭、短时开闭、抖动、脱落、掉线和恢复测量。 |
| 用户实测电量/续航（非 Wh） | Notebookcheck 对 Nuki Smart Lock Ultra 的测试列电池标称 **9.7 Wh**，作者称四口之家密集使用略多于 5 个月；这是型号/测试配置下的续航观察。Haade 对 Tedee GO 测试披露产品由 Tedee 提供；作者在 9 天时 app 电量显示 94%，按每天低于 8 次动作推算约 150 天。T3 对 Nuki Pro 记录约 3 个月测试仍显示 32%，文章前后对已使用时长措辞不完全一致。 | **B：**这些是少数单一门/作者/固件下的 runtime 或设备 app gauge 观察；确有不同续航表现，动作数、门阻、网络连接会影响结果。 | **不是实测 Wh。**app 百分比未校准为剩余焦耳；Notebookcheck 的 9.7 Wh 是电池规格而非测试耗电量；Haade 的 150 天是按显示百分比外推，且样本只有 9 天。不能按 pack Wh / 自述月份倒算并宣称真实 Wh/day 或 Wh/动作。 |
| 网友测得 Wh/动作、锁电流与温升 | 在本轮检索到的有效来源中，**没有找到可复核的普通用户/评测者用功率分析仪同步公开 VBAT、电流、时间并积分出 retrofit smart lock Wh/动作的数据**；也没有公开的同型号电机/驱动器电流波形、stall current、锁芯端温升记录。找到的是电池规格、app 余量百分比、续航期、操作声音或主观发热叙述。 | 公开资料可支持“续航/负载/无线方式需要比较”的风险假设，Nuki 官方说明 Bluetooth 待机耗能低于 Thread/Wi-Fi，重门、频繁查询与低温会缩短续航。 | 对“用户实测 Wh 横向排名”本轮 **N/V（not verifiable）**，不要造表或伪精确值。LockPCB 下一步必须自己量 `VBAT × IBAT` 并积分 Wh，同时单独测待机 Wh/day；motor branch 测 peak/RMS current；温升用固定热电偶位置/环境温度而非手摸。 |
| 兼容性/安装实测 | TechReviewer 的 SwitchBot Lock Pro 单样件实测说校准用了多次，安装/设置总计不到 20 分钟；Techlicious 报告在一扇 1960 年代锁具上用原锁螺丝安装。SlashGear 报告一个美国 deadbolt 门没对齐，Pro 一次能动作，但评测者仍准备先拉门来减负。Nuki 官方兼容 guide 给的是型号化尺寸条件。 | **B：**可把校准、安装计时、固定方式、门偏位与救援动作纳入失效模式；安装、app 设置、calibration 应拆开记时。 | 都是单门实测或型号官方条件；美国 deadbolt 不能证明欧规 cylinder；短期一次成功不是兼容率、寿命或安全测试。必须回到 EC550 样件与后续门板夹具实际测。 |

### 对“全网用户测量”的关键边界

1. 公开用户报告更常见的是“几个月/电量百分比/卡住/重新校准”；硬件测试仪器、门型、负载、固件、电池包和采样口径通常缺失。
2. 电池容量（Wh）、实测消耗（Wh）、App 电量百分比、预计续航（月）是不同量，禁止互相替代。
3. 扭矩计测到的整机输出转矩不是安全限矩门槛；安全门槛须以钥匙/adapter/夹具在受控条件下出现滑脱、损伤与停机的数据制定。
4. 访谈、客户/供应商联系没有发生；本报告的“网友体验”只包括公开帖子、媒体样件评测和官方支持文章。

## 三、对外 OEM 客户与供应商选择（公开候选排序，不代表已合格/已承诺）

### 3.1 潜在客户：先选客户类型，拒绝把竞争品牌误算成已验证客户

| 公共候选 | 产品契合 | 主要机会 | 主要冲突/风险 | 桌面排序 |
|---|---|---|---|---|
| **Tedee / GERDA** | 最高：欧洲 retrofit key-turner、电池锁与 Euro-profile/双离合有关联，和本项目机构最近 | 可能作为技术 benchmark / 潜在联合开发或次平台对照 | 已有 GO/GO2/PRO 智能锁和 cylinder 合作，是直接竞品；公开资料未显示它正寻找外部 PCBA 或新供应商 | **第一技术参照，不是已验证销售机会** |
| **ABUS** | 高：公开 HomeTec Pro 是电池式门锁执行器；EC550 又是便于买到的机械样件 | 评估电池/门锁负载、维修/渠道/电机执行器产品差距 | 自有完整产品与品牌；未见公开采购外部 retrofit PCBA 信号 | 第二基准/低获客预期 |
| **Nuki / REHAU** | Nuki 有 key-over retrofit；公开报道另有 Nuki Smart Module 与门窗系统集成 | 品牌/门厂集成生态可帮助定义安装、状态与 OEM 接口 | Nuki 是直接竞品；REHAU 是门窗平台伙伴，不可当作 PCBA 买家 | 战略参照，不优先假定采购 |
| **FUHR / GU-BKS / Winkhaus** | 有电动多点锁与电机解锁产品，B2B 门厂集成属性高 | 若用户未来把项目转为门厂控制模块或电动锁体子系统，有平台集成空间 | 很多现有产品为 12/24 V 有线、完整多点锁体，和低功耗 key-over retrofit V1 不同 | 后续 adjacent market，不是当前第一 V1 客户 |

**本轮选择：**先把 **EU 门锁/安防 OEM 的 private-label/新产品团队**作为潜在付费试点客户画像；在公开已知名字中，Tedee/GERDA 是最高的技术匹配参照，但由于竞争关系，不把其列为最可能买家。若必须从现有具名候选选一个桌面“优先调查对象”，选 **ABUS HomeTec/智能门锁产品团队**作为产品平台/电池执行器需求对照，同时把商业成功概率标为低；原因是技术与电池产品相关但已有完整产品。当前没有公共证据支持任何一家已有采购需求、愿意付 NRE、愿意提供样件或愿意做 OEM pilot；“潜在候选”不等于“客户已合格”。国家仍不预先锁定。

实际获客优先顺序建议：
1. **第一画像：**拥有欧洲锁具/门五金渠道，但当前没有 key-over battery retrofit 自有 SKU 的中型品牌/门系统 OEM（从公开产品目录筛）；
2. **第二画像：**希望 white-label 现有成熟 retrofit actuator 的欧盟经销商/门禁方案商；
3. **第三画像：**上述既有智能锁品牌（Tedee/ABUS/Nuki）只作为差异化/平台合作假设，考虑竞争/供应链壁垒后低优先。

### 3.2 供应商：确定先买什么/谁作为下一步候选

| 采购/供应类别 | 本轮选择 | 公开依据 | 主要风险与评审门 |
|---|---|---|---|
| EVT-A 机械样件 | **先用 ABUS EC550 30/30 N+G（VS）** | W+M 公共零售页面给 SKU/条码/尺寸/N+G/当前价格，方便可追溯购样 | 零售价不是 OEM 报价；key adapter 适配未知；拿到实物后核真实型号、包装与双钥匙功能 |
| 欧规 smart lock OEM/ODM 供应商候选 | **Eleksec 作为第一家桌面供应商候选**，只进后续技术/供应链审核名单 | 公司公开产品包含 retrofit motorized lock D2、智能锁芯、accessory；自述可 OEM/ODM、有内部 testing lab、覆盖欧洲等市场 | 以上均为厂商自述，不能代替现场审厂/认证核查；同类 D2 可能与本项目直接竞争；可能涉及 IP/固件/云平台/数据归属/锁体接口依赖；没有询价、认证文件核验或客户引用验证 |
| 自研驱动 IC / PCBA | **暂不选定最终供应商/芯片**；继续国内优先的 A/B/C 路线并行，负载量测后选 2–3 个枝做同条件 EVT | 12 号文档已有 TI/国产器件/MPS 等公开电压、保护、供应线索；所有 motor 与锁芯负载数据仍未知 | 现在用竞品 1.2–1.6 N·m 输出数据去推芯片电流会误导；先量锁芯扭矩和 gear ratio，才能选电机电阻/堵转电流/驱动峰值 |
| cylinder 后续 ODM | 先不做定制 cylinder，不进入换芯路线 C | 30/30 公共零售样件够建立 first bench | 改芯会改变本项目 retrofit 概念与安全/钥匙管理范围；先证明 A key-over 接口，再讨论自有芯/配套钥匙 |

**供应商选择结论：**本轮采取“标准渠道买一只/几只现成机械锁芯 + 台架自研执行器”的快速原型路线；把 Eleksec 保留为未来若需 full OEM/ODM 的第一候选，但**没有接洽、没有选定供货合同、没有将其产品规格当作 LockPCB 规格**。低成本/国产优先不等于把安全关键机械、电控和固件全部交给未经核实的单一 ODM。

## 四、转成实际下一步：A0–A3 台架执行关卡

### A. 样件和记录

- 样件 target ID：`CYL-ABUS-EC550-30-30-NG-VS`（内部暂拟 ID）；实际到货后按实物标签、EAN/MPN、批次和照片登记。
- 建议样件 3 只同型号；可追溯从 W+M public SKU 126346 采购，公开价格快照 €26.08/只含 VAT + 运费，不是采购批准或报价承诺。
- 确认 emergency/danger function：室内钥匙插入，外侧第二把钥匙应能插入并转动；开门状态先做，确认后再在受控台架/门板做闭门状态。无法双向操作就停止，把该样本标 incompatible/样件错配，不强扭。
- 对 keyover 先记录刀片厚度、头部宽/长/厚、锁芯伸出量、内外钥匙方向和夹具轴线；不假设圆柱直径或竞品兼容模板适配自家 adapter。

### B. 手动基线及止损

1. 在夹具装好后，力臂 + 力计缓慢测 unlock/lock 两方向 force vs angle；至少 3 次，分别记启动峰、运行段、每个硬止点、转数与回差。
2. 计算 `T = F × r × sin(theta)`，同步记录 cylinder angle；同一型号重复性超出量具误差时查夹具对中/润滑/样品个体差异，不先报 motor torque。
3. 记录外侧第二钥匙在室内钥匙插入时的通行，确保只有在真实 N+G 工作后才进入电驱。
4. 设硬限流/超时和机械急停；钥匙弯曲、coupling 滑、cylinder 变形、外侧钥匙受阻、fixture shift 任一出现即停。竞品 1.21/1.28/1.6 N·m 不作为 LockPCB 电机/限扭设定。

### C. 电气/状态/热与续航

- A2 coupling 手动通过后才接马达；A3 初次点动限流，完整单次动作成功后再试锁芯负载。
- 每次同步捕捉 `VBAT, IBAT, VM, IMOTOR, angle, lock command, reported state, manual_operation`；用本项目 `scripts/analyze_evta_trace.py` 积分得到 **bench Wh per trace**，后续分成运行 Wh/动作与 sleep Wh/day。
- 温度传感器固定在 ambient、driver case、motor case、coupling/key/cylinder；台架先校准接触位置与响应。现阶段没有任何温度数值可填。
- 每一个软件动作/人工旋钮/外侧钥匙/门开闭动作都单独打 timestamp marker；状态不确定时记录 `unknown`，不让一次 command 被 UI 当作物理成功。
- 无线/云先不做；V1 依然建议 local BLE + manual route，低功耗比较要另外测 BLE sleep、轮询、Thread/Wi-Fi 连接场景后才选。

### D. 下一步 exit criteria

| Gate | 当前新增 exit evidence | 失败时处理 |
|---|---|---|
| A0 — 样件、安全夹具 | 3 个样件可追溯；样件钥匙与 N+G 手动检查通过；扭矩/角度仪表可用；护罩、限流和急停检查完成 | 不上电，修正样件/夹具/安全措施 |
| A1 — 扭矩/角度基线 | 双方向 3 次以上手动 force-angle / torque-angle；出示测量不确定度/重复性；外钥匙可用 | 排查夹具、样件、误差和门体负载定义；不挑大电机硬顶 |
| A2 — adapter/coupling | 插装不损坏 key/cylinder，低速手动反复行程无滑移，有断电手动脱离通道 | 修改 coupling 几何/材料/保持方式；不改变 cylinder 为适配件凑合 |
| A3 — 单次受限电驱 | 低电流/单次完整目标行程；原始 CSV、波形和测试版本齐全；未出现错误 lock-state 报告 | 停止循环、修正机械传动/电源/限流/位置检测 |
| A4 — 重复与功耗温升 | 预先批准循环数/环境/低压条件后，给出总 Wh、Wh/动作、静态 Wh/day、热点温升与重标定情况 | 未定义目标/样本与热边界之前不做“续航月数”结论 |

### E. 预算和权限边界

- 本文提供的是公开样件型号、零售渠道和价格快照，**不代替用户授权购买**；未进行订单、打款或供应商询价。
- 公开供应商候选只进入桌面审核；用户此前要求 no-contact 仍然有效，本轮没有联系或访谈任何客户、供应商或评测者。
- 首年预算仍低于 US$100,000 等值；样件/夹具/BOM/认证需要后续在预算口径确认后列入，不因零售价看似低而自动购置。

## 五、公开来源索引（查看日期 2026-12-14）

### 机械样件 / 客户候选与供应商

- ABUS EC550 精确型号、30/30、N+G、商品价格/交期快照：https://www.wplusm.de/en/product/abus-locking-cylinder-ec-550-9294/
- ABUS D6X 欧规 cylinder（作同品牌公开系列参考，不是本轮选择）：https://www.abus.com/int/Consumer/Door-security/Door-cylinders/ABUS-D6X
- 现有欧盟候选公司与基础评分见 `05-europe-customer-shortlist.md`；该短名单没有采访/采购信号。
- ELEKSEC OEM/ODM / retrofit D2 页面（供应商自述）：https://eleksec.com/
- ELEKSEC 官网 Terms of Service：规格/交易/质保/合规以单独协议和具体配置为准；仅用于界定尽调风险，不构成第三方核验：https://eleksec.com/terms-of-service/
- TTLock/Sciener 公开 smart-lock PCBA、软件与平台自述：https://ttlock.com/
- Nuki Smart Module / REHAU 集成公告（合作事实，不代表外采 PCBA）：https://nuki.io/en/company/press-releases/launch-smart-module-and-kp2nfc-white
- ABUS HomeTec Pro CFA3100 页面（现有产品基准）：https://www.abus.com/int/Consumer/Door-security/HomeTec-Pro-Bluetooth-R-door-lock-drive/HomeTec-Pro-CFA3100
- FUHR、GU/BKS、Winkhaus 等电动锁产品来源与筛选说明见 `05-europe-customer-shortlist.md`。

### 扭矩、同步/校准、Door/Lock 与 battery observations

- COMPUTER BILD Nuki Gen 5 Pro / Ultra 测得不同模式扭矩：https://www.computerbild.de/artikel/cb-Tests-Smart-Home-Nuki-Smart-Lock-Ultra-Pro-5-Generation-2025-Test-39129459.html
- Nuki 官方关于电机约 2 N·m 和门阻力影响电池（厂商说明，不是独立扭矩实测）：https://help.nuki.io/hc/en-001/articles/360017858157-Stiff-door
- Tedee GO2 原厂 1.6 N·m 和材料改进声明（市场宣传，不是独立应力试验）：https://tedee.com/introducing-tedee-go2-the-original-go-smart-lock-is-now-even-better/
- Nuki 官方 calibration / manual-key position-loss guide：https://help.nuki.io/hc/en-001/articles/7104608511761-How-to-calibrate-your-Smart-Lock
- SwitchBot Lock Pro 用户手动操作后丢 calibration 个案（版本/样件不同）：https://www.reddit.com/r/TrySwitchBot/comments/1eawjkw/lock_pro_recalibrate_daily/ ; https://www.reddit.com/r/TrySwitchBot/comments/1cstnkq/issue_lock_pro_and_physical_key/
- Nuki 用户报告状态错误/卡住（论坛个案）：https://www.reddit.com/r/homeautomation/comments/1dfmjvh/nuki_lock_shows_incorrect_state/
- Tedee Door Sensor 官方对 Door state / Lock state 分别说明：https://tedee.com/knowledge-base/tedee-door-sensor/
- Nuki Door Sensor state update 问题论坛讨论（旧 firmware / Bridge 组合，仅作 fault hypothesis）：https://developer.nuki.io/t/door-sensor-useless/30294
- Notebookcheck Nuki Ultra 电池 9.7 Wh spec + intensive-use >5 months reviewer observation：https://www.notebookcheck.net/Door-lock-with-Matter-support-universal-cylinder-and-quiet-brush-motor-Nuki-Smart-Lock-Ultra-review.1191481.0.html
- Haade reviewer Tedee GO 9-day app-battery observation / 150-day estimate; sample was provided by Tedee; not Wh-meter test：https://haade.fr/en/blog/test-of-the-tedee-go-connected-lock-and-accessories
- Nuki official battery/performance effects: https://support.nuki.io/hc/en-us/articles/19247328369425-Average-battery-consumption-of-the-Nuki-Smart-Lock
- Nuki Power Pack 12 Wh product data (older power pack generation; not Smart Lock Pro gen 5 capacity): https://help.nuki.io/hc/en-001/articles/4406552099857-Mounting-and-charging-the-Power-Pack-of-your-Smart-Lock

### 安装兼容实测

- TechReviewer Lock Pro 一个月使用、校准重试、<20 min setup：`https://www.techreviewer.eu/switchbot-lock-pro-review/`
- Techlicious SwitchBot Lock Pro 在 1960s 锁上安装和螺钉固定：`https://www.techlicious.com/review/switchbot-lock-pro-review/`
- SlashGear 一个北美 deadbolt 门对位不佳的体验：`https://www.slashgear.com/1563557/switchbot-lock-pro-review-smart-door-lock-apartment-simple/`
- Nuki 官方 Pro compatibility guide（只适用于 Nuki，不当作 LockPCB 规格）：`https://nuki.io/en/products/product-details/smart-lock-pro-compatibility-guide`

外部数据尽量用具名原文，不采信搜索结果里的 SEO/AI 摘要作为关键证据；论坛报告仅用于 FMEA，不推估概率。电池规格/百分比/续航和实测 Wh 分开记录。

## 六、本轮追加全网检索：网友报告、建议与决策对照（2026-12-14）

检索范围是围绕 **retrofit smart lock / Euro-profile cylinder / torque / current / temperature / battery-cycle / OEM-ODM** 的公开网页、具名评测、品牌支持页、开发者论坛和 Reddit/Tedee 用户社区做定向搜索，不可能证明“全互联网没有任何资料”。对搜索引擎摘要、内容农场、匿名聚合和无法打开的页面不作为关键结论来源；下面只记能够辨认来源性质的内容。

### 6.1 新增网友实测与证据边界

| 可追溯公开报告 | 原始报告内容 | 用户实测可支持的结论 | 与本项目建议的对照 |
|---|---|---|---|
| SwitchBot Lock Pro Reddit 个案，2024，帖子称固件 2.3 | 单个用户写道：首组电池在轻使用约 4 个月后耗尽；电量约 23% 时一次 night-latch 未释放，App 报 jam / emergency unlock，人工旋钮一度卡住；换电池和重新校准后继续用。之后又报告两个不同的 jam/误报场景和校准重试困难；另一个用户称可能手动操作触发。回复对是否已由 v2.3 修复有不同说法。无法 fetch Reddit 正文，但网页搜索结果返回帖子内容；所以保留作低置信、不可交叉验证个案。 | **C / 不可独立复核：**适合作为“低电量 + 受载夜闩 + 手动恢复 + jam 误报/校准”的失效注入假设；不能证明 Lock Pro 普遍缺陷，不能确认固件因果或发生率。 | 支持 EVT-A 的低压受载动作、真卡滞 vs 误报区分、手动操作后状态重核与故障恢复记录。不能据此写“需加大电机”，相反应同时检查机构阻力、供电下陷和状态判定。来源：https://www.reddit.com/r/TrySwitchBot/comments/1gp47wq/switchbot_pro_really_dont_like_manual/ |
| Tedee 社区 Tedee Pro 电池续航主题，2025–2026 | 具名用户报告一个 Tedee Pro 使用 3 个月到 15% 电量；配置含 Bridge、Keypad Pro、Door Sensor、auto-lock / Auto Unlock，并描述每次进出会用 latch 拉簧/门闩。另一位用户说其 4 周从 65% 到 51%；2026 另一位西语用户称约 4–5 次/日只拉 latch 时约 3–4 个月。没有电流仪/电池端数据、温度或完整循环计数；有人明确推测门负载/连接质量会影响。 | **C：**比单纯“几个月”多出一些配置和使用频率上下文，显示功能组合与 latch 操作应记录；多个相反 battery-gauge 个案说明个体门/使用差异可能大。仍是设备百分比与用户自述，不是同口径能量数据。 | EVT 日志明确记录操作定义（解锁、上锁、拉 latch、双转）、每天动作次数、通信/配件模式与门负载；以电池端 V×I 积分，不把 3–4 月换算为 Wh/动作或续航承诺。来源：https://community.tedee.com/t/tedee-pro-battery-life/612 |
| Nuki Smart Lock Ultra / PCMag 等具名评测的续航快照 | PCMag 页面搜索摘要报告约 1.5 个月测试后电量 58%，作者据此估计 3 个月以上；无法抓取其页面正文（HTTP 403），故不把型号代际、动作数或 Wi-Fi 条件写成已核事实。Notebookcheck Ultra 实测稿可正常抓取：报告标称 9.7 Wh 电池、四人家庭密集使用略超 5 个月，但没有公开循环总数和电池端放电 trace。 | **B（Notebookcheck）/待核（PCMag 摘要）：**只能用于实际续航范围与测试假设，不可推导 Wh/动作。 | 继续坚持 pack 容量、App 百分比、观察月份、实测 Wh 分栏。新发现没有推翻“缺可复算 Wh/动作”结论。PCMag 只列搜索线索，不列定量依据。Notebookcheck：https://www.notebookcheck.net/Door-lock-with-Matter-support-universal-cylinder-and-quiet-brush-motor-Nuki-Smart-Lock-Ultra-review.1191481.0.html |
| COMPUTER BILD Nuki Pro 5th Gen / Ultra 评测（已抓原文） | Standard/Gentle 模式 Pro 约 1.21 N·m、Ultra 约 1.28 N·m；Insane 模式约 0.90 N·m（原文相邻语境未充分说明该数值是否同时适用于两款）；第 4 代约 1.50 N·m 对照。 | **B：**有具体模式和量化扭矩，但测台细节/测量不确定度公开不足。 | 可作为外部 bench benchmark；不将它设成限扭值。加独立测力传感器、角度与 stop/fault cause。来源：https://www.computerbild.de/artikel/cb-Tests-Smart-Home-Nuki-Smart-Lock-Ultra-Pro-5-Generation-2025-Test-39129459.html |
| Nuki 官方 Stiff door 支持文章 | 官方说其锁“works with a force of 2 Nm”，并说门越涩，电机所需电流越高，续航越短；建议门关上时钥匙也应顺畅转动。 | **A / 原厂声明：**给出产品力矩描述及厂商对阻力/耗电的因果说明。 | 与用户续航报告方向一致但不能替代自有能量测量；该 2 Nm 不是第三方实测、钥匙损伤阈值或本项目规格。来源：https://help.nuki.io/hc/en-001/articles/360017858157-Stiff-door |

**本轮新增搜索没有发现可靠的公开锁芯电机电流波形、校准过的轴端温升曲线、或同步计数的真实 Wh/动作测量。**搜索中出现通用智能锁电流估算和 AI/SEO 技术文章，但没有可追溯到某具体型号/版本、仪器、采样设置和原始数据的测试方法，已排除，不作为电机/驱动选型依据。Reddit 403 或不可读取内容也降级为搜索线索；没有根据摘要扩展事实。

### 6.2 客户 / ODM 线索新增尽调条件

**Eleksec 仍是第一“可桌面尽调的 retrofit OEM/ODM 候选”，而不是已选定供应商。**其公开官网列有 retrofit motorized smart lock D2、电子锁芯和 OEM/ODM；但官网条款明确：产品图片/规格仅作一般参考，供应与交易要另签协议，最终规格以合同/PO 为准；平台可变更，产品认证和市场合规需按具体产品配置核实。由此将其从“看起来有能力”降格为“自述产品线与 OEM 服务存在、待验证具体交付与合规”。仍无独立审核、认证证书核验、客户引用或合作意向。

供应商路线选择保持：

1. **先 EVT 自研 key-over 机构/驱动，不外包安全关键控制。**先获取允许采购的 EC550 样件并测锁芯负载；不使用“供应商列有 OEM/ODM”代替实物验证。
2. **Eleksec：**作为一种可能的整机/ODM 商务线索，适合未来书面尽调其确切硬件版本、钥匙/锁芯接口、固件/API、低功耗原始数据、质量/追溯、目标市场合规文件、源代码/IP/data ownership、MOQ/NRE/质保。当前 no-contact，以上全是待授权后才执行的检查清单。
3. **TTLock/Sciener：**公开自述为 smart-lock PCBA + software/platform 解决方案，适合作为未来平台依赖/白牌路径的比较对象，不是机械锁芯/整机 OEM 的事实证据；需要单独判断共享 App/cloud、账号/数据控制、离线能力、BOM 与 API 费用，未证明适合低功耗 key-over 项目。来源：https://ttlock.com/
4. 新搜到的其它 OEM 网页大多是厂商自述、新闻稿或内容营销，产品以整门板锁、酒店锁、指纹把手为主，未比 Eleksec 更清晰地证明 Euro-profile key-over retrofit + 对外定制能力；因此不增补为优先候选。尚无公开资料证明任何客户需求、采购预算、MOQ 可接受度或合作意愿。

### 6.3 相对上轮建议：哪些强化、哪些仍只是工作假设

- **强化：**Door/lock state 必须分别报告；手动 key/旋钮后需要重新核验；受载锁芯必须同时测扭矩、状态、供电、时长和温升；电量百分比/months 不能换算 Wh；EU V1 按一个真实 Euro-profile cylinder 先做窄范围适配。
- **不变：**EC550 30/30 N+G 为第一台架 target；但仍待采购授权、到货核型号、N+G 双钥匙实测和 adapter 几何验证，不意味着最终产品兼容 EC550。
- **仍未证实：**LockPCB 的电机/限流阈值、实际用户门负载、锁芯安全边界、每动作能量、续航、寿命、温升和兼容率。外部报告只能触发测试项目，不能代替这些数据。
- **业务判断：**可见的头部 smart-lock 品牌多已自有相关产品，是更好的 bench comparator 而非近期已验证客户。真正较合理的假设客户是有当地锁具/门五金渠道但还缺 key-over 电池 retrofit 产品的品牌商、经销商品牌或 OEM 团队；尚未从公开信息中找到能证明具体购买意向的公司。

### 6.4 继续推进步骤（不触达外部）

1. **先锁住执行权限边界：**EC550 采购需项目负责人明确批准；没有批准，当前停在具体 SKU 和零售渠道研究，不下单。
2. **获准后样件登记 A0：**3 个同 SKU（不足则 2 个，一只工作、一只留样）；拍实物标签/钥匙/包装，核 MPN/EAN、尺寸、N+G，使用第二把钥匙做内侧插钥匙下的外侧操作验证。
3. **A1 手测基线：**分别测门开/锁芯空载与受载工况，力—角曲线、unlock/lock 启动峰、运行段、停点与回差；仪器校准、角度零点、力臂、夹具轴线写入 metadata。
4. **A2–A3 限能量：**可更换 coupling 手动测试无滑移后，再限流单次驱动；记录原始 CSV、锁态真值与 reported state、门态真值与 reported door state；任一不可确认写 unknown。
5. **记录电能和温度：**每个单动作独立 trace，长窗待机另 trace；电池端电压/电流同步积分，温度点固定在 driver/motor/coupling/key/cylinder，并留原始仪器文件；不以单个温度或一次动作推寿命。
6. **测试设计 review：**以 A0/A1 数据决定选电机齿比、电流保护候选与 coupling 结构；只有用户批准目标循环数/环境后才进入 A4，不把 Nuki/Tedee 外部参数当合格线。
7. **供应商尽调暂缓：**只有确认自研路线不足且取得用户授权后，才开展 Eleksec/平台方案询价、索证或供应商接洽；本次没有任何对外联系或样件请求。

更新 `14-evta-prototype-workpack.md` 的字段/SOP 已覆盖这一路线；系统级物料、估算方法和 A0–A4 分阶段采购门见 `17-evta-system-bom-and-budget-estimate.md`。上述文件仍是计划，不是执行记录；估算不构成采购授权。

## 七、本轮新增：锁具执行器电流/热、torque-angle夹具及OnMicro选项 (2026-12-14)

本轮检索回答的是此前“公开案例有没有同时给电流波形和热表现”这一缺口。结论：智能锁 DIY/应用案例能补上启动/运行/关断电流示例，但公开页面中仍未找到同一具名锁芯、同一电机、同一夹具的同步 torque-angle + current + motor/driver temperature 原始数据集。引用的数据绝不能拼成 LockPCB 参数。

| 来源与证据类型 | 报告/观察 | 采用方式 / 明确限制 |
|---|---|---|
| BCIT SmartLock 学生项目报告；原文称示波器 + 电流取样电阻测舵机电流，项目用两节AA及升压器，测试动作会导致 Arduino reset。 [报告](https://www.slideshare.net/slideshow/smartlockfinalreport/44049543) | 初估舵机峰值约0.5 A，实测最高峰 1.3 A；报告其他段落记 loaded peak 约0.8 A；3 V 输入/5 V 输出升压方案能力约0.45 A。 | 是公开项目实测叙述，不是目标有刷电机/锁芯测量；同一报告不同数值语境须分开记，不能把0.8和1.3 A合为单一规格；没有对应温升曲线。可转化为验证升压器瞬态、逻辑复位与事件同步的测试项。 |
| Hackster/GreenPAK SLG47105 smart-lock作者工程演示，3 V regulated motor rail。 [文章](https://www.hackster.io/IrynaBilyk/diy-smart-lock-motor-driver-with-voltage-regulation-e08b23) | 作者给启动约100 ms、最大电流约310 mA、RMS约208 mA；启动屏蔽约150 ms、一个 overcurrent stop threshold约290 mA；文章另称6 V/3.6 V输入下 PWM约50%/83%以维持约3 V电机电压。 | 有项目级数据和电路/波形解释，但未给校准N·m、样本数/不确定度或温度记录；阈值是作者本机设置，不是产品安全限值。 |
| Power Electronics News/Dial​og-GreenPAK application example，四节AA设计样例；另有 [Hackster walkthrough](https://www.hackster.io/greenpak/smart-lock-motor-driver-with-battery-discharge-compensation-214bf3) | 6.0 V时启动约2 A、约200 ms后下降；文中列6.0 V no-load RMS约170 mA / turn-off threshold 620 mA，3.6 V no-load约127 mA / 460 mA，3.0 V loaded example约310 mA / 670 mA；有100 ms启动堵转检查和阈值随状态调整。 [文章](https://www.powerelectronicsnews.com/integrated-smart-lock-motor-driver-with-dynamic-overcurrent-detection/) | 应用工程示例，非独立竞品评测；“turn-off current”是例程配置而非电机堵转本征值/通用限值；电压/负载条件不同，不得横向拼阈值。无对应温升资料。 |
| Hacker-project qualititative report: Smart Lock with ESP32/BLE/Android. [Hackster](https://www.hackster.io/mircemk/professional-grade-smart-lock-with-esp32-ble-and-android-e28404) | 报告改装标准尺寸机械锁、ACS712堵转过流停机、软启动屏蔽和实验校定制动脉冲/阈值/连续样本数。 | 适合形成控制状态机和假触发验证清单；未给可追溯标定曲线、样本统计或热数据，不作为电流数值来源。 |
| REV Robotics NEO locked-rotor controlled test (robotics motor, not lock actuator). [Test method/results](https://docs.revrobotics.com/brushless/neo/locked-rotor-testing) | 公开不同受控电流下失效时间、控制器限制和内部温度读数；指出温度传感器相对绕组温度有滞后，结果非保证值。 | 不作为本项目候选电机或阈值；只支持“堵转能量必须短时受控、壳体/内置温度不等于绕组真值”的试验设计提醒。 |
| ENDUTEQ cylinder lock tester and IMADA torque-angle system instrument literature. [ENDUTEQ](https://enduteq.com/en/norm-tests/cylinder-lock-tester/) / [IMADA TAA](https://www.forcegauge.net/pdf/taa_e.pdf) | ENDUTEQ描述双侧钥匙旋转、钥匙插入滑台、循环和电机电流代理负载记录；IMADA TAA公开2 kHz torque-angle acquisition及自身仪器精度。 | 证明可使用受控夹具采曲线/循环，而非目标锁芯测量或设备推荐。先由手动基线确定传感器量程和接口；当前未采购/联系设备商。 |

### 证据与工程建议对照

- **网友/作者实测：**BCIT以及Hackster项目报告为具名项目记载；应用工程示例为来源方具体测试/电路案例；均非LockPCB实测。保存原条件、测量对象及限制，禁止把个案当作候选电机datasheet。
- **厂商/仪器资料：**OnMicro器件功能和IMADA/ENDUTEQ测试设备能力属于官方/供应商公开陈述，不代表第三方验证目标性能；REV locked-rotor数据属于其指定样机/控制器与条件的受控测试，不能平移到小型有刷锁电机。
- **工程建议：**启动blanking只能通过真正常规起动与卡滞样本的分布分离来确定；至少记录启动峰、稳定负载段、受控端点/堵转、反向、低电压/等效内阻、供电跌落、motor/driver温升与位置真值。首版以硬件限能量与短时停止兜底，软件阈值只作附加保护；未测试不冻结数值。
- **客户/供应商筛选：**无新增公开资料足以证明客户购买意愿或某具体电机供应商的锁芯适配。下一步桌面筛选应要求供应商给带负载条件的 motor torque-speed/current curve、stall current、允许 stall duration/thermal data、gearbox backlash/life、工作电压/温度、样件版本可追溯性；客户需求则以锁芯/门态/钥匙功能与集成边界作筛选。现阶段不联系任何人。
- **获取步骤（仅计划，不外联）：**在用户另行授权后先登记锁芯与门况、手动测双向 torque-angle；再按测得曲线筛2–3个有完整数据的候选电机；向合规渠道取样并保留批次/数据手册；安全审查通过后在限流/护罩/急停治具记录同步电流、角度、VBAT/VM、motor/driver/key/cylinder温度；以受载和低电压样本更新设计。当前未采购、询价、申请样件、客户访谈或开展实测。

### BOM工程状态

本轮将控制层扩展为四家并行 SoC 路径：OnMicro **OM6626B**、TI **CC2340R5**、Nordic **nRF52832**、Silicon Labs **EFR32BG22**（10/11/12/17/18号文档）。公开规格说明这些候选都有 BLE/控制外设，但没有一个可替代独立电机 H 桥。第一轮功率级台架暂用外部有线控制；BLE SoC 需在同一测试口径下比较休眠电流、复位默认态、PWM/ADC、RF共存和SDK生命周期后才选一颗集成。OM71353 是另一路可选 buck：官方列 3.5–28 V、最高 5 A、570 kHz、137 µA 静态工作电流及 2.4 µA 关断电流；由于产品 rail/低负载效率/电池寿命影响未验证，不纳入基线。确切价格/库存/SDK/EVB/参考布局仍未确认，成本不计预算；无外联或采购。BLDC 三相桥与有刷 DC H 桥继续分开决策。

电机/供电暂定推进方向：先筛有完整曲线、温度与减速箱寿命资料的可逆有刷 DC gearmotor；不锁电机 MPN。3.7–6.4 V仅作为 TI TIDA-00757 四节 AA 对照窗口，不是 LockPCB 电池定案。目标锁芯“扭矩预计值”仍不能从用户/竞品文章推成项目实测；把 UAP ZL 报告的 0.15 N·m durability load、1.5 N·m operation criterion 用作量具与测试方法参考，不等于日常阻力或 LockPCB 需求。电流观察计划为覆盖约 0–2 A 参考区间，但不据此冻结保护阈值；motor current trip 和热限值仍 unset，需选定电机及实际 torque-angle / voltage / winding-temperature data 后推导。

TI TIDA-00757 的 Rev B schematic/BOM PDF 已通过在线文本抽取审阅：BOM 明确 R3=0.1 Ω 1% 0.5 W 1206；schematic文本识别出 DRV8833、AISEN/BISEN 与 bridge输出标签，但文本抽取不能呈现线图连线；下载的本地原理图文件、可生成网表的源 CAD及R3逐网验证尚缺。故 R3/AISEN/BISEN审计保持 **INCOMPLETE / NO-GO**，不能声称 R3 功能已确认。当前环境未找到 KiCad 工具，项目也没有 `.kicad_sch`、`.kicad_pcb`、netlist、Gerber；本轮未生成/审核 CAD 或安排制板，未实测、询价、采购、外联或申请样片。只有取回确切 revision 的源设计资源、绘制项目 schematic、生成网表并逐 pin/net 审核、跑 ERC/DRC 和电热审查后，才能放行 Gerber/打样。详细材料见 `docs/hardware/18-manual-torque-to-drive-board-gates.md`。

### 7.1 本次后续检索：锁芯标准测试锚点、电机用户实测和打样决策 (2026-12-14)

| 证据分类 | 公开内容 / 可复核条件 | 可用推论与边界 |
|---|---|---|
| **独立实验室 cylinder test report** | Exova Warringtonfire 2014年为UAP Ltd测试型号ZL、50×50mm Euro profile cylinder。样品1/2的EN1303:2005 durability测试在0.15 N·m resistive torque下循环100,000次、每cycle/key通过360°；报告还记载正确钥匙在不超过1.5 N·m下应可操作，且给出温度测试条件。原始PDF可查：[UAP/Exova report](https://uaplimited.com/wp-content/uploads/2018/02/En1303-Cylinder-Report.pdf)。 | 这是另一款具名锁芯的合规/耐久实验，不是目标EC550/LockPCB测量。0.15 N·m是耐久测试加载值；1.5 N·m是操作验收上限，不是平常转矩/目标需求，也没有公开连续torque-angle样本。只可用于选定可覆盖约0–1.5 N·m的量测范围、并确保低端分辨率和过载余量；0–2 N·m是夹具/传感器候选，不是锁芯估算值。 |
| **TI官方智能锁参考设计** | TIDA-00757 Rev C：4×AA 3.7–6.4V，有刷电机，50mA平均 / 2A peak；条件还限定事件率/LED/无线工作。测试数据描述其自有design。 [TI page](https://www.ti.com/tool/TIDA-00757) [Guide](https://www.ti.com/lit/pdf/TIDUBV3)。 | 对评估系统量程提供参考：可让台架电流测量覆盖sub-amp到约2A峰值级，附外部限流和急停。不能推导本项目分流/过流点，因为该设计所配电机、机构、电池源阻抗不相同。 |
| **TI E2E用户论坛（具名操作者自述，非独立实验室）** | 一个DRV8837 + 4×AA门锁项目帖子记录约5.8V供电下stall测量1.6–1.7A，电机端电压约1.4V；fresh cells时另测总包电压6.2V无载、stall时3.64V包电压和2.0V motor voltage；不同电机在该电路里表现不同，作者也称有约3.8A datasheet stall motor。 [TI E2E thread](https://e2e.ti.com/support/motor-drivers-group/motor-drivers/f/motor-drivers-forum/862839/drv8837-need-help-and-clarification-on-designing-for-stall-torque-and-current)。 | **网友实际台架记录**，但仪器/探头带宽、取样误差、夹具与样本复现不足；能说明供电压降和电机电阻会让stall电流远离理想规格，不能当LockPCB读数或目标锁限流阈值。 |
| **Hackaday作者个案** | 欧洲锁芯DIY作者描述三个完整转数，6kg servo曾数次成功后塑料齿轮损坏，缺少阈值/位置检测时机构也有损坏风险；其电流传感器ADC数据有噪声。 [Project](https://hackaday.io/project/11917-smart-lock)。 | 有真实项目机制/失效教训，支持机械止动保护、方向/行程确认、噪声过滤和减速箱失效观察；无校准的N·m、电流/温升曲线。 |
| **客户/供应商筛选更新** | 检索没找到公开客户购买意向、LockPCB目标样件load data或已合格供应商。 OnMicro官方公开目录列无线连接SoC和模拟电源类，未找到有刷/BLDC power-stage part；OB6617/OB6627/OB6625检索结果属于 **On-Bright/昂宝电子**，非昂瑞微OnMicro。 [OnMicro catalog](https://www.onmicro.com.cn/) [On-Bright OB6617](https://www.on-bright-gz.com/chipdetail/cid/21/id/183.shtml) | OnMicro继续作为控制/BLE可选路径筛；电机功率级需独立器件，当前不将昂宝产品错列成OnMicro料号。若未来单独筛On-Bright，需独立评估电机算法/反转、低速起动/保持、供电窗、电流/热保护及SDK，不代表适配本项目。没有外联。 |

**量化估算结论（必须区分估计与实测）：**

- 锁芯：目前可提供的是测量仪器量程候选0–2 N·m和测量步骤，不能给出 LockPCB 的真实转矩曲线。100 mm 力臂下，0.15 N·m=1.5 N，1.5 N·m=15 N，2.0 N·m=20 N；仅为换算帮助，不是负载预测。
- 电流：建议台架探头/采集量程覆盖约0–2 A作为参考设计比较能力，不把它设为硬件限流点。现有来源差异从约0.29A软件/应用阈值到2A启动峰值、论坛测量的1.6–1.7A stall，说明不能选一个跨设备“LockPCB电流限值”。保护阈值必须等目标电机/锁芯、供电窗、阻抗和波形齐全后估算并测试。
- 温度：未找到可用于目标电机的相同条件 winding temperature/time 数据；外壳温度不能代替绕组温度。当前无数值热限值，须依所选电机/驱动数据手册与同步温升测量确定。
- 实测曲线：公开来源不能“替代开展LockPCB实测”。任何合成的角度/电流/温度点如未标为simulation/derived都会伪造事实，因此本轮没有生成伪曲线或填入测量表。

**参考板放行决策：NO-GO for fabrication。**本地仓库无 `.kicad_sch`、`.kicad_pcb`、netlist、Gerber、BOM-verified schematic。公有TI资料能核实DRV8833 AISEN/BISEN分别接电流检测电阻或GND；TI EVM指南给出每桥0.15Ω对应约1.33A示例，但这并不证明TIDA BOM中的R3=0.1Ω在待制作板上的具体网络功能或并联配置。须先取回并锁定TI原理图/布局版本，绘制项目原理图、生成netlist、人工逐网核R3/AISEN/BISEN、保护公式/容差、铜皮热路径，再经工程审查。所有项完成前不发布Gerber、不下制板单。详细门控见 `18-manual-torque-to-drive-board-gates.md`。

### 7.2 后续电池路径与首级驱动决策 (2026-12-14)

- 并行路径：1S Li-ion → protection → DRV8833PWPR → 合规低压有刷电机；2S Li-ion → protection → 直接驱动（仅当motor rating覆盖8.4V）或 OM71353 buck → DRV8833 H-bridge → motor。OM71353是异步降压转换器而非H桥；其官方VIN下限3.5V不能覆盖1S全电压窗，因此1S枝排除。
- 首级H桥决定：EVT bench candidate采用DRV8833PWPR，初测仅populate单桥。0.40Ω/1% sense shunt给约0.396–0.606A/bridge硬件chop范围（VTRIP/resistor tolerance only）；这是受控台架起点，不是最终LockPCB电流阈值。测试时仍必须有current-limited bench supply及物理断电。
- 热：只冻结电热审查目标，估算DRIVER TJ ≤125°C @40°C provisional ambient；motor winding温限未定，因为motor尚无MPN/rating/thermal constant。它不是产品热限或通过记录。
- TIDA R3：TI TIDA BOM/文本提取不能证明R3 pad-to-net。额外查阅TI DRV8833 EVM显示其R5/R6为AISEN/BISEN各自0.15Ω至GND，但这是不同设计，不能代替TIDA schematic。本项目新网表拟独立使用双sense电阻，TIDA原板R3仍 **INCOMPLETE**。
- KiCad获取：检查了公开 GitHub release 的KiCad 9.0.7 AppImage（214,189,248 bytes，SHA256发布值），但 `gh release download` 和 API asset endpoint都跳转到未放通的 `release-assets.githubusercontent.com` 并返回EOF。未安装成功，无 schematic/PCB/netlist/Gerber，无ERC/DRC和电热release review。**Fabrication NO-GO** 仍是当前状态。细节见 `19-cell-topology-and-provisional-drive-decision.md`。
