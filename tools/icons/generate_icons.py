#!/usr/bin/env python3
"""Genera los PNG de icono de launcher Android (y el de la ficha de Play) desde los masters.

Arte del icono = **mascota M del cliente**: PNG crudo 1024x1024 RGBA
``Docs/art/brand/src/app_icon_cliente_1024.png``, compuesto por
``tools/icons/build_client_icon_masters.py`` (Pillow, sin Chrome/SVG) sobre el fondo plum.
Masters 1024x1024 en ``Docs/art/brand/export/``:

* ``icon_background_1024.png`` — capa 0 adaptativa: fondo plum + glow magenta (RGB, full-bleed; sin tocar).
* ``icon_foreground_1024.png`` — capa 1 adaptativa: mascota M (RGBA, escala 0.500 en la safe zone).
* ``app_icon_1024.png``        — icono completo compuesto (RGB: fondo + mascota, bbox al 90% del alto).

Este script solo remuestrea los masters con LANCZOS en un paso (no redibuja):

* ``Assets/Art/AppIcon/app_icon_background.png``  432x432 RGB  (adaptive capa 0)
* ``Assets/Art/AppIcon/app_icon_foreground.png``  432x432 RGBA (adaptive capa 1)
* ``Assets/Art/AppIcon/app_icon_legacy.png``      192x192 RGB
* ``Assets/Art/AppIcon/app_icon_round.png``       192x192 RGB
* ``Docs/release/assets/store-icon-512.png``      512x512 RGBA (alpha 255; ficha de Play)

La capa 0 NO lleva la mascota (en Android 12+ se anima la capa 1 sobre la 0 y se veria duplicada).
El foreground (mascota M) vive dentro de la safe zone adaptativa (circulo 66/108 del canvas):
radio maximo ~126.6 px en 432 (limite 132), ~10.55% opaco (umbral 5%).

Uso:
    python tools/icons/generate_icons.py            # escribe los 5 PNG
    python tools/icons/generate_icons.py --check    # exit 1 si algun PNG difiere en pixeles
    python tools/icons/generate_icons.py --manifest # imprime sha256 de los 5 PNG

``--check`` compara modo + tamano + bytes de pixel decodificados, NO el archivo:
el byte comprimido depende de la version de zlib de cada maquina.
"""

from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
BRAND_EXPORT = REPO_ROOT / "Docs" / "art" / "brand" / "export"
BG_MASTER = BRAND_EXPORT / "icon_background_1024.png"
FG_MASTER = BRAND_EXPORT / "icon_foreground_1024.png"
COMPOSITE_MASTER = BRAND_EXPORT / "app_icon_1024.png"
ICON_DIR = REPO_ROOT / "Assets" / "Art" / "AppIcon"
STORE_DIR = REPO_ROOT / "Docs" / "release" / "assets"

MASTER_SIZE = (1024, 1024)

# Paleta de marca (literal, no muestreada).
BRAND_PLUM = (70, 50, 79)       # #46324F: color dominante esperado de la capa 0
BRAND_PLUM_TOLERANCE = 20       # el fondo es gradiente + glow: se admite holgura por canal
BRAND_ORANGE = (241, 123, 16)   # #F17B10: la mascota no puede aparecer en la capa 0
BRAND_HOT_MAX_RATIO = 0.005     # pixeles calidos (r>170 o g>120) permitidos en el fondo

SAFE_ZONE_DIAMETER_RATIO = 66.0 / 108.0  # 0.6111: safe zone adaptativa sobre canvas 108dp
ADAPTIVE_CLEAR_MIN_RATIO = 0.02
# La mascota M mide ~10.55% opaco en 432 (medido por este script): el umbral de 5% deja
# ~5.5 pp de margen; clear>=2% + radio/centro/bbox siguen detectando capas rotas.
ADAPTIVE_OPAQUE_MIN_RATIO = 0.05

ADAPTIVE_CANVAS = 432
LEGACY_CANVAS = 192
STORE_CANVAS = 512

OUTPUTS = (
    # (ruta, canvas, modo, rol)
    (ICON_DIR / "app_icon_background.png", ADAPTIVE_CANVAS, "RGB", "adaptive layer 0 (background)"),
    (ICON_DIR / "app_icon_foreground.png", ADAPTIVE_CANVAS, "RGBA", "adaptive layer 1 (foreground)"),
    (ICON_DIR / "app_icon_legacy.png", LEGACY_CANVAS, "RGB", "legacy"),
    (ICON_DIR / "app_icon_round.png", LEGACY_CANVAS, "RGB", "round"),
    (STORE_DIR / "store-icon-512.png", STORE_CANVAS, "RGBA", "Play listing icon"),
)


class ArtworkError(Exception):
    """La marca/master no cumple el contrato: hay que parar, no regenerar a ciegas."""


def _load(path: Path, size: tuple[int, int], mode: str, label: str) -> Image.Image:
    if not path.is_file():
        raise ArtworkError("falta el master %s (%s)" % (path.relative_to(REPO_ROOT), label))
    with Image.open(path) as im:
        im.load()
        if im.size != size:
            raise ArtworkError("el master %s mide %dx%d, se esperaba %dx%d" % (label, im.size + size))
        if im.mode != mode:
            raise ArtworkError("el master %s esta en modo %s, se esperaba %s" % (label, im.mode, mode))
        return im.copy()


def load_masters() -> tuple[Image.Image, Image.Image, Image.Image]:
    bg = _load(BG_MASTER, MASTER_SIZE, "RGB", "fondo (icon_background_1024.png)")
    fg = _load(FG_MASTER, MASTER_SIZE, "RGBA", "foreground (icon_foreground_1024.png)")
    comp = _load(COMPOSITE_MASTER, MASTER_SIZE, "RGB", "icono compuesto (app_icon_1024.png)")
    return bg, fg, comp


def hot_ratio(im: Image.Image) -> float:
    """Fraccion de pixeles calidos (naranja/magenta de la mascota M): r>170 o g>120."""
    rgb = im.convert("RGB")
    total = rgb.width * rgb.height
    hot = 0
    px = rgb.load()
    for y in range(rgb.height):
        for x in range(rgb.width):
            r, g, _b = px[x, y]
            if r > 170 or g > 120:
                hot += 1
    return hot / total if total else 0.0


def dominant_color(im: Image.Image) -> tuple[int, int, int]:
    colors = im.convert("RGB").getcolors(maxcolors=1 << 24) or []
    return max(colors)[1]


def validate_background(bg: Image.Image, verbose: bool) -> None:
    hot = hot_ratio(bg)
    if hot > BRAND_HOT_MAX_RATIO:
        raise ArtworkError(
            "el master de fondo tiene %.2f%% de pixeles calidos (max %.2f%%): la capa 0 no puede "
            "llevar la mascota ni gotas (van en el foreground)" % (100.0 * hot, 100.0 * BRAND_HOT_MAX_RATIO)
        )
    dom = dominant_color(bg)
    delta = max(abs(dom[i] - BRAND_PLUM[i]) for i in range(3))
    if delta > BRAND_PLUM_TOLERANCE:
        raise ArtworkError(
            "el color dominante del fondo #%02X%02X%02X no es el plum de marca #%02X%02X%02X (+-%d)"
            % (dom + BRAND_PLUM + (BRAND_PLUM_TOLERANCE,))
        )
    if verbose:
        print("fondo master 1024 RGB: dominante #%02X%02X%02X (plum #%02X%02X%02X), calidos %.2f%%"
              % (dom + BRAND_PLUM + (100.0 * hot,)))


def measure_foreground(fg: Image.Image) -> dict:
    """Geometria del alpha: bbox, centro, radio maximo y diagonal (en el canvas del fg)."""
    w, h = fg.size
    alpha = fg.getchannel("A").load()
    center = w / 2.0
    left, upper, right, lower = w, h, -1, -1
    max_radius = 0.0
    clear = opaque = 0
    for y in range(h):
        for x in range(w):
            a = alpha[x, y]
            if a < 16:
                clear += 1
            if a > 240:
                opaque += 1
            if a == 0:
                continue
            if x < left:
                left = x
            if x > right:
                right = x
            if y < upper:
                upper = y
            if y > lower:
                lower = y
            radius = math.hypot((x + 0.5) - center, (y + 0.5) - center)
            if radius > max_radius:
                max_radius = radius
    if right < 0:
        raise ArtworkError("el foreground quedo sin contenido visible")
    total = w * h
    return {
        "bbox": (left, upper, right + 1, lower + 1),
        "diagonal": math.hypot(right - left + 1, lower - upper + 1),
        "max_radius": max_radius,
        "center_offset": (((left + right + 1) / 2.0) - center, ((upper + lower + 1) / 2.0) - center),
        "clear_ratio": clear / total,
        "opaque_ratio": opaque / total,
    }


def validate_foreground(fg432: Image.Image, verbose: bool) -> None:
    canvas = fg432.width
    m = measure_foreground(fg432)
    safe_diameter = SAFE_ZONE_DIAMETER_RATIO * canvas
    failures = []
    if m["max_radius"] > safe_diameter / 2.0:
        failures.append("radio maximo %.2f > safe zone %.2f (canvas %d)"
                        % (m["max_radius"], safe_diameter / 2.0, canvas))
    # La diagonal del bbox es informativa: la safe zone adaptativa es radial (circulo 66/108)
    # y la mascota M ocupa las esquinas del bbox sin llenarlas; lo que manda es max_radius.
    if abs(m["center_offset"][0]) > 2 or abs(m["center_offset"][1]) > 2:
        failures.append("centro desviado %.2f, %.2f px (tolerancia 2)" % m["center_offset"])
    if m["clear_ratio"] < ADAPTIVE_CLEAR_MIN_RATIO:
        failures.append("alpha transparente %.1f%% < %.0f%%" % (100 * m["clear_ratio"], 100 * ADAPTIVE_CLEAR_MIN_RATIO))
    if m["opaque_ratio"] < ADAPTIVE_OPAQUE_MIN_RATIO:
        failures.append("alpha opaco %.1f%% < %.0f%%" % (100 * m["opaque_ratio"], 100 * ADAPTIVE_OPAQUE_MIN_RATIO))
    if m["bbox"][0] < 1 or m["bbox"][1] < 1 or m["bbox"][2] > canvas - 1 or m["bbox"][3] > canvas - 1:
        failures.append("el bbox toca el borde del canvas %d" % canvas)
    if failures:
        raise ArtworkError("geometria del foreground fuera de contrato: " + "; ".join(failures))
    if verbose:
        print("foreground %d: bbox=%r diagonal=%.1f radio_max=%.1f safe=%.1f centro=(%+.1f,%+.1f) "
              "transparente=%.1f%% opaco=%.1f%%"
              % (canvas, m["bbox"], m["diagonal"], m["max_radius"], safe_diameter / 2.0,
                 m["center_offset"][0], m["center_offset"][1],
                 100 * m["clear_ratio"], 100 * m["opaque_ratio"]))


def render(masters: tuple[Image.Image, Image.Image, Image.Image]) -> dict:
    bg, fg, comp = masters
    out = {}
    for path, canvas, mode, _role in OUTPUTS:
        if path.name == "app_icon_background.png":
            im = bg.resize((canvas, canvas), Image.LANCZOS).convert("RGB")
        elif path.name == "app_icon_foreground.png":
            im = fg.resize((canvas, canvas), Image.LANCZOS).convert("RGBA")
        elif path.name == "store-icon-512.png":
            im = comp.resize((canvas, canvas), Image.LANCZOS).convert("RGBA")
        else:
            im = comp.resize((canvas, canvas), Image.LANCZOS).convert(mode)
        out[path] = im
    return out


def save(im: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Sin dpi= (evita el chunk pHYs), sin metadatos: mismo input -> mismos bytes.
    im.save(path, format="PNG", optimize=False, compress_level=9)


def build_all(verbose: bool = True) -> dict:
    masters = load_masters()
    validate_background(masters[0], verbose)
    rendered = render(masters)
    validate_foreground(rendered[ICON_DIR / "app_icon_foreground.png"], verbose)
    if verbose:
        for path, _canvas, mode, role in OUTPUTS:
            im = rendered[path]
            print("  %-34s %3dx%d %-4s  %s" % (path.relative_to(REPO_ROOT), im.width, im.height, mode, role))
    return rendered


def do_check(rendered: dict) -> int:
    failures = []
    for path, im in rendered.items():
        rel = path.relative_to(REPO_ROOT)
        if not path.is_file():
            failures.append("%s: falta (correr sin --check para generarlo)" % rel)
            continue
        with Image.open(path) as current:
            current.load()
            if current.size != im.size:
                failures.append("%s: mide %dx%d, se esperaba %dx%d" % (rel, current.size + im.size))
                continue
            if current.mode != im.mode:
                failures.append("%s: modo %s, se esperaba %s" % (rel, current.mode, im.mode))
                continue
            if current.tobytes() != im.tobytes():
                failures.append("%s: los pixeles difieren del artwork commiteado" % rel)
    if failures:
        print("FALLA: los PNG commiteados no coinciden con la marca:", file=sys.stderr)
        for f in failures:
            print("  - " + f, file=sys.stderr)
        print("  Regenerar: python tools/icons/generate_icons.py", file=sys.stderr)
        return 1
    print("OK: %d archivos identicos a los commiteados" % len(rendered))
    return 0


def do_manifest(rendered: dict) -> int:
    for path in rendered:
        rel = path.relative_to(REPO_ROOT)
        if not path.is_file():
            print("FALTA  " + str(rel), file=sys.stderr)
            return 1
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        print("%s  %s" % (digest, rel))
    return 0


def main(argv: list[str]) -> int:
    known = {"--check", "--manifest"}
    unknown = [a for a in argv if a not in known]
    if unknown:
        print("argumentos desconocidos: %r (validos: %s)" % (unknown, " ".join(sorted(known))),
              file=sys.stderr)
        return 2

    try:
        rendered = build_all(verbose="--manifest" not in argv)
    except ArtworkError as err:
        print("FALLA: %s" % err, file=sys.stderr)
        return 1

    if "--check" in argv:
        return do_check(rendered)
    if "--manifest" in argv:
        return do_manifest(rendered)

    for path, im in rendered.items():
        save(im, path)
    print("escritos %d PNG" % len(rendered))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
