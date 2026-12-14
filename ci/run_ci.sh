#!/usr/bin/env bash
# Run real KiCad 8 generation, ERC, netlist pin audit, DRC, and manufacturing exports.
set -u
mkdir -p reports/gerbers reports/drill reports/render
status=0
run() {
  local name="$1"; shift
  echo "===== ${name}: $* ====="
  "$@" >"reports/${name}.log" 2>&1
  local rc=$?
  cat "reports/${name}.log"
  echo "${name}_exit_code=${rc}" | tee -a reports/summary.txt
  if [ "$rc" -ne 0 ]; then status=1; fi
}
: > reports/summary.txt

run version kicad-cli version
python3 ci/check_kicad_major.py reports/version.log 8 > reports/version-gate.log 2>&1
rc=$?
cat reports/version-gate.log
echo "version_gate_exit_code=${rc}" | tee -a reports/summary.txt
if [ "$rc" -ne 0 ]; then status=1; fi

run schematic_generate python3 ci/generate_project.py --symbol-dir /usr/share/kicad/symbols
# Do not run KiCad checks against the committed placeholder schematic if generation failed.
if ! grep -q '^schematic_generate_exit_code=0$' reports/summary.txt; then
  echo "overall=FAIL (schematic generation failed; downstream checks were not run)" | tee -a reports/summary.txt
  exit 1
fi
run erc kicad-cli sch erc --output reports/erc.rpt pcb/LockPCB.kicad_sch
run erc_policy python3 ci/check_erc_report.py reports/erc.rpt
run netlist_export kicad-cli sch export netlist --output reports/LockPCB.net pcb/LockPCB.kicad_sch
if [ -s reports/LockPCB.net ]; then cp reports/LockPCB.net pcb/LockPCB.net; fi
run netlist_pin_audit python3 ci/check_netlist.py reports/LockPCB.net reports/netlist-pin-audit.txt
run pcb_placement_generate python3 ci/build_pcb.py --netlist reports/LockPCB.net --template ci/templates/LockPCB_outline.kicad_pcb --output pcb/LockPCB.kicad_pcb --footprint-dir /usr/share/kicad/footprints
run drc kicad-cli pcb drc --exit-code-violations --output reports/drc.rpt pcb/LockPCB.kicad_pcb
run drc_summary python3 ci/summarize_drc.py reports/drc.rpt
run pcb_structure python3 ci/check_pcb_structure.py pcb/LockPCB.kicad_pcb reports/pcb-structure.txt
run schematic_svg kicad-cli sch export svg --output reports/render/schematic pcb/LockPCB.kicad_sch
run pcb_svg kicad-cli pcb export svg --layers "F.Cu,B.Cu,Edge.Cuts,Dwgs.User,Cmts.User,Eco1.User,Eco2.User,User.1,User.2,User.3,User.4,User.5,User.6,User.7,User.8,User.9" --output reports/render/pcb pcb/LockPCB.kicad_pcb
run gerbers kicad-cli pcb export gerbers --layers "F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts" --output reports/gerbers/ pcb/LockPCB.kicad_pcb
run drill kicad-cli pcb export drill --output reports/drill/ pcb/LockPCB.kicad_pcb

if [ "$status" -ne 0 ]; then
  echo "overall=FAIL (see ERC/DRC and intent diagnostics; not a fabrication approval)" | tee -a reports/summary.txt
  exit 1
fi
echo "overall=PASS (all configured checks passed; physical fit/current/thermal tests remain outstanding)" | tee -a reports/summary.txt
