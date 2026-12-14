#!/usr/bin/env python3
"""Instantiate the schematic's real footprints/nets on the provisional 14x50 outline.

This places exact library footprints and assigns every pad from KiCad's exported
schematic netlist. Copper routing is deliberately not fabricated by this script;
DRC's unconnected reports remain release blockers and are not suppressed.
"""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from generate_project import parse_sexp, first, children

PLACEMENT = {
    "J1": (7.0, 12.0, 0),
    # Move the series fuse away from the J1 pad/keepout; routing will join VM_BUS.
    "F1": (3.0, 16.5, 0),
    "C1": (10.4, 20.0, 0),
    "C2": (3.6, 20.5, 0),
    "U1": (7.0, 25.5, 0),
    # Keep the VCP capacitor near U1 while clearing the VM/GND exposed-pad area.
    "C3": (11.5, 26.0, 0),
    "R3": (10.4, 30.5, 90),
    "R1": (3.0, 32.0, 90),
    "R2": (5.0, 34.0, 90),
    "R4": (9.0, 34.0, 90),
    "R5": (11.0, 32.0, 90),
    "J3": (7.0, 37.0, 0),
    # Separate the motor connector from the parallel host header within the outline.
    "J2": (11.0, 46.0, 0),
}


def mm(pcbnew, value: float) -> int:
    return pcbnew.FromMM(float(value))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--netlist", type=Path, required=True)
    ap.add_argument("--template", type=Path, default=Path("ci/templates/LockPCB_outline.kicad_pcb"))
    ap.add_argument("--output", type=Path, default=Path("pcb/LockPCB.kicad_pcb"))
    ap.add_argument("--footprint-dir", type=Path, default=Path("/usr/share/kicad/footprints"))
    args = ap.parse_args()
    try:
        import pcbnew  # supplied by the KiCad PPA package
        doc = parse_sexp(args.netlist.read_text(encoding="utf-8"))
        export = doc if doc and doc[0] == "export" else None
        if not export:
            raise ValueError("netlist root is not (export ...)")
        compsection = first(export, "components")
        netsection = first(export, "nets")
        if not compsection or not netsection:
            raise ValueError("netlist is missing components or nets")

        comps: dict[str, tuple[str,str]] = {}
        for comp in children(compsection, "comp"):
            r, v, fp = first(comp, "ref"), first(comp, "value"), first(comp, "footprint")
            if r and v:
                ref = str(r[1])
                footprint = str(fp[1]) if fp and len(fp) > 1 else ""
                comps[ref] = (str(v[1]), footprint)

        pin_net: dict[tuple[str,str],str] = {}
        net_names: set[str] = set()
        for net in children(netsection, "net"):
            n = first(net, "name")
            if not n:
                continue
            name = str(n[1])
            net_names.add(name)
            for node in children(net, "node"):
                r, p = first(node, "ref"), first(node, "pin")
                if r and p:
                    pin_net[(str(r[1]), str(p[1]))] = name

        board = pcbnew.LoadBoard(str(args.template))
        if board is None:
            raise RuntimeError(f"could not load mechanical template {args.template}")
        for footprint in list(board.GetFootprints()):
            board.Remove(footprint)
        for track in list(board.GetTracks()):
            board.Remove(track)

        nets_by_name = {}
        for name in sorted(net_names):
            net = pcbnew.NETINFO_ITEM(board, name)
            board.Add(net)
            nets_by_name[name] = net

        for ref, (value, footprint_id) in sorted(comps.items()):
            if ref.startswith("#") or not footprint_id:
                continue
            if ref not in PLACEMENT:
                raise ValueError(f"no provisional placement defined for {ref}")
            if ":" not in footprint_id:
                raise ValueError(f"invalid footprint ID for {ref}: {footprint_id}")
            lib, name = footprint_id.split(":", 1)
            lib_path = args.footprint_dir / f"{lib}.pretty"
            fp = pcbnew.FootprintLoad(str(lib_path), name)
            if fp is None:
                raise ValueError(f"footprint not found: {lib_path}/{name}.kicad_mod")
            fp.SetReference(ref)
            fp.SetValue(value)
            x, y, angle = PLACEMENT[ref]
            fp.SetPosition(pcbnew.VECTOR2I(mm(pcbnew, x), mm(pcbnew, y)))
            fp.SetOrientationDegrees(angle)
            board.Add(fp)
            # Some exposed-pad footprints use unnumbered paste-only apertures;
            # they are manufacturing mask primitives, not electrical pads.
            pads = {
                str(pad.GetNumber()): pad
                for pad in fp.Pads()
                if str(pad.GetNumber()).strip()
            }
            for padnum, pad in pads.items():
                name_for_pin = pin_net.get((ref, padnum))
                if name_for_pin is None:
                    # All physical pads must exist in the exported pin-level netlist.
                    raise ValueError(f"unmapped footprint pad {ref}.{padnum} ({footprint_id})")
                pad.SetNet(nets_by_name[name_for_pin])
            expected = {pin for (r, pin) in pin_net if r == ref}
            missing = sorted(expected - set(pads))
            if missing:
                raise ValueError(f"netlist pin(s) have no matching footprint pads for {ref}: {missing}")

        args.output.parent.mkdir(parents=True, exist_ok=True)
        pcbnew.SaveBoard(str(args.output), board)
        msg = [
            "PASS: generated physical footprint placement from KiCad 8 library footprints and exported netlist.",
            f"Board: {args.output}",
            f"Populated footprints: {len(board.GetFootprints())}",
            f"Named nets: {len(net_names)}",
            "Copper tracks: 0 (routing is intentionally not invented; DRC connectivity will fail until routed).",
            "Outline/holes/contact references remain provisional and are NOT fit- or fabrication-approved.",
        ]
        print("\n".join(msg))
        return 0
    except Exception as exc:
        print(f"build_pcb: FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
