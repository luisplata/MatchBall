#!/usr/bin/env python3
"""Post-proceso Pillow del VFX de congelamiento (change iceball-vfx, pieza ball_state_frozen_01).

Transforma los raw de Layer (fondo negro puro) en las dos texturas que consume
``FreezePlayerMono`` y valida su geometria/alfa:

    compose-master RAW OUT     key sobre negro -> recorte central 2:5 -> 410x1024 a proporcion
                               nativa (2:5 = 0.4): el sprite mide 4.10 x 10.24 mundo a PPU 100,
                               que es el rect de la zona (4.096 x 10.24). Sin pre-estirado ni
                               squash: la textura se ve igual que en el juego.
    compose-shimmer RAW OUT    hoja 4x2 -> 8 celdas 205x512 (mitad exacta del master) con mascara
                               keep-clear (alfa 0 en el centro, chispas solo en bordes/esquinas)
                               -> hoja 820x1024.
    preview IN OUT             vista de juego: recorta/escala a 410x1024 (opcional --bg).
    contact OUT IMG...         tira de contacto de candidatos (para elegir a ojo).
    check MASTER [SHEET]       gates de tamano/alfa (exit 1 con motivo nombrado).
    selftest                   imagenes sinteticas en Temp: el gate pasa y falla donde debe.

Key sobre negro (contrato de diseno): m = max(R,G,B); a = clip((m-6)/249, 0, 1);
RGB = C/a sin premultiplicar (recortado a 255). Un raw con alfa real (fallback
``image.remove_background``) saltea el key y usa su alfa.

Determinismo: Pillow 13.0.0, sin numpy, ``compress_level=9``, ``optimize=False``, sin
iCCP/gAMA/pHYs. Mismo input -> mismos bytes.

Uso:
    python tools/art/iceball_vfx.py compose-master RAW OUT
    python tools/art/iceball_vfx.py compose-shimmer RAW OUT
    python tools/art/iceball_vfx.py preview IN OUT [--bg 0e1420]
    python tools/art/iceball_vfx.py contact OUT IMG [IMG ...]
    python tools/art/iceball_vfx.py check MASTER [SHEET]
    python tools/art/iceball_vfx.py selftest
"""
import math
import os
import sys
import tempfile

from PIL import Image, ImageDraw

DESIGN = (410, 1024)  # diseno a proporcion real (2:5); 1 px = 0.01 mundo en ambos ejes
TEXTURE = (410, 1024)  # textura que se entrega: mismo tamano nativo que el diseno (sin squash)
CELL = (205, 512)  # una celda de la hoja de shimmer (2:5)
SHEET = (820, 1024)  # 4 columnas x 2 filas
COLS, ROWS = 4, 2
DESIGN_ASPECT = DESIGN[0] / DESIGN[1]

KEY_FLOOR = 6
KEY_RANGE = 249

# Gate S8 / check: rectangulo central legible y banda de borde.
CENTRAL = (0.15, 0.15, 0.85, 0.85)
CENTRAL_MAX = 0.20
CENTRAL_MEAN = 0.08
EDGE = 0.06
EDGE_MEAN = 0.35
EDGE_COVER = 0.40
CORNER = 8  # parche de esquina (px) para el alfa de las 4 esquinas
# Keep-clear del shimmer: rect diseno x 22..78 %, y 18..82 %, rampa de 8 % hacia afuera.
KEEP_HX, KEEP_HY, KEEP_FEATHER = 0.28, 0.32, 0.08
# Gate de hoja: no estatica. Se mide sobre el soporte activo (pixeles con alfa > ACTIVE_FLOOR en
# cualquiera de los dos cuadros): una capa de chispas dispersas cubre ~10 % de la celda, asi que
# la media global de |dalfa| de un parpadeo real es ~0.004-0.012; en el soporte activo es
# 0.03-0.10. El gate exige ademas que ningun par consecutivo sea identico (dalfa global > 0).
PAIR_MIN_DIFF = 0.03
PAIR_MIN_COUNT = 5
ACTIVE_FLOOR = 25


# --------------------------------------------------------------------------- utilidades


def save_png(im, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    im.save(path, format="PNG", compress_level=9, optimize=False)


def has_real_alpha(im):
    if im.mode != "RGBA":
        return False
    lo, hi = im.getchannel("A").getextrema()
    return lo < 250 and lo < hi


def crop_central(img, aspect=DESIGN_ASPECT):
    w, h = img.size
    if w / h > aspect:
        cw = int(round(h * aspect))
        x0 = (w - cw) // 2
        box = (x0, 0, x0 + cw, h)
    else:
        ch = int(round(w / aspect))
        y0 = (h - ch) // 2
        box = (0, y0, w, y0 + ch)
    return img.crop(box)


def key_dark(rgb):
    """RGB sobre negro -> (premult_rgb, alpha L). Ver contrato en el docstring."""
    w, h = rgb.size
    data = rgb.tobytes()
    n = w * h
    alpha = bytearray(n)
    prem = bytearray(n * 3)
    for i in range(n):
        j = i * 3
        r = data[j]
        g = data[j + 1]
        b = data[j + 2]
        m = r if r > g else g
        if b > m:
            m = b
        if m <= KEY_FLOOR:
            continue
        av = (m - KEY_FLOOR) / KEY_RANGE
        if av > 1.0:
            av = 1.0
        a8 = int(av * 255.0 + 0.5)
        if a8 <= 0:
            continue
        alpha[i] = a8
        inv = 1.0 / av
        R = int(r * inv + 0.5)
        G = int(g * inv + 0.5)
        B = int(b * inv + 0.5)
        prem[j] = 255 if R > 255 else R
        prem[j + 1] = 255 if G > 255 else G
        prem[j + 2] = 255 if B > 255 else B
    return (
        Image.frombytes("RGB", (w, h), bytes(prem)),
        Image.frombytes("L", (w, h), bytes(alpha)),
    )


def premultiply(rgba):
    rgb = rgba.convert("RGB")
    a = rgba.getchannel("A")
    data = rgb.tobytes()
    ad = a.tobytes()
    out = bytearray(len(data))
    for i in range(len(ad)):
        av = ad[i]
        if av == 0:
            continue
        j = i * 3
        out[j] = (data[j] * av + 127) // 255
        out[j + 1] = (data[j + 1] * av + 127) // 255
        out[j + 2] = (data[j + 2] * av + 127) // 255
    return Image.frombytes("RGB", rgb.size, bytes(out)), a


def unpremultiply(prem, alpha):
    w, h = prem.size
    pd = prem.tobytes()
    ad = alpha.tobytes()
    n = w * h
    out = bytearray(n * 4)
    for i in range(n):
        o = i * 4
        a = ad[i]
        out[o + 3] = a
        if a == 0:
            continue
        j = i * 3
        inv = 255.0 / a
        R = int(pd[j] * inv + 0.5)
        G = int(pd[j + 1] * inv + 0.5)
        B = int(pd[j + 2] * inv + 0.5)
        out[o] = 255 if R > 255 else R
        out[o + 1] = 255 if G > 255 else G
        out[o + 2] = 255 if B > 255 else B
    return Image.frombytes("RGBA", (w, h), bytes(out))


def keep_clear_factor(xn, yn):
    dx = abs(xn - 0.5) - KEEP_HX
    dy = abs(yn - 0.5) - KEEP_HY
    if dx < 0:
        dx = 0.0
    if dy < 0:
        dy = 0.0
    d = math.sqrt(dx * dx + dy * dy)
    t = d / KEEP_FEATHER
    if t <= 0.0:
        return 0.0
    if t >= 1.0:
        return 1.0
    return t * t * (3.0 - 2.0 * t)


def apply_keep_clear(alpha):
    w, h = alpha.size
    ad = alpha.tobytes()
    out = bytearray(len(ad))
    for y in range(h):
        yn = (y + 0.5) / h
        row = y * w
        for x in range(w):
            k = keep_clear_factor((x + 0.5) / w, yn)
            if k > 0.0:
                out[row + x] = int(ad[row + x] * k + 0.5)
    return Image.frombytes("L", (w, h), bytes(out))


# --------------------------------------------------------------------------- compose


def trim_gutters(cell):
    """Recorta el marco blanco de rejilla que algunos modelos dibujan alrededor de cada celda.

    Determinista: se pelan filas/columnas del borde cuya luminancia media >= 128 (una fila de
    gutter es casi blanca; una de contenido es mayormente negra con chispas dispersas). Si el
    recorte dejara la celda casi vacia se devuelve la celda original.
    """
    g = cell.convert("L")
    w, h = g.size
    px = g.load()
    cap_x, cap_y = w // 4, h // 4
    left = 0
    while left < cap_x and sum(px[left, y] for y in range(h)) / h >= 128:
        left += 1
    right = w
    while right > w - cap_x and sum(px[right - 1, y] for y in range(h)) / h >= 128:
        right -= 1
    top = 0
    while top < cap_y and sum(px[x, top] for x in range(w)) / w >= 128:
        top += 1
    bottom = h
    while bottom > h - cap_y and sum(px[x, bottom - 1] for x in range(w)) / w >= 128:
        bottom -= 1
    if right - left < 8 or bottom - top < 8:
        return cell
    return cell.crop((left, top, right, bottom))


def _cut_cell_assets(cell):
    """Celda RGB/RGBA -> (prem 205x512, alpha 205x512) con recorte central 2:5."""
    if has_real_alpha(cell):
        rgba = cell.convert("RGBA")
        prem, alpha = premultiply(rgba)
        p, a = crop_central(prem), crop_central(alpha)
        p = p.resize(CELL, Image.LANCZOS)
        a = a.resize(CELL, Image.LANCZOS)
        return p, a
    rgb = cell.convert("RGB")
    c = crop_central(rgb).resize(CELL, Image.LANCZOS)
    return key_dark(c)


CENTRE_CLAMP = 0.20  # tope de alfa en el rectangulo central legible (R1.2 / S8)
CENTRE_FEATHER = 0.06  # rampa hacia afuera del rectangulo, en fracciones de textura


def clamp_centre_alpha(alpha):
    """Tope suave de alfa en el rectangulo central (x,y 15..85 %): el raw trae chispas
    sueltas ahi adentro; se atenuan a <= 0.20 sin tocarlos de forma dura."""
    w, h = alpha.size
    ad = alpha.tobytes()
    out = bytearray(ad)
    x0, x1 = CENTRAL[0], CENTRAL[2]
    y0, y1 = CENTRAL[1], CENTRAL[3]
    cap_min = int(round(CENTRE_CLAMP * 255.0))
    for y in range(h):
        yn = (y + 0.5) / h
        dy = y0 - yn if yn < y0 else (yn - y1 if yn > y1 else 0.0)
        row = y * w
        for x in range(w):
            xn = (x + 0.5) / w
            dx = x0 - xn if xn < x0 else (xn - x1 if xn > x1 else 0.0)
            d = dx if dx > dy else dy
            if d <= 0.0:
                cap = cap_min
            else:
                t = d / CENTRE_FEATHER
                if t >= 1.0:
                    continue
                cap = cap_min + int(round(t * t * (3.0 - 2.0 * t) * (255 - cap_min)))
            i = row + x
            if ad[i] > cap:
                out[i] = cap
    return Image.frombytes("L", (w, h), bytes(out))


def compose_master(raw_path, out_path):
    """Raw (negro o RGBA) -> RGBA 410x1024 a proporcion nativa: key -> recorte 2:5 -> 410x1024
    -> tope de alfa en el centro. Sin reescalado no uniforme."""
    im = Image.open(raw_path)
    if has_real_alpha(im):
        prem, alpha = premultiply(im.convert("RGBA"))
        p = crop_central(prem).resize(DESIGN, Image.LANCZOS)
        a = crop_central(alpha).resize(DESIGN, Image.LANCZOS)
    else:
        d = crop_central(im.convert("RGB")).resize(DESIGN, Image.LANCZOS)
        p, a = key_dark(d)
    out = unpremultiply(p, a)
    out.putalpha(clamp_centre_alpha(out.getchannel("A")))
    save_png(out, out_path)
    return out_path


def compose_shimmer(raw_path, out_path):
    im = Image.open(raw_path)
    W, H = im.size
    cw, ch = W // COLS, H // ROWS
    sheet = Image.new("RGBA", SHEET, (0, 0, 0, 0))
    for row in range(ROWS):
        for col in range(COLS):
            cell = im.crop((col * cw, row * ch, (col + 1) * cw, (row + 1) * ch))
            cell = trim_gutters(cell)
            p, a = _cut_cell_assets(cell)
            a = apply_keep_clear(a)
            sheet.paste(unpremultiply(p, a), (col * CELL[0], row * CELL[1]))
    save_png(sheet, out_path)
    return out_path


def make_preview(in_path, out_path, bg=None):
    im = Image.open(in_path).convert("RGBA").resize(DESIGN, Image.LANCZOS)
    if bg is not None:
        base = Image.new("RGBA", DESIGN, bg + (255,))
        im = Image.alpha_composite(base, im)
    save_png(im, out_path)
    return out_path


def make_contact(out_path, paths, thumb_w=360, gap=10, bg=(32, 36, 46)):
    thumbs = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        th = int(round(thumb_w * im.size[1] / im.size[0]))
        thumbs.append(im.resize((thumb_w, th), Image.LANCZOS))
    th = max(t.size[1] for t in thumbs)
    W = gap + len(thumbs) * (thumb_w + gap)
    strip = Image.new("RGB", (W, th + 2 * gap), bg)
    for i, t in enumerate(thumbs):
        strip.paste(t, (gap + i * (thumb_w + gap), gap))
    save_png(strip, out_path)
    return out_path


# --------------------------------------------------------------------------- check


def _alpha_stats_master(alpha):
    w, h = alpha.size
    ad = alpha.tobytes()
    lo = 255
    hi = 0
    for v in ad:
        if v < lo:
            lo = v
        if v > hi:
            hi = v
    x0, y0 = int(round(w * CENTRAL[0])), int(round(h * CENTRAL[1]))
    x1, y1 = int(round(w * CENTRAL[2])), int(round(h * CENTRAL[3]))
    cmax = 0
    csum = 0
    cn = 0
    for y in range(y0, y1):
        row = y * w
        for x in range(x0, x1):
            v = ad[row + x]
            csum += v
            if v > cmax:
                cmax = v
            cn += 1
    ew = max(1, int(round(w * EDGE)))
    eh = max(1, int(round(h * EDGE)))
    esum = 0
    ecount = 0
    ehalf = 0
    en = 0
    for y in range(h):
        edge_y = y < eh or y >= h - eh
        row = y * w
        for x in range(w):
            if not edge_y and ew <= x < w - ew:
                continue
            v = ad[row + x]
            esum += v
            en += 1
            if v >= 128:
                ehalf += 1
    corners = []
    for cx, cy in ((0, 0), (w - CORNER, 0), (0, h - CORNER), (w - CORNER, h - CORNER)):
        s = 0
        for y in range(cy, cy + CORNER):
            row = y * w
            for x in range(cx, cx + CORNER):
                s += ad[row + x]
        corners.append(s / (CORNER * CORNER) / 255.0)
    return {
        "min": lo / 255.0,
        "max": hi / 255.0,
        "central_max": cmax / 255.0,
        "central_mean": csum / cn / 255.0,
        "edge_mean": esum / en / 255.0,
        "edge_cover": ehalf / en,
        "corners": corners,
    }


def _alpha_stats_sheet(alpha):
    w, h = alpha.size
    ad = alpha.tobytes()
    cw, ch = CELL
    cells = []
    for row in range(ROWS):
        for col in range(COLS):
            x0, y0 = col * cw, row * ch
            n = cw * ch
            buf = bytearray(n)
            k = 0
            for y in range(y0, y0 + ch):
                row_off = y * w + x0
                buf[k:k + cw] = ad[row_off:row_off + cw]
                k += cw
            cells.append(buf)
    return cells


def check_master(path):
    fails = []
    info = {}
    im = Image.open(path)
    if im.size != TEXTURE:
        fails.append("MASTER-SIZE %s != %s" % (im.size, TEXTURE))
        return fails, info
    if im.mode != "RGBA":
        fails.append("MASTER-MODE %s != RGBA" % im.mode)
        return fails, info
    st = _alpha_stats_master(im.getchannel("A"))
    info = st
    if not (st["min"] == 0.0 and st["max"] >= 0.9):
        fails.append("MASTER-ALPHA-RANGE min=%.3f max=%.3f (need 0 and >=0.9)" % (st["min"], st["max"]))
    if st["central_max"] > CENTRAL_MAX:
        fails.append("MASTER-CENTRE-MAX alpha=%.3f > %.2f" % (st["central_max"], CENTRAL_MAX))
    if st["central_mean"] > CENTRAL_MEAN:
        fails.append("MASTER-CENTRE-MEAN alpha=%.3f > %.2f" % (st["central_mean"], CENTRAL_MEAN))
    if st["edge_mean"] < EDGE_MEAN:
        fails.append("MASTER-EDGE-MEAN alpha=%.3f < %.2f" % (st["edge_mean"], EDGE_MEAN))
    if st["edge_cover"] < EDGE_COVER:
        fails.append("MASTER-EDGE-COVER %.2f < %.2f" % (st["edge_cover"], EDGE_COVER))
    for i, c in enumerate(st["corners"]):
        if c < 0.5:
            fails.append("MASTER-CORNER[%d] alpha=%.2f < 0.50" % (i, c))
    return fails, info


def check_sheet(path):
    fails = []
    info = {}
    im = Image.open(path)
    if im.size != SHEET:
        fails.append("SHEET-SIZE %s != %s" % (im.size, SHEET))
        return fails, info
    if im.mode != "RGBA":
        fails.append("SHEET-MODE %s != RGBA" % im.mode)
        return fails, info
    cw, ch = CELL
    cells = _alpha_stats_sheet(im.getchannel("A"))
    cx0, cx1 = int(round(cw * 0.23)), int(round(cw * 0.77))
    cy0, cy1 = int(round(ch * 0.19)), int(round(ch * 0.81))
    opaque_counts = []
    centre_max = []
    for i, buf in enumerate(cells):
        opaque = 0
        for v in buf:
            if v >= 128:
                opaque += 1
        opaque_counts.append(opaque)
        cm = 0
        for y in range(cy0, cy1):
            row = y * cw
            for x in range(cx0, cx1):
                if buf[row + x] > cm:
                    cm = buf[row + x]
        centre_max.append(cm)
        if opaque < 16:
            fails.append("SHEET-CELL-EMPTY[%d] opaque=%d" % (i, opaque))
        if cm != 0:
            fails.append("SHEET-CELL-CENTRE[%d] max_alpha=%d" % (i, cm))
    n = len(cells)
    diffs = []
    global_diffs = []
    for i in range(n):
        a = cells[i]
        b = cells[(i + 1) % n]
        s = 0
        s_act = 0
        act = 0
        for k in range(len(a)):
            va = a[k]
            vb = b[k]
            d = va - vb
            if d < 0:
                d = -d
            s += d
            if va > ACTIVE_FLOOR or vb > ACTIVE_FLOOR:
                act += 1
                s_act += d
        diffs.append(s_act / act / 255.0 if act else 0.0)
        global_diffs.append(s / len(a) / 255.0)
        if s == 0:
            fails.append("SHEET-STATIC IDENTICAL-PAIR[%d]" % i)
    moving = sum(1 for d in diffs if d >= PAIR_MIN_DIFF)
    info = {"opaque": opaque_counts, "centre_max": centre_max, "diffs": diffs, "global_diffs": global_diffs, "moving_pairs": moving}
    if moving < PAIR_MIN_COUNT:
        fails.append("SHEET-STATIC moving_pairs=%d/%d (active diff min %.3f)" % (moving, n, PAIR_MIN_DIFF))
    return fails, info


# --------------------------------------------------------------------------- selftest


def _synthetic_raw_master(path, opaque_centre=False):
    w, h = 1080, 1920
    im = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(im)
    # marco de escarcha: banda de borde (180 px) + cristales en esquinas
    d.rectangle((0, 0, w - 1, h - 1), outline=(220, 240, 255), width=180)
    for cx, cy in ((0, 0), (w, 0), (0, h), (w, h)):
        d.ellipse((cx - 220, cy - 220, cx + 220, cy + 220), fill=(200, 235, 255))
    for y in range(200, h - 200, 90):
        d.ellipse((140, y, 260, y + 70), fill=(150, 210, 255))
        d.ellipse((w - 260, y + 30, w - 140, y + 100), fill=(150, 210, 255))
    if opaque_centre:
        d.rectangle((w // 2 - 200, h // 2 - 400, w // 2 + 200, h // 2 + 400), fill=(120, 130, 140))
    save_png(im, path)


def _synthetic_raw_sheet(path, static=False):
    # celda 224x524 = gutter blanco 12 px + contenido 200x500 (2:5 exacto)
    cw, ch = 224, 524
    g = 12
    im = Image.new("RGB", (cw * COLS, ch * ROWS), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for row in range(ROWS):
        for col in range(COLS):
            i = row * COLS + col
            ox, oy = col * cw, row * ch
            d.rectangle((ox, oy, ox + cw - 1, oy + ch - 1), fill=(250, 250, 250))
            d.rectangle((ox + g, oy + g, ox + cw - g - 1, oy + ch - g - 1), fill=(0, 0, 0))
            for k in range(16):
                gx = ox + g + (20 if k % 2 == 0 else 180)
                gy = oy + g + 20 + k * (460 // 15)
                r = 9
                phase = 1 if static else (i + k) % 3
                v = (255, 255, 255) if phase != 2 else (0, 0, 0)
                d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=v)
    save_png(im, path)


def selftest():
    tmp = os.path.join("Temp", "iceball-vfx", "selftest")
    os.makedirs(tmp, exist_ok=True)
    results = []

    raw = os.path.join(tmp, "master_good_raw.png")
    _synthetic_raw_master(raw, opaque_centre=False)
    good = os.path.join(tmp, "master_good.png")
    compose_master(raw, good)
    f, _ = check_master(good)
    results.append(("master good -> PASS", f == [], f))

    raw = os.path.join(tmp, "master_bad_raw.png")
    _synthetic_raw_master(raw, opaque_centre=True)
    bad = os.path.join(tmp, "master_bad.png")
    compose_master(raw, bad)
    f, _ = check_master(bad)
    results.append(("master opaque centre -> MASTER-CENTRE-MEAN (el clamp topa el max)", any(x.startswith("MASTER-CENTRE-MEAN") for x in f), f))

    raw = os.path.join(tmp, "sheet_good_raw.png")
    _synthetic_raw_sheet(raw, static=False)
    good = os.path.join(tmp, "sheet_good.png")
    compose_shimmer(raw, good)
    f, _ = check_sheet(good)
    results.append(("sheet good -> PASS", f == [], f))

    raw = os.path.join(tmp, "sheet_static_raw.png")
    _synthetic_raw_sheet(raw, static=True)
    bad = os.path.join(tmp, "sheet_static.png")
    compose_shimmer(raw, bad)
    f, _ = check_sheet(bad)
    results.append(("sheet static -> SHEET-STATIC", any(x.startswith("SHEET-STATIC") for x in f), f))

    wrong = os.path.join(tmp, "wrong_size.png")
    Image.new("RGBA", (100, 100), (0, 0, 0, 0)).save(wrong)
    f, _ = check_master(wrong)
    results.append(("master wrong size -> MASTER-SIZE", any(x.startswith("MASTER-SIZE") for x in f), f))

    ok = True
    for name, passed, fails in results:
        print("[%s] %s%s" % ("OK" if passed else "FAIL", name, (" :: " + "; ".join(fails)) if fails else ""))
        ok = ok and passed
    print("selftest: %s (%d/%d)" % ("PASS" if ok else "FAIL", sum(1 for r in results if r[1]), len(results)))
    return 0 if ok else 1


# --------------------------------------------------------------------------- CLI


def _parse_bg(s):
    s = s.strip().lstrip("#")
    if len(s) != 6:
        raise ValueError("bg debe ser RRGGBB")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "compose-master" and len(argv) == 4:
        compose_master(argv[2], argv[3])
        print("compose-master -> %s" % argv[3])
        return 0
    if cmd == "compose-shimmer" and len(argv) == 4:
        compose_shimmer(argv[2], argv[3])
        print("compose-shimmer -> %s" % argv[3])
        return 0
    if cmd == "preview" and len(argv) >= 4:
        bg = None
        if "--bg" in argv:
            bg = _parse_bg(argv[argv.index("--bg") + 1])
        make_preview(argv[2], argv[3], bg)
        print("preview -> %s" % argv[3])
        return 0
    if cmd == "contact" and len(argv) >= 4:
        make_contact(argv[2], argv[3:])
        print("contact -> %s" % argv[2])
        return 0
    if cmd == "check" and len(argv) in (3, 4):
        fails, info = check_master(argv[2])
        print("MASTER %s" % argv[2])
        print("  %s" % {k: (round(v, 4) if isinstance(v, float) else ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 4))) for k, v in info.items()})
        if len(argv) == 4:
            sfails, sinfo = check_sheet(argv[3])
            fails += sfails
            print("SHEET %s" % argv[3])
            print("  opaque=%s centre_max=%s active_diffs=%s global_diffs=%s moving_pairs=%s" % (sinfo.get("opaque"), sinfo.get("centre_max"), [round(x, 4) for x in sinfo.get("diffs", [])], [round(x, 4) for x in sinfo.get("global_diffs", [])], sinfo.get("moving_pairs")))
        if fails:
            for x in fails:
                print("  FAIL %s" % x)
            print("check: FAIL")
            return 1
        print("check: PASS")
        return 0
    if cmd == "selftest":
        return selftest()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
