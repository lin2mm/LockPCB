# Retrofit Lock — EVT-A 系统级 BOM 与预算估算（桌面版）

- 日期：2026-12-14
- 状态：**工程估算 / BOM skeleton；不是采购订单、正式报价或冻结设计**
- 目的：把 14 号 EVT-A 执行工作包落到系统级物料清单，区分可追溯公开价格、工程预算 allowance、待报价和实验室可复用资产。
- 相关文件：`10-ev0-provisional-bom.md`（驱动枝）、`11-bom-decision-tree.md`、`12-multi-vendor-chip-landscape.md`、`14-evta-prototype-workpack.md`、`15-public-field-evidence-and-recommendation.md`、`16-public-validation-landscape-and-evta-next-step.md`
- 权限边界：**未采购、未向供应商询价、未确认实验室现有仪器、未制造夹具、未做任何 LockPCB 实物测量。**只有用户明确授权采购后才可以下单。

## 1. 估算前提和价格标签

| 标签 | 意义 | 用法 |
|---|---|---|
| **P — Public snapshot** | 公共零售/分销网页在 2026-12-14 可见的价格或价阶 | 用作可追溯的预算锚点；不是当前库存承诺、正式报价、授权状态确认或到岸成本 |
| **E — Engineering allowance** | 为形成预算范围而留的内部估算额；没有供应商报价支持 | 只用于决定“要不要继续验证”；采购前必须以实际规格、报价和批准预算替换 |
| **Q — Quote needed** | 规格尚未冻结，或未取得可比价格 | 不编造价格；按采购前门槛取得正式报价/现有库存成本 |
| **R — Reuse if available** | 假定实验室已拥有并校准合格的设备 | 若没有，应先做设备能力/报价方案；本估算不把仪器购置成本当作已知值 |
| **N/V — Not verified** | 项目尚无相应实测 | 不能以竞品数字/工程猜值代替 LockPCB 测量 |

**预算范围说明：**预算币种分列，不用访问日汇率造一个精确总额。初步材料现金估算为 **US$240–730 + €78.24**，仅在复用电源、示波器/DAQ、扭矩/力测量设备、DAQ/温度采集器等实验室仪器时成立；不含仪器购置、运费、税/关税、加工返工、认证、App/固件、人员工时或备件。可选 DRV8214 EVM 另加网页价格快照 **约 US$118.80**。该范围由未报价的 E allowance 组成，不能当成成本核算或采购额度。

## 1.1 昂瑞微 OnMicro 可选控制/无线路径（叠加于所有并行功率级）

| RefDes | Qty | Optional candidate | Function / evidence | Verification and cost status |
|---|---:|---|---|---|
| U_MCU | 1 | OnMicro **OM6626B** QFN32 (OM6626A LGA28 only as separate footprint/board) | BLE 5.3 + 2.4 GHz SoC, Cortex-M4 up to 64 MHz, 80 KB SRAM, 1 MB serial flash, GPIO, PWM/timers, I²C, 12-bit ADC; official supply range 1.71–3.6 V. Optional host/control interface only. [Official page](https://www.onmicro.com.cn/BLE/649.html) | Datasheet/reference design/SDK, RF layout, antenna, clocking, reset/pin states and software suitability require review; no product selection made. |
| U_SUPPORT | 1 set | Clock/RF matching/antenna/decoupling/programming parts per controlled official reference design | SoC support components, exact values and MPNs TBD | Don't infer from marketing page; review the guide/EVB layout first. |
| U_REG | 0–1 | **Conditional 2S branch:** OnMicro OM71353 buck before separate H-bridge; not used in 1S path | Official page lists 3.5–28 V input, up to 5 A, operating IQ 137 µA / shutdown 2.4 µA. It is a nonsynchronous buck, not a motor driver/H-bridge. [Official page](https://www.onmicro.com.cn/DCDC/757.html) | Conditional 2S power-path BOM line only; exact motor rail, passives, efficiency, transient and thermal behavior need the controlled datasheet and test. Not universal/1S baseline. |
| J_IF | 1 | Branch-specific control/fault/current-sense interface | MCU-to-independent motor driver interface; fail-safe pulls keep motor disabled while reset/high-Z | Driver pin logic, fault output and analog feedback need branch-specific check. |

This OnMicro option applies to every parallel BOM route listed in this system estimate and its associated power-stage BOMs (DRV8833 R, DRV8212P L, DRV8213 S, DRV8214 P/EVM, other discrete/IC branches). It **does not replace any H-bridge, shunt, current protection or safety disconnect**. The current official OnMicro public information reviewed did not identify a verified brushed-DC H-bridge or 3-phase BLDC/PMSM power-stage part number; never list OM6626/OM6629 SoCs or OM71353 buck as bridge ICs. Search results for OB6617/OB6627/OB6625 are On-Bright/昂宝电子 products, not OnMicro/昂瑞微, so do not classify them as OnMicro parts. OM6629 is future evaluation only pending controlled datasheet and product verification.

**Budget handling:** exact OnMicro prices, MOQ and authorized stock were not captured; mark `Q/NV` and leave out of the USD/EUR subtotal. No inquiries, samples, purchases or vendor contact have been made.

## 2. 当前可估与不可估的工程结果

| 项目 | 当前项目数据 | 可用外部锚点/工程建议 | 现阶段处理 |
|---|---|---|---|
| EC550 手动转矩 | **N/V**：尚无锁芯实物/力角曲线 | Nuki 竞品测台扭矩及厂商标称只用于说明需测，不是 EC550 或 LockPCB 数值 | A0 实物核样后，A1 双方向至少 3 次 force-angle；用 `T=F×r×sin(theta)` 报测量不确定度 |
| Motor/driver 电流 | **N/V**：无本项目电机、锁芯/负载和电流 trace | TIDA-00757 的约 50 mA 平均动作电流是参考电路数据，不是本项目峰值/限流设置；IC peak/rms 额定也不是实际负载 | 先做被动手动锁芯基线再选电机；A3 同步采 VBAT/IBAT/VM/IMOTOR 与角度 |
| 温升 | **N/V**：无温度数据 | 仅可确定测试点要覆盖 driver、motor、coupling、key、cylinder 和环境 | 固定热电偶位置/采样时间；不要用手感或竞品外壳温度定本项目热边界 |
| Wh/动作、待机 Wh/day | **N/V**：无电池端电压/电流/时间积分 | 竞品电池容量、百分比、续航月份不是实际能耗 | 独立单动作 trace 和长窗待机 trace；积分 VBAT×IBAT。trace 动作定义、循环计数和通信模式须一并记录 |
| 续航 | **N/V**：没有电池规格冻结或运行 trace | 4×AA 3.7–6.4 V 是参考测试窗，不是批准的产品电源/可用容量 | 先量出 Wh/action、Wh/day 与有效电池能量，再建场景模型；当前不发布月数 |
| 兼容性 | **N/V**：未拿到 EC550 样件、钥匙或 coupling 实物 | EC550 30/30 N+G 是公开可追溯的首个 bench target，不是已兼容产品 | 核 MPN/EAN 和双钥匙功能，再测钥匙外形、夹具同轴度、门态/锁态；不外推至所有 Euro-profile |

用户网友报告 / 证据等级 / 客户供应商筛选见 `15` 和 `16`。论坛个案只触发 FMEA；它们不进入本项目的实测列或 BOM 电流/转矩值列。

## 3. EVT-A 系统 BOM（建议按 Gate 分批，不一次采购全表）

### 3.1 A0/A1：样件登记、双钥匙安全核验与手动基线

| ID | 品名/规格 | Qty | 料号/选择条件 | 状态 / 单价 | 估算与采购动作 |
|---|---|---:|---|---|---|
| M-01 | ABUS Euro-profile double cylinder, EC550 30/30, VS, N+G | 3 | 公开零售变体 10043493-01 / SKU 126346；以实物标签为准 | **P：€26.08/只** 网页快照；交期/库存需重核 | 3 只合计 €78.24（运费另计）。此预算锚不是采购授权；到货先复核尺寸、包装、钥匙数、N+G 功能 |
| M-02 | 样件钥匙与备用钥匙 | 随 cylinder | 原厂配套钥匙；不另行复制/不锉改 | P：按商品包内含；交货内容未独立确认 | 用于手动基线、N+G 第二钥匙功能试验和留样；标记样件关联，不把钥匙与锁芯混用 |
| M-03 | Lock cylinder holder / adjustable fixture | 1 套 | 铝型材或底板 + 可调夹块、软接触垫、二次固定 | **E：US$50–150**，非报价 | 预算 allowance；尺寸等样件到手后再加工；不得夹压变形 cylinder |
| M-04 | 防护罩、stop、机械急停支架/护线 | 1 套 | 透明 PC/亚克力罩、挡片、防脱件；材料规格按现场安全复核 | **E：US$25–75**，非报价 | 手动转矩基线也防止钥匙/零件飞脱；若现有台架具备合格护罩，可记 R 并扣除 allowance |
| M-05 | Force gauge / torque transducer | 1 | 量程须在手动初测后选；需可校准且符合待测扭矩/方向 | **R/Q**：现有设备优先；没有时先确认量程与报价 | 不先写 MPN/金额，也不指定不合适的量程；A1 数据将决定传感器分辨率和容量 |
| M-06 | 力臂、角度基准、轴线定位件 | 1 套 | 可追溯长度的刚性力臂；角度标尺或 encoder | **E：US$10–40** 仅作加工/小料 allowance | 尺寸和夹具图依据样件确认；校准长度、角度零点和受力点拍照归档 |
| M-07 | 样件标识 / 记录用耗材 | 1 批 | 标签、见证线、固定螺钉、非损伤垫 | **E：US$10–25** | 不改变 cylinder 外壳；原始样件留照、序列号/批次登记 |

### 3.2 A2/A3：可换 coupling、受限电驱与电气采集

| ID | 品名/规格 | Qty | 料号/选择条件 | 状态 / 单价 | 估算与采购动作 |
|---|---|---:|---|---|---|
| E-01 | 可换 coupling / key adapter prototypes | 3–5 版 | 3D 打印仅用于几何验证；后续材料/加工路线待实测 | **E：US$20–60** prototype allowance | 不以未验证打印件承受卡滞扭矩；先手动全行程、见证线无滑移，才考虑受限电驱 |
| E-02 | DC geared motor candidates | 2–3 颗 | 有刷、可逆；齿比/输出轴/额定电压依据 A1 转矩/行程数据选择 | **Q / 不估单价** | 不从竞品 N·m 或 TIDA 平均电流反推电机；A1 后以实际候选和授权渠道报价更新 |
| E-03 | R-branch reference driver board | 1 | DRV8833PWPR + 经过原理图/网表复核的电流检测和保护；以 10 号文档为部件参考 | **P：主要四器件约 $5.05/样机级阶梯快照**；不是整板价 | 外围、PCB、焊接、连接器、保护与调试均不在 $5.05 内。R3=0.1Ω 未确认网络功能前不得当限流器 |
| E-04 | Alternative driver branch | 0–1，A1 后决定 | DRV8213/DRV8212 小板或 DRV8214 EVM；按负载/位置观测需求选择其一 | **P：DRV8214 EVM 旧快照约 $118.80；其他 branch Q** | 首轮先只验证 R 参考枝；电流波形显示有价值时再加 S/L；只有需要验证纹波位置估算才加 P-EVM |
| E-05 | PCB fabrication / assembly | 1 小批 | 2 层原型板；板框/铜厚/铜宽/SMT 工艺需据峰值电流和热验证 | **E：US$40–120**，非报价 | 预算范围涵盖一小批低复杂度板材/装配的占位 allowance；需拿到 Gerber/BOM/板数后重新询价 |
| E-06 | External controller / MCU dev board | 1 | 现有 MCU/函数发生器优先；有线控制 IN1/IN2/nSLEEP/FAULT/marker | **R/Q** | 本阶段不选 BLE、App、云或量产 MCU；缺现成开发板时按接口要求另行询价 |
| E-07 | Current shunt / probes / differential voltage probe | 1 套 | 校准或已知精度，满足启动脉冲带宽、共模与峰值；motor branch / battery branch 区分 | **R/Q** | 没有合格仪器就不能宣称有电流结果；按实测峰值选择量程，仪器购置预算未纳入总估算 |
| E-08 | Bench PSU + series-resistance box | 1 套 | 可编程限流；起步覆盖参考 3.7–6.4 V，电源电流能力按候选电机和安全限流计算 | **R/Q** | 先复用实验室设备；不把供电范围写成产品规格；电阻箱功率额定与急停需现场安全复核 |
| E-09 | Fuses, E-stop, wiring, connector, test points | 1 批 | Fuse/current trip 值依据真实电机电阻、测试电压及 safe limit 计算 | **E：归入 US$25–75 安全/热小料 allowance** | 未测电机前不冻结 fuse、线径、连接器额定；备用保护不能替代可编程限流和急停 |

### 3.3 A3/A4：状态、Wh、温升测试与可复用设备

| ID | 品名/规格 | Qty | 料号/选择条件 | 状态 / 单价 | 估算与采购动作 |
|---|---|---:|---|---|---|
| D-01 | Encoder / output and cylinder angle truth | 1–2 channel | 分辨率应能识别所需 stop repeatability；分辨率基于 A1 行程和减速比选择 | **R/Q** | A2 后锁定：电机轴角和 cylinder 轴角需分辨，优先复用现有 encoder/DAQ |
| D-02 | Oscilloscope / DAQ / synchronized capture | 至少 5 个同步模拟通道较合适，另留数字/event marker | 同步采 VBAT、IBAT、VM、IMOTOR、Vmotor；angle 与 fault/command marker 需同一时基或可校准对齐；采样率按启动波形确定 | **R/Q** | 现有设备可用则按 R；否则先列设备需求和采购报价，仪器成本未纳入材料总额 |
| D-03 | Temperature sensors + logger | 5–6 points | 环境、driver、motor、coupling、key、cylinder；热电偶/RTD 依响应和安装选 | **E：US$25–75 allowance**（含于本轮小料估算） | 若已有 logger 只采购探头耗材；位置固定，空白留空，不制造温升数 |
| D-04 | 4×AA battery holder + cell set | 1–2 套 | 4S holder，化学/型号、状态与温度须记录 | **E：US$10–30** | 仅用于电源模拟器后续交叉验证；不是最终产品电池定型 |
| D-05 | Door panel / cylinder state fixture | 0–1 | 首轮 cylinder-only 先完成；A1 后按需要制作有开/关门态、可调预载门板夹具 | **E/Q：后续单列** | 门态/锁态不能用一只裸 cylinder 代表；做门板 fixture 需另定结构、预算和安全检查 |
| D-06 | Data storage / labels / trace archive | 1 | raw CSV、scope files、固件/PCB rev、设备校准记录 | **R/E：US$0–15** | 使用仓库模板；每个单次动作一条 trace，长窗待机独立 trace |

## 4. 预算估算汇总（只对物料，排除复用资本设备）

### 基准 A0–A3 方案（R 分支单板；无额外 EVM）

| 预算项 | 估算口径 | USD allowance | EUR snapshot |
|---|---|---:|---:|
| 3 个 EC550 样件 | P：€26.08 × 3 | — | €78.24 |
| 夹具、护罩、机械 coupling / 角度小料 | E：M-03、M-04、M-06、M-07、E-01 | $115–350 | — |
| 驱动板外围、PCB/焊接 | P：驱动核心四件约 $5.05；E：E-05/未计价外围 | $45–125 | — |
| 电机候选 | E：E-02 仅作预算占位，待 A1 决定型号/数量 | $20–60 | — |
| 保护、电气线材、热电偶/标识/AA cells | E：E-09、D-03、D-04、D-06 的分项 allowance 合计 | $60–195 | — |
| **材料总范围** | 以上估算项相加；不含复用仪器和运费/税费 | **$240–730** | **€78.24** |

范围采用宽区间，且多个 E 项尚未有报价，因此总额只表示“先准备预算余量”的量级。M-04 护罩/支架与 D-03 温度探头是不同物料，分别计入机械安全和数据采集项；如实验室已有可复用料件，按清点结果下调，不可重复计价。若现场需新买校准扭矩仪、示波器、电流探头、温度 logger、电源或加工门板，实际金额会显著增加，当前总额无效，须另做资本设备 BOM。

### 可选位置估算枝

| 可选项 | 公开价格快照 | 触发条件 | 不包括 |
|---|---:|---|---|
| DRV8214 EVM（P 枝） | 约 **US$118.80/套**（10 号文档 2026-12-14 快照，采购前重核） | A3 数据显示依赖电流/行程无法稳定识别完成，需验证 ripple-count estimator 是否增加系统价值 | 运费、税、EVM 适配线、外部 encoder 与运行测试工时 |
| 第二驱动小板（S 或 L） | **Q / 另估** | R 参考枝过门后，且 A1 电机电流/待机需求明确 | 任何电流/温升/定位结果都不能用 chip datasheet 或竞品测试替代 |
| 新购量测设备 | **Q / TBD** | 现有设备能力/校准不满足 A1/A3 | 不包含在上述物料总范围；先确认量程、带宽、精度、校准与安全类别 |

## 5. 工程采购决策：先买什么、先不买什么

**取得采购授权后先做 A0/A1 小包：**3 个 EC550（或用户批准的数量）、标签、力臂/角度小料和夹具材料；有现成合格扭矩/力测量设备时做人工基线。此阶段暂不买多款电机、不下 PCB 批量、不同时买 R/L/S/P 所有 driver。

A1 后按真实测量结果执行：

1. 用 measured torque-angle、turn count、stop behavior 选择 2–3 个低压可逆电机候选并估定可安全测试的行程/扭矩范围；这是选择电机，不是建立产品规格。
2. 做一个 R 参考驱动分枝，先核 TIDA-00757 schematic/netlist 中 sense/R3 连接和限流实现；然后才发 PCB。
3. 在 A3 之前先 review 硬限流、保险丝、急停、护罩、探头量程和失效释放路径；缺任一项不通电。
4. 只有 R 枝出现待机/电流可观测/位置估算的明确决策价值，再开放 DRV8213/DRV8212/DRV8214 中最多一个候选，按 11/12 号决策树选型。
5. 完整 raw data 归档后，才为 A4 循环、低温/高温、低电量/内阻、门板偏载和寿命预算另行估 BOM 与测试 protocol。

## 6. 仍需补充的 BOM 冻结输入

- 用户/项目负责人对样件购买数量及预算的明确批准。
- 现有实验室仪器盘点：PSU 最大电流/限流、scope 带宽/采样率、current probe / shunt 校准、DAQ 同步、扭矩仪量程/精度、温度记录通道。
- A1 数据：手动开锁/上锁 torque-angle、双钥匙 emergency function、转数、钥匙与 cylinder 几何。
- 电机候选的规格/样件和源端/板端波形：启动、典型负载、终点、短时受控卡滞、重复率、VM-min。
- 机械夹具尺寸、材料与固定方式；安全人员复核护罩/急停/电气限值。
- 实时授权供应商价阶、库存、MPN/封装、交期、税/运/关税、最小订单量；目前未询价。

在以上数据补齐前，文件中的 BOM 行为采购建议/allowance，而非冻结料表。本轮没有发生购买、对外联络、样件测试，也没有 LockPCB 锁芯、电流、温升、Wh、续航或兼容性实测。
