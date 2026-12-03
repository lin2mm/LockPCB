# T17 — 竞品全网采集与拆解记录

**状态：22条竞品台账；Lock Pro内部FCC图像逐页目视7/7，外部附件标题4/4但图像目视0/4；实物拆解0台、校准测量0项、可比实测0组。** 目录、搜索片段和宣传文字不等于实物拆解证据。

## 结论

- 用户要求的竞争产品清单已按型号展开至 `competitor_matrix.csv`（共 22 条待调查项，按明确型号/系列合并项计）；绝大多数机械、PCB、电池和电气字段仍为 `未采集`。
- Lock Pro FCC ID `2AKXB-W3500000` 内照附件7077761文字层标题逐页抽取7/7：拆壳视图、主板正反面/RF Chip标题、两块次板正反面/PCB Antenna标题、电池标题。可核查原始附件：[FCC-hosted 7077761](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761)；索引镜像：[fccid.io文字视图](https://fccid.io/ViewExhibitReport.cfm?id=7077761)。图注只确认标签，不确认芯片料号、PCB尺寸/层数、元件或电池配置。
- 外照附件7077763文字层标题逐页抽取4/4：front/rear、left/right、top/bottom、accessory；没有比例尺与校准尺寸，不能量板或外形：[FCC-hosted 7077763](https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763) / [文本视图](https://fccid.io/ViewExhibitReport.cfm?id=7077763)。
- 竞品尺寸/电流/扭矩/温度等可比实测仍为0组；22个台账行不等于已完成22项研究。

## 缺口 / 下一步

1. 对尚无证据的型号补 FCC ID、可公开拆解/专利/评测/评论/规格页；Lock Pro内部7页现已目视，但外部图像0/4、比例标定/PCB与器件信息仍待补；未知字段逐个填写 `未找到`，不能留作暗示性空白。
2. 对Lock Pro内部照片已有的刻度尺/照片做共面比例和透视校准，尝试读取器件标记；外部附件仍需像素目视。逐页记录图号、图像方向、估尺误差与证据等级。厂商图无可靠共面标尺时不得声称尺寸实测。
3. 拆实体机时记录型号、硬件/固件修订、PCB 长宽厚与层数、元件顶标、电芯及保护板、机械限位/离合/钥匙直通、电机条件；每次测量至少重复 3 次并报告最小/最大/典型及环境。
4. 仅当“同型号、可追溯来源、测量条件相同”时比较最小值/最大值/故障；评论和营销值单独标注，不混入规格书或实测统计。

详细字段与限制见 [`detailed.md`](detailed.md)；逐型号登记表见 [`competitor_matrix.csv`](competitor_matrix.csv)；可复核来源见 [`sources.csv`](sources.csv)；尝试失败记录见 [`failed_links.csv`](failed_links.csv)；证据状态图在 [`figures/evidence_map.svg`](figures/evidence_map.svg)。


## 新增明确缺口 / ProBots补抓状态

用户给出的ProBots Yale/Philips准确目标链接已实际重试；HTTPS、www、HTTP、主页、WP REST、Wayback、exact-path/title/site查询与YouTube/字幕线索均无文章正文/归档/转载/匹配视频。正文不可用，因此meta/canonical/alternate/Open Graph字段是“无法读取”，不是空字段或否定证据。逐项结果见 [`failed_links.csv`](failed_links.csv)。

ReverseToBuild文章由用户更正的路径是 `/teardown/switchbot-lock-pro-teardown-fcc-analysis/`；它的直接访问失败，本轮搜索索引提供不带`/teardown/`路径的文章片段。该文章自述基于FCC资料与工程分析，归类为FCC分析，不计入实物拆解。具体说法及证据边界在T1 README/detailed中。

人工看图列表及完成数字见 [T1 FCC人工看图清单](../T1_SwitchBot_Lock_Pro/FCC人工看图清单.md)：内部图像目视7/7；外部仅文字标题4/4、像素目视0/4。


本轮新增官方规格/功能抓取与数值条件表、证据等级和堵转/PCB适用性见 [`detailed.md`](detailed.md) 的“本轮官方产品来源补录”；来源S7–S13具体URL均为厂商支持/产品页面，不是拆解数据。FCC内部7页图像已实际查看，但未校准尺寸，不能据图声明PCB适配。
