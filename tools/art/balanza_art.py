#!/usr/bin/env python3
"""Evidencia P1 del change balanza-art (opciones de look de la balanza, 0 CU).

Trabaja solo con los 4 raws que devuelve Layer (seedream-5.5, batch 4, prompt-only)
y con una captura real del tablero:

    contact OUT RAW_A RAW_B RAW_C RAW_D
        Hoja de contacto 2x2 (tiles 540x960, etiquetas A-D), fondo tinta.
    mockup RAW CAPTURE OUT [--label A] [--width 820] [--bottom 1870]
        Recorta el fondo plum del raw (key por distancia de color contra el borde),
        escala el recorte a proporcion nativa (Lanczos, sin estirar) al ancho del
        hueco real de la balanza en la captura, borra el arte placeholder viejo de
        la captura (columnas blancas, cards grises, varillas, vigas y mastiles) por
        interpolacion local y pega el raw encima. 900x1900 -> 900x1900.
    selftest
        Imagenes sinteticas en Temp: el key deja pasar el sujeto y descarta el fondo,
        el mockup conserva tamano, el contacto es determinista.

Determinismo: Pillow puro (sin numpy), Lanczos, PNG compress_level=9 optimize=False,
sin iCCP/gAMA. Mismo input -> mismos bytes.

Uso:
    python tools/art/balanza_art.py contact OUT RAW_A RAW_B RAW_C RAW_D
    python tools/art/balanza_art.py mockup RAW CAPTURE OUT [--label A] [--width 820] [--bottom 1870]
    python tools/art/balanza_art.py selftest
"""
import hashlib
import math
import os
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

INK = (26, 14, 16)  # #1A0E10
TILE = (540, 960)  # 9:16 a media resolucion del raw 1080x1920
MARGIN = 24
CAPTION = 46
CAPTION_FONT = 30

# Key del fondo plum: distancia euclidiana al color de fondo estimado del borde.
KEY_EDGE = 14  # ancho del marco de borde para estimar el fondo
KEY_T0 = 12.0  # por debajo: fondo puro (alfa 0)
KEY_T1 = 34.0  # por encima: sujeto opaco (alfa 255)
KEY_FLOOR = 56  # alfa minimo para conservar un pixel (descarta ruido de fondo del raw)

# Geometria medida en Docs/art/verify/partida/play-smoke/pve-game.png (900x1900):
# ancho entre el borde exterior de los pans (42..860) = 818 px -> 820.
MOCK_DEFAULT_WIDTH = 820
MOCK_DEFAULT_BOTTOM = 1870

# Arte placeholder viejo de la captura (x0, x1, y0, y1), inclusivo. Medido en pve-game.png.
# Columnas blancas 223..231 / 445..454 / 668..677 con halo oscuro que se desvanece ~25 px a
# cada lado (x 200..256 / 420..476 / 644..700): la banda cubre todo el halo.
ERASE_BANDS_X = (
    (196, 258, 600, 1900),  # columna izquierda + mastil (y hasta H)
    (420, 482, 371, 1900),  # columna central (arranca debajo de la estrella) + mastil
    (644, 706, 600, 1900),  # columna derecha + mastil
)
# Cards grises de los pans (con contorno y sombra inferior). Cada card se reemplaza por una
# interpolacion horizontal entre los pixeles inmediatamente a izquierda y derecha de la card
# (fondo plum liso o borde de splash), con el borde fundido en FEATHER px.
ERASE_CARDS = (
    (32, 193, 1609, 1726),  # card 1 (izq Player)
    (260, 421, 1609, 1726),  # card 2 (der Player)
    (475, 637, 1609, 1726),  # card 3 (izq IA)
    (708, 868, 1609, 1726),  # card 4 (der IA)
)
CARD_FEATHER = 10
# Orbe de la IA que se dibuja delante del pan derecho (centro cx, cy, radio): se restaura
# desde la captura original despues de borrar el pan.
KEEP_ORB = (781, 1625, 68)
PLUM_REF = (57, 28, 59)
# Varillas naranjas (x) y vigas horizontales (y) debajo de las cards.
ERASE_RODS_X = ((102, 124), (329, 352), (544, 567), (777, 800))
ERASE_ROD_Y = (1706, 1790)
ERASE_BEAMS = ((102, 353, 1782, 1796), (546, 790, 1782, 1796))


# --------------------------------------------------------------------------- utilidades


def save_png(im, path):
    d = os.path.dirname(os.path.abspath(path))
    if d:
        os.makedirs(d, exist_ok=True)
    im.save(path, format="PNG", compress_level=9, optimize=False)


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def clamp8(v):
    return 0 if v < 0 else (255 if v > 255 else int(v + 0.5))


def tile_font(size=CAPTION_FONT):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow viejo: fuente bitmap fija
        return ImageFont.load_default()


# --------------------------------------------------------------------------- key del raw


def estimate_bg(im):
    """Color de fondo = mediana por canal del marco de borde (fondo plum con viñeta suave)."""
    px = im.load()
    w, h = im.size
    rs, gs, bs = [], [], []
    e = KEY_EDGE
    edge_px = []
    for x in range(0, w, 3):
        for y in list(range(0, e)) + list(range(h - e, h)):
            edge_px.append((x, y))
    for y in range(e, h - e, 3):
        for x in list(range(0, e)) + list(range(w - e, w)):
            edge_px.append((x, y))
    for x, y in edge_px:
        r, g, b = px[x, y][:3]
        rs.append(r)
        gs.append(g)
        bs.append(b)
    rs.sort()
    gs.sort()
    bs.sort()
    n = len(rs)
    return (rs[n // 2], gs[n // 2], bs[n // 2])


def key_raw(im, t0=KEY_T0, t1=KEY_T1, floor=KEY_FLOOR):
    """Recorta el fondo plano: alfa = rampa por distancia RGB al fondo; RGB intacto.

    Los pixeles con alfa < floor se descartan (ruido de fondo del raw)."""
    rgb = im.convert("RGB")
    bg = estimate_bg(rgb)
    px = rgb.load()
    w, h = rgb.size
    alpha = Image.new("L", (w, h), 0)
    apx = alpha.load()
    br, bgc, bb = bg
    span = t1 - t0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            dr = r - br
            dg = g - bgc
            db = b - bb
            d = math.sqrt(dr * dr + dg * dg + db * db)
            if d <= t0:
                continue
            if d >= t1:
                apx[x, y] = 255
            else:
                a = int(255.0 * (d - t0) / span + 0.5)
                if a >= floor:
                    apx[x, y] = a
    out = rgb.convert("RGBA")
    out.putalpha(alpha)
    return out, bg


def crop_bbox(rgba, thr=128, pad=0):
    """Bounding box de los pixeles con alfa > thr, con padding opcional."""
    a = rgba.getchannel("A")
    w, h = rgba.size
    nz = a.point(lambda v: 255 if v > thr else 0)
    box = nz.getbbox()
    if box is None:
        return (0, 0, w, h)
    x0, y0, x1, y1 = box
    return (max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad), min(h, y1 + pad))


# --------------------------------------------------------------------------- borrado del placeholder viejo


def _set_px(px, x, y, c):
    px[x, y] = (clamp8(c[0]), clamp8(c[1]), clamp8(c[2]))


def erase_band_h(px, w, h, x0, x1, y0, y1):
    """Reemplaza las columnas x0..x1 (filas y0..y1) interpolando horizontalmente."""
    lx = max(0, x0 - 1)
    rx = min(w - 1, x1 + 1)
    for y in range(max(0, y0), min(h, y1 + 1)):
        lc = px[lx, y]
        rc = px[rx, y]
        span = rx - lx
        diff = math.sqrt(sum((lc[i] - rc[i]) ** 2 for i in range(3)))
        if diff > 70:
            # bordes de colores muy distintos (bordes de splash): no gradear, usar el mas plum
            dl = sum((lc[i] - PLUM_REF[i]) ** 2 for i in range(3))
            dr = sum((rc[i] - PLUM_REF[i]) ** 2 for i in range(3))
            fill = lc if dl <= dr else rc
            for x in range(x0, x1 + 1):
                _set_px(px, x, y, fill)
            continue
        for x in range(x0, x1 + 1):
            t = (x - lx) / span
            _set_px(px, x, y, (lc[0] + (rc[0] - lc[0]) * t, lc[1] + (rc[1] - lc[1]) * t, lc[2] + (rc[2] - lc[2]) * t))


def erase_band_v(px, w, h, x0, x1, y0, y1):
    """Reemplaza las filas y0..y1 (columnas x0..x1) interpolando verticalmente."""
    ty = max(0, y0 - 1)
    by = min(h - 1, y1 + 1)
    for x in range(max(0, x0), min(w, x1 + 1)):
        tc = px[x, ty]
        bc = px[x, by]
        span = by - ty
        for y in range(y0, y1 + 1):
            t = (y - ty) / span
            _set_px(px, x, y, (tc[0] + (bc[0] - tc[0]) * t, tc[1] + (bc[1] - tc[1]) * t, tc[2] + (bc[2] - tc[2]) * t))


def blend_rect(px, x0, y0, x1, y1, fill_fn, feather=10):
    """Pinta el rectangulo con fill_fn(x, y) y funde el borde en ``feather`` px."""
    for y in range(y0, y1 + 1):
        dy = min(y - y0, y1 - y)
        for x in range(x0, x1 + 1):
            d = min(min(x - x0, x1 - x), dy)
            a = 1.0 if d >= feather else (d + 1) / (feather + 1)
            new = fill_fn(x, y)
            if a >= 1.0:
                px[x, y] = (clamp8(new[0]), clamp8(new[1]), clamp8(new[2]))
            else:
                old = px[x, y]
                px[x, y] = (
                    clamp8(old[0] + (new[0] - old[0]) * a),
                    clamp8(old[1] + (new[1] - old[1]) * a),
                    clamp8(old[2] + (new[2] - old[2]) * a),
                )


def paste_disc(dst, src, cx, cy, radius, feather=6):
    """Copia un disco de la imagen original (restaura elementos de juego que tapan el arte viejo)."""
    dpx = dst.load()
    spx = src.load()
    w, h = dst.size
    inner = radius - feather
    for y in range(max(0, cy - radius), min(h, cy + radius + 1)):
        for x in range(max(0, cx - radius), min(w, cx + radius + 1)):
            r = math.sqrt((x - cx) * (x - cx) + (y - cy) * (y - cy))
            if r > radius:
                continue
            if r <= inner:
                dpx[x, y] = spx[x, y]
            else:
                a = (radius - r) / feather
                old = dpx[x, y]
                new = spx[x, y]
                dpx[x, y] = (
                    clamp8(old[0] + (new[0] - old[0]) * a),
                    clamp8(old[1] + (new[1] - old[1]) * a),
                    clamp8(old[2] + (new[2] - old[2]) * a),
                )


def erase_old_balance(im):
    """Borra el arte placeholder de la balanza (columnas, cards, varillas, vigas, mastiles)."""
    orig = im.convert("RGB")
    out = orig.copy()
    px = out.load()
    w, h = out.size
    # Orden: cards primero (cada una con una interpolacion horizontal entre sus bordes
    # exteriores, que ya son fondo limpio), despues varillas, vigas y columnas (la
    # interpolacion de bandas lee bordes ya limpios de las cards).
    for (x0, x1, y0, y1) in ERASE_CARDS:
        def card_fill(x, y, x0=x0, x1=x1):
            lc = px[x0 - 1, y]
            rc = px[x1 + 1, y]
            t = (x - (x0 - 1)) / (x1 + 1 - (x0 - 1))
            return (lc[0] + (rc[0] - lc[0]) * t, lc[1] + (rc[1] - lc[1]) * t, lc[2] + (rc[2] - lc[2]) * t)

        blend_rect(px, x0, y0, x1, y1, card_fill, CARD_FEATHER)
    for (x0, x1) in ERASE_RODS_X:
        erase_band_h(px, w, h, x0, x1, ERASE_ROD_Y[0], ERASE_ROD_Y[1])
    for (x0, x1, y0, y1) in ERASE_BEAMS:
        erase_band_v(px, w, h, x0, x1, y0, y1)
    for (x0, x1, y0, y1) in ERASE_BANDS_X:
        erase_band_h(px, w, h, x0, x1, y0, y1)
    paste_disc(out, orig, KEEP_ORB[0], KEEP_ORB[1], KEEP_ORB[2])
    return out


# --------------------------------------------------------------------------- comandos


def make_contact(out, raws):
    tiles_x, tiles_y = 2, (len(raws) + 1) // 2
    tw, th = TILE
    W = MARGIN + tiles_x * (tw + MARGIN)
    H = MARGIN + tiles_y * (th + CAPTION + MARGIN)
    sheet = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(sheet)
    font = tile_font()
    for i, path in enumerate(raws):
        im = Image.open(path)
        im.load()
        tile = im.convert("RGB").resize(TILE, Image.LANCZOS)
        col = i % tiles_x
        row = i // tiles_x
        x = MARGIN + col * (tw + MARGIN)
        y = MARGIN + row * (th + CAPTION + MARGIN)
        sheet.paste(tile, (x, y))
        label = chr(ord("A") + i)
        draw.text((x + 4, y + th + 8), label, fill=(255, 255, 255), font=font)
        draw.text((x + 48, y + th + 16), os.path.basename(path), fill=(156, 143, 163), font=tile_font(18))
    save_png(sheet, out)
    return sheet.size


def make_mockup(raw_path, capture_path, out, label=None, width=MOCK_DEFAULT_WIDTH, bottom=MOCK_DEFAULT_BOTTOM):
    raw = Image.open(raw_path)
    raw.load()
    keyed, bg = key_raw(raw)
    box = crop_bbox(keyed, thr=128, pad=8)
    cut = keyed.crop(box)
    cw, ch = cut.size
    new_w = int(width)
    new_h = int(round(ch * (new_w / cw)))  # escala uniforme (Lanczos)
    cut = cut.resize((new_w, new_h), Image.LANCZOS)

    cap = Image.open(capture_path)
    cap.load()
    base = erase_old_balance(cap)
    W, H = base.size
    x0 = (W - new_w) // 2
    y0 = bottom - new_h
    if y0 < 0:
        y0 = 0
    base.paste(cut, (x0, y0), cut)
    if label:
        draw = ImageDraw.Draw(base)
        font = tile_font(28)
        draw.rounded_rectangle((12, 12, 62, 54), radius=10, fill=INK, outline=(255, 255, 255), width=2)
        draw.text((26, 16), label, fill=(255, 255, 255), font=font)
    save_png(base, out)
    return {"bg": bg, "bbox": box, "cut": (cw, ch), "scaled": (new_w, new_h), "at": (x0, y0)}


def _selftest():
    tmp = tempfile.mkdtemp(prefix="balanza_selftest_")
    # raw sintetico: fondo plum plano con un "sujeto" oscuro + borde neon
    bg = (60, 33, 54)
    raw = Image.new("RGB", (108, 192), bg)
    px = raw.load()
    for y in range(40, 152):
        for x in range(20, 88):
            px[x, y] = (22, 16, 24) if not (x < 26 or y < 46) else (240, 40, 150)
    keyed, est_bg = key_raw(raw)
    assert all(abs(est_bg[i] - bg[i]) <= 2 for i in range(3)), est_bg
    a = keyed.getchannel("A")
    assert a.getpixel((2, 2)) == 0, "el fondo debe quedar transparente"
    assert a.getpixel((60, 100)) == 255, "el sujeto debe quedar opaco"
    assert a.getpixel((21, 50)) >= 240, "el borde neon debe quedar casi opaco"
    box = crop_bbox(keyed)
    assert box == (20, 40, 88, 152), box

    # contacto determinista (4 tiles)
    raws = []
    for i in range(4):
        p = os.path.join(tmp, "raw_%d.png" % i)
        save_png(raw, p)
        raws.append(p)
    c1 = os.path.join(tmp, "c1.png")
    c2 = os.path.join(tmp, "c2.png")
    size = make_contact(c1, raws)
    make_contact(c2, raws)
    assert size == (MARGIN + 2 * (TILE[0] + MARGIN), MARGIN + 2 * (TILE[1] + CAPTION + MARGIN)), size
    assert sha256_file(c1) == sha256_file(c2), "contact no determinista"

    # mockup: captura sintetica 900x1900, conserva tamano y determinismo
    cap = Image.new("RGB", (900, 1900), (57, 28, 59))
    cp = os.path.join(tmp, "cap.png")
    save_png(cap, cp)
    m1 = os.path.join(tmp, "m1.png")
    m2 = os.path.join(tmp, "m2.png")
    info = make_mockup(raws[0], cp, m1, label="A", width=200, bottom=1800)
    make_mockup(raws[0], cp, m2, label="A", width=200, bottom=1800)
    out = Image.open(m1)
    assert out.size == (900, 1900), out.size
    assert sha256_file(m1) == sha256_file(m2), "mockup no determinista"
    # el sujeto escalado queda dentro del lienzo y pintado
    x0, y0 = info["at"]
    w, h = info["scaled"]
    assert 0 <= x0 and y0 >= 0 and x0 + w <= 900 and y0 + h <= 1900, info
    assert out.getpixel((x0 + w // 2, y0 + h // 2))[0] < 60, "sujeto no pegado"
    assert out.getpixel((5, 5)) == (57, 28, 59), "fondo de captura alterado"
    print("selftest PASS 5/5")
    print("  key bg estimado:", est_bg, "bbox:", box)
    print("  contact:", size, sha256_file(c1)[:16])
    print("  mockup:", info, sha256_file(m1)[:16])


def _main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "contact":
        out = argv[2]
        raws = argv[3:]
        if len(raws) != 4:
            print("contact necesita exactamente 4 raws")
            return 2
        size = make_contact(out, raws)
        print("contact", out, size, sha256_file(out))
        return 0
    if cmd == "mockup":
        args = argv[2:]
        pos = []
        opts = {"--label": None, "--width": str(MOCK_DEFAULT_WIDTH), "--bottom": str(MOCK_DEFAULT_BOTTOM)}
        i = 0
        while i < len(args):
            if args[i] in opts:
                opts[args[i]] = args[i + 1]
                i += 2
            else:
                pos.append(args[i])
                i += 1
        raw, cap, out = pos
        info = make_mockup(
            raw,
            cap,
            out,
            label=opts["--label"],
            width=int(opts["--width"]),
            bottom=int(opts["--bottom"]),
        )
        print("mockup", out, info, sha256_file(out))
        return 0
    if cmd == "selftest":
        _selftest()
        return 0
    print("comando desconocido:", cmd)
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
