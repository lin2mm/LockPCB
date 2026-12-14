# 智能门锁电机控制 — EVT-0 电机功率级暂定 BOM

- 日期：2026-12-14
- BOM 类别：**内部台架/EVT-0 功率级参考 BOM**，不含锁体、电机、MCU/BLE、固件、外壳或量产测试治具
- 当前器件策略：不冻结单一方案；DRV8833 + TIDA-00757 是参考复现枝，并扩展低待机/微型负载、电流诊断、位置估算、双电机、国产低价和高电流等并行枝；完整方案与门槛见 `docs/hardware/11-bom-decision-tree.md`。EVT-A 系统级物料、预算 allowance 与可估/不可估实测项见 `docs/hardware/17-evta-system-bom-and-budget-estimate.md`。
- 适用假设：TIDA-00757仅为4×AA碱性电池3.7–6.4 V的公开对照；本项目现并行规划1S和2S Li-ion功率枝，电池、马达MPN和截止窗口均未冻结。
- 禁止外推：尚未基于本项目锁体实测；不是客户交付 BOM、报价 BOM、认证 BOM 或量产版本。详细路径和保护边界见 `docs/hardware/19-cell-topology-and-provisional-drive-decision.md`。

## 1. 方案选型结论

本表中的 DRV8833 是**首个可复现参考功率级**，不是已经胜出的唯一料号。后续按真实电机/电池的波形和板级温升，对 DRV8212P、DRV8213、DRV8214、GC9112、AT8236 等独立分枝并行评估；分枝入口、淘汰条件及成本/性能权衡见 `docs/hardware/11-bom-decision-tree.md`。

| 路线 | 驱动方案与公开数据 | 成本/供应快照¹ | 对当前 EVT-0 的判断 |
|---|---|---|---|
| **A. TI 参考设计（R 枝基准）** | DRV8833PWPR，2.7–10.8 V；双 H 桥；TI TIDA-00757 将两桥用于同一有刷电机并联，设计指南描述外部电流调节；并联额定规格须按 PWP 封装条件核验；TIDA BOM 的 R3=0.1 Ω 不能仅凭零件表认定为限流电阻 | DigiKey 页面快照：约 US$1.86/颗 @100、US$1.61/颗 @2,000；库存和交期会波动 | **选作首个可复现对照**：有公开锁具系统设计和工作电压基准，便于建立台架基线；不预判其能通过目标负载或胜过其他分枝 |
| B. TI 集成功能增强 | DRV8214RTER，电机 VM 0–11 V、逻辑 VCC 1.65–5.5 V；2 A RMS / 4 A peak；集成电流调节、堵转/纹波计数位置和速度功能，I²C 配置 | DigiKey 快照约 US$3.39/颗 @100、US$2.94/颗 @3,000；另一个快照的 DRV8214EVM 约 US$118.80/套 | **用 EVM 做对照**：验证位置/速度观测是否减少外部传感器或提升终点判断；不与 DRV8833 放在同一 PCB 上，封装/接口不同 |
| C. TI 超低静耗单桥 | DRV8213RTER，VM 1.65–11 V、逻辑 VCC 1.65–5.5 V；电流检测/调节、RTE 堵转检测、睡眠电流规格 <60 nA；“4 A peak”不等于持续 4 A，TI EVM 指南列出的峰值持续时间为 4.2 µs | DigiKey 搜索快照：约 US$0.89/颗 @100、US$0.80/颗 @1,000；页面库存状态有波动 | **暂不装入首板**：低待机有吸引力，但 4.2 µs 峰值不能据此覆盖智能锁参考的启动脉冲；须先拿到电机脉冲波形并核对电流调节设置 |
| D. 国产成本候选 | GC9112，公开 V1.3 镜像：2–7 V、1.1 A 连续、2.2 A 峰值、DFN8；与官方网页旧参数有版本差异 | LCSC 快照约 US$0.0524/颗 @500、US$0.0469/颗 @3,000 | **不装入首板**：成本显著低，但 1.1 A 连续额定和数据版本差异不适合作为未经测量的 2 A 参考电机主驱动；留到较低电流电机样本验证 |

¹ 价格为网页零售/分销阶梯快照，查阅日 2026-12-14，币种 USD；地区、税费、运费、关税、卷带费、MOQ、授权追溯及实时报价未统一，**不用于采购承诺或量产 BOM 成本结论**。

### 为什么把 DRV8833 列为参考枝，而非直接定为最终方案

- 它不是仅按宣传电流挑出来的：TI 有针对 4×AA 智能锁的 TIDA-00757 系统实例，且公开可复核电路、BOM、布局和电池寿命预算方法。
- 双桥并联提供高于单桥的电流余量；参考设计在其电路中加入外部电流限值，适合作为可复现实验基线。
- DRV8214 功能更丰富，但 I²C、纹波计数和较高单价只有在电机/机构实测证明其位置估算有价值时才值得加入。
- 国产 GC9112 的低价不能抵消电流余量、版本和热数据不足；先留作独立低功率实验料，不让它决定第一版板卡。

## 1.1 可选共用主控/BLE BOM 路径：昂瑞微 OnMicro OC-1（叠加于每条驱动分枝）

> **定位很重要：**OnMicro 这条路线是可选的 MCU/BLE/控制层 BOM overlay，可与 A/B/C/D 及 11/12 号文件全部并行功率级组合；它**不是 H 桥、电机驱动器或硬件限流路径**。本次查阅 OnMicro 官方产品目录/OM6626 产品页未发现公开的有刷 DC H-bridge 产品。每个驱动枝继续使用自己的 U_motor_driver、sense/保护和分立 PCB/EVM。

| RefDes | Qty | 可选料号/规格 | 作用与证据状态 | 限制/后续门 |
|---|---:|---|---|---|
| U_MCU | 1 | **OnMicro OM6626B**, QFN32 4 × 4 mm（OM6626A LGA28 为备选封装，不混板） | BLE 5.3/2.4 GHz SoC，最高 64 MHz，80 KB SRAM、1 MB serial flash、GPIO/PWM、master I²C、12-bit ADC；官方页给 1.71–3.6 V 供电与特定条件 1.2 µA sleep。可作可选外部控制器/BLE host。 | 未冻结；完整受控资料、硬件参考设计、引脚复用、RF布局/晶振/匹配、SDK可用性与OTA/产品软件验证仍需核验。不能直接驱动电机。官方资料：https://www.onmicro.com.cn/BLE/649.html |
| Y_RF / decoupling / programming | 1 set | OM6626B 当前官方硬件指南所要求的晶振、匹配/天线、去耦、复位/烧录连接；精确 MPN/值待受控参考设计 | SoC 必需支撑件；料号与值不从营销页推算 | 先取得/归档官方硬件指南与 EVB 布局并检查授权/SDK 条款；本次不联系厂商 |
| U_REG (conditional) | 0–1 | **OM71353** 3.5–28 V / 5 A nonsynchronous buck; output target/passives TBD | Optional 2S→motor/logic rail candidate ahead of a separate H-bridge | It is **not** a motor driver/H-bridge; excluded from the 1S path because VIN min=3.5 V. Official page lists 570 kHz, 137 µA operating IQ; exact datasheet/passive design/efficiency/thermal review remains required. https://www.onmicro.com.cn/DCDC/757.html |
| J_MOTOR_IF | 1 | 分枝专用 PWM/方向/睡眠/故障/电流反馈逻辑接口 | 将 SoC 与各驱动独立连接，提供默认禁用拉电阻/调试测试点 | 每个驱动输入电平/故障开漏/电流测量量程分别核对；nSLEEP 默认态硬件确定 |

**全并行路线挂接表：**A=DRV8833、B=DRV8214、C=DRV8213、D=GC9112，以及 11 号 R/L/S/P/C/H/D/E/T/G/X、12 号 M/A/I/U/V/W 分枝，均可选择“OM6626B 控制板 + 各自独立功率板”组合。第一轮仍先外部有线控制验证驱动板；OM6626B 只在驱动功率级安全与测量门通过后另行作为系统集成选项评估，不放在 motor power PCB 上。

OnMicro 最新 OM6629 先列为 future evaluation only：官方新闻披露 BLE 5.4、USB/QSPI 等升级但未在已查页面给完整电气规格/受控版数据手册，因此不替代当前 OM6626B 的规格基础。没有价格/MOQ/授权库存快照时，成本填 `Q/NV`，不写猜测单价。未联系、未询价、未索样、未采购。

**新增全站检索结果（2026-12-14）：**仍未找到昂瑞微 OnMicro 官方公开的有刷 H-bridge 或三相 BLDC/PMSM driver/pre-driver MPN。其官网公开目录类别为射频前端、无线连接 SoC、模拟芯片（Buck/LDO/Gauge）；OM6626 为 BLE SoC，OM71353 为 buck regulator。注意搜索结果中的 **OB6617/OB6627/OB6625 属于 On-Bright/昂宝电子，不是 OnMicro/昂瑞微**，不得把这些料号合并进 OnMicro 选项；如有需要应另开供应商分枝与独立审查。来源：https://www.onmicro.com.cn/ ; https://www.onmicro.com.cn/BLE/649.html ; https://www.on-bright-gz.com/chipdetail/cid/21/id/183.shtml 。当前参考路线的控制层选择与电机功率级分开；**不能用公开资料代替实际负载测量或电气/热保护验证。**

### 1.2 平行SoC BOM选项（控制层，不替代电机功率级）

| RefDes | Candidate | Public control-layer role | Status in EVT-0 |
|---|---|---|---|
| U_MCU-OM | OnMicro OM6626B | BLE 5.3, up to 25 GPIO, PWM timers, 12-bit ADC, 1.71–3.6 V | Requested optional path; requires SDK/reference design and RF validation. |
| U_MCU-TI | TI CC2340R5 | BLE 5.4 wireless MCU, timer/PWM, ADC, low-power options | Cross-vendor comparator; exact variant/power state conditions to verify. |
| U_MCU-NORDIC | Nordic nRF52832 | BLE SoC, 3 PWM blocks, 12-bit ADC, reference-layout ecosystem | Cross-vendor comparator; no smart-lock motor trace found for this part. |
| U_MCU-SILABS | Silicon Labs EFR32BG22 | BLE SoC, ADC, timer/PWM, low-power modes | Cross-vendor comparator; no integrated motor power stage. |

EVT-0 first motor board stays wired-controlled so we can isolate driver and load behavior. Select at most one SoC only after checking the same measured requirements, reset-safe output states, ADC-to-shunt scaling, RF performance while motor switches, firmware support and per-option sleep current. These are MCU/BLE host options; TI DRV8833 (or separate candidate bridge) remains the motor power stage.

### 1.3 1S / 2S 电池分枝决策（参考功率级之前的系统分枝）

| 方案 | 初选功率路径 | 结论 / 约束 |
|---|---|---|
| 1S Li-ion | 1S cell → protection → **DRV8833PWPR** → brushed DC motor | DRV8833 VM minimum is 2.7 V, but cell loaded voltage can sag below it; use motor rated for 1S voltage unless a qualified boost is added. **OM71353 excluded** because official minimum VIN 3.5 V does not cover 1S discharge window. |
| 2S Li-ion | 2S pack → protection → (optional **OM71353** regulated motor/logic rail) → **DRV8833PWPR** → brushed DC motor | If direct drive, motor must tolerate full pack voltage (up to 8.4 V) and speed/load. If the motor needs ~5 V, OM71353 is a conditional upstream buck only; it does not reverse motor polarity and cannot replace the H-bridge. Check controlled datasheet/passives/current/thermal behavior before inclusion in a buildable BOM. |

First board direction: external wired control, DRV8833PWPR with one bridge populated, independent 0.40 Ω current-sense shunt for that bridge (nominal 0.50 A chopping; tolerance-only arithmetic range 0.396–0.606 A). This is a conservative first bench setting, not a LockPCB operating current limit. See 19 for calculation and current/thermal gating. Do not assume R3 in TI TIDA BOM has this value/function/topology; this project's draft uses explicit independent `R_SA` / `R_SB` designators and does not claim TI's R3 net has been resolved.

## 2. EVT-0-R 分枝 BOM：参考电机功率级

以下直接抽取 TI TIDA-00757 官方 BOM 的电机/电池相关器件，再加最少的测试接口。括号中的“参考设计值”表示是复用基准，不表示器件已适配目标产品。

| RefDes | Qty | MPN / 规格 | 厂商/封装 | 用途 | 价格/状态 |
|---|---:|---|---|---|---|
| U3 | 1 | **DRV8833PWPR** | Texas Instruments, HTSSOP-16 PWP | 双 H 桥驱动；桥并联与电流调节按已核实的 TI 原理图/数据手册实现（当前 R3 网络用途待核） | 见上方驱动比较；有授权分销商挂牌，采购前复核当前库存与批次 |
| Q1 | 1 | **CSD25310Q2** | Texas Instruments, SON 2×2 mm | 电池反接保护 P-MOSFET（TI 参考设计） | DigiKey 快照约 US$0.295 @100；不是完整到岸价 |
| R3 | 1 | **CSR1206FKR100**, 0.1 Ω, 1%, 0.5 W | Stackpole, 1206 | TIDA-00757 BOM 中的电阻；虽然设计指南另有 100 mΩ 感测参数，但当前文本提取不足以证明 R3 连线/具体作用，需核对原始原理图与网表后才能定功能 | 分销商聚合价格快照约 US$0.129 @100；DigiKey 刊载页用于核对料号/规格，现价下单前重新读取 |
| C3 | 1 | **C3216X5R1A107M160AC**, 100 µF, 10 V, X5R | TDK, 1206 | 电池/电机母线储能（TI 参考设计值） | DigiKey 页面快照约 US$0.480 @100；MLCC 有效电容量会受 DC bias 影响，需核查曲线 |
| C9 | 1 | **EMK212BB7106MG-T**, 10 µF, 16 V, X7R | Taiyo Yuden, 0805 | 驱动电源本地去耦（TI 参考设计值） | 未在本表计价 |
| C8 | 1 | **C1005X7R1C103K050BA**, 10 nF, 16 V, X7R | TDK, 0402 | 驱动电源局部旁路/参考布局器件 | 未在本表计价 |
| J3 | 1 | **OSTTE020161**, 2 位、3.5 mm | On-Shore Technology, THT | 电机端子 | 未在本表计价；量产需校核电流、振动与线束拉力 |
| BT1, BT2 | 2 | **2462**, 双 AA 电池座 | Keystone, THT | 两个双节电池座串联成 4S1P，接线须防反/防松 | 未在本表计价；仅用于台架，不代表最终产品电池盒 |
| J1 | 1 | **61300211121**, 2 位 2.54 mm header | Würth Elektronik, THT | TI 参考板电池跳线/输入连接用途 | 未在本表计价；成品模块建议换成锁扣式连接器 |
| J_CTRL | 1 | 1×6、2.54 mm 排针/测试插座；通用规格，**未冻结 MPN** | THT | 外部 MCU/测试器控制：IN1、IN2、nSLEEP、nFAULT、3V3、GND | 样机件；电平由外部 3.3 V 控制器提供 |
| R_FAULT_PU | 1 | 10 kΩ, 1%, 0402/0603；通用规格，**未冻结 MPN** | SMD | nFAULT 开漏输出上拉至 3V3（若外部主控未提供上拉）；默认可 DNP | 选装；焊接前核对外部接口电压 |
| R_SLEEP_PD | 1 | 100 kΩ, 1%, 0402/0603；通用规格，**未冻结 MPN** | SMD | nSLEEP 下拉，确保接口悬空时驱动默认禁用 | 选装；确认驱动内部默认状态后可 DNP |
| TP_VBAT, TP_VM, TP_GND, TP_OUT1, TP_OUT2, TP_FAULT | 6 | 2 mm 或 Keystone 微型测试点；**未冻结 MPN** | THT/SMD | 同时测电池端、驱动端、电机端及故障信号 | 测试点布局需保留探头回流路径 |
| PCB-001 | 1 | 2 层原型板；尺寸/铜厚/板框未冻结 | FR-4 | 驱动、电池大电流回路与测试点 | 未报价；需按目标电流/温升检查铜厚和走线 |

### BOM 已核实的可计价小计（仅大件，100 pcs 价阶）

U3 + Q1 + R3 + C3 约 **US$2.76/套**（不含 C8/C9、连接器、电池座、PCB、SMT、运输、税费、测试、损耗和备料）。这是四个可查到价格的器件网页阶梯相加，不是整板 BOM 成本，也不是 EU 到岸价。样机 1 套零售阶梯约 US$5.05，仅作成本敏感性对照。

## 3. 第一版装配 / 测试方法

- R 枝参考板只装 DRV8833；L/S 等不同封装驱动应使用独立小板或 EVM，不把不同封装 IC 硬塞进一个 footprint。
- P 枝 DRV8214 先用 TI 官方 EVM，外接相同电源和电机样本，避免先花 PCB/NRE 复制第二套方案。
- L/S 枝 DRV8212P 与 DRV8213 用独立小板或小批样片并行比较；GC9112 仅在低电流样本/成本门槛触发时启动，AT8236 仅在 VM 条件满足时验证。未完成脉冲、温升和电源压降测试前均不进入产品装配。
- 外部电池输入默认用限流可编程电源，不装真实电芯时可串入电阻模拟电池内阻；再用 4×AA 新电池和部分放电电池复测。
- 不要直接将 TIDA-00757 BOM 的 R3=0.1 Ω 当作本板限流值：在原始原理图/网表中追踪其两端连接，确认是否及如何接入 AISEN/BISEN；再按 DRV8833 数据手册和桥并联方式核算电流调节。当前文本提取未完成该连线确认，因此 EVT-0 原理图中应先标记为待核，不得声称限流已设定。
- 上电前确认 `nSLEEP` 默认拉低/驱动禁用；接入电机后低压、限流、单次短动作，确认方向与故障信号，再进入脉冲和负载测试。

## 4. 不纳入本 BOM 的功能（避免假装客户产品已定型）

- MCU、BLE/Thread/Wi-Fi、固件、LED、键盘/指纹、无线认证；本板从外部测试接口控制。
- 真实门锁专用电机及机械传动；TIDA-00757 官方 BOM 不含能代表本项目锁体的电机。
- 充电器、锂电池保护、电量计、升压/降压稳压器；第一轮按电池直驱电机 + 外部控制逻辑供电验证。
- EMC/ESD/安规认证件的最终定值；电机线长、连接器、机壳和整机射频环境尚未知。
- 量产 BOM 报价、备选料承认、PCN/EOL 追踪与欧洲到岸成本。

## 5. 本次选型门与下一步

**EVT-0-R 分枝暂定：DRV8833PWPR + 经原理图复核后的 TIDA-00757 电池/电机功率级作为参考实现。** DRV8212P/DRV8213 等仍需平行小板或 EVM 评估；任何分枝都未获得目标负载通过结论。下一阶段按以下顺序继续：

1. 取得/归档 TI TIDA-00757 的最新可下载原理图、BOM、布局，并将功率级与 MCU/BLE/LED 相关部分明确分离；
2. 基于上述 BOM 画一张仅含电机功率级和测试接口的原型原理图；先逐项复核 DRV8833 并联桥、sense、电容和 P-MOS 极性连接；
3. 对 R 参考板、L/S 独立小板、P 的 DRV8214 EVM 使用相同电源、1 个低电流与 1 个高峰值等级有刷减速电机实施同一套脉冲/负载试验；C/H 通过各自电压/负载前置门槛后再加入；
4. 只有候选在适用电池窗口下通过启动/重复脉冲、温升、待机电流和故障状态检查，才进入 EVT-1；最终最多保留两条候选路线，再考虑 GC9112 成本样板或 AT8236 高电压分支。

当前文档已经构成**暂定 EVT-0 BOM**，但不应据此作批量采购。尚未画出本项目原理图、下单、制板或做硬件测试。

## 6. 价格/资料来源（网页快照：2026-12-14）

- TI TIDA-00757 官方设计页、BOM、参考设计文件：https://www.ti.com/tool/TIDA-00757
- TI TIDA-00757 设计指南：https://www.ti.com/lit/ug/tidubv3c/tidubv3c.pdf
- TI TIDA-00757 BOM（DRV8833PWPR、CSD25310Q2、CSR1206FKR100、C3216X5R1A107M160AC、连接器等）：https://www.ti.com/lit/pdf/TIDRMQ4A
- DRV8833PWPR DigiKey： https://www.digikey.com/en/products/detail/texas-instruments/DRV8833PWPR/2743167
- CSD25310Q2 DigiKey： https://www.digikey.com/en/products/detail/texas-instruments/CSD25310Q2/4701489
- CSR1206FKR100 DigiKey： https://www.digikey.com/en/products/detail/stackpole-electronics-inc/CSR1206FKR100/1646317
- C3216X5R1A107M160AC DigiKey： https://www.digikey.com/en/products/detail/tdk-corporation/C3216X5R1A107M160AC/2443485
- DRV8214RTER DigiKey： https://www.digikey.com/en/products/detail/texas-instruments/DRV8214RTER/22077487
- DRV8213RTER DigiKey： https://www.digikey.com/en/products/detail/texas-instruments/DRV8213RTER/22147249
- GC9112 LCSC： https://www.lcsc.com/product-detail/Gate-Drive-ICs_SX-globalchip-GC9112_C16197222.html
