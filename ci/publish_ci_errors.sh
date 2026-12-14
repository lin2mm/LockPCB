#!/usr/bin/env bash
# Surface concise failure details as GitHub check annotations (also retained in artifacts).
set -u
if [ ! -f reports/summary.txt ]; then
  echo '::error title=KiCad CI::summary.txt was not produced; inspect runner logs/artifacts.'
  exit 0
fi
while IFS= read -r entry; do
  case "$entry" in
    *_exit_code=*)
      value="${entry##*=}"
      [ "$value" = "0" ] && continue
      name="${entry%%_exit_code=*}"
      echo "::error title=KiCad ${name}::command exited with code ${value}"
      file="reports/${name}.log"
      [ "$name" = "version_gate" ] && file="reports/version-gate.log"
      if [ -f "$file" ] && [ "$name" != "netlist_pin_audit" ]; then
        tail -n 18 "$file" | while IFS= read -r line; do
          line=${line//'%'/'%25'}
          line=${line//$'\r'/'%0D'}
          line=${line//$'\n'/'%0A'}
          echo "::error title=${name} detail::${line}"
        done
      fi
      ;;
  esac
done < reports/summary.txt

# KiCad CLI's console output only says "Running ERC/DRC"; the job summary
# includes the complete report and the artifact preserves source reports.
for pair in "erc:erc.rpt" "drc:drc.rpt"; do
  name=${pair%%:*}
  report=${pair#*:}
  if grep -q "^${name}_exit_code=[1-9]" reports/summary.txt; then
    if [ -s "reports/${report}" ]; then
      echo "::notice title=${name} report::${report} ($(wc -c < "reports/${report}") bytes)"
      # Full ERC/DRC text is included in the Actions job summary and artifact.
    else
      echo "::error title=${name} report::${report} is missing or empty; inspect ${name}.log and the uploaded artifact."
    fi
  fi
done

if grep -q '^drc_exit_code=[1-9]' reports/summary.txt && [ -s reports/drc_summary.log ]; then
  # Temporary bounded chunks expose the complete report for this repair pass.
  if [ -s reports/drc.rpt ]; then
    drc_report=$(base64 -w0 reports/drc.rpt)
    for chunk_index in 0 1 2 3 4 5; do
      start=$((chunk_index * 2400))
      chunk=${drc_report:$start:2400}
      [ -n "$chunk" ] && echo "::notice title=Temporary DRC chunk ${chunk_index}::${chunk}"
    done
  fi
  drc_summary=$(tr '\n' ';' < reports/drc_summary.log)
  drc_summary=${drc_summary//'%'/'%25'}
  drc_summary=${drc_summary//$'\r'/'%0D'}
  drc_summary=${drc_summary//$'\n'/'%0A'}
  echo "::notice title=DRC summary::${drc_summary}"
fi

if grep -q '^netlist_pin_audit_exit_code=[1-9]' reports/summary.txt; then
  if [ -s reports/netlist-pin-audit.txt ]; then
    details=$(grep '^ERROR:' reports/netlist-pin-audit.txt | awk 'NR == 1 { printf "%s", $0; next } { printf "; %s", $0 }')
    if [ -n "$details" ]; then
      details=${details//'%'/'%25'}
      details=${details//$'\r'/'%0D'}
      details=${details//$'\n'/'%0A'}
      echo "::error title=netlist pin audit findings::${details}"
    else
      echo '::error title=netlist pin audit::audit failed without a detailed ERROR line; inspect the uploaded report.'
    fi
  else
    echo '::error title=netlist pin audit::audit report is missing; inspect the uploaded artifact.'
  fi
fi
