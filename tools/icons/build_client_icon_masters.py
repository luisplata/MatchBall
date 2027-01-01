#!/usr/bin/env python3
"""Construye los masters del icono de la app desde la mascota M del cliente.

Fuente cruda (versionada, nunca se modifica):
``Docs/art/brand/src/app_icon_cliente_1024.png`` — PNG 1024x1024 RGBA entregado por el
cliente (mascota M teal con cuernos magenta/naranja, cutout transparente).

Fondo (intacto): ``Docs/art/brand/export/icon_background_1024.png`` — capa 0 adaptativa
plum + glow, SIN la mascota.

Pipeline determinista (Pillow, 0 CU; reemplaza al rasterizado Chrome/SVG del icono v66):

1. Limpieza del crudo: ``alpha < 16 -> (0,0,0,0)`` y RGB=(0,0,0) donde alpha==0
   (elimina el fringe gris alpha 1..15 que llega a los bordes; los bordes reales ya
   son negros -> sin halo claro).
2. Reescalado SIEMPRE premultiplicado (Pillow no premultiplica solo: RGB*A/255 ->
   LANCZOS por canal -> alpha LANCZOS -> des-premultiplicar), centrando el centro del
   bbox de contenido (``alpha >= 16``) en el centro del canvas (512,512).

Masters escritos en ``Docs/art/brand/export/``:

* ``icon_foreground_1024.png``        RGBA 1024 — capa 1 adaptativa, mascota a escala 0.500
  (radio max 297.86 <= safe zone 312.89; opaco 10.79%; transparente 88.86%).
* ``app_icon_1024.png``               RGB  1024 — compuesto full-bleed: fondo + mascota con
  el bbox de contenido al 90% del alto (escala 0.90*1024/881 = 1.046084; margenes ~5%).
* ``app_icon_512.png``                RGB  512  — compuesto 1024 -> LANCZOS 512.
* ``app_icon_512 rounded`` -> ``app_icon_rounded_512.png`` RGBA 512 — compuesto 512 con
  mascara rounded-rect radio 116 px @512, supersample 4x.
* ``icon_mascot_transparent_1024.png`` RGBA 1024 — crudo limpio (cutout para la pagina).

NO toca ``icon_background_1024.png`` ni ``monogram_transparent_1024.png`` (historico).
``tools/icons/generate_icons.py`` sigue siendo el unico que escribe
``Assets/Art/AppIcon/*.png`` y ``Docs/release/assets/store-icon-512.png``.

Uso:
    python tools/icons/build_client_icon_masters.py            # escribe los 5 masters
    python tools/icons/build_client_icon_masters.py --check    # exit 1 si algun master difiere
    python tools/icons/build_client_icon_masters.py --manifest # imprime sha256 de los 5 masters

``--check`` compara modo + tamano + bytes de pixel decodificados, NO el archivo
comprimido (zlib puede variar entre maquinas).
"""

from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

REPO_ROOT = Path(__file__).resolve().parents[2]
BRAND_SRC = REPO_ROOT / "Docs" / "art" / "brand" / "src"
BRAND_EXPORT = REPO_ROOT / "Docs" / "art" / "brand" / "export"
RAW = BRAND_SRC / "app_icon_cliente_1024.png"
BG_MASTER = BRAND_EXPORT / "icon_background_1024.png"

MASTER_SIZE = (1024, 1024)
ALPHA_CLEAN_MIN = 16          # px con alpha 1..15 = fringe gris; no es contenido
FG_SCALE = 0.500              # capa 1: radio ~298 sobre safe zone 312.9
COMPOSITE_HEIGHT_RATIO = 0.90 # bbox de contenido del compuesto = 90% del alto del canvas
ROUNDED_RADIUS_512 = 116      # radio de esquina medido del rounded v66 @512
ROUNDED_SUPERSAMPLE = 4       # mascara a 2048 -> LANCZOS 512 (antialias)
FG_SIZE = 512                 # 1024 * FG_SCALE

# Contrato propio (espejo de generate_icons.py pero a 1024).
FG_SAFE_RADIUS_MAX = (66.0 / 108.0) * 1024.0 / 2.0  # 312.89
FG_OPAQUE_MIN_RATIO = 0.05
FG_CLEAR_MIN_RATIO = 0.02
FG_CENTER_MAX_OFFSET = 2.0
COMPOSITE_MARGIN_MIN_RATIO = 0.04
COMPOSITE_OPAQUE_MIN_RATIO = 0.30
RAW_OPAQUE_RANGE = (0.30, 0.60)
RAW_CLEAR_MIN_RATIO = 0.30

OUTPUTS = (
    # (ruta, tamano, modo, rol)
    (BRAND_EXPORT / "icon_foreground_1024.png", MASTER_SIZE, "RGBA", "capa 1 adaptativa (mascota, safe zone)"),
    (BRAND_EXPORT / "app_icon_1024.png", MASTER_SIZE, "RGB", "compuesto full-bleed 1024"),
    (BRAND_EXPORT / "app_icon_512.png", (512, 512), "RGB", "compuesto 512 (cuadrado)"),
    (BRAND_EXPORT / "app_icon_rounded_512.png", (512, 512), "RGBA", "compuesto 512 redondeado (radio 116)"),
    (BRAND_EXPORT / "icon_mascot_transparent_1024.png", MASTER_SIZE, "RGBA", "mascota transparente 1024"),
)


class ArtworkError(Exception):
    """El crudo o el resultado no cumple el contrato: parar, no escribir a ciegas."""


def _load_png(path: Path, size: tuple[int, int], mode: str, label: str) -> Image.Image:
    if not path.is_file():
        raise ArtworkError("falta %s (%s)" % (path.relative_to(REPO_ROOT), label))
    with Image.open(path) as im:
        im.load()
        if im.size != size:
            raise ArtworkError("%s mide %dx%d, se esperaba %dx%d" % ((label,) + im.size + size))
        if im.mode != mode:
            raise ArtworkError("%s esta en modo %s, se esperaba %s" % (label, im.mode, mode))
        return im.copy()


def load_raw() -> Image.Image:
    raw = _load_png(RAW, MASTER_SIZE, "RGBA", "crudo del cliente (app_icon_cliente_1024.png)")
    return raw


def clean(raw: Image.Image) -> Image.Image:
    """alpha < ALPHA_CLEAN_MIN o alpha == 0 -> (0,0,0,0); resto intacto."""
    out = raw.copy()
    px = out.load()
    w, h = out.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < ALPHA_CLEAN_MIN:
                px[x, y] = (0, 0, 0, 0)
            elif a == 0:
                px[x, y] = (0, 0, 0, 0)
    return out


def alpha_ratios(im: Image.Image) -> tuple[float, float]:
    """(fraccion alpha<16, fraccion alpha>240) sobre el histograma del canal A."""
    histogram = im.convert("RGBA").getchannel("A").histogram()
    total = float(sum(histogram)) or 1.0
    return sum(histogram[:16]) / total, sum(histogram[241:]) / total


def content_metrics(clean_im: Image.Image) -> dict:
    """Bbox de contenido (alpha>=16), centro, tamano y radio maximo desde (512,512)."""
    w, h = clean_im.size
    alpha = clean_im.getchannel("A").load()
    left, upper, right, lower = w, h, -1, -1
    max_radius = 0.0
    center = w / 2.0
    for y in range(h):
        for x in range(w):
            if alpha[x, y] < ALPHA_CLEAN_MIN:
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
        raise ArtworkError("el crudo del cliente no tiene contenido visible con alpha >= %d" % ALPHA_CLEAN_MIN)
    return {
        "bbox": (left, upper, right + 1, lower + 1),
        "width": right - left + 1,
        "height": lower - upper + 1,
        "center": ((left + right + 1) / 2.0, (upper + lower + 1) / 2.0),
        "max_radius": max_radius,
    }


def place_premultiplied(clean_im: Image.Image, scale: float, centre: tuple[float, float], size: int = 1024) -> Image.Image:
    """Escala ``clean_im`` con LANCZOS premultiplicado y centra ``centre`` en el canvas.

    Pillow no premultiplica solo: se multiplica RGB por A, se reescala cada canal y el
    alpha por separado, se des-premultiplica y se pega en un canvas transparente con el
    centro del contenido en (size/2, size/2). Devuelve RGBA ``size`` x ``size``.
    """
    resized_side = round(clean_im.width * scale)
    rgb = clean_im.convert("RGB")
    alpha = clean_im.getchannel("A")
    premult = ImageChops.multiply(rgb, Image.merge("RGB", (alpha, alpha, alpha))).split()
    channels = [c.resize((resized_side, resized_side), Image.LANCZOS) for c in premult]
    alpha_resized = alpha.resize((resized_side, resized_side), Image.LANCZOS)

    red, green, blue = (c.load() for c in channels)
    a_px = alpha_resized.load()
    layer = Image.new("RGBA", (resized_side, resized_side), (0, 0, 0, 0))
    out_px = layer.load()
    for y in range(resized_side):
        for x in range(resized_side):
            a = a_px[x, y]
            if a == 0:
                continue
            out_px[x, y] = (
                min(255, red[x, y] * 255 // a),
                min(255, green[x, y] * 255 // a),
                min(255, blue[x, y] * 255 // a),
                a,
            )

    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    offset = (round(size / 2.0 - centre[0] * scale), round(size / 2.0 - centre[1] * scale))
    canvas.paste(layer, offset)
    return canvas


def rounded_mask(size: int, radius: int, supersample: int) -> Image.Image:
    big = size * supersample
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, big - 1, big - 1), radius=radius * supersample, fill=255)
    return mask.resize((size, size), Image.LANCZOS)


def composite_metrics(layer: Image.Image) -> dict:
    """Bbox de contenido (alpha>=16) del layer mascota ya colocado + margenes y opaco."""
    left, upper, right, lower = layer.getchannel("A").point(lambda v: 255 if v >= ALPHA_CLEAN_MIN else 0).getbbox() or (0, 0, 0, 0)
    size = layer.width
    clear, opaque = alpha_ratios(layer)
    return {
        "bbox": (left, upper, right, lower),
        "margins": (left, upper, size - right, size - lower),
        "opaque_ratio": opaque,
        "clear_ratio": clear,
        "max_radius": _layer_max_radius(layer),
    }


def _layer_max_radius(layer: Image.Image) -> float:
    alpha = layer.getchannel("A").load()
    w, h = layer.size
    center = w / 2.0
    max_radius = 0.0
    for y in range(h):
        for x in range(w):
            if alpha[x, y] == 0:
                continue
            radius = math.hypot((x + 0.5) - center, (y + 0.5) - center)
            if radius > max_radius:
                max_radius = radius
    return max_radius


def layer_geometry(layer: Image.Image) -> dict:
    """Geometria completa de un layer RGBA 1024 (bbox de alpha!=0, centro, ratios)."""
    alpha = layer.getchannel("A").load()
    w, h = layer.size
    center = w / 2.0
    left, upper, right, lower = w, h, -1, -1
    max_radius = 0.0
    for y in range(h):
        for x in range(w):
            a = alpha[x, y]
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
        raise ArtworkError("layer sin contenido visible")
    clear, opaque = alpha_ratios(layer)
    return {
        "bbox": (left, upper, right + 1, lower + 1),
        "center_offset": (((left + right + 1) / 2.0) - center, ((upper + lower + 1) / 2.0) - center),
        "max_radius": max_radius,
        "clear_ratio": clear,
        "opaque_ratio": opaque,
    }


def validate_raw(raw: Image.Image) -> None:
    _clear, opaque = alpha_ratios(raw)
    if not (RAW_OPAQUE_RANGE[0] <= opaque <= RAW_OPAQUE_RANGE[1]):
        raise ArtworkError(
            "el crudo tiene %.1f%% opaco; se esperaba %.0f%%..%.0f%% (mascota M del cliente?)"
            % (100 * opaque, 100 * RAW_OPAQUE_RANGE[0], 100 * RAW_OPAQUE_RANGE[1])
        )
    clear, _ = alpha_ratios(raw)
    if clear < RAW_CLEAR_MIN_RATIO:
        raise ArtworkError("el crudo tiene %.1f%% transparente; se esperaba >= %.0f%%"
                           % (100 * clear, 100 * RAW_CLEAR_MIN_RATIO))


def validate_foreground(fg: Image.Image, verbose: bool) -> None:
    g = layer_geometry(fg)
    failures = []
    if g["max_radius"] > FG_SAFE_RADIUS_MAX:
        failures.append("radio maximo %.2f > safe zone %.2f" % (g["max_radius"], FG_SAFE_RADIUS_MAX))
    if abs(g["center_offset"][0]) > FG_CENTER_MAX_OFFSET or abs(g["center_offset"][1]) > FG_CENTER_MAX_OFFSET:
        failures.append("centro desviado %.2f, %.2f px" % g["center_offset"])
    if g["clear_ratio"] < FG_CLEAR_MIN_RATIO:
        failures.append("alpha transparente %.1f%% < %.0f%%" % (100 * g["clear_ratio"], 100 * FG_CLEAR_MIN_RATIO))
    if g["opaque_ratio"] < FG_OPAQUE_MIN_RATIO:
        failures.append("alpha opaco %.1f%% < %.0f%%" % (100 * g["opaque_ratio"], 100 * FG_OPAQUE_MIN_RATIO))
    bbox = g["bbox"]
    if bbox[0] < 1 or bbox[1] < 1 or bbox[2] > fg.width - 1 or bbox[3] > fg.height - 1:
        failures.append("el bbox toca el borde del canvas %d" % fg.width)
    if failures:
        raise ArtworkError("geometria del foreground fuera de contrato: " + "; ".join(failures))
    if verbose:
        print("foreground 1024: bbox=%r radio_max=%.2f safe=%.2f centro=(%+.1f,%+.1f) "
              "transparente=%.2f%% opaco=%.2f%%"
              % (bbox, g["max_radius"], FG_SAFE_RADIUS_MAX, g["center_offset"][0], g["center_offset"][1],
                 100 * g["clear_ratio"], 100 * g["opaque_ratio"]))


def validate_composite(layer: Image.Image, verbose: bool) -> None:
    c = composite_metrics(layer)
    min_margin = COMPOSITE_MARGIN_MIN_RATIO * layer.width
    failures = []
    for side, value in zip(("izq", "sup", "der", "inf"), c["margins"]):
        if value < min_margin:
            failures.append("margen %s %d px < %.1f px" % (side, value, min_margin))
    if c["opaque_ratio"] < COMPOSITE_OPAQUE_MIN_RATIO:
        failures.append("opaco %.1f%% < %.0f%%" % (100 * c["opaque_ratio"], 100 * COMPOSITE_OPAQUE_MIN_RATIO))
    if failures:
        raise ArtworkError("compuesto fuera de contrato: " + "; ".join(failures))
    if verbose:
        print("compuesto 1024: bbox_contenido=%r margenes L%d/T%d/R%d/B%d opaco=%.2f%% radio_max=%.1f"
              % (c["bbox"], c["margins"][0], c["margins"][1], c["margins"][2], c["margins"][3],
                 100 * c["opaque_ratio"], c["max_radius"]))


def build_masters(verbose: bool = True) -> dict:
    raw = load_raw()
    if verbose:
        print("crudo: %dx%d %s" % (raw.width, raw.height, raw.mode))
    validate_raw(raw)
    clean_im = clean(raw)
    metrics = content_metrics(clean_im)
    if verbose:
        print("contenido crudo alpha>=%d: bbox=%r (%dx%d) centro=(%.1f,%.1f) radio_max=%.2f"
              % (ALPHA_CLEAN_MIN, metrics["bbox"], metrics["width"], metrics["height"],
                 metrics["center"][0], metrics["center"][1], metrics["max_radius"]))

    fg = place_premultiplied(clean_im, FG_SCALE, metrics["center"], MASTER_SIZE[0])
    validate_foreground(fg, verbose)

    composite_scale = COMPOSITE_HEIGHT_RATIO * MASTER_SIZE[0] / metrics["height"]
    composite_layer = place_premultiplied(clean_im, composite_scale, metrics["center"], MASTER_SIZE[0])
    validate_composite(composite_layer, verbose)

    bg = _load_png(BG_MASTER, MASTER_SIZE, "RGB", "fondo (icon_background_1024.png)")
    composite = Image.alpha_composite(bg.convert("RGBA"), composite_layer).convert("RGB")
    app_512 = composite.resize((512, 512), Image.LANCZOS).convert("RGB")
    mask = rounded_mask(512, ROUNDED_RADIUS_512, ROUNDED_SUPERSAMPLE)
    rounded = app_512.convert("RGBA")
    rounded.putalpha(mask)

    out = {
        BRAND_EXPORT / "icon_foreground_1024.png": fg,
        BRAND_EXPORT / "app_icon_1024.png": composite,
        BRAND_EXPORT / "app_icon_512.png": app_512,
        BRAND_EXPORT / "app_icon_rounded_512.png": rounded,
        BRAND_EXPORT / "icon_mascot_transparent_1024.png": clean_im,
    }
    if verbose:
        for path, _size, mode, role in OUTPUTS:
            im = out[path]
            print("  %-44s %4dx%-4d %-4s  %s" % (path.relative_to(REPO_ROOT), im.width, im.height, mode, role))
    return out


def save(im: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Sin dpi= (evita pHYs), sin metadatos: mismo input -> mismos bytes.
    im.save(path, format="PNG", optimize=False, compress_level=9)


def do_check(masters: dict) -> int:
    failures = []
    for path, im in masters.items():
        rel = path.relative_to(REPO_ROOT)
        if not path.is_file():
            failures.append("%s: falta (correr sin --check para generarlo)" % rel)
            continue
        with Image.open(path) as current:
            current.load()
            if current.size != im.size:
                failures.append("%s: mide %dx%d, se esperaba %dx%d" % ((rel,) + current.size + im.size))
                continue
            if current.mode != im.mode:
                failures.append("%s: modo %s, se esperaba %s" % (rel, current.mode, im.mode))
                continue
            if current.tobytes() != im.tobytes():
                failures.append("%s: los pixeles difieren del crudo/mascara commiteados" % rel)
    if failures:
        print("FALLA: los masters commiteados no coinciden con el crudo del cliente:", file=sys.stderr)
        for f in failures:
            print("  - " + f, file=sys.stderr)
        print("  Regenerar: python tools/icons/build_client_icon_masters.py", file=sys.stderr)
        return 1
    print("OK: %d masters identicos a los commiteados" % len(masters))
    return 0


def do_manifest(masters: dict) -> int:
    for path in masters:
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
        masters = build_masters(verbose="--manifest" not in argv)
    except ArtworkError as err:
        print("FALLA: %s" % err, file=sys.stderr)
        return 1

    if "--check" in argv:
        return do_check(masters)
    if "--manifest" in argv:
        return do_manifest(masters)

    for path, im in masters.items():
        save(im, path)
    print("escritos %d masters" % len(masters))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
