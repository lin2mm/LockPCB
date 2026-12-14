# 欧洲锁具 OEM 首轮发现工具包（封存：当前不执行）

- 日期：2026-12-14
- 目标：验证有没有客户愿意提供真实电机/电池/锁体规格，并支持付费 NRE 或样机试点
- 优先账户：FUHR、GU/BKS、Tedee/GERDA、Winkhaus；ABUS、Nuki 作高竞争对照；REHAU 作门厂转介/集成伙伴
- 预算约束：首年 < US$100k 等值；不得在无客户规格、样件和付费意向时投入专属板卡开发
- 状态：这是未发送的内部历史材料；用户已明确要求不访谈，因此禁止据此联络客户、发送邮件或启动访谈

## 1. 本轮沟通目标

首轮不是推销一块“已完成”的板，也不是打听客户保密数据；只确认以下四点：

1. 对方是否掌握一款明确的电机锁产品平台和硬件决策权；
2. 对方是否存在低功耗、电池寿命、堵转、噪声、成本、二供或集成方面的真实问题；
3. 对方是否允许外部控制模块 / 联合开发 / ODM / 第二来源；
4. 是否愿意提供非保密规格或样件、支付 NRE / 工程样机费，并给出大致量产时间和年量级。

满足以上条件才进入客户专属设计。若只愿意讨论概念、没有规格或付费路径，记作市场访谈线索，不进入硬件开发漏斗。

## 2. 每类账户的切入点

| 账户 | 首次沟通的技术切口 | 要验证的问题 | 不要这样开场 |
|---|---|---|---|
| **FUHR** | 其机电多点锁与 SmartAccess 系统已有集成；询问特定平台是否存在电源/备用供电、电机诊断、控制接口或成本优化需求 | 目标产品是门体供电还是电池/备电？SmartAccess 的职责边界在哪里？外部驱动/电源子模块能否以 OEM 项目评估？ | 不声称要替换现有 SmartAccess；不把门体外供电需求假设成电池需求 |
| **GU/BKS** | A-Opener 属于多点锁的电动开门组件；围绕启动/堵转、电机接口、异常状态和门厂生产集成进行讨论 | A-Opener 周边控制电子由谁设计/采购？是否存在客户专属的供电/驱动版本？接口和责任边界由谁冻结？ | 不把 A-Opener 说成低压电池产品；不要求首轮就提供商业机密 |
| **Tedee / GERDA** | 电池式改装智能锁和锁具机械平台合作；讨论下一代电池寿命、堵转/锁体差异、维修/服务和新平台 | 电机/齿轮机构的公开目标规格是否可提供？是否有某个新型号/定制 OEM 项目？外部 PCBA 或二供是否接受？ | 不笼统承诺“更长续航/更低成本”；不把现售产品当作尚未解决的问题 |
| **Winkhaus** | blueMotion 是机电多点锁平台；讨论 OEM 门厂集成、马达电源与控制子系统，而非假设消费级电池锁 | 哪些控制/电源组件由 Winkhaus、门厂或第三方提供？是否有小批 OEM 版本需求？24V 系统是否存在备电或低功耗改版项目？ | 不将 24V 外供锁直接包装成 AA 电池产品；不建议未经验证地改安全相关回路 |
| **ABUS** | HomeTec Pro 已有电池驱动和智能电机控制器；只探询新平台/成本优化/第二来源/ODM 的可能性 | 自有架构哪些部分可外部合作？下一代平台何时立项？有无供应链或长期供货痛点？ | 不推标准通用板替换成熟产品；不索取其未公开电路或固件 |
| **Nuki** | Smart Module 正面覆盖门内集成电机锁控制，且有门厂合作；按战略集成/补充模块/区域合作切入 | Smart Module 的产品边界是什么？有无客户需要不同电压/驱动接口/功能安全子模块？是否存在 partner/ODM 评估流程？ | 不把 Nuki 作为容易成交的电池驱动板客户；不重复推售与其模块直接冲突的泛化方案 |
| **REHAU** | 门厂集成链路与制造流程；询问电子模块的选型责任、门厂研发需求及引荐机制 | 谁对门内控制板、电机和供应商准入负责？哪些集成问题由门厂提出？ | 不把型材/门窗系统伙伴误作最终 PCBA 买家 |

## 3. 首轮问题顺序（按 NextBoard 快速模式，批量填写）

### A. 产品与决策权

- 具体是哪一系列/机型？门锁、门机、改装驱动，还是门内电动多点锁？
- 您是锁体/整机设计方、品牌方、门厂集成方还是渠道方？谁拥有驱动、电池和 PCBA 的设计冻结权？
- 是新平台开发、现有产品降本、长续航升级、故障改善，还是第二来源项目？目标时间点是什么？

### B. 电机与机构

- 电机类型（有刷 DC / BLDC / 步进 / 其他）、型号与数据手册？
- 额定/启动/堵转电流，堵转持续时间，电压范围，动作周期，温升上限？
- 锁舌行程/预压力/最大机械负载？有无低温、门扇偏移、阻塞/未关严等异常工况？
- 用什么方式判定到位：限位开关、霍尔、编码器、锁控主板反馈，还是电流特征？

### C. 电池与控制接口

- 电池化学体系/节数/容量/允许放电电流？充电是否在本板范围内？
- 目标待机电流、每日操作次数、目标续航、低电量时必须完成的最后动作？
- 已有锁控 MCU、接口电压、方向/PWM/使能信号、故障反馈、线束长度？无线与加密由哪个模块承担？

### D. 商务与导入

- 预计样机量、试点量、量产时间、年度平台销量区间？
- 目标板卡/电控系统价格或允许成本区间？当前供应方案的主要痛点？
- NRE、样机、治具、认证和工程支持如何付费？能否提供电机/锁体/主板样件及测试条件？
- 供应商准入需要哪些质量/法规/安全文件？整机品牌方与 PCBA 供应商分别承担哪些责任？

## 4. 客户资格分级

| 级别 | 满足条件 | 下一步 |
|---|---|---|
| **A — 可进入样机定义** | 有明确产品/工程负责人；能提供电机、电池与锁体关键规格；有目标量和项目时间；接受付费 NRE/样机或已明确商业试点 | 签 NDA（如需要）→ 数据/样件交换 → 联合需求冻结 → 同一规格比较 A/B/C BOM |
| **B — 继续发现** | 产品相关且对话有效，但缺规格、没有付费机制或项目时间不清 | 只做一次跟进；要求补关键资料或安排第二次工程会；不做专属设计 |
| **C — 暂停** | 无决策权、无平台规格、只要免费设计/报价、没有可验证量或职责边界 | 放入长期观察，不投入硬件资源 |

## 5. 建议首轮英语邮件（可编辑，未发送）

**Subject:** Engineering discussion — motor-control integration for electromechanical locks

Hello [Name],

We are evaluating a compact motor-control subsystem for smart-lock and electromechanical-lock OEM platforms. Our current focus is battery/power optimization, reliable end-stop and stall handling, and a clean interface to an existing lock controller. We have not frozen a motor, battery, or product architecture yet, so we are looking for an OEM platform where the engineering requirements can be defined from real hardware rather than assumptions.

Would you be the right person for a short engineering discussion, or could you point us to the product or embedded-hardware owner? We would like to understand whether there is an upcoming platform, redesign, cost-down, or integration need; what motor and power classes are involved; and how your team evaluates an external module or paid engineering pilot.

We are not asking for confidential schematics or firmware in an initial conversation. A non-confidential motor type, voltage/current envelope, battery boundary, interface outline, project timing, and indicative production-volume band would be enough to determine whether a technical fit exists. If the fit is real, we can agree on an NDA and a paid sample/NRE scope before detailed design work.

Best regards,
[Name / Company / contact details]

## 6. 适合附带的一页非保密资料

在拿到规格前，只附一页“开发范围与输入清单”，不附假 BOM、未经验证的电路、单价承诺或电池寿命承诺：

- 目标：按 OEM 实际电机/电池/锁体参数设计可测试的电机控制子系统；
- 可讨论模块：电机驱动、峰值电流/堵转检测、低电量处理、控制接口、状态反馈；
- 三种供货探索路线：国产、海外成熟、混合；均待同一规格询价/样机验证；
- 客户需提供：电机、锁体、电池、主控接口、动作次数、故障工况、目标年量/时间；
- 不包含：未授权复制竞品、未经实测的安全/认证声明、免费专属原理图/BOM、量产保证；
- 试点机制：先冻结需求与验收项，再约定付费 NRE、样机量、验证范围和数据归属。

## 7. 本轮成功指标与下一步

- 选 4 家第一批账户分别发出定制化的技术交流邀请；当前没有用户授权发送，所以仅准备文案，不发送。
- 记录每家是否触达决策人、是否接受第三方模块、能否提供规格/样件、年量级/项目时间、付费试点意愿。
- 只要出现 1 家 A 级客户，即以其实际参数推进 `docs/hardware/06-system-decomposition.md` 的门槛，补充 `03-components.md` 和验证计划；不要先为不同电机做多版本 PCB。
- 如果 4 家均无规格或付费意向，先暂停产品化，继续筛新客户，而不是通过降低价格来赌市场。
