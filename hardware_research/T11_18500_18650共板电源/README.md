# 18500 and 18650 shared-PCB power architecture

**状态：部分桌面研究已整理；具体电芯、保护和共板边界未确认；实物测试和兼容验证未完成。**

## 给设计师的结论

Both 18500 and 18650 series are confirmed project variants; shared PCB is a target, not a fit or electrical compatibility finding. User input gives one 18650 cell as 3.0–4.2 V; chemistry and exact SKU are not confirmed, and this range must not be assigned to 18500 without its own cell spec. A reseller listing for candidate Panasonic NCR18500A reports 3.6 V nominal/2040 mAh/3.88 A max and dimensions, but it is not selected hardware and is secondary [S18]. Molicel 18650 P28A and Tenpower 32HE PDFs are candidate-specific source leads only [S20,S22].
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
