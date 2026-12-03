# Universal clamping finger adapter concept

**状态：概念研究；GlobalLockSummary目录几何为第三方待核线索，尚未实测/与标准对照，物理适配未验证，禁止普遍兼容声明。**

## 给设计师的结论

A clamping adapter should transmit motor torque to a knob/tailpiece while retaining manual-key path and avoiding damaging torque. No verified SwitchBot/August/Yale dimensions, tolerance stack or material grade are available in this evidence set; the proposal is a design-study concept only. A symmetric split clamp with replaceable contact insert, compliant/preload feature and a deliberately weak replaceable shear feature can be evaluated. This does not claim universal compatibility or a safe breakaway force.
Material choice (POM vs glass-filled nylon), moisture/creep, friction, temperature and molding tolerances must be based on exact grade supplier data. Fit requires interface geometry and clearance inspection; torque needs a fixture and go/no-go criteria defined from lock/key limits. The current drawing is a labeled conceptual SVG, not production CAD.

## 对比表

| Design axis | Candidate | Needed evidence |
|---|---|---|
| Clamp body | POM or reinforced PA candidate | Exact grade, creep, moisture, temp, fatigue data |
| Contact | Replaceable geometry-specific insert | Tailpiece/knob dimensions and wear test |
| Torque fuse | Replaceable pin/notch concept | Safe limit below damage threshold, above worst-case operation |
| Tolerance | Adjustable/sized inserts | Actual variant geometry and manufacturing process capability |
| Key path | Keep exterior key clear | Exact door/cylinder configuration and operational test |
## 证据边界与缺项

- No measured knob/tailpiece sample library or tolerance distributions.
- No selected resin grade supplier datasheet, friction, creep or low-temperature strength evidence.
- No safe max torque, jam torque or key-break threshold from user product tests.
- No fit check or physical prototype; dimensions deliberately omitted.

## 下一步

1. Build a small interface sample matrix and measure keyed geometry on legally available representative locksets.
2. Define fail-safe torque window with locksmith/mechanical review; test sacrificial fuse repeatability and manual override.
3. Select material only after grade-level data and humidity/temperature/creep tests; create parametric CAD after dimensions are sourced.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
