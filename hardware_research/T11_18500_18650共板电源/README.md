# 18500 and 18650 shared-PCB power architecture

**状态：桌面电芯候选与条件化电源灵敏度计算已整理；18500/18650产品系列存在已确认，但料号、保护参数、共板电气/机械适配和实物验证均未完成。**

## 给设计师的结论

Both 18500 and 18650 series are confirmed project variants; shared PCB is a target, not a fit or electrical compatibility finding. User input gives one 18650 cell as 3.0–4.2 V; chemistry and exact SKU are not confirmed, and this range must not be assigned to 18500 without its own cell spec. Candidate NCR18500A records include 3.6/3.7 V nominal, 2040 mAh typical/1940 mAh minimum under specified test, and a 3.88 A maximum-discharge entry whose duration/continuous meaning is not defined in the reviewed spec text. Treat it as a candidate-specific value, not a continuous rating or approved-cell limit [S18](https://www.keeppower.com.cn/products_detail.php?id=534), [S26](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf), [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf). Molicel 18650 P28A and Tenpower 32HE PDFs are candidate-specific source leads only [S20,S22].
A common PCB concept should isolate common electronics from variant-specific cell holder/contact geometry, retain common regulated/driver interface only if both cell voltage/discharge curves support it, and have no assumption that housings, contacts or assembly interchange. Verify voltage minimum/maximum including protection cutoff, pulse current, DCIR across SOC/temperature, connector/contact drop, physical envelope, polarity and protection scheme independently for each SKU. Board can be electrically common while battery carrier/enclosure differs.

## 对比表

| Dimension | 18650 series | 18500 series | Shared-PCB decision now |
|---|---|---|---|
| Product existence | Confirmed by user | Confirmed by user | Source is project instruction |
| Exact SKU/chemistry | Missing; user voltage lead 3.0–4.2 V only for 18650 | Missing; do not infer range | No final electrical commonality claim |
| Candidate spec | P28A / 32HE manufacturer PDFs are leads [S20,S22] | NCR18500A reseller listing [S18] | Candidates not actual BOM |
| Pack envelope/contacts | Need variant CAD/measurement | Need variant CAD/measurement | Must not assume common mechanical fit |
| PCB target | Common where feasible | Common where feasible | Electrical and mechanical verification outstanding |
## 证据边界与缺项

- Exact chosen SKU/chemistry per series; 18500 voltage and protection limits unknown.
- Cell holder/contact/housing mapping, polarity, pack protection, maximum pulse current and cold DCIR not verified.
- Current project PCB fit and assembly compatibility across two housings not demonstrated.

## 下一步

1. Freeze exact cell part numbers and obtain manufacturer datasheets, including charge/discharge voltage, current, temperature and DCIR method.
2. Make a variant matrix for mechanical envelope, contacts, wiring and protection; keep variant-specific carrier/adapter until CAD and fit checks are proven.
3. Validate common PCB with worst-case voltage, pulse and thermal corners for both chemistries; test each pack independently before compatibility claims.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。`code/cell_screen.py`区分规格数字头间距和“持续/热定义已核”标志；数值筛选不等于批准。图为信息图/示意，不代表实物测量。


## 关键候选数值的边界与条件化计算

- NCR18500A spec mirror lists 3.88 A maximum discharge but does not define duration/continuous rating for that line. It separately describes 1.94 A continuous discharge at 25°C to 2.5 V with a ≥54 min cycle-life criterion [S30](https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf). Do not recast the 3.88 A figure as sustained current.
- An independent NCR18500A sample test reports capacity points at 0.39 A, 2 A and 4 A, at 23.0–24.5°C, after standard charge/rest, using a ZKETECH EBC-A20 and a self-built holder; 2 A result about 1981 mAh and 4 A about 1940 mAh are that test/sample results, not population min/max or a product rating [S31](https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/).
- User asks to screen a common 2.75 V over-discharge protection point. No exact protector MPN/threshold/delay/tolerance has been verified; 2.75 V is an assumed scenario only. The candidate cell mirror’s 2.5 V discharge cutoff is not itself an acceptable product protection setting.
- Conditional arithmetic: at 2 A, 38 mΩ yields 76 mV cell sag and 152 mW I²R; 100 mΩ yields 200 mV sag and 0.40 W. The 38 mΩ value is an independent sample/measurement lead, while the mirrored spec OCR says ≥100 mΩ, so these are sensitivity cases—not a guaranteed NCR18500A resistance range. At open-circuit 3.0 V, 2 A, and assumed 2.75 V cutoff, margins are 174 mV (38 mΩ) and 50 mV (100 mΩ), before contacts, wiring, temperature/SOC effects or protector dynamics.
- 220 µF provides an idealized 55 µs at 2 A only if 0.5 V droop is allowed (`t=C·ΔV/I`). This excludes capacitor ESR/ESL, DC bias, tolerance, aging, wiring and load shape; it cannot cover a millisecond motor-start interval.
- Reproduce with `python3 code/cell_power_sensitivity.py`; outputs are conditional calculations only.
