# Yale retrofit mechanical behavior — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence
Yale Assure Lock 2 manual mirror is a user-facing source for installation and troubleshooting, including jam/low-battery guidance [S10]. It does not provide a dimensional transmission section, lock-cylinder torque curve, clutch internals or key torque in the material examined. August and Nuki support instructions are useful retrofit analogues: free movement/manual stiffness and adapter alignment matter [S6,S8], but must not be attributed to Yale.
Mechanical path for a retrofit is conceptually key/tailpiece → interior coupling/adapter → actuator, while retaining exterior key access is a product requirement, not proof that every Yale model allows simultaneous key and interior drive. Confirm exact cylinder/deadbolt type and whether clutch/dual-clutch is present before designing a universal coupling.

## 设计师比较

| Question | Evidence | Finding |
|---|---|---|
| Mechanical jam diagnosis | Yale manual mirror [S10] | User-level troubleshooting exists; no torque values extracted |
| Tailpiece adaptation | August support analogue [S8] | Adapter match is important in another product; not Yale-specific proof |
| Key direct path / clutch | Not found for exact Yale model | TBD; keep access requirement and verify cylinder compatibility |
| Motor position/gear ratio | Not found | No quantitative data |
| Lock-turn load | Not found | Must measure on exact lockset with appropriate fixture |

## 缺失项

- Exact Yale model, lock family, cylinder/tailpiece dimensions and key/bypass behavior unspecified.
- No primary mechanical section drawing, clutch construction, torque or backlash measurements.
- The exact user-provided ProBots URL was retried, but the page body/metadata were unavailable; no content is attributed to it. Full stepwise results are in T3/failed_links.csv.

## 建议后续步骤

1. Identify exact Yale model and compatible lock/cylinder; collect manual, parts drawing and installation constraints.
2. Measure free-running torque/angle and deadbolt travel on door-open and door-loaded states using a torque transducer.
3. Check manual-key operation and clutch disengagement safely; do not extrapolate one cylinder to the Yale family.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。


## Yale Linus L2 2025资料核验
- **F:** Yale原厂 brochure 列 Linus L2 外廓 52×146×46 mm（excluding knob）、重量662 g、可充电锂离子电池，USB-C；描述内侧旋钮可手动锁/解锁以及兼容 Euro profile friction cylinder，突出至少3 mm [S12]。
- **I:** 对LockPCB有价值的是“内侧旋钮+外置执行器”交互与明确按锁芯/突出量检查的用户适配路径；不能将brochure尺寸当成PCB包络，也不能推导内部传动、峰值扭矩或钥匙力。
- **M:** 无精确gearbox剖面、齿轮数/材料、传动比、空程、脱开结构、电机型号/堵转电流或扭矩曲线。整机外廓的唯一名义值没有最小/最大公差或可靠测试条件。
