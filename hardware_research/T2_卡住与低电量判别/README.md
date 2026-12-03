# Jam and low-battery diagnosis

**状态：桌面研究/证据整理完成（本轮）；实物测试和兼容验证未完成。**

## 给设计师的结论

- Nuki calls “motor blocked” a failure to turn the key/tailpiece and cites obstacles/stiff doors; it advises checking battery and whether the door can be operated manually [S6]. This supports separating mechanical resistance from electrical low supply, not a claim about how its firmware computes the fault.
- August's official support directs users to verify correct tailpiece adapter, free rotation off the door, recalibration, and motor reset [S8]. It treats physical binding/alignment as an actionable cause.
- Search result for Nuki FAQ gives a below-20% notification threshold; Aqara FAQ mirror gives below-20% alert and approximate two weeks, Lockin manual search result gives <10% and approx. seven days. These are model-specific user-facing claims, not transferable battery chemistry thresholds [S7,S12,S13].
- **Proposal (not validated):** preflight voltage under load plus temperature; measure motor current and position/endpoint sensor; classify undervoltage separately from stalled motion. A voltage-only decision cannot distinguish depleted/high-impedance cell from mechanical jam. A current-only rule confounds cold grease, initial inrush and obstruction.
- Task-specific `code/diagnostic_window.py` evaluates synchronized V/I/motion samples using explicit voltage/current/motion thresholds and consecutive-sample window; tests cover current spikes, persistent jam candidate and low-voltage overlap. It is a proposed classifier, not calibrated firmware or a validated threshold set.

## 对比表

| Brand/model | User-visible signal / instruction | Evidence boundary |
|---|---|---|
| Nuki | “motor blocked”; check battery and stiff door/manual operation | Official support text, no internal algorithm disclosed |
| August Wi-Fi/Smart Lock support | Check adapter; turn freely off-door; recalibrate/reset | Official support procedure |
| Yale Assure Lock 2 | Manual has low-battery/jam troubleshooting sections | Mirror; exact page/model regional match to verify |
| Aqara U200 | FAQ mirror states <20% alert and approx. 2 weeks | Mirror/edition-specific |
| Lockin Veno | Manual search snippet: <10%, approx. 7 days, motor jam alert | Exact model/manual revision needed |
## 证据边界与缺项

- No lock-specific motor current traces or OEM numeric jam thresholds were found.
- Temperature thresholds, voltage-at-load, debounce, stall time and retry count are engineering hypotheses, not manufacturer values.
- No tests at 0°C, low SOC, misaligned bolt or key force were performed; no verified fixture/test protocol yet.

## 下一步

1. Use open-door/door-closed load profiles at full, mid and near-empty cell state and multiple temperatures.
2. Record Vcell, Vmotor, I(t), motor position, case temperature and outcome, then fit per-cell voltage-drop model.
3. Retain manual key override; stop retries on severe current or non-progress and report actionable cause rather than unsafe repeated torque.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
