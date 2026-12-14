#!/usr/bin/env python3
"""Pin-by-pin comparison of the KiCad-exported netlist with the design manifest."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from generate_project import COMPONENTS, NETS, parse_sexp, children, first


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("netlist", type=Path)
    ap.add_argument("report", type=Path)
    args = ap.parse_args()
    errors: list[str] = []
    observed: dict[tuple[str,str], str] = {}
    expected_nc = {
        (ref, pin)
        for ref, pins in NETS.items()
        for pin, net in pins.items()
        if net == "NC"
    }
    try:
        doc = parse_sexp(args.netlist.read_text(encoding="utf-8"))
        export = doc if doc and doc[0] == "export" else None
        if not export:
            raise ValueError("netlist root is not (export ...)")
        nets_node = first(export, "nets")
        if not nets_node:
            raise ValueError("netlist contains no nets section")
        for net in children(nets_node, "net"):
            name = first(net, "name")
            if not name or len(name) < 2:
                continue
            for node in children(net, "node"):
                ref = first(node, "ref")
                pin = first(node, "pin")
                if ref and pin and not str(ref[1]).startswith("#"):
                    key = (str(ref[1]), str(pin[1]))
                    net_name = str(name[1])
                    # KiCad exports explicit no-connect pins as synthetic nets.
                    # Accept that representation only for manifest-declared NC pins.
                    if net_name.startswith("unconnected-(") and key in expected_nc:
                        continue
                    observed[key] = net_name
    except Exception as exc:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(f"FAIL: cannot parse KiCad netlist: {exc}\n", encoding="utf-8")
        print(args.report.read_text(), end="")
        return 1

    expected: dict[tuple[str,str], str] = {}
    for ref, pins in NETS.items():
        for pin, net in pins.items():
            if net != "NC":
                expected[(ref, pin)] = net
    for key, net in sorted(expected.items()):
        actual = observed.get(key)
        if actual != net:
            errors.append(f"{key[0]}.{key[1]} expected {net}, exported {actual or 'NO NET'}")
    unexpected = sorted(set(observed) - set(expected))
    if unexpected:
        errors.append(f"unexpected connected component pins: {unexpected}")
    for key in sorted(set(expected) - set(observed)):
        errors.append(f"expected connected pin missing from netlist: {key[0]}.{key[1]}")

    # Explicit AISEN/BISEN/R3 invariant requested for the H-bridge reference.
    if observed.get(("U1", "3")) != observed.get(("R3", "1")):
        errors.append("AISEN invariant failed: U1 pin 3 must share exactly the R3.1 current-sense net")
    if observed.get(("U1", "6")) != "GND":
        errors.append("BISEN invariant failed: PWP pin 6 must be grounded when unused")
    if observed.get(("R3", "2")) != "GND":
        errors.append("R3 invariant failed: sense resistor low side must return to GND")
    if observed.get(("U1", "3")) == observed.get(("U1", "6")):
        errors.append("AISEN/BISEN short: current-sense pin 3 and unused BISEN pin 6 share a net")
    for pin in ("5", "7"):
        if ("U1", pin) in observed:
            errors.append(f"unused B bridge output U1 pin {pin} should be explicitly no-connect, but appears in a net")

    result = ["FAIL" if errors else "PASS", f"KiCad netlist nets: {len(children(nets_node, 'net'))}", f"Connected pins audited: {len(observed)}", f"Manifest connections checked: {len(expected)}", "", "Pin map:" ]
    for (ref,pin), net in sorted(observed.items()):
        result.append(f"  {ref}.{pin} -> {net}")
    result.extend(f"ERROR: {e}" for e in errors)
    report = "\n".join(result) + "\n"
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(report, encoding="utf-8")
    print(report, end="")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
