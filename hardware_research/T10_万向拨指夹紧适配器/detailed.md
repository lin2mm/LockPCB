# Universal clamping finger adapter concept — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Design concept (unvalidated)
A clamping adapter should transmit motor torque to a knob/tailpiece while retaining manual-key path and avoiding damaging torque. No verified SwitchBot/August/Yale dimensions, tolerance stack or material grade are available in this evidence set; the proposal is a design-study concept only. A symmetric split clamp with replaceable contact insert, compliant/preload feature and a deliberately weak replaceable shear feature can be evaluated. This does not claim universal compatibility or a safe breakaway force.
Material choice (POM vs glass-filled nylon), moisture/creep, friction, temperature and molding tolerances must be based on exact grade supplier data. Fit requires interface geometry and clearance inspection; torque needs a fixture and go/no-go criteria defined from lock/key limits. The current drawing is a labeled conceptual SVG, not production CAD.

## 设计师比较

| Design axis | Candidate | Needed evidence |
|---|---|---|
| Clamp body | POM or reinforced PA candidate | Exact grade, creep, moisture, temp, fatigue data |
| Contact | Replaceable geometry-specific insert | Tailpiece/knob dimensions and wear test |
| Torque fuse | Replaceable pin/notch concept | Safe limit below damage threshold, above worst-case operation |
| Tolerance | Adjustable/sized inserts | Actual variant geometry and manufacturing process capability |
| Key path | Keep exterior key clear | Exact door/cylinder configuration and operational test |

## 缺失项

- No measured knob/tailpiece sample library or tolerance distributions.
- No selected resin grade supplier datasheet, friction, creep or low-temperature strength evidence.
- No safe max torque, jam torque or key-break threshold from user product tests.
- No fit check or physical prototype; dimensions deliberately omitted.

## 建议后续步骤

1. Build a small interface sample matrix and measure keyed geometry on legally available representative locksets.
2. Define fail-safe torque window with locksmith/mechanical review; test sacrificial fuse repeatability and manual override.
3. Select material only after grade-level data and humidity/temperature/creep tests; create parametric CAD after dimensions are sourced.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## GlobalLockSummary 几何线索与许可边界
- **F（站点自述，第三方，低-中）：** `catalog.json` 元数据声明 CC BY 4.0、生成日2026-10-26；站点锁型页与adapter页列出扁槽2.2/4.5 mm、ADP-04铝件，以及一个US deadbolt页面扭矩值0.18–0.35 N·m typical、>0.85 N·m需排查等内容 [S11–S13]。生成日是站点文件中的元数据，不是本次访问日期。
- **重要限制：** 站点页面虽有“verified/实物试装”措辞，但本次未见对应量具、样本、统计分布、实验报告或来源引用；只能作为设计线索。不可把站点宣称的测量直接写作LockPCB锁具数据或跨型号保证。
- **I:** 适配件不应只靠摩擦夹紧；可设计可替换衬套/档位拨指、限矩或可脱开机构，并确保手动钥匙路径。具体形状必须按逐款锁具测得的接口确定。
- **M:** 无原始CAD、逐项型号样本编号、尺寸公差、材料牌号证书和扭矩测量原始数据。尚未与 ANSI/BHMA A156.36 或实物标准/样本逐条交叉核对。
- **许可：** 若复用 catalog 中的数据或图形，按 CC BY 4.0 标注 GlobalLockSummary、链接、修改情况；仅引用/复述事实也保留来源记录。不可把原站资料包装为本项目原创或实测。
