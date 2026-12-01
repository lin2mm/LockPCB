# Jam and low-battery diagnosis — detailed evidence

**研究边界：** 桌面调研与仿真；没有采购、制造、固件烧录或真实硬件测试。文中 F=来源可直接支持的原文事实；I=工程推断/方案；M=缺失。每一项结论通过 [Sx] 指向 `sources.csv` 的具体 URL。

## Evidence and proposed distinction
- Nuki calls “motor blocked” a failure to turn the key/tailpiece and cites obstacles/stiff doors; it advises checking battery and whether the door can be operated manually [S6]. This supports separating mechanical resistance from electrical low supply, not a claim about how its firmware computes the fault.
- August's official support directs users to verify correct tailpiece adapter, free rotation off the door, recalibration, and motor reset [S8]. It treats physical binding/alignment as an actionable cause.
- Search result for Nuki FAQ gives a below-20% notification threshold; Aqara FAQ mirror gives below-20% alert and approximate two weeks, Lockin manual search result gives <10% and approx. seven days. These are model-specific user-facing claims, not transferable battery chemistry thresholds [S7,S12,S13].
- **Proposal (not validated):** preflight voltage under load plus temperature; measure motor current and position/endpoint sensor; classify undervoltage separately from stalled motion. A voltage-only decision cannot distinguish depleted/high-impedance cell from mechanical jam. A current-only rule confounds cold grease, initial inrush and obstruction.
- The attached C sample illustrates a finite state machine with explicit timeout/retry limits; thresholds are deliberately configuration inputs and require bench calibration.

## 设计师比较

| Brand/model | User-visible signal / instruction | Evidence boundary |
|---|---|---|
| Nuki | “motor blocked”; check battery and stiff door/manual operation | Official support text, no internal algorithm disclosed |
| August Wi-Fi/Smart Lock support | Check adapter; turn freely off-door; recalibrate/reset | Official support procedure |
| Yale Assure Lock 2 | Manual has low-battery/jam troubleshooting sections | Mirror; exact page/model regional match to verify |
| Aqara U200 | FAQ mirror states <20% alert and approx. 2 weeks | Mirror/edition-specific |
| Lockin Veno | Manual search snippet: <10%, approx. 7 days, motor jam alert | Exact model/manual revision needed |

## 缺失项

- No lock-specific motor current traces or OEM numeric jam thresholds were found.
- Temperature thresholds, voltage-at-load, debounce, stall time and retry count are engineering hypotheses, not manufacturer values.
- No tests at 0°C, low SOC, misaligned bolt or key force were performed; no verified fixture/test protocol yet.

## 建议后续步骤

1. Use open-door/door-closed load profiles at full, mid and near-empty cell state and multiple temperatures.
2. Record Vcell, Vmotor, I(t), motor position, case temperature and outcome, then fit per-cell voltage-drop model.
3. Retain manual key override; stop retries on severe current or non-progress and report actionable cause rather than unsafe repeated torque.

## 复现/检查

目录 `code/` 内提供范围受限的 Python smoke test，检查任务的计算/分类约束；它不替代硬件验证。运行：`python3 -m unittest discover -s code -p 'test_*.py'`。
