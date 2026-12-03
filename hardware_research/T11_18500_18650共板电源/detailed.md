# 18500 and 18650 shared-PCB power architecture — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Confirmed scope and evidence
Both 18500 and 18650 series are confirmed project variants; shared PCB is a target, not a fit or electrical compatibility finding. User input gives one 18650 cell as 3.0–4.2 V; chemistry and exact SKU are not confirmed, and this range must not be assigned to 18500 without its own cell spec. A reseller listing for candidate Panasonic NCR18500A reports 3.6 V nominal/2040 mAh/3.88 A max and dimensions, but it is not selected hardware and is secondary [S18]. Molicel 18650 P28A and Tenpower 32HE PDFs are candidate-specific source leads only [S20,S22].
A common PCB concept should isolate common electronics from variant-specific cell holder/contact geometry, retain common regulated/driver interface only if both cell voltage/discharge curves support it, and have no assumption that housings, contacts or assembly interchange. Verify voltage minimum/maximum including protection cutoff, pulse current, DCIR across SOC/temperature, connector/contact drop, physical envelope, polarity and protection scheme independently for each SKU. Board can be electrically common while battery carrier/enclosure differs.

## 设计师比较

| Dimension | 18650 series | 18500 series | Shared-PCB decision now |
|---|---|---|---|
| Product existence | Confirmed by user | Confirmed by user | Source is project instruction |
| Exact SKU/chemistry | Missing; user voltage lead 3.0–4.2 V only for 18650 | Missing; do not infer range | No final electrical commonality claim |
| Candidate spec | P28A / 32HE manufacturer PDFs are leads [S20,S22] | NCR18500A reseller listing [S18] | Candidates not actual BOM |
| Pack envelope/contacts | Need variant CAD/measurement | Need variant CAD/measurement | Must not assume common mechanical fit |
| PCB target | Common where feasible | Common where feasible | Electrical and mechanical verification outstanding |

## 缺失项

- Exact chosen SKU/chemistry per series; 18500 voltage and protection limits unknown.
- Cell holder/contact/housing mapping, polarity, pack protection, maximum pulse current and cold DCIR not verified.
- Current project PCB fit and assembly compatibility across two housings not demonstrated.

## 建议后续步骤

1. Freeze exact cell part numbers and obtain manufacturer datasheets, including charge/discharge voltage, current, temperature and DCIR method.
2. Make a variant matrix for mechanical envelope, contacts, wiring and protection; keep variant-specific carrier/adapter until CAD and fit checks are proven.
3. Validate common PCB with worst-case voltage, pulse and thermal corners for both chemistries; test each pack independently before compatibility claims.

## 复现/检查

目录 `code/` 内提供电芯数值筛查、内阻压降/功耗/保护门限余量/电容保持时间敏感度计算，以及面向该任务的测试。所有输入条件均显式给出；不是实测，也不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## 18500候选料号证据（不可泛化为系列参数）
|候选/来源|规格或测试数据|最小/最大/典型|条件|故障关联|可靠度/边界|
|---|---|---|---|---|---|
|NCR18500A specification mirror [S26]|典型容量2040 mAh、最低1940 mAh；3.6/3.7 V nominal；4.2 V charge、2.5 V cutoff；最大放电3.88 A|capacity min 1940 / typical 2040 mAh；最大电流3.88 A是规格上限，未代表实际项目可持续输出|容量测试标称0.388 A、25°C；放电最大值的温度/连续定义须回原版规格书|电芯压降、保护和端子阻抗可能导致马达启动欠压|规格镜像，中；待核制造商原始PDF与批次|
|NCR18500A独立测试 [S27]|0.39 A、2 A、4 A测试；约23–24.5°C；重复≥2次（通常3–4次）；文中报告2 A约1981 mAh、4 A约1940 mAh|报道点不是样本总体min/max/typical；测试样本的容量点仅代表该样品|ZKETECH EBC-A20，独立持架，休息1–1.5 h；具体cutoff见原文|较大负载下能量下降与电压曲线变化需结合本品门限测量|独立实验，中；不是本项目采购批次|
|Keeppower 18500-A3 [S28]|卖家列2C 4.5 A continuous、约3C 6.75 A/3 s pulse|页面给额定/单脉冲条件，不提供当前项目批次min/max分布|卖家规格页；未取得原厂datasheet确认完整温度/保护条件|若脉冲条件/保护板能力错配可能导致掉压、保护切断|二手/低-中；不作为定型依据|
|Keeppower P1850C3 [S29]|保护型按钮顶端18500，最大外形约18.5×52.4 mm，卖家列4 A|页面容量典型/最小需对具体SKU复核；保护板型号及trip曲线未知|商家产品页，保护板集成|外形超出裸电芯名义尺寸、保护电路可能在马达峰值切断|二手/低-中；只作外形和规格线索|

### 变体决策边界
1S 18650仍为V1方向；工程师“3.0–4.2 V”只标**待核验**，不可作为18500供电范围。以上18500规格候选显示不同裸芯/保护型版本的尺寸、电流和保护差异，因此共板只能以所选具体SKU通过电压、脉冲、保护、温度和机械公差测试后成立。


## NCR18500A 规格与测试/保护边界（数值逐项记条件）

| Metric | Min / max / typical | Test condition | Failure relation / value-to-fault | Source / confidence |
|---|---|---|---|---|
| Capacity spec mirror | minimum 1940 mAh at 0.388 A; typical 2040 mAh listed in model title/secondary listings | Spec mirror states 25°C and 2.5 V endpoint for capacity tests [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | Capacity cannot be equated with motor pulse capability; low SOC/cold resistance may cause MCU reset or driver UVLO | Candidate-spec mirror; medium, exact original revision unverified |
| Nominal / charge / cutoff voltage | 3.7 V nominal / 4.2 V charge / 2.5 V cell discharge cutoff | NCR18500A spec text [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | 2.5 V is cell test cutoff, not a verified product protector threshold | Mirror text; medium |
| Max discharge entry | 3.88 A | The spec’s line says max discharge; duration, temperature/SOC, and continuous/pulse meaning are not given in that line | Must not claim 3.88 A continuous. Motor leads ~2 A stall are also unmeasured; system pulses still require exact cell and protection validation | Ambiguous source field; medium-low |
| Cycle-life test current | 1.94 A continuous to 2.5 V, at 25°C, with ≥54 min criterion | Explicit test statement in same mirror [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) | This supports only that specified cycle-life test condition; not a 3.88 A continuous rating | Spec mirror; medium |
| Independent capacity points | At 0.39 A near 2100 mAh; 2 A: ~1981 mAh/6.9 Wh; 4 A: ~1940 mAh/6.5 Wh | One reviewer’s sample, EBC-A20, self-made holder; charged per stated spec; rest 1–1.5 h; 23.0–24.5°C; each test at least twice, usually 3–5 repetitions [S31](https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/) | No published population range/lot traceability; capacity results do not prove safe pulse temperature or PCB operation | Independent test/review; medium for that sample, low generalization |
| Internal resistance | Reviewer reports ~38±1 mΩ at 1.94 A fully charged; spec mirror OCR shows “≥100 mΩ” AC 1 kHz at 50% SOC | Different methods/conditions and potential OCR/identity issue [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf), [S31](https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/) | Conflict makes resistance unsuitable as a design limit; use 38mΩ and 100mΩ only as sensitivity points | Conflicting secondary/spec mirror; low-medium |
| Protection threshold scenario | 2.75 V assumed only | No exact BMS/protection IC or trip delay/tolerance evidence found | At OCV 3.0 V, I=2 A, R=38mΩ ideal sag 76mV, load 2.924V (174mV over hypothetical 2.75V); at R=100mΩ load 2.800V (50mV over). Contacts/temp/aging can consume margin | Arithmetic exact under assumptions; threshold unverified |
| Bulk capacitance | 220µF user scenario | Constant 2 A, permitted droop 0.5 V, ideal C only | `t=CΔV/I=55µs`; excludes ESR/ESL/tolerance and is too short to bridge a millisecond-scale motor event | Conditional calculation; not device measurement |

`code/cell_power_sensitivity.py` evaluates sag, I²R and cutoff margin from explicit OCV/R/cutoff values and ideal capacitor hold-up; `test_cell_power_sensitivity.py` checks the equations and given cases. No source here proves the selected 18500 cell, current limit, protector threshold, or 18650 family envelope. Exact lot/MFR data, protector MPN/trip delay, current waveform and cold/low-SOC resistance remain open.


## NCR18500A规格镜像补录（不能映射到竞品）

抓取的规格PDF [NCR18500A 2040mAh cell specification](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf) 标题称2040mAh、标称3.7V；文本表列最低容量1940mAh（0.388A放电至2.5V，23±5°C）；最大放电电流栏写3.88A，但没有足够信息确认连续时间/脉冲条件，不能当作项目连续额定。规格描述初始容量试验和300次循环后1.94A放电至2.5V，最低时长分别≥54min、≥38min；这些是规格试验判据，不是LockPCB负载实测。尺寸标称直径18.5mm、长度49.5mm，重量最大34.5g；初始阻抗文本原样写“≥100mΩ（1kHz、50% SOC）”，不自行修正这个可能异常的比较符号。该PDF是镜像，制造商原版、批次、保护板仍待核验。

|指标|最小|最大|典型/标称|条件|故障关联|可靠度/URL|
|---|---:|---:|---:|---|---|---|
|容量|1940mAh|未列|标题2040mAh|0.388A放电至2.5V；环境23±5°C|无项目堵转配对数据|规格镜像，中，[PDF](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf)|
|放电电流|未列|3.88A规格栏|未列|最大值时长/温度/连续定义不明|不能据此判断能否避免堵转压降|规格镜像，中，同上|
|循环容量判据|300次后≥38min|—|初始≥54min|1.94A恒流放电至2.5V；循环/温度按文件方法|没有与锁具故障关联|规格镜像，中，同上|
|外形/质量|—|34.5g最大|18.5mm直径×49.5mm长度|文件尺寸/重量声明|只用于候选包络核对，不证明共板或装配适配|规格镜像，中，同上|

同一指标在LockPCB实际负载条件下的最小/最大/典型电流、端电压与故障关系均为0组；18500共板、装配fit、保护动作与热性能均待验证。
