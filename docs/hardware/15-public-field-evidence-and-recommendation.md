# Retrofit Lock — 公开实测/用户反馈证据与 EVT-A 设计更新

- 日期：2026-12-14
- 目的：把可检索的独立评测、官方兼容数据与公开用户故障报告变成具体原型测试要求；不把少量样本外推成失效率或市场普遍规律。
- 边界：仅桌面研究；未联系客户/供应商/测评作者；未买锁具、未做实际台架测试。公开评论用于**发现故障模式**，不能替代本项目实测或受控试验。
- 上游：`13-retrofit-lock-product-definition.md`；执行工件：`14-evta-prototype-workpack.md`、`docs/hardware/templates/evta-run-template.csv`、`scripts/analyze_evta_trace.py`

## 1. 证据分级方法

| 级别 | 资料类型 | 可以支持 | 不能支持 |
|---|---|---|---|
| **A — 原厂兼容/规格** | 原厂安装条件、产品页、固件/安全公告 | 兼容门槛、外形尺寸、标称电池/扭矩/说明书步骤、故障机制需验证 | 独立性能结论、量产失效率、第三方门适配 |
| **B — 具名独立实测** | 具名媒体说明具体门、安装步骤、试用时长或测量数据 | 识别真实安装步骤、试用期内行为和需要覆盖的工况 | 统计显著的可靠性、寿命或续航分布 |
| **C — 单个/论坛用户报告** | 消费者评论、论坛帖、公开客服往来 | 构造保守故障注入用例、发现疑似失效路径 | 故障率、某品牌普遍缺陷、所有固件版本均受影响 |
| **D — 聚合/SEO/AI 摘要** | AI 汇总、聚合页、无原始量测方法的二手文 | 仅作搜索线索 | 任何器件定型、量化失效率或安全结论；本表不以此类来源作为关键证据 |

## 2. 公开一手实测与用户反馈摘录

| 来源/型号 | 公开观察（按原文范围转述） | 证据级别 / 限制 | 导出的设计/测试动作 |
|---|---|---|---|
| T3，Nuki Smart Lock Pro 第 5 代 | 作者说实装使用刚过两个月、电量还剩 32%；文章总结约近四个月使用后才需要充电。测试持续时间与结论措辞略有差异。作者另报告门型虽不常见，借助调整仍安装成功。 | B；单作者、单门、低样本；是部分放电快照，不是完整充放电测试或电池寿命保证。 | EVT 同时记每次动作电量、连接模式、动作速度和锁芯负载；测试结果按实际使用次数归一，不照抄厂商“月数”。 |
| Techlicious，SwitchBot Lock Pro | 实测安装于一把 1960 年代锁具，使用原锁的两颗螺钉固定，作者报告安装少于 10 分钟；提示部分门型需要对齐；电池 9 个月为原厂宣称，文章没有 9 个月续航实测。 | B；明确了安装时间和样件，但续航不是作者实测；评测有联盟营销披露。 | 把“既有螺孔/锁体连接”列为独立固定路线；安装计时记录是否含 App 配对/校准，拆开机械安装与软件安装。 |
| TechReviewer.de，SwitchBot Lock Pro | 作者称实测约 1 个月；校准需几次尝试；从拆装到 app 设置不足 20 分钟；测试期间无意外失效，电机较安静；没有长期电池结果。 | B；一个样件、一个门/锁芯、短时间窗口。 | 校准错误和重复尝试作为 EVT 计数项；确认安装流程对门闩/锁舌位置的解释可复现；噪声加近场/走廊录音测量。 |
| SlashGear，SwitchBot Lock Pro（美国 deadbolt 安装样件） | 评测者称自家前门不完全对齐，原版 Lock 会卡；Lock Pro 在该门上能完成锁闭/解锁，但她预期负载较高，仍会先拉门协助。 | B；一个美国 deadbolt 门、主观行为描述，无转矩/循环量测；不能作为 Euro-profile 结果。 | 增加“平顺”及“受控偏载/门框轻微错位”台架对照；不把大电机推得动一次当成可接受设计，测扭矩/电流/温升与循环后漂移。 |
| Tedee GO（旧一代）历史事件 + GO2 原厂说明 | 2023 年独立报道记录旧 Tedee GO 曾有钥匙受力/折断投诉，随后有降低电机作用力的固件更新报道；GO2 原厂后来声明重做齿轮并改用碳纤增强内壳，仍标称 1.6 N·m。 | A + C：GO2 材料/标称数据为原厂自述；旧款事件为公开报道/单一型号历史反馈。不是 GO2 的失效证据，也不能确定旧款事件发生率或全部根因。 | 每个 coupling/钥匙试验加入受控限扭和停机；记录钥匙几何/材料、最大阻力、受力和外侧钥匙结果；不追求“能拧动任何卡锁”。 |
| 多个 SwitchBot Lock Pro Reddit 公开帖 | 多位用户报告手动转旋钮/外侧用钥匙后位置估算漂移、校准失步或需要重新校准；描述受多转锁芯/夜闩模式影响，报告版本、样件和结果不一致。 | C；论坛自选报告、重复用户/版本未知/固件可能已变更；不能推断故障率或当前版本仍有问题。 | 将“软件动作后—人工旋钮后—外侧钥匙后—再 app 动作”做交叉矩阵；若位置会漂移，产品需感知手动反驱或在动作前重新定位/校准并报告 unknown。 |
| Nuki 开发者论坛，Smart Lock Pro Gen 5 | 一位用户报告 shortest-locking-path 设置几天后丢校准；讨论回复说明位置感应分辨率约 10°，建议路径端点留有角度余量。 | C / 技术社区；非正式排障说明，且只针对一个 setting 和 firmware。 | 开发台架记录测量分辨率与锁芯真实角度；不把单个算法位置样本当精准绝对位置；改变最短行程、回差和低电池条件测试是否误报完成。 |

### 真实用户数据的正确使用

1. 报告只用于“故障模式/验收项目发现”；样本数小、门型和固件不同、消费者自选偏差明显，不估算用户失效率。
2. 电池“剩余百分比”是设备报告值，不等于经校准的放电量；只有同时记录实际动作次数、网络状态、环境温度、电芯化学、端电压和电流，才可比较电池能耗。
3. 量产前一定要对照某一具体产品世代与固件。旧型号、Pro/Ultra、欧规/北美版、评测日期和电池方案不得混成同一个数据点。
4. 原厂宣称、独立媒体记录、单个用户抱怨分列，禁止把“厂商 8 个月”改写成“用户实测 8 个月”。

## 3. 对供应商/产品方向的公开基准（未联络）

| 品牌/型号 | 公开边界 | 对我们 V1 的启发 | 需要避免的推论 |
|---|---|---|---|
| Nuki Smart Lock Pro (Gen 5) | Key-over retrofit；原厂写明 Euro-profile/部分 Swiss round cylinder、钥匙≤4 mm 厚、突出≤37 mm、特定门框/把手间距、emergency function；产品是内置可充电电池版本 | 可用作产品兼容检查表与安装包装信息基准；要单独考虑 Wi-Fi/Thread/速度设置对功耗影响 | Nuki 的产品窗口不能直接视为市场覆盖率或 LockPCB 的最终尺寸；其续航不能等同我们的预期 |
| SwitchBot Lock Pro | 依地区/型号存在欧洲 cylinder 与北美 deadbolt 安装方案；特定版本使用 AA；有不同支架和适配器 | 说明不同地区应做机械 SKU/安装套件，不能把美国 deadbolt 与欧规 cylinder 叫“同一 universal 接口”；螺钉固定、贴片、门磁的兼容性需分测 | 评测或官网“多数门可装”不证明 LockPCB 的安装成功率 |
| Tedee GO2 | Euro-profile key-over；原厂列 1.6 N·m 标称扭矩、3×CR123 系列、双离合/emergency function 要求，并称改进内部材料 | 重点对比紧凑性、可换钥匙适配器和限扭策略；可将其公开标称数据列入 bench 参考，不直接复制其 motor/torque | 标称最大扭矩不代表钥匙/锁芯安全边界；一个旧型号钥匙事故不能给 GO2 贴故障率标签 |

以上仅为公开产品页/指南与评测研究，没有向任何厂商询价、索取样品、确认授权状态或承诺采用其技术。

## 4. 调整后的 EVT-A 建议（更新 `14-evta-prototype-workpack.md`）

### 新增故障模式优先级

| 优先级 | 加入的场景 | 采集/判定 |
|---|---|---|
| **P0 safety** | 内侧插入动力钥匙时，从外侧用第二把钥匙操作；断电、执行器移除和电机卡滞时分别测 | Emergency/danger function 可用与否是产品兼容硬门；若不支持就不准把门外机械钥匙标作后备路径 |
| **P0 mechanical** | 钥匙头、钥匙杆、adapter、key slot 的夹持与滑移/弯曲 | 限制电机最大命令转矩/电流，并加被动 slip/clutch 或等效机械保护评估；最大数值须来自测量与样件强度，当前不编数 |
| **P0 state estimation** | 先用 actuator 转一部分，再人工旋钮/门外钥匙操作，再让 actuator 执行；另覆盖多转锁芯、门闩/夜闩和手抬把手多点锁 | 将 lock state 标为 locked/unlocked/unknown；门磁仅提供 door state；人工变化无法侦知时不报确定状态，测试自动重同步方案 |
| **P1 misalignment** | 门开/关、门闩对位/偏位、侧向预载轻/中/停机三档 | 用可调夹具施加载荷并测轴扭矩/电流/动作时间/壳温；不得靠无限增加电机功率掩盖门或锁芯故障 |
| **P1 installation** | 试装步骤、校准重试、适配件/支架更换、拆除 | 分别计机械固定、App onboarding、calibration 和 troubleshooting 时间；记录是否需要加工、额外工具或新孔 |
| **P1 power** | 不同门阻力、速度档、BLE/Wi-Fi 类功能和 4×AA/可充电候选 | 按实测电池端 Wh/动作及静态耗电比较；网评月数只作 sanity-check，不作为通过条件 |

### 新增测试序列

```text
手动平顺门开锁芯基线
   → 低阻无负载一次行程
   → 门关闭/锁舌受载的基准行程
   → 调整侧载/门闩阻力，测限流和停机边界
   → actuator 自动上锁/解锁
   → 内侧手动转动再自动命令
   → 外侧钥匙动作再自动命令
   → 断电后门内外钥匙/手柄恢复
   → 同步检查软件 lock_state、独立 door_state、编码器、motor current
```

每步重复对同一配置采迹，换 `branch_id`/`manual_operation` 注释保存；先做单个动作与安全停机，再做周期测试。出现钥匙变形、传动滑脱、夹具移动、外侧钥匙受阻、失步后软件仍显示“已锁”或电池/电机过温，立即判该台架配置 FAIL 并停测。

### 面向 V1 的推荐收敛

1. **Euro-profile key-over 仍作为 EU V1 基线**，但明确适配一个 cylinder/钥匙 envelope，而不是 universal；包装内做自测表并用实际测量提示不兼容门型。
2. **取消“只看角度/电流即可确认 locked”假设**。机械端点、编码器、外侧钥匙造成的人工状态变化均需纳入状态机；不能识别就报告 `unknown`，门磁和锁舌状态分开。
3. **将机械扭矩限幅作为设计要求，不选固定数值**。在可更换的 sacrificial key/coupling 上测试受载上限，再制定 product torque/current envelope；H 桥 OCP/TSD 是故障保护，不是钥匙防断或机构安全限扭的替代。
4. **V1 初版不追自动解锁**。先做用户明确触发的 BLE 上锁/解锁；自动解锁列为 Beta，测试误触发、手机定位/蓝牙丢失、家中多人和手动钥匙状态不一致。
5. **供电比较必须基于“每次动作的 Wh + 每日待机 Wh”**。V1 可换 AA 与可充电包都先用外形/电气样机测；不要用竞品的电池月数反推我们的电芯或续航承诺。
6. **客户/供应商路径目前仅公开研究**：如未来要联系 OEM、样机实验室或器件原厂，需用户另行明确授权；本轮不联系、不发邮件、不提交询价表。

## 5. 五类材料的项目状态与下一步

| 材料 | 当前记录/边界 | 交付或下一步 |
|---|---|---|
| 计划、计算脚本与公开参数 | 计划和 bench SOP 在 `14`；角度/扭矩/电流字段及模板在 `14`/`templates/evta-run-template.csv`；CSV 能量/扭矩/角度摘要脚本在 `scripts/analyze_evta_trace.py`。现有官方参数、竞品扭矩/电池/兼容窗口位于 `08–13`，一律为参考输入。 | 真实样件读数必须写 raw trace 与样件 ID；不反填估算值、不用脚本生成伪实测。脚本目前有 3 个 unittest，通过；它只做输入数据计算，不是 pass/fail 判定器。 |
| 全网已有用户/评测者实测 | 本文第 2 节列具名评测和个体帖子；已把短期单门评测、用户轶事、官方宣称分开。 | 仅作为 FMEA/测试假设，持续记录型号世代、地域、门/锁芯、固件和测试时长。不得由评论数量估算失效率。 |
| 我们的建议和分析 | 本文第 4 节提出机械限扭、人工操作后状态同步、安装时间拆分、Wh/动作 + 待机 Wh、EU V1 单一 Euro-profile 样件族。 | 这是当前工程建议，未经用户批准为正式产品规格；依据 A0–A5 样件数据再提交产品边界决策。 |
| 客户/供应商信息 | **当前为空：未访谈、未联络、未询价、未索样。**潜客 shortlist 仅为内部公开信息研究，不能称为客户需求或供应商报价。 | 保持 no-contact；待用户另行授权后才可设计 OEM 样机/器件询价计划。 |
| 下一步工作 | 目前是台架/记录工具准备状态，无采购、生产、真实锁芯/钥匙/夹具、电气或兼容测试结果。 | (1) 用户/项目负责人确认预算和采购授权；(2) 按 14 号文件登记 2–3 只可追溯锁芯/钥匙；(3) 先做 A0/A1 人工扭矩/角度与外侧钥匙核验；(4) 依样件加工可调安全夹具；(5) A2 coupling，再限流完成单次 A3；(6) 复核 trace 后评审是否进入 A4 循环测试。每个 Gate FAIL 即停，不直接扩大兼容承诺。 |

## 6. Sources (publicly accessed 2026-12-14)

### First-person/reviewer testing

- T3, Nuki Smart Lock Pro Gen 5, reviewer in a flat, 2+ months / reported 32% remaining battery, some adaptation needed: https://www.t3.com/home-living/smart-home/nuki-smart-lock-pro-review
- Techlicious, SwitchBot Lock Pro tested on a 1960s lock; <10 min installation; mount secured with original lock screws; manufacturer battery claim separated from test: https://www.techlicious.com/review/switchbot-lock-pro-review/
- TechReviewer.de, one-month SwitchBot Lock Pro hands-on; calibration retries, under-20-minute install/setup: https://www.techreviewer.eu/switchbot-lock-pro-review/
- SlashGear, one misaligned door where stronger Pro operated but reviewer cautioned about extra load: https://www.slashgear.com/1563557/switchbot-lock-pro-review-smart-door-lock-apartment-simple/

### Manufacturer specifications and support

- Nuki Smart Lock Pro Gen 5 compatibility requirements: https://nuki.io/en/products/product-details/smart-lock-pro-compatibility-guide
- Nuki Smart Lock Pro Gen 5 official product / battery context: https://nuki.io/en/products/smart-lock-pro-5th-gen
- SwitchBot Lock Pro official EU/US compatibility/product info: https://www.switch-bot.com/pages/switchbot-lock-pro ; https://us.switch-bot.com/pages/switchbot-lock-pro-compatibility
- Tedee GO2 original announcement of improved mechanical materials and 1.6 N·m motor: https://tedee.com/introducing-tedee-go2-the-original-go-smart-lock-is-now-even-better/
- Tedee GO2 official page and emergency-function/key compatibility: https://tedee.com/product-info/tedee-go2/

### Customer/forum anecdotes (hypotheses only)

- SwitchBot Lock Pro manual-operation/calibration drift user reports, 2024: https://www.reddit.com/r/TrySwitchBot/comments/1eawjkw/lock_pro_recalibrate_daily/ ; https://www.reddit.com/r/TrySwitchBot/comments/1cstnkq/issue_lock_pro_and_physical_key/
- SwitchBot Lock Pro/Ultra calibration and manual input discussion, 2025: https://www.reddit.com/r/TrySwitchBot/comments/1lcmspo/switchbot_lock_ultra_sadly_the_same_calibration/
- Nuki Smart Lock Pro Gen 5 shortest-path calibration discussion (single user report; device maintainer discusses approximate sensor resolution): https://developer.nuki.io/t/nuki-smart-lock-pro-gen-5-loses-calibration-with-shortest-locking-path-setting-latest-firmware-5-4-6/37889
- Tedee GO key force/firmware issue (older generation, not GO2 incidence): https://smartapfel.com/key-breakage-risk-at-tedee-new-matter-lamps-and-more/
- Amazon listing surfaced in search with Tedee GO2 keywords but fetched product title/image and linked SKU showed the older tedee GO, while the reviews were not consistently tied to GO2. **Excluded from GO2 evidence** rather than treating the key-break report as a GO2 incident.

URLs may change and reviews are secondary evidence. Use original product manual/official support pages to define actual sample versions; store dated screenshots or PDFs only when needed for design-history retention. Do not contact authors or brands under current no-contact boundary.

## 7. 2026-12-14 补充核验与样件推荐更新

更完整的扭矩、状态同步、能量证据和客户/供应商筛选见配套报告 [`16-public-validation-landscape-and-evta-next-step.md`](16-public-validation-landscape-and-evta-next-step.md)。本节记录会改变 EVT 执行选择的增量，避免把外部竞品数据误写成本项目结果。

### 7.1 样件选择从候选转为更可追溯的 bench target（仍未采购）

前版把 ABUS D6XNP 30/30 N+G 列作候选；当时可见的是电商搜索线索，型号/尺寸/功能尚未由独立打开的具体商品页确认。当前抓取的 ABUS 商品页实际上是 **EC550，不是 D6XNP**，因此不能把 EC550 的规格/价格当作 D6XNP 证据。为了先获得具体 SKU、尺寸、N+G 声明及公开零售价格作为可复核 bench target，工程建议改为 **ABUS EC550 30/30 / VS / N+G（目录标记 SKU 126346、manufacturer article number 10043493-01）**。来源是 W+M 的零售商品页，价格为访问日快照，不是报价、购买记录、批量价或采购授权。

该改变是**研究样件建议**而非产品规格冻结。到样后必须记录实物标签并独立验证 emergency/danger function、双钥匙操作和 key-over adapter 几何；若具体商品变体错发或钥匙/夹具不兼容，停止驱动并记录，不强行修改钥匙。没有下单或索样。

### 7.2 可量化的竞品扭矩是特定台测值，公开安全阈值仍缺失

COMPUTER BILD 对 Nuki Smart Lock Pro 第五代报告 Standard/Gentle 约 **1.21 N·m**，Ultra 同模式约 **1.28 N·m**，Insane 模式约 **0.90 N·m**（原文相邻语境没有充分说明该数值是否同时适用于两款）；文章摘要还对照 Nuki 第四代约 **1.50 N·m**。这是具名媒体在其测试配置中的执行器扭矩测量，足以说明产品/模式之间有可测差异；公开文章没有给出足以复算不确定度、加载夹具与受力路径的信息。它不是 LockPCB 实测、不是外侧钥匙安全极限、不是 motor current limit，也不是机械离合器释放值。Nuki 官方帮助页提到“约 2 N·m”是原厂性能说明；Tedee GO2 的 **1.6 N·m** 同样是原厂标称。EVT-A 继续先测 EC550 双方向手动 force-angle/torque-angle，再通过有保护的台架测 coupling 端输出与停机边界；不复制竞品数字作为目标上限。

### 7.3 把 `door state` 与 `lock state` 分字段、分证据报告

Tedee 官方 Door Sensor 文档把 door open/closed 与 lock locked/unlocked 分别显示；Nuki 官方校准支持说明了手动钥匙不同步时位置可能丢失，并建议现场确认状态后再校准。两者支持的工程动作是“独立状态真值、独立设备报告、未知就标 unknown”，并不证明任一传感方案可靠性。EVT CSV 现在有 door 真值/来源和 expected/reported door-state 字段，以及 expected/reported lock-state 字段。门磁不能证明锁舌位置；一次命令完成也不能证明门关上。

### 7.4 Wh/动作的公开对比结论为未验证（N/V）

Notebookcheck 报 Nuki Ultra 电池 **9.7 Wh** 与四人家庭密集使用略多于五个月；这不是由整段运行的电流积分得到的 Wh 消耗。Haade 的 Tedee GO 文章在 9 天后报告 App 显示 94%，再外推约 150 天；这也是 app 电量快照推算，不是 Wh 计量。没有找到同时公开电池端电压、电流、时间积分和明确动作计数的可复核 retrofit lock Wh/动作实测。EVT 用真实 `VBAT × IBAT` 积分，单次 trace 定义一个动作或明确循环组，另测长窗待机 Wh/day；分开报告 motor peak/RMS current 与接触点温升。记录不完整就不报 Wh/动作或续航月份。

### 7.5 客户与供应商筛选是公开事实 + 风险假设

- 客户候选类型优先为已有欧洲锁具/门五金渠道、但公开目录中没有 key-over retrofit SKU 的 private-label/OEM 团队；Tedee/GERDA、ABUS、Nuki 是产品/技术参照，存在竞品冲突，公开资料未证明其采购需求或合作意愿。
- ABUS EC550 是机械台架样件，不等于 ABUS 有意成为客户。
- Eleksec 网站公开自述 retrofit lock/OEM/ODM 和测试能力，进入未来供应商桌面尽调名单；认证覆盖、质量体系适用性、交付能力、性能、IP/数据条款和合作意愿均未独立验证。没有询价、联系或索样。
- 供应商能力事实与业务意愿严格分开；客户筛选与产品筛选不代表客户验证。

### 7.6 新增论坛实测上下文（低置信，非量化能耗）

- Tedee Community 一位 Tedee Pro 用户报告约 3 个月到 15% App 电量，并列出 Bridge、Keypad Pro、Door Sensor、auto-lock/Auto Unlock 和每次进出使用 latch pull；另一位报告 4 周电量显示 65%→51%，还有用户以 4–5 次/日估约 3–4 个月。没有电池电流/动作 trace、温度或可比门负载，所以只能用于丰富测试场景字段，不能换算 Wh/动作或验证 Tedee 的平均续航。来源：`https://community.tedee.com/t/tedee-pro-battery-life/612`，详见 16 号报告 6.1。
- Reddit 的 SwitchBot Lock Pro 手动操作/jam 个案仅能从搜索摘要看到，本次抓取 HTTP 403。其固件、负载及低电压信息不完整，保留作弱 FMEA 假设，不作为设备普遍故障结论或产品比较数据。来源：`https://www.reddit.com/r/TrySwitchBot/comments/1gp47wq/switchbot_pro_really_dont_like_manual/`。
- ELEKSEC 服务条款将产品资料界定为一般信息，交易/最终规格/质保依单独书面协议，认证需按市场与具体产品配置确认；它仍是可桌面尽调的 OEM/ODM 线索，不是已核验合格供应商或已承诺伙伴。TTLock 官方公开自述提供 smart-lock PCBA、软件及开放平台；这只说明存在平台/模块路径，不证明其适配本项目或没有平台依赖。来源及筛选条件见 16 号报告 6.2。

本项目仍无 LockPCB 锁芯、钥匙、电流、温升、Wh、续航或兼容性实测；其余权限边界见第 5 节。
