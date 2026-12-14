# 智能门锁电机控制 — 多品牌驱动器扩展候选与供应链分枝

- 日期：2026-12-14
- 状态：公开数据初筛；候选枝供下一轮 EVT-0 并行评估；**不是采购清单、产品定型或量产 BOM**
- 上游决策树：`docs/hardware/11-bom-decision-tree.md`
- 参考输入：`docs/hardware/09-reference-derived-inputs.md`
- 当前假设窗口仅用于筛选：TI TIDA-00757 的 4×AA 3.7–6.4 V；并非用户已确认的产品电池规格或负载规格。

## 1. 扩展后供应商地图

| 提供方/品牌 | 型号 / 扩展枝 | 公开核心能力 | 对 4×AA 参考窗口的初步判断 | 建议分枝/风险 |
|---|---|---|---|---|
| Texas Instruments | DRV8833PWPR / R | 双 H 桥；TIDA-00757 智能锁参考基线 | 电压窗口初步覆盖 | 参考复现枝；R3=0.1 Ω 用途先查原图网表，不凭 BOM 推断 |
| Texas Instruments | DRV8210P / D、DRV8837 / E | 单 H 桥、低静耗选项；DRV8210P 适合低电流，DRV8837 输出能力较高 | 电压范围可覆盖 | 低电流/低待机分枝；分别核对高 RDS(on)、推荐电流与板级热限制 |
| Texas Instruments | DRV8212P / L、DRV8213 / S、DRV8214 / P、DRV8874 / G | 低静耗、IPROPI/堵转诊断、纹波计数、较高电流等不同功能 | DRV821x 适配参考窗口；DRV8874 VM 最低 4.5 V，不覆盖 3.7 V 末端 | 不是同功能替换，按功能分别评估；4 A/6 A 峰值均非连续额定 |
| Monolithic Power Systems (MPS) | MP6612/MP6612D / M | 单 H 桥；4–40 V；5 A 连续宣传规格；电流检测、逐周期限流/调节、故障保护；TSSOP-20EP | 4.0 V 最低工作电压，比 4×AA 参考下限 3.7 V 高；不能保证全包络直驱 | 高电流/电流感测枝；只有电池最小 VM ≥4 V 或电源被管理时入测；公开产品/料号与库存需复核 |
| Analog Devices / Maxim | MAX14870 / A | 4.5–36 V；约 2.5 A peak；外部分流电流限值/快速衰减，带故障输出；TDFN-12 | 最低 4.5 V，不覆盖低电压末端 | 高性能电流调节对照枝；高于 AA 窗口底端，且睡眠约 10 µA max（12 V 条件），需权衡续航/成本 |
| Infineon / MOTIX | TLE9201SG / I | 5.0–28 V；6 A H 桥等级；约 100 mΩ/开关典型；SPI 诊断/状态；AEC-Q100；带电流斩波保护 | 最低 5.0 V，不覆盖 3.7 V 末端，4×AA 低电压区不可直驱 | 工业/车规高电流诊断枝；典型 8 A 电流限制阈值不是精确目标调节，待机电流的具体条件按数据手册复核，封装与软件接口更复杂 |
| Heroic / 禾润电子 | HTD9202 / U | 2–6 V；厂商产品页标示 DFN8 2.0 A continuous、SOP8/SOT23-6 1.8 A；0.3 Ω 总导通电阻；sleep、UVLO、thermal shutdown | 覆盖 3.7 V 低端，但 4×AA 新电池 6.4 V 高于 6.0 V 上限 | 国产低压主候选；必须选 DFN 与相应封装额定；只有上端 VM 被控制在 ≤6.0 V、或已确定电池最高值 ≤6.0 V 时直接评估；检查受控 datasheet 修订和电流热定义 |
| Heroic / 禾润电子 | HR1124S / V | 1.8–6.8 V；SOP8；约 1.2 A continuous、约 0.3 Ω (HS+LS)；约 10 nA standby、约 0.2 mA operating-current 引述 | 电压范围可覆盖假设 3.7–6.4 V | 国产低电流/极低待机枝；只有目标电机波形确在持续/峰值/热限制内才适合；公开说明以热关断为主，不等同可编程限流/电流检测 |
| ChipNorth / 芯北科技 | CN8001 / W1；CN8001A / W2 | CN8001：2.7–6 V、0.8 A continuous、3 A peak（峰值时间需看 datasheet）；CN8001A：2–6 V、0.8 A continuous、OCP/TSD；多种封装 | CN8001A 可覆盖低端，但 6.0 V 上限仍低于参考假设 6.4 V；CN8001 低压端 2.7 V 可用 | 国产最低成本/低电流枝；不可因 3 A peak 判断能过门锁启动；需控制母线最高值、核对所选版本修订及受控供货 |
| Bardeen Micro / 深圳博德安 | BDR6122F-S / W | 0–12 V VM 与 1.8–6 V VCC 分供；SOP8；1.85 A 上限参数、约 280 mΩ；sleep/保护 | 电机轨电压覆盖；逻辑 VCC 对 4×AA 6.4 V 上端不直接兼容 | 国产分供轨/低压 H 桥研究枝；公开 V1.2 电流/静耗描述不一致（简述的 10 nA 与表内 60–90 µA 等数据需原厂澄清），严禁直接按宣传静耗做续航承诺 |
| Toshiba | TB6612FNG / 已有 T 枝 | 双 H 桥；低压时电流限制降额；适合两个小电机，不预设并桥 | VM 电压覆盖但低于 4.5 V 时工作电流上限显著下降 | 继续作为双执行器枝，须按数据手册 operating current 而非 absolute maximum 判定 |

## 2. 新增供应商分枝的启用门

这些枝与 11 号文档的 R/L/S/P 主筛选并行，但不需要第一批全部制板。按相同仪器、同一电机样品、同一电池模拟点比对。

| 新枝 | 进入门槛 / 初始最小 BOM | 重要淘汰门 |
|---|---|---|
| **M — MPS MP6612(D)** | 2–3 颗芯片或 EV6612D EVB；外加应用手册建议的电流设定/CS、旁路与故障网络 | 电池最低 VM <4.0 V 则不作为直接驱动枝；高静态工作状态、启动脉冲/温升和实际 ISET 配置不过门即淘汰 |
| **A — ADI MAX14870** | 2–3 颗或 MAX14870EVKIT；按 datasheet 的 RSENSE/COM/SNS 连接并留可替换电阻 | VM 低于 4.5 V 不得直驱；核对 2.5 A peak（而非 DigiKey 参数分类中的电流字段）和 shutdown current；若整机 sleep 预算无法接受，淘汰 |
| **I — Infineon TLE9201SG** | 2–3 颗；先在评估板/小板验证 PWM/DIR、DIS、SPI/ERR 与故障清除 | VM 低于 5.0 V 不得直驱；SPI 软件成本与数据手册规定条件下的 standby current 是否值得，为进入产品板的门槛 |
| **U — Heroic HTD9202** | 选定一个封装、2–3 颗；优先 DFN8 方案（产品页规格为 2 A continuous）；SOP/SOT23-6 独立按 1.8 A 条件评估 | 供电必须控制在 2–6 V；如果不能保证电池最高端 ≤6 V，直接电池轨方案淘汰或改独立受控 VM，不得只用 PWM 作为过压合规替代 |
| **V — Heroic HR1124S** | 3–5 颗 SOP8；可用厂商评估板/独立小板；同步测驱动 IC 和整板 sleep | 持续电流约 1.2 A 上限不可当不降额目标；如真实启动/卡滞脉冲越界或系统静耗超过预算则淘汰 |
| **W1/W2 — ChipNorth CN8001/CN8001A** | 每个版本各 3–5 颗，先小板；W2 CN8001A 的厂商页列有 OCP/TSD，W1 参数/保护功能以对应版手册为准 | 电流上限主要为约 0.8 A 连续；6 V 上限需处理；峰值脉冲规格未清晰前不按峰值数字准入 |
| **W — Bardeen BDR6122F-S** | 2–3 颗加独立 VM/VCC 电源监测；分别测 VM sleep、VCC sleep 和桥禁用电流 | 先要求厂家书面解释 datasheet 静耗矛盾，并拿到完整受控版与温度/负载条件；否则只作为桌面候选，不制板 |

### 评估板可用性门

| 器件/供应商 | 桌面核实的可用性 | 进入评估建议 |
|---|---|---|
| MPS MP6612D | MPS 官方列有 EV6612D-F-00A；官方页显示 Active，页面出现有限库存/约 US$50 快照 | 适合先用 EVB 验证 CS/ISET 和热行为；采购前复核当前库存、EVB 版次与可改动性 |
| ADI/Maxim MAX14870 | ADI 官方产品页标注 Evaluation Kit Available；有 MAX14870EVKIT | 适合快速验证感测/限流；EVK 上默认配置和分流电阻须检查，不能默认 current regulation 已启用 |
| Infineon TLE9201SG | 本次桌面检索未核实到可直接订购的配套 EVB 型号 | 先查 Infineon 当前评估套件目录；如无可用板，使用厂商推荐 layout 做小板，先测 SPI 故障状态 |
| Heroic HTD9202 / HR1124S | 原厂有产品页/资料；本次未确认原厂专用评估板。市面可见第三方 HR1124S 模块，不等于生产级参考设计 | 第三方模块只可作电机功能预检；量芯片级电流、sleep 或温升时需自制受控 PCB/夹具 |
| ChipNorth CN8001/CN8001A | 原厂提供资料和样品申请入口；本次未确认原厂 EVB | 先申请可追溯样品，按具体封装 datasheet 做小板；不得把通用模块结果当做器件额定验证 |
| Bardeen BDR6122F-S | 本次未核实原厂 EVB | 只有拿到受控资料和静耗矛盾澄清后再打样 |

EVB 的存在只能降低原型门槛，不代表候选已经满足电池窗、温升或量产供应条件；需把“芯片可得”“评估板可得”“授权批量供货”分成三列管理。

## 3. 不应进入新设计的“参数看起来很大”候选

| 型号/品牌 | 资料发现 | 结论 |
|---|---|---|
| **Toshiba TB67H450FNG** | 官方产品页标记 **Not Recommended for New Design (NRND)**；工作 4.5–44 V；推荐运行电流 ≤3 A，3.5 A 属于绝对最大值，峰值仅纳秒级边界 | 除非既有客户平台锁定该料并获得生命周期批准，不增加新 EVT 板；可看带自动恢复的 TB67H451FNG，但仍有 4.5 V 最小 VM，另须核其具体状态 |
| **NXP MC33926** | NXP 官网明确 End of Life，列出 last-time-buy 2027-08-06、last-time-delivery 2028-08-06 | 仅作历史架构/旧平台替代背景，不采入新设计 BOM；高库存第三方料不改变原厂 EOL 风险 |
| **Allegro A4950** | 厂商数据手册电气工作范围为 VBB 8–40 V，±3.5 A peak 等额定；分销商可能按 3.5 A 显示 | 不适合 4×AA 直驱；仅在系统转为 ≥8 V 电池/升压架构时重新打开，不能把 40 V 绝对上限误读为最低工作电压 |
| **Toshiba TB67H450 / Allegro A4950 与 NXP MC33926 高电流旧型号** | 分销商有现货/聚合页有价格，或绝对最大电流亮眼 | 现货不替代 NRND/EOL、最低工作电压与建议热条件；先过生命周期/电压硬门槛再比价格 |

## 4. 新的分枝决策路径

```text
先通过电机类型/电池窗口门 G0–G1，再测电流波形：
  ├─ 3.7V 附近仍要驱动且 VM 峰值可控至 ≤6.0V
  │    └─ U：HTD9202（封装依电流档）并行比 DRV8833；未控上端则不准直连
  ├─ 电池上限 6.4V 可直接到 VM、实际电机电流较低
  │    ├─ V：HR1124S（≤约1.2A连续区间）
  │    ├─ W1：CN8001（≤约0.8A连续）/ W2：CN8001A（低压且需核实限流）
  │    └─ W：BDR6122F-S（双供电轨与静耗数据需先澄清）
  ├─ 系统已能保证 VM ≥4.0V，且测得高启动脉冲/需要 current sense
  │    └─ M：MP6612(D)；若最低轨不足4.0V则必须重新评估升压损耗
  ├─ VM 始终 ≥4.5V（或另有经验证的电源变换）
  │    └─ A：MAX14870（低额定峰值/外部分流限流）
  └─ VM 始终 ≥5.0V（或另有经验证的电源变换）
       └─ I：TLE9201SG（SPI诊断/高电流，电流限制阈值约8A typ）
```

以上是规格筛查树，不代表设计确定。决定候选是否留在 BOM 的共同证据仍是：电池端及 VM 实测波形、负载电流持续时间、封装温升、sleep 电流、动作可靠性、器件修订与生命周期。

## 5. 价格/供应快照及资料来源（查阅日期：2026-12-14）

价格来自公开页面/分销阶梯或代理页面，区域、包装、授权链和含税口径不同；有些结果是历史缓存或现货卖家页面，均不是承诺价格。

| 型号 | 价格/供应线索 | 资料来源 |
|---|---|---|
| MP6612/MP6612D | 芯片本轮未取得可核验、稳定的授权渠道阶梯价；MPS EV6612D-F-00A 官方评估板页面显示约 US$50/低库存，页面价格库存需下单前复核 | MPS：https://www.monolithicpower.com/en/mp6612d.html；datasheet：https://www.monolithicpower.com/en/documentview/productdocument/index/version/2/document_type/Datasheet/lang/en/sku/MP6612DGF/document_id/9901；官方 EVB：https://www.monolithicpower.com/en/ev6612d-f-00a.html |
| MAX14870ETC+T | DigiKey 搜索快照约 US$3.636 @100，库存快照约 4,122；MAX14870EVKIT 页面约 US$133.81 | ADI：https://www.analog.com/en/products/max14870.html；DigiKey：https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/MAX14870ETC-T/5050181 |
| TLE9201SG | Mouser/授权分销聚合快照约 US$2.95 @100；不同封装后缀/库存量价差明显，现价待实时复核 | Infineon：https://www.infineon.com/part/TLE9201SG；datasheet：https://www.infineon.com/assets/row/public/documents/10/49/infineon-tle9201sg-ds-en.pdf |
| HTD9202 | Sekorm 快照不同封装约 ¥0.33–0.45，标示少量现货；代理页价格不是正式量产报价 | Heroic 原厂页：https://www.heroic.com.cn/product/motor-driven/motor-driven2-217.html；Sekorm：https://www.sekorm.com/news/91562146.html |
| HR1124S | Sekorm 快照约 ¥0.51–0.61，标示约 60 件少量现货；具体封装/税含与采购追溯需复核 | Heroic 原厂页：http://heroic.com.cn/products/motor/brushed-dc-motor-driver-chip/hr1124shr1154d-145.html；Sekorm：https://www.sekorm.com/doc/1111171.html |
| CN8001/CN8001A | 本轮未取得足够可靠的当日授权分销价格；历史 2023 LCSC/样品阶梯只能作为成本筛查线索，不计入现 BOM 成本 | ChipNorth 原厂产品页：https://www.chipnorth.com/productclass_32/productdetail_74.shtml；CN8001A：https://www.chipnorth.com/productclass_32/productdetail_73.shtml；datasheet 镜像：https://datasheet.lcsc.com/lcsc/2206231830_Xinbei-Electronics-Technology-CN8001DHR_C3039513.pdf |
| BDR6122F-S | X-ON 第三方 listing 快照约 US$0.328/颗（MOQ 5）但配送/原厂追溯须复核；不以此作成本承诺 | 厂商资料镜像：https://atta.szlcsc.com/upload/public/pdf/source/20240320/7EA1C5C6B37DCCD8B952CFF74D6A7AAE.pdf；价格线索：https://www.xonelec.com/mpn/bardeenmicro/bdr6122fs |
| TB67H450FNG | 供应商页面仍有价格和现货摘要，但 Toshiba 官方状态是 NRND，因此不据此考虑新设计采购 | Toshiba：https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB67H450FNG.html |
| MC33926 | 可见库存/聚合报价仍在，但 NXP EOL 状态优先级最高 | NXP：https://www.nxp.com/products/MC33926；停产通知：https://www.nxp.com/pcn/202608007DN |
| A4950KLJTR-T | 本轮未留存可复核的授权渠道正式报价；厂商工作电压从 8 V 起，不适配 AA 直驱 | Allegro：https://www.allegromicro.com/en/products/motor-drivers/multichannel-and-solenoid-drivers/high-side-and-low-side-drivers/a4950；datasheet：https://www.allegromicro.com/~/media/Files/Datasheets/A4950-Datasheet.pdf |

## 6. 供应商/器件选择建议

### 全并行功率 BOM 的可选 OnMicro 控制层 overlay

将昂瑞微 OnMicro 作为一个额外的**控制/无线子系统选项**接到本文件全部 M/A/I/U/V/W 并行驱动分枝，并与 11 号文件的 R/L/S/P/C/H/D/E/T/G/X 及 10/17 号文件的 DRV8833、DRV821x 等路线保持一致：

| BOM item | Optional part | Capability / source | Not this function / open verification |
|---|---|---|---|
| U_MCU | OnMicro OM6626B (QFN32, 4 × 4 mm); OM6626A LGA28 is a separate layout option | BLE 5.3/2.4 GHz SoC, Cortex-M4 up to 64 MHz, SRAM/flash, GPIO/PWM, I²C and ADC per official public page: https://www.onmicro.com.cn/BLE/649.html | Not an H-bridge or protection element. Verify controlled datasheet, reference schematic/PCB, exact clocks/RF network, package availability, SDK/toolchain and lifecycle before any design freeze. |
| Support parts | Crystal, RF match/antenna, decoupling, programming/reset interface | Values to follow the controlled OM6626B guide/EVB | No guessed values or universal footprint; route RF/control separately from motor current. |
| U_REG (optional) | OM71353 only as a separate buck-supply study | Official page states 3.5–28 V input, up to 5 A output and 137 µA operating IQ: https://www.onmicro.com.cn/DCDC/757.html | Buck regulator, **not** a motor driver. Not baseline until standby budget, dynamics and thermal behavior are tested. |

Every power-stage branch retains its own driver IC, current sense/protection, connectors and safe-disable behavior. The SoC must not be assigned the safety function of stopping a motor on software alone. OM6629 is future evaluation only pending controlled datasheet and software/support verification. Public price, authorized inventory and MOQ are `Q/NV`; no supplier contact, quote, sample request or purchase occurred. The official public information reviewed does not establish an OnMicro brushed motor H-bridge or 3-phase BLDC/PMSM power-stage part number. Search hits for OB6617/OB6627/OB6625 belong to On-Bright/昂宝电子 (a different vendor), not OnMicro/昂瑞微; don't merge those into the OnMicro BOM. [OnMicro catalog](https://www.onmicro.com.cn/) [On-Bright OB6617](https://www.on-bright-gz.com/chipdetail/cid/21/id/183.shtml).



1. **低电压国产首轮增加 U/V/W 的筛选**：HTD9202 的 2–6 V 区间与参考电池窗口部分重叠最好，但电池最高 6.4 V 超出；HR1124S 的 1.8–6.8 V 窗口覆盖更完整，但约 1.2 A continuous 限制电流档；CN8001A 的 2–6 V/0.8 A 档只适合作低电流或成本边界样本。
2. **高电流多品牌增加 M/A/I**：MPS MP6612 的 4 V 下限最接近 AA 低端且有检测/调节；MAX14870 的最低 VM 为 4.5 V、TLE9201SG 为 5.0 V，均有诊断/限流价值但无法覆盖 3.7 V 末端直驱；不可为了 5 A/6 A 峰值先加入升压级，须先量电池压降。
3. **国内供应链优先不等于“只看中国品牌”**：可将 MPS、Infineon、ADI 的已核实供货渠道作为功能/第二来源基准；品牌来源、封装、质量追溯、PCN/EOL 和地区交付分别打分。
4. **严格淘汰生命周期错配件**：NXP MC33926 官网已经 EOL，Toshiba TB67H450FNG NRND；两者从新产品 BOM 排除，即使第三方仍报有现货或低价。
5. **本轮建议并行板数量控制**：在一块参考枝板之外，新增最多 3 类代表枝：一块国产低压/电流较高板（HTD9202 or HR1124S 二选一依电池上限/电流门），一块 MPS 或 Infineon/ADI 的≥4 V 高电流板，一块国产极低成本小电流板（CN8001A 或 HR1124S）；同枝候选先用小样或现成评估板，不一次做多种 PCB。

所有候选仍须回到真实电机/电池/锁体参数和热测试后收敛。此表的公开供货/价格快照不等同正式报价，也未联系任何客户或供应商。
