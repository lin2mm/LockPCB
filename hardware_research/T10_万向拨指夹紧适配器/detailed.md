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
