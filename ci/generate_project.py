#!/usr/bin/env python3
"""Generate the first electrically connected LockPCB actuator-driver KiCad schematic.

Run only with the KiCad 8 libraries installed (GitHub Actions PPA workflow). The
symbol library blocks are embedded in the resulting schematic so that the CAD
source remains portable; electrical labels are placed directly at every pin.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import uuid
from pathlib import Path
from typing import Any

PROJECT_UUID = "c23bdcc8-7c25-476a-bd0c-8f1e94a604d2"
ROOT = Path(__file__).resolve().parents[1]

# This is a bench actuator-driver daughterboard, not the complete BLE lock.
# All passives and footprints are schematic-level candidates pending sourcing.
COMPONENTS = [
    {"ref":"M1", "lib":"Motor:Motor_DC", "value":"Pololu #1101 100:1 Micro Metal Gearmotor HP 6V", "at":(220.0,78.0), "fp":"", "board":False, "ds":"https://www.pololu.com/product/1101"},
    {"ref":"U1", "lib":"Driver_Motor:DRV8833PWP", "value":"DRV8833PWPR", "at":(135.0,112.0), "fp":"Package_SO:HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm", "ds":"https://www.ti.com/lit/ds/symlink/drv8833.pdf"},
    {"ref":"F1", "lib":"Device:Polyfuse", "value":"1.5 A hold (candidate)", "at":(55.0,74.0), "fp":"Fuse:Fuse_1206_3216Metric"},
    {"ref":"R1", "lib":"Device:R", "value":"100k", "at":(88.0,55.0), "fp":"Resistor_SMD:R_0603_1608Metric"},
    {"ref":"R2", "lib":"Device:R", "value":"100k", "at":(102.0,55.0), "fp":"Resistor_SMD:R_0603_1608Metric"},
    {"ref":"R3", "lib":"Device:R", "value":"0.27R 1% 0.5W", "at":(75.0,111.0), "fp":"Resistor_SMD:R_2512_6332Metric"},
    {"ref":"R4", "lib":"Device:R", "value":"100k", "at":(116.0,55.0), "fp":"Resistor_SMD:R_0603_1608Metric"},
    {"ref":"R5", "lib":"Device:R", "value":"10k", "at":(130.0,55.0), "fp":"Resistor_SMD:R_0603_1608Metric"},
    {"ref":"C1", "lib":"Device:C", "value":"10uF 10V X7R", "at":(167.0,82.0), "fp":"Capacitor_SMD:C_0805_2012Metric"},
    {"ref":"C2", "lib":"Device:C", "value":"2.2uF 10V X7R", "at":(167.0,102.0), "fp":"Capacitor_SMD:C_0805_2012Metric"},
    {"ref":"C3", "lib":"Device:C", "value":"10nF 16V X7R", "at":(167.0,122.0), "fp":"Capacitor_SMD:C_0603_1608Metric"},
    {"ref":"J1", "lib":"Connector_Generic:Conn_01x02", "value":"Protected 1S pack input", "at":(43.0,78.0), "fp":"Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical"},
    {"ref":"J2", "lib":"Connector_Generic:Conn_01x02", "value":"6V micro gearmotor", "at":(217.0,108.0), "fp":"Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical"},
    {"ref":"J3", "lib":"Connector_Generic:Conn_01x06", "value":"Host control (3V3 logic)", "at":(217.0,151.0), "fp":"Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical"},
]

NETS: dict[str, dict[str, str]] = {
    "M1": {"1":"MOTOR_A", "2":"MOTOR_B"},
    "U1": {"1":"NSLEEP", "2":"MOTOR_A", "3":"AISEN", "4":"MOTOR_B", "5":"NC", "6":"GND", "7":"NC", "8":"NFAULT", "9":"GND", "10":"GND", "11":"VCP", "12":"VM_BUS", "13":"GND", "14":"VINT", "15":"AIN2", "16":"AIN1", "17":"GND"},
    "F1": {"1":"VBAT_PROT", "2":"VM_BUS"},
    "R1": {"1":"NSLEEP", "2":"GND"},
    "R2": {"1":"AIN1", "2":"GND"},
    "R3": {"1":"AISEN", "2":"GND"},
    "R4": {"1":"AIN2", "2":"GND"},
    "R5": {"1":"NFAULT", "2":"VIO_3V3"},
    "C1": {"1":"VM_BUS", "2":"GND"},
    "C2": {"1":"VINT", "2":"GND"},
    "C3": {"1":"VCP", "2":"VM_BUS"},
    "J1": {"1":"VBAT_PROT", "2":"GND"},
    "J2": {"1":"MOTOR_A", "2":"MOTOR_B"},
    "J3": {"1":"VIO_3V3", "2":"GND", "3":"NSLEEP", "4":"AIN1", "5":"AIN2", "6":"NFAULT"},
}

LIBRARIES = {
    "Driver_Motor:DRV8833PWP": ("Driver_Motor.kicad_sym", "DRV8833PWP"),
    "Device:Polyfuse": ("Device.kicad_sym", "Polyfuse"),
    "Device:R": ("Device.kicad_sym", "R"),
    "Device:C": ("Device.kicad_sym", "C"),
    "Motor:Motor_DC": ("Motor.kicad_sym", "Motor_DC"),
    "Connector_Generic:Conn_01x02": ("Connector_Generic.kicad_sym", "Conn_01x02"),
    "Connector_Generic:Conn_01x06": ("Connector_Generic.kicad_sym", "Conn_01x06"),
    "power:PWR_FLAG": ("power.kicad_sym", "PWR_FLAG"),
}


_UID_COUNTER = 0

def uid() -> str:
    global _UID_COUNTER
    _UID_COUNTER += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"lockpcb-ev0-drive-{_UID_COUNTER}"))


def tokens(text: str) -> list[str]:
    return re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', text)


def parse_sexp(text: str) -> Any:
    ts = tokens(text)
    i = 0
    def parse_one() -> Any:
        nonlocal i
        if i >= len(ts):
            raise ValueError("unexpected end of S-expression")
        t = ts[i]
        i += 1
        if t != "(":
            if t == ")":
                raise ValueError("unexpected close paren")
            if t.startswith('"'):
                return json.loads(t)
            return t
        out = []
        while i < len(ts) and ts[i] != ")":
            out.append(parse_one())
        if i >= len(ts):
            raise ValueError("unclosed S-expression")
        i += 1
        return out
    form = parse_one()
    if i != len(ts):
        raise ValueError("trailing S-expression data")
    return form


def children(node: Any, key: str) -> list[Any]:
    if not isinstance(node, list):
        return []
    return [x for x in node if isinstance(x, list) and x and x[0] == key]


def first(node: Any, key: str) -> Any | None:
    xs = children(node, key)
    return xs[0] if xs else None


def raw_form_at(text: str, start: int) -> str:
    depth = 0
    quoted = False
    escaped = False
    for i in range(start, len(text)):
        c = text[i]
        if quoted:
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == '"':
                quoted = False
            continue
        if c == '"':
            quoted = True
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return text[start:i+1]
    raise ValueError("unterminated library form")


def load_symbol(lib_root: Path, lib_id: str) -> tuple[str, dict[str, tuple[float, float, float]], dict[str, str]]:
    lib, name = lib_id.split(":", 1)
    path = lib_root / f"{lib}.kicad_sym"
    if not path.is_file():
        raise FileNotFoundError(f"KiCad symbol library not found: {path}")
    text = path.read_text(encoding="utf-8")
    match = re.search(r'\(symbol\s+"' + re.escape(name) + r'"', text)
    if not match:
        raise ValueError(f"symbol {name!r} not found in {path}")
    raw = raw_form_at(text, match.start())
    form = parse_sexp(raw)
    pins: dict[str, tuple[float, float, float]] = {}
    pin_names: dict[str, str] = {}
    def walk(n: Any) -> None:
        if not isinstance(n, list):
            return
        if n and n[0] == "pin":
            num = first(n, "number")
            at = first(n, "at")
            pin_name = first(n, "name")
            if num and at and len(num) >= 2 and len(at) >= 4:
                pins[str(num[1])] = (float(at[1]), float(at[2]), float(at[3]))
                if pin_name and len(pin_name) >= 2:
                    pin_names[str(num[1])] = str(pin_name[1])
        for sub in n:
            if isinstance(sub, list):
                walk(sub)
    walk(form)
    if not pins:
        raise ValueError(f"no pins found for {lib_id}")
    root = re.sub(r'^\(symbol\s+"' + re.escape(name) + r'"', '(symbol ' + json.dumps(lib_id), raw, count=1)
    return root, pins, pin_names


def snap_to_schematic_grid(value: float) -> float:
    """Keep placed symbols and their pin-attached labels on KiCad's 1.27 mm grid."""
    grid = 1.27
    return round(value / grid) * grid


def set_driver_pin_electrical_types(raw: str) -> str:
    """Correct library pin electrical types to the DRV8833 datasheet semantics.

    AISEN/BISEN are sense inputs. VINT is an internally regulated output that
    requires a bypass capacitor, not an input supply pin.
    """
    replacements = {"3": ("bidirectional", "input"), "6": ("bidirectional", "input"), "14": ("power_in", "power_out")}
    spans: list[tuple[int, int, str]] = []
    seen: set[str] = set()
    for match in re.finditer(r"\(pin\s", raw):
        pin_raw = raw_form_at(raw, match.start())
        form = parse_sexp(pin_raw)
        number = first(form, "number")
        if not number or str(number[1]) not in replacements:
            continue
        pin_number = str(number[1])
        old_type, new_type = replacements[pin_number]
        if len(form) < 2 or form[1] != old_type:
            raise ValueError(f"unexpected DRV8833 pin {pin_number} electrical type: {form[1] if len(form) > 1 else 'missing'}")
        changed = re.sub(r"^\(pin\s+" + re.escape(old_type) + r"\b", "(pin " + new_type, pin_raw, count=1)
        spans.append((match.start(), match.start() + len(pin_raw), changed))
        seen.add(pin_number)
    missing = set(replacements) - seen
    if missing:
        raise ValueError(f"DRV8833 library symbol missing electrical-type pin(s): {sorted(missing)}")
    for start, end, replacement in reversed(spans):
        raw = raw[:start] + replacement + raw[end:]
    return raw


def q(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def property_block(name: str, value: str, x: float, y: float, hidden: bool = False, angle: int = 0) -> str:
    hide = "\n      (hide yes)" if hidden else ""
    return f'''    (property {q(name)} {q(value)}
      (at {x:g} {y:g} {angle})
      (effects (font (size 1.0 1.0)){hide})
    )'''


def emit_instance(comp: dict[str, Any], root_uuid: str, pin_locations: dict[str, tuple[float, float, float]]) -> str:
    ref, lib_id = comp["ref"], comp["lib"]
    x, y = comp["at"]
    # Place component fields to the right of two-terminal passives and above IC/connectors.
    if ref.startswith(("R", "C", "F")):
        rpos, vpos = (x + 5.5, y - 1.2), (x + 5.5, y + 1.2)
    else:
        rpos, vpos = (x, y - 9.0), (x, y - 6.5)
    pin_blocks = "\n".join(f'    (pin {q(n)} (uuid {q(uid())}))' for n in sorted(pin_locations, key=lambda z: int(z)))
    fp = comp.get("fp", "")
    ds = comp.get("ds", "")
    return f'''  (symbol
    (lib_id {q(lib_id)})
    (at {x:g} {y:g} 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom yes)
    (on_board {"yes" if comp.get("board", True) else "no"})
    (dnp no)
    (uuid {q(uid())})
{property_block("Reference", ref, *rpos)}
{property_block("Value", comp["value"], *vpos)}
{property_block("Footprint", fp, x, y, True)}
{property_block("Datasheet", ds, x, y, True)}
{pin_blocks}
    (instances (project "LockPCB" (path {q("/" + root_uuid)} (reference {q(ref)}) (unit 1))))
  )'''


def global_label(name: str, x: float, y: float) -> str:
    return f'''  (global_label {q(name)}
    (shape input)
    (at {x:.4f} {y:.4f} 0)
    (fields_autoplaced yes)
    (effects (font (size 0.9 0.9)) (justify left))
    (uuid {q(uid())})
    (property "Intersheetrefs" "${{INTERSHEET_REFS}}" (at {x+6.0:.4f} {y:.4f} 0)
      (effects (font (size 0.9 0.9)) (justify left) (hide yes)))
  )'''


def emit_flag(lib_id: str, x: float, y: float, ref: str, root_uuid: str, pins: dict[str, tuple[float,float,float]]) -> str:
    pin_blocks = "\n".join(f'    (pin {q(n)} (uuid {q(uid())}))' for n in pins)
    return f'''  (symbol
    (lib_id {q(lib_id)})
    (at {x:g} {y:g} 0)
    (unit 1)
    (exclude_from_sim no)
    (in_bom no)
    (on_board no)
    (dnp no)
    (uuid {q(uid())})
{property_block("Reference", ref, x+2.5, y-2.5)}
{property_block("Value", "PWR_FLAG", x+2.5, y)}
{property_block("Footprint", "", x, y, True)}
{property_block("Datasheet", "", x, y, True)}
{pin_blocks}
    (instances (project "LockPCB" (path {q("/" + root_uuid)} (reference {q(ref)}) (unit 1))))
  )'''


def emit_label_at_pin(comp: dict[str, Any], pin: str, pin_at: tuple[float,float,float], net: str) -> str:
    x0, y0 = comp["at"]
    px, py, _ = pin_at
    # KiCad library symbols use a Y-up local coordinate system; schematic sheets use Y-down.
    x, y = x0 + px, y0 - py
    return global_label(net, x, y)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbol-dir", type=Path, default=Path("/usr/share/kicad/symbols"))
    ap.add_argument("--schematic", type=Path, default=ROOT / "pcb/LockPCB.kicad_sch")
    args = ap.parse_args()
    try:
        defs: dict[str, str] = {}
        pins_by_lib: dict[str, dict[str, tuple[float,float,float]]] = {}
        names_by_lib: dict[str, dict[str, str]] = {}
        for comp in COMPONENTS:
            comp["at"] = tuple(snap_to_schematic_grid(v) for v in comp["at"])
        for lib_id, (filename, _name) in LIBRARIES.items():
            raw, pins, pin_names = load_symbol(args.symbol_dir, lib_id)
            if lib_id == "Driver_Motor:DRV8833PWP":
                raw = set_driver_pin_electrical_types(raw)
            defs[lib_id] = raw
            pins_by_lib[lib_id] = pins
            names_by_lib[lib_id] = pin_names

        # TI's HTSSOP PWP pin map: nSLEEP=1, VM=12, GND=13, VINT=14, AIN2=15,
        # AIN1=16; EP=17. Fail closed if the stock symbol pins differ.
        required_u1 = {str(i) for i in range(1, 18)}
        if not required_u1.issubset(pins_by_lib["Driver_Motor:DRV8833PWP"]):
            raise ValueError("KiCad Driver_Motor:DRV8833PWP symbol must expose PWP pins 1-17 including EP/GND")
        expected_pwp = {"1":"SLEEP", "2":"AOUT1", "3":"AISEN", "4":"AOUT2", "5":"BOUT2", "6":"BISEN", "7":"BOUT1", "8":"FAULT", "9":"BIN1", "10":"BIN2", "11":"VCP", "12":"VM", "13":"GND", "14":"VINT", "15":"AIN2", "16":"AIN1"}
        actual_pwp = names_by_lib["Driver_Motor:DRV8833PWP"]
        for pin, expected_name in expected_pwp.items():
            normalized_name = re.sub(r"[~{}]", "", actual_pwp.get(pin, "")).upper()
            if normalized_name != expected_name.upper():
                raise ValueError(f"PWP symbol pin-map mismatch at pin {pin}: expected {expected_name} (active-low marks ignored), library shows {actual_pwp.get(pin)!r}")
        if "GND" not in actual_pwp.get("17", "").upper():
            raise ValueError(f"PWP exposed pad pin 17 is not grounded in symbol: {actual_pwp.get('17')!r}")
        for comp in COMPONENTS:
            lib = comp["lib"]
            if lib not in pins_by_lib:
                raise ValueError(f"no loaded symbol pins for {lib}")
            missing = set(NETS[comp["ref"]]) - set(pins_by_lib[lib])
            if missing:
                raise ValueError(f"{comp['ref']} symbol pin(s) missing in {lib}: {sorted(missing)}")

        root_uuid = PROJECT_UUID
        embedded = "\n".join("    " + d.replace("\n", "\n    ") for d in defs.values())
        body = [
            '(kicad_sch (version 20231120) (generator "eeschema") (generator_version "8.0")',
            f'  (uuid {q(root_uuid)})',
            '  (paper "A3")',
            '  (title_block (title "LockPCB 1S Brushed-Motor Driver Daughterboard") (date "2026-12-14") (rev "EV0-DRIVE-PRELIMINARY") (company "LockPCB") (comment 1 "PIN-LEVEL ELECTRICAL DESIGN; NOT RELEASED FOR FABRICATION") (comment 2 "Pololu #1101 6V HP motor and 1S protected 18650 pack are bench candidates") (comment 3 "External controller, pack protection, final mechanical fit and thermal validation remain open"))',
            '  (lib_symbols', embedded, '  )',
            '  (text "EV0 ACTUATOR DRIVER - 1S PACK / DRV8833 PWP / CURRENT-LIMITED SINGLE BRIDGE" (at 32 32 0) (effects (font (size 1.5 1.5)) (justify left bottom)) (uuid ' + q(uid()) + '))',
            '  (text "R3/AISEN=0.27R, 1% => nominal 0.74A chop; datasheet VTRIP tolerance gives 0.587-0.898A (before dynamics)." (at 32 38 0) (effects (font (size 1 1)) (justify left bottom)) (uuid ' + q(uid()) + '))',
            '  (text "MOTOR CANDIDATE: Pololu #1101 100:1 Micro Metal HP 6V; additional final gear stage and load torque TBD." (at 32 44 0) (effects (font (size 1 1)) (justify left bottom)) (uuid ' + q(uid()) + '))',
            '  (text "P28A is a bare cell: use an externally protected 1S pack. Host must supervise low-battery cutoff and motor timeout." (at 32 50 0) (effects (font (size 1 1)) (justify left bottom)) (uuid ' + q(uid()) + '))',
        ]
        for comp in COMPONENTS:
            body.append(emit_instance(comp, root_uuid, pins_by_lib[comp["lib"]]))
        for ref, mapping in NETS.items():
            comp = next(c for c in COMPONENTS if c["ref"] == ref)
            for pin, net in mapping.items():
                loc = pins_by_lib[comp["lib"]][pin]
                if net == "NC":
                    x0, y0 = comp["at"]
                    x, y = x0 + loc[0], y0 - loc[1]
                    body.append(f'  (no_connect (at {x:.4f} {y:.4f}) (uuid {q(uid())}))')
                else:
                    body.append(emit_label_at_pin(comp, pin, loc, net))

        # Power flags make the externally supplied pack rail and common return explicit to ERC.
        flagpins = pins_by_lib["power:PWR_FLAG"]
        for ref, net, x, y in (("#FLG01", "VM_BUS", 67.0, 74.0), ("#FLG02", "GND", 67.0, 84.0)):
            x, y = snap_to_schematic_grid(x), snap_to_schematic_grid(y)
            body.append(emit_flag("power:PWR_FLAG", x, y, ref, root_uuid, flagpins))
            pin = next(iter(flagpins.values()))
            body.append(global_label(net, x + pin[0], y - pin[1]))
        body.append('  (sheet_instances (path "/" (page "1")))')
        body.append(')')
        args.schematic.parent.mkdir(parents=True, exist_ok=True)
        args.schematic.write_text("\n".join(body) + "\n", encoding="utf-8")
        print(f"Generated {args.schematic} with {len(COMPONENTS)} components and {len(NETS)} pin maps")
        print("Review-only design choices: Pololu #1101; 1S protected 18650 pack; DRV8833PWPR; 0.27 ohm AISEN shunt.")
        return 0
    except Exception as exc:
        print(f"generate_project: FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
