# Yale retrofit mechanical behavior

**状态：桌面证据有限；核到Yale Linus L2原厂外形/操作规格，内部机构与实测未验证。**

## 给设计师的结论

Yale Assure Lock 2 manual mirror is a user-facing source for installation and troubleshooting, including jam/low-battery guidance [S10]. It does not provide a dimensional transmission section, lock-cylinder torque curve, clutch internals or key torque in the material examined. August and Nuki support instructions are useful retrofit analogues: free movement/manual stiffness and adapter alignment matter [S6,S8], but must not be attributed to Yale.
Mechanical path for a retrofit is conceptually key/tailpiece → interior coupling/adapter → actuator, while retaining exterior key access is a product requirement, not proof that every Yale model allows simultaneous key and interior drive. Confirm exact cylinder/deadbolt type and whether clutch/dual-clutch is present before designing a universal coupling.

## 对比表

| Question | Evidence | Finding |
|---|---|---|
| Mechanical jam diagnosis | Yale manual mirror [S10] | User-level troubleshooting exists; no torque values extracted |
| Tailpiece adaptation | August support analogue [S8] | Adapter match is important in another product; not Yale-specific proof |
| Key direct path / clutch | Not found for exact Yale model | TBD; keep access requirement and verify cylinder compatibility |
| Motor position/gear ratio | Not found | No quantitative data |
| Lock-turn load | Not found | Must measure on exact lockset with appropriate fixture |
Task-specific `code/evidence_gate.py` audits whether exact model, internal mechanism evidence, motor/gear data, key override, adapter geometry, torque and test conditions are documented. With current exterior-only evidence, 1/7 fields are supplied and approval remains false; a complete record still does not auto-approve fit/safety.

## 证据边界与缺项

- Exact Yale model, lock family, cylinder/tailpiece dimensions and key/bypass behavior unspecified.
- No primary mechanical section drawing, clutch construction, torque or backlash measurements.
- ProBots Yale/Philips target URL was supplied and retried; body/metadata were unavailable. Exact HTTPS, www, HTTP, root, WP REST, archive, path/title/site and video searches are documented in T3 `failed_links.csv`; no ProBots content is claimed.

## 下一步

1. Identify exact Yale model and compatible lock/cylinder; collect manual, parts drawing and installation constraints.
2. Measure free-running torque/angle and deadbolt travel on door-open and door-loaded states using a torque transducer.
3. Check manual-key operation and clutch disengagement safely; do not extrapolate one cylinder to the Yale family.

详细证据：[`detailed.md`](detailed.md)；来源：[`sources.csv`](sources.csv)；失败链接：[`failed_links.csv`](failed_links.csv)。图为信息图/示意，不代表实物测量。
