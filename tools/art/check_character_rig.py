#!/usr/bin/env python3
"""Gate del rig de personajes por partes (cutout).

Valida `parts.json` contra los PNG en disco antes de que Unity construya el prefab.
No toca Unity: corre en CI.

Uso:
    python tools/art/check_character_rig.py Assets/Art/Characters/RobotTest
    python tools/art/check_character_rig.py Assets/Art/Characters/RobotTest --json
"""
from __future__ import annotations

import argparse
import json
import os
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    print("ERROR: falta Pillow (pip install pillow)", file=sys.stderr)
    raise SystemExit(2)

REQUIRED_TOP = ("character", "canvas", "ppu", "bones", "parts")
REQUIRED_PART = ("part", "file", "bone", "parent", "canvas_offset", "size", "pivot_norm", "joint_canvas", "z")


def fail(findings, code, msg):
    findings.append(f"{code}: {msg}")


def check(folder):
    findings = []
    manifest_path = os.path.join(folder, "parts.json")
    if not os.path.exists(manifest_path):
        return [f"MANIFEST-MISSING: no existe {manifest_path}"], None

    with open(manifest_path, encoding="utf-8") as fh:
        try:
            m = json.load(fh)
        except json.JSONDecodeError as exc:
            return [f"MANIFEST-INVALID: {exc}"], None

    for key in REQUIRED_TOP:
        if key not in m:
            fail(findings, "SCHEMA", f"falta la clave '{key}'")
    if findings:
        return findings, m

    W, H = m["canvas"]
    if W <= 0 or H <= 0:
        fail(findings, "CANVAS", f"canvas invalido {m['canvas']}")
    if m["ppu"] <= 0:
        fail(findings, "PPU", f"ppu invalido {m['ppu']}")

    raw_bones = m["bones"]
    if isinstance(raw_bones, list):
        bones = {b["name"]: b for b in raw_bones if isinstance(b, dict) and "name" in b}
        if len(bones) != len(raw_bones):
            fail(findings, "SCHEMA", "bones: alguna entrada no tiene 'name' o esta repetida")
    else:
        bones = raw_bones
    parts = m["parts"]
    if not parts:
        fail(findings, "PARTS-EMPTY", "el manifiesto no declara partes")
        return findings, m

    seen_files, seen_z, seen_parts = set(), set(), set()

    for p in parts:
        for key in REQUIRED_PART:
            if key not in p:
                fail(findings, "SCHEMA", f"parte {p.get('part', '?')} sin '{key}'")
        pid = p.get("part")
        if pid in seen_parts:
            fail(findings, "PART-DUP", f"parte duplicada '{pid}'")
        seen_parts.add(pid)

        if p.get("bone") not in bones:
            fail(findings, "BONE-UNDECLARED", f"{pid}: hueso '{p.get('bone')}' no esta en bones")
        if p.get("parent") not in bones:
            fail(findings, "BONE-UNDECLARED", f"{pid}: padre '{p.get('parent')}' no esta en bones")

        if p.get("z") in seen_z:
            fail(findings, "Z-DUP", f"{pid}: z={p.get('z')} ya usado por otra parte")
        seen_z.add(p.get("z"))

        fn = p.get("file", "")
        if fn in seen_files:
            fail(findings, "FILE-REUSED", f"{pid}: el archivo '{fn}' ya lo usa otra parte")
        seen_files.add(fn)

        path = os.path.join(folder, "Parts", fn)
        if not os.path.exists(path):
            fail(findings, "PNG-MISSING", f"{pid}: no existe Parts/{fn}")
            continue
        with Image.open(path) as im:
            if im.mode not in ("RGBA", "LA", "P"):
                fail(findings, "NO-ALPHA", f"{pid}: {im.mode} sin canal alfa")
            else:
                alpha = im.convert("RGBA").getchannel("A")
                if alpha.getextrema()[0] != 0:
                    fail(findings, "NO-TRANSPARENT", f"{pid}: ningun pixel transparente (fondo sin recortar)")
            size = list(im.size)
        if size != list(p.get("size", [])):
            fail(findings, "SIZE-DRIFT", f"{pid}: manifest {p.get('size')} vs disco {size}")

        ox, oy = p.get("canvas_offset", [0, 0])
        px, py = p.get("joint_canvas", [0, 0])
        if not (0 <= px <= W and 0 <= py <= H):
            fail(findings, "JOINT-OUTSIDE", f"{pid}: joint {p.get('joint_canvas')} fuera del canvas")
        if ox < 0 or oy < 0:
            fail(findings, "OFFSET-NEGATIVE", f"{pid}: offset {p.get('canvas_offset')} negativo")

    # jerarquia: cada cadena debe terminar en un hueso raiz (parent inexistente o null)
    def chain_ok(bone, depth=0):
        if depth > 32:
            return False
        parent = bones[bone].get("parent")
        if parent is None or parent not in bones:
            return True
        return chain_ok(parent, depth + 1)

    for b in bones:
        if not chain_ok(b):
            fail(findings, "CYCLE", f"hueso '{b}' no termina en una raiz (ciclo o cadena rota)")

    # todo hueso que no sea estructural debe tener al menos una parte dibujada
    bones_with_parts = {p.get("bone") for p in parts}
    for b, meta in bones.items():
        if meta.get("structural"):
            continue
        if b not in bones_with_parts:
            fail(findings, "BONE-EMPTY", f"hueso '{b}' sin ninguna parte asociada")

    return findings, m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", help="carpeta del personaje (con parts.json y Parts/)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    findings, manifest = check(args.folder)
    if args.json:
        print(json.dumps({"folder": args.folder, "findings": findings, "count": len(findings)}, indent=2))
    else:
        if manifest:
            print(f"PERSONAJE {manifest.get('character')}  canvas={manifest.get('canvas')}  ppu={manifest.get('ppu')}")
            print(f"H U E S O S  {len(manifest.get('bones', {}))}   P A R T E S  {len(manifest.get('parts', []))}")
        for f in findings:
            print(f"  {f}")
        print(f"RESULTADO {'PASS' if not findings else 'FAIL'} ({len(findings)} hallazgos)")
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
