# T17 — 竞品全网采集与拆解记录（详细）

**范围：** 用户列出的智能门锁/retrofit 锁型号及国内方案。状态仅表示已收集的桌面材料，不表示拆解/实测完成。

## 当前可核查的 Lock Pro FCC exhibit 元数据/页标题

- FCC ID：`2AKXB-W3500000`；产品代码 W3500000；设备名 SwitchBot Lock Pro；受理方 Woan Technology (Shenzhen) Co., Ltd.；申请日期 2024-01-25；可用日期 2024-07-23；来源为 [FCC 页面](https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761) 与 [附件文本视图](https://fccid.io/ViewExhibitReport.cfm?id=7077761)。以上为 FCC 目录/附件元数据，不是拆机发现。
- 内部照片 PDF 7 页：1–3 页标题为 EUT uncover view 1–6；第 4 页 main board top view / RF Chip / main board rear view；第 5 页 secondary board 1 top/rear；第 6 页 secondary board 2 top、PCB antenna、rear；第 7 页 battery。附件可抽取的标题文字没有芯片料号或尺寸。**因为本轮页面提取返回的是文字层、无法读取原图像像素，本文件没有声称逐页目视分析；人工逐页任务拆分及空缺见 [T1 FCC人工看图清单](../T1_SwitchBot_Lock_Pro/FCC人工看图清单.md)。**
- FCC 展品网页文档标题写作 “EXTERNAL EUT PHOTOS”，而附件文字主标题为 “EUT INTERNAL PHOTOS”；按附件内容记录为内部照片，标题矛盾本身作为元数据异常保留，不擅自消解。
- 外部照片附件 7077763 有 4 页：front/rear、left/right、top/bottom、accessory；同样没有比例尺数据可据此量出 PCB。已直接取得FCC托管文字层：[7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)、[7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763)；标题可用于目录审计，不表示图像人工审阅。
- 附件 SHA-256（FCC 页面列示）：`4171107fcdf65dfa6a726666bb7976c488f31502dc0b41c31e065784defe7bb6`。哈希校验只用于文件身份，不证明图像内容。

## 竞品收集矩阵字段说明

`competitor_matrix.csv` 目前是一份显式的 21 项调查台账，不是 21 项已完成研究。产品命名由用户提供的待调查清单形成；空白参数不得视为不存在。每项字段按如下规则补录：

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

- 当前会话新增 FCC exhibit 网页访问按沙箱 UTC 时钟日志记为 2026-12-03；UTC 时间来源为执行 `date -u` 的工具输出（05:21:02 UTC）。系统会话日期另标为 2026-10-16；两种时钟存在冲突，因此不能把本机时钟日期伪装成页面服务器时间。新增来源行将保留这一来源说明。
- 已有早期来源行保留其原始 2026-10-16 记录，不批量覆盖。每个 `sources.csv` 的 `accessed_utc` 是来源访问日期，不等于用户指定的项目日期。

## 来源

详见 `sources.csv`。FCC 的文件元数据、标题抽取和真实图像目视检查是不同证据等级。


## 本轮逐页文本层记录与视觉审阅缺口

- 内部附件7077761：第1页 EUT uncover 1/2；第2页 uncover 3/4；第3页 uncover 5/6；第4页 main board top / RF Chip / rear；第5页 secondary board 1 top/rear；第6页 secondary board 2 top / PCB Antenna / rear；第7页 battery。准确文字层链接：[FCC 7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)。
- 外部附件7077763：第1页 front/rear；第2页 left/right；第3页 top/bottom；第4页 accessory。准确文字层链接：[FCC 7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763)。
- 工具可提取文字，不能给我提供本轮逐页图像像素：视觉人工审阅0/11页、实物拆机0台、测量0项。`FCC人工看图清单.md`分配了11页的检查项、不可推断项及测量记录要求。
- 文本层没有给出元件料号、尺寸/层数、齿轮比或电芯具体型号。图注中RF Chip、PCB Antenna、Battery只是标签文本。

## 对T1文章类型的分类

ReverseToBuild正确请求URL为 https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/。目标页抓取失败；索引器返回同题文章的另一URL路径文本。该作者声明以FCC filing、产品规格和机械理论为基础，故证据类别为“FCC/工程分析”，不能算已完成实物 teardown。搜索文本所述20 kgf·cm为claimed torque，且没有测量流程或离散比值；不得录入为竞品测量。
