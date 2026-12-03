#!/usr/bin/env python3
"""Audit the captured Sciener catalog transcription without promoting catalog claims to BOM facts."""
from pathlib import Path
import re


def audit(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    rows = re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", text, flags=re.M)
    catalog_rows = [r for r in rows if r[0] not in {"Page category/title", "---"}]
    ble = [r for r in catalog_rows if "BLE module" in r[0] and "SN-9243" in r[1]]
    missing_models = [r for r in catalog_rows if not r[1].strip()]
    return {"catalog_rows": len(catalog_rows), "ble_sn9243_rows": len(ble), "missing_models": len(missing_models),
            "chipset_disclosed_in_capture": bool(re.search(r"chipset[^\n]{0,80}(?:OM\d|TLSR|nRF\d)", text, re.I))}

if __name__ == "__main__":
    result = audit(Path(__file__).resolve().parents[1] / "sciener_catalog_capture.md")
    print(result)
    if result["catalog_rows"] < 35 or result["ble_sn9243_rows"] != 1 or result["missing_models"]:
        raise SystemExit(1)
