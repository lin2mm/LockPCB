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
      if [ -f "$file" ]; then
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

# KiCad CLI's console output only says "Running ERC/DRC"; publish the actual
# report text so failures can be diagnosed from the Actions check without
# downloading an artifact.
for pair in "erc:erc.rpt" "drc:drc.rpt"; do
  name=${pair%%:*}
  report=${pair#*:}
  if grep -q "^${name}_exit_code=[1-9]" reports/summary.txt; then
    if [ -s "reports/${report}" ]; then
      echo "::notice title=${name} report::${report} ($(wc -c < "reports/${report}") bytes)"
      if [ "$name" = "erc" ]; then
        encoded=$(base64 -w0 "reports/${report}")
        for chunk_index in 0 1 2 3; do
          start=$((chunk_index * 2500))
          chunk=${encoded:$start:2500}
          [ -n "$chunk" ] && echo "::notice title=erc report base64 chunk ${chunk_index}::${chunk}"
        done
      fi
      tail -n 100 "reports/${report}" | while IFS= read -r line || [ -n "$line" ]; do
        line=${line//'%'/'%25'}
        line=${line//$'\r'/'%0D'}
        line=${line//$'\n'/'%0A'}
        echo "::error title=${name} report::${line}"
      done
    else
      echo "::error title=${name} report::${report} is missing or empty; inspect ${name}.log and the uploaded artifact."
    fi
  fi
done

if grep -q '^netlist_pin_audit_exit_code=[1-9]' reports/summary.txt; then
  if [ -s reports/netlist-pin-audit.txt ]; then
    while IFS= read -r line || [ -n "$line" ]; do
      line=${line//'%'/'%25'}
      line=${line//$'\r'/'%0D'}
      line=${line//$'\n'/'%0A'}
      echo "::error title=netlist pin audit::${line}"
    done < reports/netlist-pin-audit.txt
  else
    echo '::error title=netlist pin audit::audit report is missing; inspect the uploaded artifact.'
  fi
fi
