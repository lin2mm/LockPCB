# LockPCB Sandbox — Project-Wide Index Tree

**Cross-model entry:** [`CROSS_MODEL_HANDOFF.md`](CROSS_MODEL_HANDOFF.md). It records the conversation summary, current project scope, Drive/Sciener/OnMicro research, and branch synchronization warning. This index maps the files currently present in the sandbox; it is not proof that all files are committed or present on GitHub.

```text
LockPCB workspace
├── README.md                           # Product/workspace overview and primary caveats
├── CROSS_MODEL_HANDOFF.md              # Cross-model summary, history, current constraints, next steps
├── SESSION_HANDOFF.md                  # Earlier handoff protocol and starting context
├── PROJECT_STATE.md                    # Current PCB/mechanical status and validation gates
├── INDEX_TREE.md                       # This whole-workspace file map
├── docs/
│   ├── PROJECT_BRIEF.md                # Product scope, user constraints, source-based outline
│   ├── PRODUCT_VARIANTS.md              # V1 18650 baseline plus confirmed 18500 series; common PCB remains unverified
│   ├── CAD_VARIANT_COMPARISON.md        # Two source CAD-folder comparison; not fit proof
│   ├── MECHANICAL_SOURCE_BASELINE.md    # Source provenance, dimensions, datum/fit limits
│   ├── MECHANICAL_INPUTS.md             # Mechanical inputs and TBD list
│   ├── POWER_TREE_AND_BUDGET.md         # Block-level power assumptions, not closed budget
│   ├── CORE_ZONING.md                   # Conceptual RF/motor/physical zones
│   ├── DESIGN_DECISIONS.md              # Current decisions and open items
│   ├── BOM_DRAFT.csv / PINOUT_DRAFT.csv / NETLIST_DRAFT.csv  # Planning-only placeholders
│   ├── WORKSPACE_RECONCILIATION.md      # Historical workspace/source reconciliation
│   ├── FILE_NAMING_RULES.md             # File naming policy
│   └── cross-session-protocol.md        # Continuity and source-of-truth rules
├── decisions/
│   ├── 0001-architecture-and-zoning.md  # Initial architecture/zoning decision
│   ├── 0002-candidate-components-and-open-items.md # Candidates only; MPNs unapproved
│   └── 0003-kicad-and-ci.md             # KiCad/CI workflow decisions
├── pcb/
│   ├── LockPCB.kicad_pro                # KiCad project
│   ├── LockPCB.kicad_sch                # Text/block intent schematic; not connected circuit
│   └── LockPCB.kicad_pcb                # Source-derived outline and annotations; no finished layout
├── ci/                                  # Structure/intent checks and local CI runner
├── .github/workflows/                   # GitHub Actions CI workflow
└── hardware_research/
    ├── INDEX_TREE.md                    # T1–T17 task index (main research index)
    ├── T1_SwitchBot_Lock_Pro/           # FCC/manual/teardown evidence limits
    ├── T2_卡住与低电量判别/               # User-visible jam/low-battery diagnostics
    ├── T3_竞品拆解与FCC/                  # Competitor/FCC evidence catalog
    ├── T4_投诉与评论/                    # Complaint sampling framework; no prevalence dataset
    ├── T5_堵转与电流数据/                # Sensitivity model, calc/CSV/SVG, assumptions
    ├── T6_堵转检测方案比较/              # Current/Hall/switch/encoder options
    ├── T7_软启动与限流方案/              # Driver current-limit/soft-start comparison
    ├── T8_最小智能锁PCB比较/              # Board-size evidence gaps
    ├── T9_Yale机械结构/                  # Yale mechanical evidence gaps
    ├── T10_万向拨指夹紧适配器/           # Adapter concept; no dimensions/fit claim
    ├── T11_18500_18650共板电源/           # Shared power target; cells/fit unresolved
    ├── T12_Sciener_OnMicro_reference/    # Sciener Drive manual/OCR, official catalog transcript, OnMicro SoC refs
    ├── T13_分域稳压/                    # Regulator comparison and annual energy scenario model
    ├── T14_待验证项/                    # P0/P1/P2 validation gates
    ├── T15_示波器验证方案/              # Scope measurement plan (no traces yet)
    ├── T16_工程建议/                    # Evidence-gated engineering actions
    └── T17_竞品采集与拆解矩阵/          # 21-item competitor matrix; no physical tear-downs
```

## Indexes and public-facing tree links

- [GitHub branch browser](https://github.com/lin2mm/LockPCB/tree/arena/3b84c22f-lockpcb)
- [GitHub hardware research index on the branch](https://github.com/lin2mm/LockPCB/blob/arena/3b84c22f-lockpcb/hardware_research/INDEX_TREE.md)
- [Workspace hardware research index](hardware_research/INDEX_TREE.md)
- [Cross-model handoff](CROSS_MODEL_HANDOFF.md)

## Status caveat

The current session branch is `arena/3b84c22f-lockpcb`; research/index changes are committed and pushed without force. See `CROSS_MODEL_HANDOFF.md` for commit and synchronization details.

- [Source access-date audit (row-by-row)](hardware_research/ACCESS_DATE_AUDIT.md)
