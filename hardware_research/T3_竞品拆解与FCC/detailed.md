# Competitor teardown and FCC records — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence
- SwitchBot W3500000 FCC index enumerates internal/external photos, manual, RF test report and metadata-only schematic/block diagram [S2]. This is a traceable FCC exhibit route, not a completed physical teardown; pixels remain unreviewed and no dimensions/component IDs are confirmed.
- FCC is useful for RF identity/exhibit metadata, not a complete product BOM or mechanical validation [S23]. A filing document title must not be promoted to evidence of a component value unless the exhibit itself is inspected.
- Product support pages offer operational clues for Nuki and August (stiff door, jam, recalibration) but do not reveal their PCBs or motor current [S6,S8].
- The user supplied exact ProBots target URL was actually retried this pass and failed across HTTPS, www, HTTP, domain root and WordPress REST. Wayback reports no capture; exact path/title/site/video searches produced no target/repost/video. No HTML was available, so meta/canonical/alternate/OG fields could not be inspected. These are access failures, not evidence the article does not exist. Every attempt is listed in `failed_links.csv`.

## 设计师比较

| Platform | Direct evidence found | Teardown facts available now |
|---|---|---|
| SwitchBot Lock Pro | FCC mirror exhibits and support leads | Filing metadata; internal images not analyzed |
| Nuki | Manufacturer jam support | No PCB/BOM dimensions found |
| August | Manufacturer jam support | No PCB/BOM dimensions found |
| Yale | Assure Lock 2 manual mirror | No teardown image analysis |
| Aqara U200 | Manual archive and FAQ mirror | No PCB dimensions/component IDs |
| TTLock class | No model-specific primary teardown captured | Missing; avoid family-level generalization |

## 缺失项

- Exact model-specific PCB dimensions, layer count, SoC, H-bridge and sensing parts not found for all competitors.
- No reliable measured internal photos or component-level teardown extracted.
- ProBots content remains unavailable after exact-URL and ordered fallback attempts; no article claims are made. See failed_links.csv.

## 建议后续步骤

1. Capture exact URLs/model IDs and retrieve FCC exhibits / official manuals for each chosen competitor.
2. Preserve PDFs, page numbers and marked image measurements; use calibrated reference dimension before measuring board geometry.
3. Separate verified text/visual facts from inferences, and populate competitor rows only with same evidence granularity.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## 新增竞品条目（型号/来源范围）
|产品型号/系列|外部公开数据或拆解证据|最小/最大/典型/条件|故障观察/关联|来源与可靠度|缺口|
|---|---|---|---|---|---|
|SwitchBot Lock Pro W3500000|FCC列internal/external photo及manual exhibit；manual mirror写外廓120×59×83.9 mm、4 AA、−10至45°C|规格表只提供单一外廓/温度范围，无min/max公差；非PCB尺寸|低于20%发出提示；耗尽会无法执行锁/开动作，手册提示携带实体钥匙|FCC/手册镜像；文件存在高、镜像产品规格中；来源S2/S24等及T1 S9|内部7页照片已目视：电机/机构及开孔板形可见，DVT2丝印可读；尺寸未校准、RF器件BOM/层数/电流/扭矩仍未知|
|Yale Linus L2 (2025 brochure)|原厂手册/宣传页列外廓52×146×46 mm（不含旋钮）、662 g；可室内手动旋钮、可充电锂电包|只给名义尺寸/重量，未给误差范围；按 brochure 公布条件|宣传页称可见异常/低电量LED；无失效频率数据|Yale原厂 brochure S24，高（声明规格）|外壳尺寸不是PCB尺寸；无FCC拆解/电机数据|
|Philips 3000 Series Wi-Fi Retrofit|手册说明安装底板及按尾轴形状选择adapter；产品页描述保留原钥匙/内侧改装|未查得PCB尺寸或电机电流min/max/typical|手册列安装/通信问题，不可推断机电根因|Philips手册镜像[S25](https://manuals.plus/m/9d3a1a8902dfe29388a1fb0df306360ff4ac919d574d61f1581d5120389dbb77)及原厂页[S26](https://us.homeaccess.philips/products/philips-3000-series-wi-fi-retrofit-lock?variant=47024567648559)，中-高|来源镜像模型写法不一致，需以产品铭牌/正式手册准确匹配|
|August Smart Lock（CNET拆解具体旧代）|文章记述拆开外壳可见齿轮、motor+drive与主板为组合，另有LED板|没有可比的尺寸、电流/扭矩数据|报道无法单独更换motor/electronics assembly为其维修性观察，不是故障率数据|CNET文章S27，中；限该样机与年代|不代表当前August产品，不应按图片推导PCB尺寸|

本轮明确能列入型号/产品线的竞品条目为4项，其中真正叙述性拆解资料仅1项（较早August文章），SwitchBot FCC照片仍未完成器件层面查看。无法满足“多款实物拆解/FCC逐件深入分析”的验证门槛；目前没有任何竞品PCB尺寸、层数或驱动IC确证数据。所有电气参数最小/最大/典型值大多未公布，故表内写“未披露”而不补造。
