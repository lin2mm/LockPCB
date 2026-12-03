# T17 — 竞品全网采集与拆解记录（详细）

**范围：** 用户列出的智能门锁/retrofit 锁型号及国内方案。状态仅表示已收集的桌面材料，不表示拆解/实测完成。

## 当前可核查的 Lock Pro FCC exhibit 元数据与图像观察

- FCC ID：`2AKXB-W3500000`；产品代码 W3500000；设备名 SwitchBot Lock Pro；受理方 Woan Technology (Shenzhen) Co., Ltd.；申请日期 2024-01-25；可用日期 2024-07-23；来源为 [FCC 页面](https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761) 与 [附件文本视图](https://fccid.io/ViewExhibitReport.cfm?id=7077761)。以上为 FCC 目录/附件元数据，不是拆机发现。
- 内部照片PDF为7页，标题依次包括拆壳视图、主板RF Chip、两块次板/PCB Antenna和Battery。后续读取了7页渲染图：可见电机/机构、环形开孔板、附线束次板；主板丝印可读`LOCKPRO_MB_DVT-V02`/`REV:DVT2`，key board可读`LOCKPRO_KEY_DVT_V02`/`REV:DVT2 20231108`。这属于照片文本/形态观察，不证明精确产品revision、BOM或量产身份；RF器件顶标仍未可靠识别。无尺寸校准。逐页限制见 [T1 FCC人工看图清单](../T1_SwitchBot_Lock_Pro/FCC人工看图清单.md)。
- FCC 展品网页文档标题写作 “EXTERNAL EUT PHOTOS”，而附件文字主标题为 “EUT INTERNAL PHOTOS”；按附件内容记录为内部照片，标题矛盾本身作为元数据异常保留，不擅自消解。
- 外部照片附件 7077763 有 4 页：front/rear、left/right、top/bottom、accessory；同样没有比例尺数据可据此量出 PCB。已直接取得FCC托管文字层：[7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)、[7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763)；标题可用于目录审计，不表示图像人工审阅。
- 附件 SHA-256（FCC 页面列示）：`4171107fcdf65dfa6a726666bb7976c488f31502dc0b41c31e065784defe7bb6`。哈希校验只用于文件身份，不证明图像内容。

## 竞品收集矩阵字段说明

`competitor_matrix.csv` 目前是一份显式的 22 项调查台账，不是 22 项已完成研究。产品命名由用户提供的待调查清单形成；空白参数不得视为不存在。每项字段按如下规则补录：

- **身份：** brand/model/FCC ID/硬件版本/固件；写产品来源链接与来源可靠度。
- **机械：** 整机外形/质量/电机、齿轮级数和齿数/估算或实测减速比/适配器和回差/钥匙直通/离合或限扭结构。
- **PCB：** 层数、长×宽×厚、主控/电机驱动/稳压或 PMIC、位置传感、天线与禁布区。每个未知项使用“未找到”并列人工检查点。
- **电源/电气：** 电池型号、数量、保护板、储能电容、运行/启动/堵转电流和最低电压、BLE 峰值/广播/连接/睡眠电流。
- **故障/评论：** 最小值—最大值—典型值—故障现象必须同列测试条件（温度、电压、SOC、电池/负载）与来源；如果故障无数值，则写“未报告”，不伪造关联。

## 数值数据统一表（当前竞品实测集）

|指标|最小值|最大值|典型值|测试条件（温度/电压/电量/负载）|观察到的故障|故障与数值关系|来源链接|来源可靠度|
|---|---|---|---|---|---|---|---|---|
|竞品样本覆盖|0|0|0|无 LockPCB/竞品电气或扭矩仪器测量|无可归因的实测故障|无配对样本，关系未知|本目录数据台账|不适用；0组实测|

该表的 0 是本工作区已记录的可比**实测组数**，不是“产品中不存在故障”。厂商 support 说明、用户评论、营销值均需单列来源类别，不能变成实测列。

## 来源与访问日期

- 历史FCC附件抓取记录的沙箱UTC时间值见对应来源行，历史会话日期另标为2026-10-16；不同值冲突且无原始请求时间戳，故访问日期仍标“访问日期未核”。本轮新增官方网页抓取后沙箱`date -u`采样为2026-12-03T09:37:56Z；工具未给每个HTTP请求的精确时间，记录于S7–S13来源审计，不能伪装成页面服务器时间。
- 已有早期来源行保留其原始 2026-10-16 记录，不批量覆盖。每个 `sources.csv` 的 `accessed_utc` 是来源访问日期，不等于用户指定的项目日期。

## 来源

详见 `sources.csv`。FCC文件元数据、文字层标题、照片可见内容和尺寸测量属于不同证据等级；本轮只对内部图像做定性观察，没有校准测量。


## FCC图像逐页复核状态（后续目视完成）

- 内部附件7077761：第1页 EUT uncover 1/2；第2页 uncover 3/4；第3页 uncover 5/6；第4页 main board top / RF Chip / rear；第5页 secondary board 1 top/rear；第6页 secondary board 2 top / PCB Antenna / rear；第7页 battery。准确文字层链接：[FCC 7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)。
- 外部附件7077763：第1页 front/rear；第2页 left/right；第3页 top/bottom；第4页 accessory。准确文字层链接：[FCC 7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763)。
- 内部图像目视7/7页，外部附件图像目视0/4页（仅标题4/4）；实物拆机0台、标定尺寸0项、电气/机构测量0项。`FCC人工看图清单.md`记录逐页观察和未确认事项。
- 文字层图注本身没有给元件料号/尺寸；目视照片另可读DVT2丝印，但没有可靠的RF芯片顶标、PCB尺寸/层数、齿轮比或电芯具体型号。

## 对T1文章类型的分类

ReverseToBuild正确请求URL为 https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/。目标页抓取失败；索引器返回同题文章的另一URL路径文本。该作者声明以FCC filing、产品规格和机械理论为基础，故证据类别为“FCC/工程分析”，不能算已完成实物 teardown。搜索文本所述20 kgf·cm为claimed torque，且没有测量流程或离散比值；不得录入为竞品测量。


## 本轮官方产品来源补录（厂商声明，不是拆解/实测）

矩阵仅增加可直接访问的产品电池/功能/外形陈述；所有PCB外形、电流、堵转扭矩、传动细节和失效因果继续留“未找到/未测”。详细逐条URL与可靠度在本目录 `sources.csv` S7–S13。

|型号与可核实陈述|最小值|最大值|典型值/标称|条件|故障与数值关系|来源/可靠度|对钥匙堵转及小板的意义/风险|
|---|---:|---:|---|---|---|---|---|
|SwitchBot Lock Pro：4节AA碱性电池|4节|4节|4节|厂商支持页电池表|未提供故障数据，无法建立关系|[SwitchBot support](https://support.switch-bot.com/hc/en-us/articles/9744936851863-What-Batteries-Should-I-Use-With-My-SwitchBot-Devices)，厂商声明，高（仅电池类型/数目）|有助识别供电类型；不说明电流或堵转，不能据此定驱动/PCB面积。|
|August Wi-Fi Smart Lock Gen 4：Ø72×46 mm；2节CR123/CR123A；“up to 3 months”|电池2节；运行时长未给最小值|厂商称最高3个月|厂家未给独立典型分布；“typical conditions”描述其上限场景|Wi-Fi enabled典型条件；受使用频率、门闩摩擦、Wi-Fi信号和路由器设置影响|无配对堵转/折钥匙数据；续航不能说明堵转保护|[August FAQ](https://support.august.com/august-wi-fi-smart-lock-faq-rk6RzQ5YI)，厂商资料，高（声明）；运行时间为条件性厂商值|提示外部摩擦影响寿命；无电流/扭矩证据。厂商期限不可转成本项目要求。|
|Yale Approach：4节AA；本体2.6×5.6×1.6 in|厂家未提供外形误差范围|厂家未提供外形误差范围|页面标称尺寸及4节电池|产品页SKU/版本须与既有Approach/Touch及FCC标识匹配|无失败数值/关联数据|[Yale product page](https://shopyalehome.com/pages/yale-approach-lock-with-wi-fi)，厂商声明，高（页面事实）|保留钥匙/内侧改装可给结构方向参考，但尺寸不是PCB空间；型号映射冲突待解。|
|Aqara U200：可充电Li-ion；备选4×AAA或12–24 V AC/DC；续航最高6个月|无最小寿命披露|厂商称最高6个月|约8次/日指纹或NFC解锁作为其续航条件|EU产品页；具体地区版本、电池包容量需核对|无堵转/折钥匙配对数据|[Aqara EU product page](https://eu.aqara.com/en-eu/products/aqara-smart-lock-u200)，厂商声明，高（功能）；续航条件性宣传值|手动钥匙应急声明值得作为接口需求；多种供电只说明产品选项，不证明共板/低堵转电流。|
|Nuki Pro 5th Gen / Ultra：内置可充电电池、无刷电机（厂商声明）|电池容量/续航最小值未提供|未提供|没有可用数值|产品系列/版本分别核实|未提供堵转、钥匙折断或电流数据|[Pro](https://nuki.io/en/products/smart-lock-pro-5th-gen)、[Ultra](https://nuki.io/en/products/smart-lock-ultra)，厂商产品页，高（功能声明）|无刷电机仅是架构参考；不证明PCB更小、堵转更安全。Ultra集成Universal Cylinder，不能直接当相同retrofit机构。|

以上“未提供”不等于0或不存在。厂商产品页和帮助中心没有给本项目需要的堵转电流最小/最大/典型、钥匙载荷或PCB层数/尺寸。独立故障样本的最小、最大、典型数据与条件均为**0组**；不做发生率或因果推断。

## 修正后的完成度

|项目|具体数字|
|---|---:|
|竞品矩阵台账行（型号/系列/候选）|22行|
|本轮新增可直接抓取厂商来源|7个页面（S7–S13）|
|FCC Lock Pro 内部页图像目视|7/7页|
|FCC外部附件图像目视|0/4页（文字标题4/4）|
|物理拆解 / 标定PCB尺寸 / 电气堵转样本|0台 / 0项 / 0组|
|竞品钥匙折断的来源佐证及可归因实测|0条已确认事实 / 0组|

**日期审计**：新增网页由本轮 `fetch_page` 成功抓取。抓取后沙箱 `date -u` 采样为 `2026-12-03T09:37:56Z`；每次工具请求没有向调用方返回可独立核实的精确调用时间，且与Arena系统会话日2026-10-16冲突，因此新增来源行保持“访问日期未核”，历史记录保留原值并注明冲突；不把本地时钟伪装成服务器访问时间。
