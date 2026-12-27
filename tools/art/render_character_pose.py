#!/usr/bin/env python3
"""Renderiza poses del personaje cutout (RobotTest) desde `parts.json` + `poses.json`.

0 CU, sin Unity ni Layer: toma las partes PNG del rig (`Parts/*.png`), aplica la
rotacion acumulada de huesos por cadena padre->hijo alrededor de `joint_canvas` y
compone por z con Pillow (transform AFFINE bicubica sobre un canvas transparente).

Convencion de angulos: grados por hueso, positivos = antihorario en pantalla
(misma convencion que la rotacion Z de Unity vista por la camara). La rotacion de
un hueso se aplica sobre su `joint_canvas` y se hereda a los huesos hijos.

Orden de composicion: las partes se recorren en el orden del manifiesto (z
descendente) y cada una se compone sobre la anterior; ese es exactamente el orden
con el que se genero la evidencia `Docs/art/evidence/character-rig-reassembled.png`,
asi que la pose `home` (0 grados) reproduce la evidencia pixel a pixel.

Uso:
    python tools/art/render_character_pose.py --all --verify-neutral
    python tools/art/render_character_pose.py --pose wave
    python tools/art/render_character_pose.py --all --out Docs/art/characters/robot_test --json

Salidas: `Docs/art/characters/robot_test/pose_<name>.png` (887x1182 RGBA8, PNG
deterministico via `ui_screen_kit.png_bytes`). Misma entrada + misma Pillow =>
mismos bytes y mismo sha256.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:  # pragma: no cover
    print("ERROR: falta Pillow (pip install pillow)", file=sys.stderr)
    raise SystemExit(2)

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import ui_screen_kit as kit  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
RIG_DIR = Path("Assets") / "Art" / "Characters" / "RobotTest"
OUT_DIR = Path("Docs") / "art" / "characters" / "robot_test"
EVIDENCE = Path("Docs") / "art" / "evidence" / "character-rig-reassembled.png"
NEUTRAL_POSE = "home"
# Tolerancia de --verify-neutral: la pose neutra debe reproducir la evidencia
# (nuestro render da diff 0); se admite un margen minimo por si cambia Pillow.
NEUTRAL_MAX_ABS = 2
NEUTRAL_MAX_RATIO = 0.0005

IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


class PoseError(Exception):
    """Manifiesto/pose invalidos."""


def _mat_mul(m1, m2):
    """Compone dos affine 2x3: (m1 o m2)(x) = m1(m2(x))."""
    a1, b1, c1, d1, tx1, ty1 = m1
    a2, b2, c2, d2, tx2, ty2 = m2
    return (
        a1 * a2 + b1 * c2,
        a1 * b2 + b1 * d2,
        c1 * a2 + d1 * c2,
        c1 * b2 + d1 * d2,
        a1 * tx2 + b1 * ty2 + tx1,
        c1 * tx2 + d1 * ty2 + ty1,
    )


def _mat_invert(m):
    a, b, c, d, tx, ty = m
    det = a * d - b * c
    if abs(det) < 1e-12:
        raise PoseError("singular affine matrix")
    ia, ib, ic, id_ = d / det, -b / det, -c / det, a / det
    return (ia, ib, ic, id_, -(ia * tx + ib * ty), -(ic * tx + id_ * ty))


def _rotation(joint, deg):
    """Affine de rotacion `deg` grados antihorario en pantalla alrededor de `joint` (canvas y-down)."""
    if deg == 0:
        return IDENTITY
    rad = math.radians(deg)
    cos_a, sin_a = math.cos(rad), math.sin(rad)
    cx, cy = joint
    return (
        cos_a, sin_a,
        -sin_a, cos_a,
        cx - cx * cos_a - cy * sin_a,
        cy + cx * sin_a - cy * cos_a,
    )


def _is_identity(m):
    return all(abs(a - b) < 1e-9 for a, b in zip(m, IDENTITY))


def load_pose(name, poses_doc):
    poses = poses_doc.get("poses") or {}
    if name not in poses:
        raise PoseError("pose %r no existe en poses.json (hay: %s)" % (name, ", ".join(sorted(poses))))
    pose = dict(poses[name] or {})
    if pose.get("inherits"):
        base = load_pose(pose["inherits"], poses_doc)
        merged = dict(base.get("bones") or {})
        merged.update(pose.get("bones") or {})
        pose["bones"] = merged
    return pose


def bone_transforms(manifest, bone_deg):
    """Affine acumulado por hueso: M_b = M_parent o R(joint_b, deg_b)."""
    bones = manifest["bones"]
    if isinstance(bones, list):
        bones = {b["name"]: b for b in bones}
    for name in bone_deg:
        if name not in bones:
            raise PoseError("hueso desconocido en la pose: %r" % (name,))
    memo: dict[str, tuple] = {}

    def solve(name, depth=0):
        if depth > 64:
            raise PoseError("ciclo en la jerarquia de huesos en %r" % (name,))
        if name in memo:
            return memo[name]
        bone = bones[name]
        parent = bone.get("parent")
        local = _rotation(bone.get("joint_canvas", [0.0, 0.0]), float(bone_deg.get(name, 0.0)))
        if parent and parent in bones:
            total = _mat_mul(solve(parent, depth + 1), local)
        else:
            total = local
        memo[name] = total
        return total

    return {name: solve(name) for name in bones}


def render_pose(rig_dir: Path, manifest: dict, pose: dict) -> Image.Image:
    width, height = (int(v) for v in manifest["canvas"])
    transforms = bone_transforms(manifest, pose.get("bones") or {})
    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    # Orden del manifiesto (z descendente): reproduce la evidencia en la pose neutra.
    for part in manifest["parts"]:
        with Image.open(Path(rig_dir) / "Parts" / part["file"]) as handle:
            handle.load()
            piece = handle.convert("RGBA")
        ox, oy = (int(v) for v in part["canvas_offset"])
        if piece.size != tuple(part["size"]):
            raise PoseError("%s: Parts/%s mide %s, el manifiesto dice %s"
                            % (part["part"], part["file"], piece.size, tuple(part["size"])))
        layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        layer.paste(piece, (ox, oy))
        matrix = transforms.get(part["bone"], IDENTITY)
        if not _is_identity(matrix):
            ia, ib, ic, id_, itx, ity = _mat_invert(matrix)
            # PIL AFFINE (a, b, c, d, e, f): x_in = a*x + b*y + c ; y_in = d*x + e*y + f
            layer = layer.transform((width, height), Image.Transform.AFFINE,
                                    (ia, ib, itx, ic, id_, ity),
                                    resample=Image.Resampling.BICUBIC)
        canvas.alpha_composite(layer)
    scale = float(pose.get("scale", 1.0))
    if scale != 1.0:
        if scale <= 0:
            raise PoseError("scale debe ser positiva")
        nw, nh = max(1, int(round(width * scale))), max(1, int(round(height * scale)))
        scaled = canvas.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        canvas.alpha_composite(scaled, ((width - nw) // 2, (height - nh) // 2))
    if pose.get("mirror"):
        canvas = ImageOps.mirror(canvas)
    return kit.to_srgb_rgba8(canvas)


def _rgba_bytes(img: Image.Image) -> bytes:
    return img.convert("RGBA").tobytes()


def compare_neutral(rendered: Image.Image, evidence_path: Path) -> dict:
    with Image.open(evidence_path) as handle:
        handle.load()
        evidence = handle.convert("RGBA")
    if evidence.size != rendered.size:
        return {"ok": False, "reason": "size %s != evidence %s" % (rendered.size, evidence.size),
                "max_abs": 255, "diff_pixels": rendered.size[0] * rendered.size[1],
                "ratio": 1.0, "pixels": rendered.size[0] * rendered.size[1]}
    a = rendered.tobytes()
    b = evidence.tobytes()
    total = rendered.size[0] * rendered.size[1]
    max_abs = 0
    diff_pixels = 0
    for offset in range(0, len(a), 4):
        d = max(abs(a[offset] - b[offset]), abs(a[offset + 1] - b[offset + 1]),
                abs(a[offset + 2] - b[offset + 2]), abs(a[offset + 3] - b[offset + 3]))
        if d:
            diff_pixels += 1
            if d > max_abs:
                max_abs = d
    ratio = diff_pixels / total if total else 0.0
    ok = max_abs <= NEUTRAL_MAX_ABS and ratio <= NEUTRAL_MAX_RATIO
    return {"ok": ok, "max_abs": max_abs, "diff_pixels": diff_pixels, "pixels": total,
            "ratio": ratio}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render de poses del rig cutout (Pillow, 0 CU)")
    parser.add_argument("--rig", default=str(REPO_ROOT / RIG_DIR), help="carpeta del personaje (parts.json + Parts/)")
    parser.add_argument("--poses", default=None, help="poses.json (default <rig>/poses.json)")
    parser.add_argument("--out", default=str(REPO_ROOT / OUT_DIR), help="carpeta de salida")
    parser.add_argument("--all", action="store_true", help="renderiza todas las poses de poses.json")
    parser.add_argument("--pose", default=None, help="renderiza solo esta pose")
    parser.add_argument("--verify-neutral", nargs="?", const="", default=None,
                        help="compara la pose neutra contra la evidencia (default %s)" % EVIDENCE)
    parser.add_argument("--evidence", default=str(REPO_ROOT / EVIDENCE), help="PNG de evidencia para --verify-neutral")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if not args.all and not args.pose and args.verify_neutral is None:
        parser.error("indica --all, --pose NAME o --verify-neutral")

    rig_dir = Path(args.rig)
    poses_path = Path(args.poses) if args.poses else rig_dir / "poses.json"
    out_dir = Path(args.out)

    try:
        manifest = json.loads((rig_dir / "parts.json").read_text(encoding="utf-8"))
        poses_doc = json.loads(poses_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print("POSE-ERROR: %s" % error)
        return 2

    if args.pose:
        names = [args.pose]
    elif args.all:
        names = list((poses_doc.get("poses") or {}).keys())
        if not names:
            print("POSE-ERROR: poses.json sin poses")
            return 2
    else:
        names = [NEUTRAL_POSE]

    rendered: dict[str, Image.Image] = {}
    result: dict[str, object] = {"rig": str(rig_dir), "out": str(out_dir), "poses": {}, "neutral": None}
    try:
        for name in names:
            pose = load_pose(name, poses_doc)
            rendered[name] = render_pose(rig_dir, manifest, pose)
    except PoseError as error:
        print("POSE-ERROR: %s" % error)
        return 2

    for name in names:
        data = kit.png_bytes(rendered[name])
        sha = hashlib.sha256(data).hexdigest()
        target = out_dir / ("pose_%s.png" % name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        result["poses"][name] = {"file": str(target), "px": list(rendered[name].size),
                                 "sha256": sha, "bytes": len(data)}

    if args.verify_neutral is not None:
        evidence_path = Path(args.evidence) if args.verify_neutral == "" else Path(args.verify_neutral)
        neutral_name = args.pose or NEUTRAL_POSE
        if neutral_name not in rendered:
            try:
                neutral_pose = load_pose(neutral_name, poses_doc)
                rendered[neutral_name] = render_pose(rig_dir, manifest, neutral_pose)
            except PoseError as error:
                print("POSE-ERROR: %s" % error)
                return 2
        report = compare_neutral(rendered[neutral_name], evidence_path)
        report["pose"] = neutral_name
        report["evidence"] = str(evidence_path)
        result["neutral"] = report
        if not report["ok"]:
            result["status"] = "FAIL"
            if args.json:
                print(json.dumps(result, indent=2, ensure_ascii=False))
            else:
                print("NEUTRAL %s vs %s: max_abs=%s diff_pixels=%s/%s (%.3f%%) -> FAIL" % (
                    neutral_name, evidence_path, report["max_abs"], report["diff_pixels"],
                    report["pixels"], 100.0 * report["ratio"]))
            return 1

    result["status"] = "PASS"
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("RIG %s  canvas=%s" % (manifest.get("character"), manifest.get("canvas")))
        for name in names:
            info = result["poses"][name]
            print("pose %-6s %dx%d sha256=%s %s" % (name, info["px"][0], info["px"][1], info["sha256"], info["file"]))
        if result["neutral"] is not None:
            report = result["neutral"]
            print("NEUTRAL %s vs %s: max_abs=%s diff_pixels=%s/%s (%.3f%%) -> PASS" % (
                report["pose"], report["evidence"], report["max_abs"], report["diff_pixels"],
                report["pixels"], 100.0 * report["ratio"]))
        print("RESULTADO PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
