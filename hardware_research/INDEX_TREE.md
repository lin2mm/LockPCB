# 硬件调研与资料整理 — Stage 0 Index Tree

**状态：仅为索引树；尚未执行 T1–T10 的实质调研。** 按要求后续严格依次交付 T1 → T10，每项独立目录。用户最新确认产品有 18650 与 18500 两个系列，目标是 PCB 尽量共用；本轮研究电源基准按用户给定的 1S 18650、3.0–4.2 V 展开。以上是项目输入，不是独立实测结论。此方向覆盖旧版 [`PRODUCT_VARIANTS.md`](../docs/PRODUCT_VARIANTS.md) 中“第二系列尺寸未定/延期”的表述；两套外壳 CAD 与系列的对应关系仍待核实，见 [`CAD_VARIANT_COMPARISON.md`](../docs/CAD_VARIANT_COMPARISON.md)。

**新 session 接续：** 在同一仓库 `lin2mm/LockPCB` 的工作分支 `arena/3b84c22f-lockpcb` 继续，并连接同一 Google Drive。先读本索引，再按 T1 开始；PCB/外壳现有事实见 [`docs/MECHANICAL_SOURCE_BASELINE.md`](../docs/MECHANICAL_SOURCE_BASELINE.md)、[`docs/PRODUCT_VARIANTS.md`](../docs/PRODUCT_VARIANTS.md) 和 [`docs/CAD_VARIANT_COMPARISON.md`](../docs/CAD_VARIANT_COMPARISON.md)。

## 状态定义

- **已验证**：可由已检查的原始文件或可追溯来源直接支持；仍须限定来源范围。
- **推测**：有依据但尚未由原始来源或测试确认；必须写出依据。
- **缺失**：尚无可靠来源/测量。用户提供的数值或产品描述若未附出处，先列作待核验线索，不升级为事实。

## 任务树

```text
硬件调研根目录
├─ T1_SwitchBot_Lock_Pro
│  ├─ 参数：供电、扭矩、尺寸、重量、FCC ID、BLE 芯片
│  ├─ 机械：电机、齿轮级数/齿数/传动比、拨指适配器、回差、钥匙与手动旋钮
│  ├─ 电气：PCB 层数/尺寸、IC、电机驱动、电流/位置检测、储能电容、天线
│  ├─ 图纸：系统框图、装配示意、PCB 分区图
│  └─ 程序：结构相关的 C 控制伪代码
├─ T2_卡住与低电量判别
│  ├─ Veno Pro / SwitchBot / August / Yale / Nuki / Aqara 手册与 App 话术比较
│  ├─ 电压预检、电压/电流/霍尔联合判据、温度与阈值推导
│  ├─ 状态机、时序图、故障码、日志字段
│  ├─ C 状态机、单元测试、Python 波形仿真
│  └─ 常温 / 0°C / 半电 / 卡死测试矩阵
├─ T3_竞品拆解与FCC
│  ├─ SwitchBot / Nuki / Yale Approach / August / Aqara / TTLock 类
│  ├─ PCB、主控、电机驱动、电源、电容、天线、尺寸、电机与齿轮比
│  ├─ FCC 内部照片、拆解、认证和专利
│  └─ 用户报告的抓取失败链接及替代来源；执行时单独生成 failed_links.csv
├─ T4_投诉与评论
│  ├─ Reddit / Amazon / Home Assistant / YouTube 评论
│  ├─ 低电量、冷天、钥匙断裂、锁舌卡死、电量显示与电池化学体系
│  └─ 现象、触发条件、品牌、样本频率、证据等级与设计建议
├─ T5_堵转与电流数据
│  ├─ 小型锁电机运行 / 启动 / 堵转电流
│  ├─ 电池内阻、低温压降、测试条件和可比性
│  ├─ 独立计算：限流、电池压降、储能电容、减速比/输出扭矩
│  └─ 用户提供的 MiniKers 120 mA、0°C 内阻变化线索待找原始来源
├─ T6_堵转检测方案比较
│  ├─ 电流检测 / 霍尔 / 微动开关 / 编码器的竞品证据
│  ├─ 空间、成本、可靠性、误判与失效模式
│  └─ 对小尺寸 PCB 的推荐组合及待测项
├─ T7_软启动与限流方案
│  ├─ 竞品/参考设计的 PWM、消隐、动态过流和电压补偿
│  ├─ TI 采样电阻/运放/电流镜与 Renesas 动态检测资料
│  └─ 参考阈值、计算和适用边界；未验证值不得写成量产参数
├─ T8_最小智能锁PCB比较
│  ├─ PCB 层数、尺寸/面积、无线、电机、传感器、电池
│  └─ 只采用公开拆解/认证的可测尺寸；缺失项标缺失，不估算成事实
├─ T9_Yale机械结构
│  ├─ 锁芯至锁舌传动、旋钮扭矩、电机位置、离合、钥匙直通
│  └─ 用户报告抓取失败的 Yale/Philips 来源与替代证据
└─ T10_万向拨指夹紧适配器
   ├─ 结构、尺寸、公差、回差与兼容旋钮形状
   ├─ POM / 玻纤尼龙材料来源与限扭销位置
   └─ 扭矩验证方法、测试夹具和通过标准
```

## 已知资料、状态与预计来源

| 任务 | 已知资料 / 原文输入（不自动视为已验证事实） | 状态 | 预计来源与链接 |
|---|---|---|---|
| T1 | 用户提供了研究字段；指出 Reverse to Build 的 SwitchBot Lock Pro 分析可打开。 | 产品参数、内部结构、电气细节：**缺失**；该博客可用性：**待本任务复核**。 | [Reverse to Build](https://reversetobuild.com/)；[FCC ID 搜索入口](https://fccid.io/)；[FCC OET](https://www.fcc.gov/oet/ea/fccid)；SwitchBot 官方支持入口（后续定位具体手册链接）。 |
| T2 | 用户给出了计划验证的软启动、消隐、重试等算法方向；阈值和时序仍是待验证设计假设。 | 品牌触发条件与话术：**缺失**；算法阈值：**推测/待推导和测试**。 | [SwitchBot Support](https://support.switch-bot.com/)；[Nuki Support](https://support.nuki.io/)；[Yale Support](https://support.yalehome.com/)；[August Support](https://support.august.com/)；[Aqara](https://www.aqara.com/)；TI、ST、Renesas 官方应用资料入口。 |
| T3 | 用户提供 FCC ID、拆解博客作为优先渠道，并报告 `tutorials.probots.co.in` 上 Yale/Philips 内容抓取失败。 | 拆解与 FCC 证据：**缺失**；失败状态目前是**用户报告、待复核**，不是本轮已重试结果。 | [FCC ID](https://fccid.io/)；[Reverse to Build](https://reversetobuild.com/)；[ProBots Tutorials](https://tutorials.probots.co.in/)；[Google Patents](https://patents.google.com/)。 |
| T4 | 用户定义了投诉主题与字段。 | 评论样本、筛选规则、频率分母：**缺失**。 | [Reddit Search](https://www.reddit.com/search/)；[Home Assistant Community](https://community.home-assistant.io/)；[YouTube](https://www.youtube.com/)；Amazon 各地区评论页（逐项记录产品/地区/日期）。 |
| T5 | 用户提供 MiniKers 小电机堵转约 120 mA、18650 在约 0°C 内阻约从 0.052 Ω 到 0.112 Ω 的线索。 | 数值来源与测试条件：**缺失/待核验**；不可用于定限流或安全额定值。 | [TI](https://www.ti.com/)；[ST](https://www.st.com/)；[Renesas](https://www.renesas.com/)；电芯制造商 datasheet、论文与带清晰条件的实测记录。 |
| T6 | 用户指定需覆盖电流、霍尔、微动、编码器。 | 具体品牌采用方式及产品拆机证据：**缺失**。 | [FCC ID](https://fccid.io/)；制造商手册/专利；可追溯拆解报告和 PCB 照片。 |
| T7 | 用户提出约 0.5 A 软限流、约 1.0 A 硬件保护、连续采样判堵、50 mΩ 采样电阻等初始计算点。 | 这些是**用户提供的待验证设计输入**，不是实测/厂家规格；适用电机、电池和温度条件：**缺失**。 | [TI 电机驱动/电流检测](https://www.ti.com/)；[Renesas](https://www.renesas.com/)；器件 datasheet 与实际波形测试。 |
| T8 | 用户定义尺寸/功能比较字段。 | 可比 PCB 尺寸与竞品拆解数据：**缺失**。 | T3 的 FCC/拆解来源；制造商公开手册；仅记录板尺寸而非把整机尺寸当 PCB 尺寸。 |
| T9 | 用户指定 Yale 机械分析字段，并报告 Yale/Philips 某教程来源抓取失败。 | 具体机型、机构和旋钮扭矩：**缺失**；失败状态为**用户报告待复核**。 | [Yale Support](https://support.yalehome.com/)；[FCC ID](https://fccid.io/)；[Google Patents](https://patents.google.com/)；替代拆解来源。 |
| T10 | 用户指定万向夹紧适配器、材料、限扭销、公差和验证字段。 | 旋钮几何样本、公差、材料牌号、验证扭矩：**缺失**。 | [Google Patents](https://patents.google.com/)；材料制造商 datasheet；对应锁体 CAD/实测；后续受控扭矩台架测试。 |
| PCB项目已有输入 | 本仓库记录设计师 PCB 外形 14 × 50 mm、DWG 厚度标注 1.20 mm、孔位参考和 STEP 来源限制；不能据此断言适配所有电芯/竞品锁。 | 来源文件记录：**已整理**；18500/18650 共板适配：**缺失/待比较**。 | [机械源基线](../docs/MECHANICAL_SOURCE_BASELINE.md)；[两套外壳 CAD 对比](../docs/CAD_VARIANT_COMPARISON.md)；[产品变体策略](../docs/PRODUCT_VARIANTS.md)。 |

## 后续每个 T 目录的交付结构

```text
Tn_<task>/
├─ README.md          # 结论、适用范围、给设计师的建议、缺失项、下一步
├─ detailed.md        # 逐条证据；事实/推断分开；写明测试条件
├─ sources.csv        # URL、标题、来源类型、访问日期、关键内容、事实/推断、状态
├─ failed_links.csv   # 仅记录已实际尝试且失败的 URL，并注明错误与替代来源
├─ figures/           # SVG 或可复现的 Matplotlib 图；数据来源/“示意”标签
└─ code/              # C 示例/伪代码、单元测试、Python 仿真与绘图脚本
```

**执行顺序：** 本轮只交付此索引树。后续从 T1 开始，按 T1 → T10 顺序逐项完成；没有可靠数据时明确写“未找到/缺失”，不以推测填补。
