# Product Variant Strategy — LockPCB

## Confirmed product-series scope

- Latest user direction confirms that **both 18500 and 18650 product series exist** and the design goal is to share as much PCB circuitry as practical. This supersedes earlier wording that treated the second series as only a possible future product.
- This confirmation does **not** establish common cell chemistry, voltage range, protection, dimensions, battery contacts, enclosure, assembly, or mechanical fit. The exact SKU and variant mapping remain TBD.
- Aim for a common electrical PCB only where exact voltage/load/thermal/interface requirements overlap. Battery holders, contact geometry, carrier, housing, connectorization, or PCB outline may need distinct variants; do not force mechanical commonality.

## V1 — current PCB design target

- User-directed first design baseline remains one 1S 18650 form factor beside the longitudinal PCB. This is a design target, not exact cell MPN approval.
- The board's `BATTERY_KEEP_OUT` annotation shows a provisional 19 × 70 mm planning envelope for an 18650-style protected/packaged cell. It is a graphical reference only: no KiCad keepout rule, SKU fit, clearance, contact, or safety validation is implied. Replace it with the selected cell's actual maximum dimensions and tolerance allowance.
- The designer factory function note says 18500, and its STEP cell-like node is about 18 × 18 × 50 mm despite the node name. Folder B contains matching component IDs but no assembled, dimensioned long-size enclosure in the reviewed contents. See [`CAD_VARIANT_COMPARISON.md`](CAD_VARIANT_COMPARISON.md). Do not claim either enclosure accepts V1 until checked against the physical assembled enclosure and exact CAD revision.
- User-provided 3.0–4.2 V applies only as an unverified 18650 input lead. Do not transfer this range to the 18500 series without its own chemistry/SKU datasheet.

## Shared-PCB strategy and validation gates

1. Select exact 18650 and 18500 part numbers, chemistry, protection configuration, max/min voltage, pulse-current limits, terminal style, maximum installed dimensions and approved supply source.
2. Build an explicit variant matrix for enclosure/CAD revision, cell/holder/contacts, polarity, wire harness, motor/gearbox, shaft, board outline and power limits. Keep unknowns TBD.
3. Compare each exact cell's output range, DCIR under controlled method vs SOC/temperature, protection cutoff, connector/contact drop and motor-pulse demand. Establish whether common regulation and driver designs work across both.
4. Compare maximum installed cell envelope against the appropriate assembled housing and tolerance stack; do not infer the 18500/18650 housing mapping from CAD filenames or STEP node labels.
5. Recalculate driver, regulator, protection, copper and thermal requirements from the actual cells and motor data. Keep variant-specific contact/carrier parts where needed.
6. Retain a single PCB only if the verified mechanical envelope and electrical worst case both pass; otherwise define a controlled outline/BOM/assembly variant rather than claiming universal fit.

No current CAD fit, electrical safety, runtime, cross-series compatibility, or fabrication readiness is claimed.
