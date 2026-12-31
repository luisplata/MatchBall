#!/usr/bin/env python3
"""Piezas P2 del change balanza-art (look v72 A, piezas cartoon planas). 0 CU: solo Pillow.

Los raws salen de Layer (seedream-5.5, transparency:true, referencia de estilo raw_A
de v72). Este script los recorta/escala de forma UNIFORME (nunca estira el arte) y
produce los archivos que P3 cablea en Game.unity:

    pan RAW OUT
        Recorta el cuenco (bbox alfa), lo encaja uniforme con margen <=4 px en el
        lienzo 223x109, centrado (bbox opaco a <=1 px del centro). RGBA8.
    column RAW OUT
        Recorta la columna (bbox alfa). Si a 1024 de alto el ancho opaco supera 62 px
        recorta la banda central del vastago (crop, no estira); resize uniforme a
        alto 1024 y centrada en un lienzo 64x1024 transparente.
    divider OUT
        Redraw Pillow 0 CU del divisor central del tablero (change balanza-divisor):
        balance_divider_01.png 64x1408 RGBA, mismo perfil horizontal y paleta que
        balance_column_01 (contorno ink, cuerpo #393645, teal #30D4E3 a la izquierda,
        brillo #6D6E7D, sombra #2B2330), extremos redondeados, SIN pie naranja/magenta.
        En escena: localScale uniforme 14.82/14.08 = 1.052557 -> 0.6736 x 14.82 u.
    beam RAW OUT
        Recorta la tira (bbox alfa), elige una ventana 4:1 deslizandola para minimizar
        el salto del borde, resize uniforme a 512x128 y, si el borde izquierdo/derecho
        no coincide, hace seam-fix determinista (crossfade de K px a cada lado con la
        columna media). Imprime la metrica del borde antes/despues.
    mast RAW OUT
        Tira del mastil: 768x64 (U = a lo largo del LineRenderer, V = ancho 0.25 u;
        escalado 1:1 con 0.25:3 = 1:12). Ventana 12:1 anclada al pie (derecha); si
        falta largo a la izquierda extiende el vastago repitiendo su columna de
        corte (no estira). Resize uniforme a 768x64; pie (splash) en U=1.
    rod MAST OUT
        Varilla 9x134 tomada del vastago de la tira del mastil: ventana vertical
        134:9 rotada 90 grados y resize uniforme a 9x134.
    proof OUTDIR PAN COLUMN BEAM MAST ROD [CAPTURE]
        proof_pieces.png (cada pieza a tamano nativo + zoom + tira de viga repetida
        al largo real de la viga + mastil a escala de juego), mockup_p2_rest.png
        (captura real 900x1900 con las piezas armadas a escala de juego),
        mockup_p2_assembled.png (unidad completa a escala de juego sobre plum, con
        el pie del mastil visible).
    check OUTDIR
        Re-mide los archivos entregados (tamanos, alfa, centro del pan, seam de la
        viga, pie del mastil) y escribe/verifica hashes. Sale con codigo 1 si algo falla.
    selftest
        Imagenes sinteticas: pan centrado, columna 64x1024, seam-fix de viga
        determinista, mastil con pie en U=1, varilla 9x134, proof 900x1900. PASS.

Determinismo: Pillow puro (sin numpy), Lanczos, PNG RGBA8 compress_level=9
optimize=False, sin iCCP/gAMA. Mismo input -> mismos bytes.

Sobre la orientacion de las tiras (LineRenderer, Unity 6000.3): la U de la textura
corre A LO LARGO de la linea y la V a lo ancho (ver docs de LineRenderer.textureMode
y el asset viejo LineaBalanza.png 305x10 usado sobre una viga horizontal de ~2.4 u
por 0.08 u). Por eso la viga es 512x128 (U x V, 4:1 = largo 0.88 u : ancho 0.22 u) y el
mastil es 768x64 (U x V, 12:1 = largo 3 u : ancho 0.25 u), con el pie en U=1.
El design #5108 anotaba el mastil como "64x768"; se transpuso a 768x64 para que
Stretch mapee 1:1 sin distorsion (misma cuenta 1:12 que el design, eje correcto).

Uso:
    python tools/art/balanza_pieces.py pan RAW OUT
    python tools/art/balanza_pieces.py column RAW OUT
    python tools/art/balanza_pieces.py column-redraw OUT
    python tools/art/balanza_pieces.py divider OUT
    python tools/art/balanza_pieces.py beam RAW OUT
    python tools/art/balanza_pieces.py mast RAW OUT
    python tools/art/balanza_pieces.py rod MAST OUT
    python tools/art/balanza_pieces.py proof OUTDIR PAN COLUMN BEAM MAST ROD [CAPTURE]
    python tools/art/balanza_pieces.py check OUTDIR
    python tools/art/balanza_pieces.py selftest
"""
import hashlib
import json
import math
import os
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

import balanza_art as BA  # key de plum, erase_old_balance, tile_font, save_png

# ----------------------------------------------------------------------------- piezas
PAN_SIZE = (223, 109)  # balanza 3.png (in-place, GUID 9121157b...)
PAN_MARGIN = 4
COLUMN_SIZE = (64, 1024)  # balance_column_01.png (1:16)
COLUMN_MAX_W = 62  # ancho opaco maximo a 1024 de alto (0.62 u x 1.0713 = 0.66 u)
COLUMN_MIN_W = 36
DIVIDER_SIZE = (64, 1408)  # balance_divider_01.png (1:22, 0.64 x 14.08 u @ PPU100)
DIVIDER_MAX_W = 62  # mismo perfil horizontal que la columna (60 px opacos)
DIVIDER_MIN_W = 56
BEAM_SIZE = (512, 128)  # balance_beam_strip.png (U x V, 4:1); 1 tile = 0.88 u x 0.22 u
BEAM_ASPECT = 4
SEAM_TOL = 10.0  # diff media premultiplicada RGBA entre col 0 y col W-1 (0..255)
SEAM_K = 14  # px de crossfade por lado en el seam-fix
MAST_SIZE = (768, 64)  # balance_mast_strip.png (U x V, 12:1); 3 u x 0.25 u, pie en U=1
MAST_ASPECT = 12
ROD_SIZE = (9, 134)  # balanza 2.png (in-place, GUID 9d377ee7...)

# Geometria de juego para los mockups (medida en Docs/art/verify/partida/play-smoke/pve-game.png,
# camara ortografica 95 px/u, centro (450, 950)):
PX_PER_UNIT = 95.0
LEFT_MID = 225.5  # centro de la sub-balanza izquierda (px)
RIGHT_MID = 672.0  # centro de la sub-balanza derecha (px)
PAN_CENTER_DY = -119.0  # centro del pan respecto de la linea de la viga (px)
PAN_SEP = 228.0 / 2  # medio tramo entre panes (px) = 1.2 u
COLUMN_TOP_DY = -1187.0  # tope de la columna respecto de la viga (px)
COLUMN_H_PX = 10.97 * PX_PER_UNIT  # 1042 px
MAST_LENGTH_PX = 3.0 * PX_PER_UNIT  # 285 px
BEAM_W_PX = 0.22 * PX_PER_UNIT  # 20.9 px
MAST_W_PX = 0.25 * PX_PER_UNIT  # 23.75 px
BEAM_TILE_PX = 0.88 * PX_PER_UNIT  # 83.6 px
PLUM = (70, 49, 77)
INK = BA.INK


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


# ----------------------------------------------------------------------------- alfa / recortes


def _key_plum(im):
    """Fondo plum opaco -> alfa por distancia de color al borde (mismo criterio que P1)."""
    rgb = im.convert("RGB")
    bg = BA.estimate_bg(rgb)
    px = rgb.load()
    w, h = rgb.size
    alpha = Image.new("L", (w, h), 0)
    apx = alpha.load()
    br, bgc, bb = bg
    t0, t1, floor = BA.KEY_T0, BA.KEY_T1, BA.KEY_FLOOR
    span = t1 - t0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            d = math.sqrt((r - br) ** 2 + (g - bgc) ** 2 + (b - bb) ** 2)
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
    return out


def cutout(path):
    """Abre un raw y garantiza alfa real (si vino opaco, key de plum)."""
    im = Image.open(path)
    im.load()
    im = im.convert("RGBA")
    a = im.getchannel("A")
    if a.getextrema()[0] == 255:
        im = _key_plum(im)
    return im


def bbox_at(im, thr):
    a = im.getchannel("A")
    nz = a.point(lambda v: 255 if v >= thr else 0)
    return nz.getbbox()


def clean_edges(im, thr=1):
    """Pone en alfa 0 los pixeles con alfa < thr (ruido suelto del generador)."""
    if thr <= 1:
        return im
    a = im.getchannel("A").point(lambda v: 0 if v < thr else v)
    out = im.copy()
    out.putalpha(a)
    return out


def _premul(p):
    a = p[3] / 255.0
    return (p[0] * a, p[1] * a, p[2] * a, p[3] * 1.0)


def col_diff(im, x0, x1, step_y=1):
    """Diferencia media (0..255) entre dos columnas, en RGBA premultiplicado."""
    px = im.load()
    h = im.height
    acc = 0.0
    n = 0
    for y in range(0, h, step_y):
        a = _premul(px[x0, y])
        b = _premul(px[x1, y])
        acc += abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(a[3] - b[3])
        n += 4
    return acc / max(1, n)


def _blend_px(p, q, t):
    """Mezcla premultiplicada de p hacia q (t=0 -> p, t=1 -> q)."""
    ap, aq = p[3] / 255.0, q[3] / 255.0
    a = ap * (1 - t) + aq * t
    if a <= 1e-6:
        return (0, 0, 0, 0)
    r = (p[0] * ap * (1 - t) + q[0] * aq * t) / a
    g = (p[1] * ap * (1 - t) + q[1] * aq * t) / a
    b = (p[2] * ap * (1 - t) + q[2] * aq * t) / a
    return (clamp8(r), clamp8(g), clamp8(b), clamp8(a * 255.0))


def seam_fix(im, k=SEAM_K):
    """Crossfade determinista de k columnas a cada lado hacia la columna media del borde."""
    w, h = im.size
    px = im.load()
    mid = [_blend_px(px[0, y], px[w - 1, y], 0.5) for y in range(h)]
    for i in range(k):
        t = 1.0 - float(i) / k  # 1 en el borde -> 0 a k px
        for y in range(h):
            px[i, y] = _blend_px(px[i, y], mid[y], t)
            px[w - 1 - i, y] = _blend_px(px[w - 1 - i, y], mid[y], t)
    return im


# ----------------------------------------------------------------------------- extractores


def extract_pan(raw, out):
    src = cutout(raw)
    box = bbox_at(src, 16)
    cut = clean_edges(src.crop(box), 1)
    w, h = PAN_SIZE
    m = PAN_MARGIN
    s = min((w - 2 * m) / cut.width, (h - 2 * m) / cut.height)
    nw = max(1, int(round(cut.width * s)))
    nh = max(1, int(round(cut.height * s)))
    cut = cut.resize((nw, nh), Image.LANCZOS)
    # centrar por el bbox opaco (alfa>=128) para que centerX quede en 0 (|dx|<=1)
    bx = bbox_at(cut, 128)
    ox = int(round((w - 1) / 2.0 - (bx[0] + bx[2] - 1) / 2.0))
    oy = int(round((h - 1) / 2.0 - (bx[1] + bx[3] - 1) / 2.0))
    ox = max(0, min(w - nw, ox))
    oy = max(0, min(h - nh, oy))
    canvas = Image.new("RGBA", PAN_SIZE, (0, 0, 0, 0))
    canvas.alpha_composite(cut, (ox, oy))
    save_png(canvas, out)
    fb = bbox_at(canvas, 128)
    cx = (fb[0] + fb[2] - 1) / 2.0
    cy = (fb[1] + fb[3] - 1) / 2.0
    return {
        "src_bbox": box, "src_cut": cut.size, "scaled": (nw, nh), "at": (ox, oy),
        "opaque_bbox": fb, "center_dx": cx - (w - 1) / 2.0, "center_dy": cy - (h - 1) / 2.0,
        "opaque_w": fb[2] - fb[0], "opaque_h": fb[3] - fb[1],
    }


def extract_column(raw, out):
    src = cutout(raw)
    box = bbox_at(src, 16)
    cut = clean_edges(src.crop(box), 1)
    bw, bh = cut.size
    cw, ch = COLUMN_SIZE
    scaled_w = bw * ch / float(bh)
    band = False
    if scaled_w > COLUMN_MAX_W:
        band_w = int(round(COLUMN_MAX_W * bh / float(ch)))
        # la banda se alinea al borde izquierdo del vastago (a media altura) para conservar
        # el contorno oscuro y la franja teal; el corte cae dentro del cuerpo oscuro.
        mid_row = bh // 2
        row = [x for x in range(bw) if cut.getpixel((x, mid_row))[3] >= 16]
        left = row[0] if row else 0
        x0 = max(0, min(bw - band_w, left - 1))
        cut = cut.crop((x0, 0, x0 + band_w, bh))
        bw, bh = cut.size
        band = True
    nw = max(1, int(round(bw * ch / float(bh))))
    if nw > cw:
        nw = cw
    nh = ch
    cut = cut.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", COLUMN_SIZE, (0, 0, 0, 0))
    ox = (cw - nw) // 2
    canvas.alpha_composite(cut, (ox, 0))
    save_png(canvas, out)
    fb = bbox_at(canvas, 128)
    cx = (fb[0] + fb[2] - 1) / 2.0
    return {
        "src_bbox": box, "src_aspect": round(box_w(box) / float(box_h(box)), 3),
        "band_cropped": band, "scaled": (nw, nh), "at": (ox, 0),
        "opaque_bbox": fb, "opaque_w": fb[2] - fb[0], "opaque_h": fb[3] - fb[1],
        "center_dx": cx - (cw - 1) / 2.0,
    }


COLUMN_PALETTE = {
    "ink": (26, 10, 20, 255),        # contorno (raw_A #1A0A14)
    "body": (57, 54, 69, 255),       # cuerpo (raw_A mastil #393645)
    "teal": (48, 212, 227, 255),     # franja teal (raw_A rim #30D4E3)
    "highlight": (109, 110, 125, 255),  # brillo (raw_A #6D6E7D)
    "shade": (43, 35, 48, 255),      # sombra derecha (raw_A #2B2330)
    "magenta": (245, 21, 111, 255),  # glow inferior (raw_A #F5156F)
    "orange": (255, 130, 31, 255),   # nucleo (raw_A #FF821F)
}


def redraw_column(out):
    """Columna 64x1024 dibujada en Pillow (0 CU) con la paleta exacta de raw_A.

    Fallback documentado: los batches M2-B/M2-Br de Layer salieron 1:6.7 y 1:7.2 (no
    1:16); recortar la banda central a 62 px de ancho se comia el contorno derecho y
    dejaba la columna medio gris. Este redraw vectorial plano (contorno grueso,
    2-3 tonos planos, franja teal fina, brillo, sombra, pie magenta/naranja) es
    determinista y se ve como el resto del set. Se dibuja a 4x y se baja con Lanczos.
    """
    ss = 4
    w, h = COLUMN_SIZE[0] * ss, COLUMN_SIZE[1] * ss
    pal = COLUMN_PALETTE
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lx, rx = 2 * ss, w - 2 * ss - 1  # 60 px opacos de 64
    d.rounded_rectangle((lx, 0, rx, h - 1), radius=14 * ss, fill=pal["ink"])
    # capa interior (recortada por la mascara redondeada interior)
    inner = Image.new("L", (w, h), 0)
    di = ImageDraw.Draw(inner)
    di.rounded_rectangle((lx + 4 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), radius=10 * ss, fill=255)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.rectangle((lx + 4 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), fill=pal["body"])
    dl.rectangle((lx + 4 * ss, 4 * ss, lx + 10 * ss, h - 1 - 4 * ss), fill=pal["teal"])
    dl.rectangle((lx + 10 * ss, 4 * ss, lx + 14 * ss, h - 1 - 4 * ss), fill=pal["highlight"])
    dl.rectangle((rx - 13 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), fill=pal["shade"])
    # pie: banda magenta + nucleo naranja (como el pie del mastil de raw_A)
    dl.rounded_rectangle((lx + 4 * ss, h - 46 * ss, rx - 4 * ss, h - 1 - 4 * ss), radius=12 * ss, fill=pal["magenta"])
    cx = (lx + rx) // 2
    dl.rounded_rectangle((cx - 16 * ss, h - 34 * ss, cx + 16 * ss, h - 1 - 5 * ss), radius=9 * ss, fill=pal["orange"])
    from PIL import ImageChops
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), inner))
    img.alpha_composite(layer)
    out_im = img.resize(COLUMN_SIZE, Image.LANCZOS)
    save_png(out_im, out)
    fb = bbox_at(out_im, 128)
    cx = (fb[0] + fb[2] - 1) / 2.0
    return {"mode": "pillow-redraw", "opaque_bbox": fb, "opaque_w": fb[2] - fb[0],
            "opaque_h": fb[3] - fb[1], "center_dx": cx - (COLUMN_SIZE[0] - 1) / 2.0}


def _warm_px(p):
    """Pixel calido-naranja/magenta (mismo criterio que el pie del mastil en extract_rod)."""
    r, g, b, a = p
    return a >= 128 and r >= 170 and r - g >= 55 and b <= 205


def _teal_px(p):
    r, g, b, a = p
    return a >= 128 and g >= 150 and b >= 180 and r <= 120


def divider_stats(im):
    """Metricas del divisor: tamano, bbox opaco, teal, cuerpo oscuro y ausencia de pie."""
    im = im.convert("RGBA")
    fb = bbox_at(im, 128)
    px = im.load()
    w, h = im.size
    mid = h // 2
    teal = sum(1 for x in range(w) if _teal_px(px[x, mid]))
    warm = 0
    dark = 0
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if _warm_px(p):
                warm += 1
            if p[3] >= 128 and abs(p[0] - 57) <= 14 and abs(p[1] - 54) <= 14 and abs(p[2] - 69) <= 14:
                dark += 1
    return {
        "size": list(im.size), "opaque_bbox": fb,
        "opaque_w": fb[2] - fb[0], "opaque_h": fb[3] - fb[1],
        "teal_px_mid_row": teal, "warm_px": warm, "body_px": dark,
        "center_dx": (fb[0] + fb[2] - 1) / 2.0 - (w - 1) / 2.0,
    }


def redraw_divider(out):
    """Divisor central 64x1408 dibujado en Pillow (0 CU) con la paleta exacta de raw_A.

    Change balanza-divisor: mismo perfil horizontal que redraw_column (contorno ink de
    4 px, teal 6 px a la izquierda, brillo 4 px, cuerpo #393645, sombra 3 px a la
    derecha, contorno ink de 4 px), extremos redondeados (radio ink 14 px / interior
    10 px) y SIN pie magenta/naranja (el divisor no es una columna). Se dibuja a 4x y
    se baja con Lanczos. Determinista.
    """
    ss = 4
    w, h = DIVIDER_SIZE[0] * ss, DIVIDER_SIZE[1] * ss
    pal = COLUMN_PALETTE
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    lx, rx = 2 * ss, w - 2 * ss - 1  # 60 px opacos de 64
    d.rounded_rectangle((lx, 0, rx, h - 1), radius=14 * ss, fill=pal["ink"])
    inner = Image.new("L", (w, h), 0)
    di = ImageDraw.Draw(inner)
    di.rounded_rectangle((lx + 4 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), radius=10 * ss, fill=255)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    dl.rectangle((lx + 4 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), fill=pal["body"])
    dl.rectangle((lx + 4 * ss, 4 * ss, lx + 10 * ss, h - 1 - 4 * ss), fill=pal["teal"])
    dl.rectangle((lx + 10 * ss, 4 * ss, lx + 14 * ss, h - 1 - 4 * ss), fill=pal["highlight"])
    dl.rectangle((rx - 13 * ss, 4 * ss, rx - 4 * ss, h - 1 - 4 * ss), fill=pal["shade"])
    from PIL import ImageChops
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), inner))
    img.alpha_composite(layer)
    out_im = img.resize(DIVIDER_SIZE, Image.LANCZOS)
    save_png(out_im, out)
    st = divider_stats(out_im)
    st["mode"] = "pillow-redraw"
    return st


def box_w(b):
    return b[2] - b[0]


def box_h(b):
    return b[3] - b[1]


def extract_beam(raw, out):
    src = cutout(raw)
    box = bbox_at(src, 8)
    cut = clean_edges(src.crop(box), 1)
    cw, ch = cut.size
    win_w = int(round(BEAM_ASPECT * ch))
    if cw > win_w:
        best = None
        step = max(1, (cw - win_w) // 96)
        sy = max(1, ch // 96)
        for x0 in range(0, cw - win_w + 1, step):
            d = col_diff(cut, x0, x0 + win_w - 1, sy)
            if best is None or d < best[0]:
                best = (d, x0)
        x0 = best[1]
        cut = cut.crop((x0, 0, x0 + win_w, ch))
        window = (x0, win_w)
    elif cw < win_w:
        pad = win_w - cw
        canvas = Image.new("RGBA", (win_w, ch), (0, 0, 0, 0))
        canvas.alpha_composite(cut, (pad // 2, 0))
        cut = canvas
        window = (0, win_w)
    else:
        window = (0, win_w)
    cut = cut.resize(BEAM_SIZE, Image.LANCZOS)
    before = col_diff(cut, 0, cut.width - 1)
    fixed = False
    if before > SEAM_TOL:
        seam_fix(cut, SEAM_K)
        fixed = True
    after = col_diff(cut, 0, cut.width - 1)
    save_png(cut, out)
    a = cut.getchannel("A")
    return {
        "src_bbox": box, "window": window, "fixed": fixed,
        "seam_mean_before": round(before, 3), "seam_mean_after": round(after, 3),
        "alpha_extrema": a.getextrema(),
    }


def extract_mast(raw, out):
    src = cutout(raw)
    box = bbox_at(src, 8)
    cut = clean_edges(src.crop(box), 1)
    cw, ch = cut.size
    win_w = int(round(MAST_ASPECT * ch))
    extended = 0
    if cw > win_w:
        x0 = cw - win_w  # ancla al pie (borde derecho)
        cut = cut.crop((x0, 0, cw, ch))
        window = (x0, win_w)
    elif cw < win_w:
        pad = win_w - cw
        canvas = Image.new("RGBA", (win_w, ch), (0, 0, 0, 0))
        canvas.alpha_composite(cut, (pad, 0))
        # extiende el vastago a la izquierda repitiendo su columna de corte (no estira)
        col0 = cut.crop((0, 0, 1, ch))
        for x in range(pad):
            canvas.paste(col0, (x, 0))
        cut = canvas
        extended = pad
        window = (0, win_w)
    else:
        window = (0, win_w)
    cut = cut.resize(MAST_SIZE, Image.LANCZOS)
    save_png(cut, out)
    a = cut.getchannel("A")
    w, h = cut.size
    # cobertura del vastago en U=0 y del pie en la cola de U (ultimo 5% del largo)
    apx = a.load()
    tail = max(1, w // 20)
    cov0 = sum(1 for y in range(h) if apx[0, y] >= 128) / float(h)
    cov_tail = sum(sum(1 for y in range(h) if apx[x, y] >= 128) for x in range(w - tail, w)) / float(h * tail)
    return {
        "src_bbox": box, "window": window, "left_extended_px": extended,
        "u0_coverage": round(cov0, 3), "foot_tail_coverage": round(cov_tail, 3),
        "alpha_extrema": a.getextrema(),
    }


def _rotate_cw(im):
    return im.transpose(Image.Transpose.ROTATE_270)  # 90 grados horario


def _rotate_ccw(im):
    return im.transpose(Image.Transpose.ROTATE_90)


def extract_rod(mast_path, out):
    """Varilla 9x134 desde el vastago de la tira del mastil (768x64, pie a la derecha)."""
    strip = Image.open(mast_path)
    strip.load()
    strip = strip.convert("RGBA")
    w, h = strip.size
    px = strip.load()
    # zona del vastago: desde U=0 hasta donde empieza el pie (primer pixel calido:
    # magenta/naranja del splash). El vastago es oscuro + teal/gris.
    foot_u = w
    for x in range(w):
        for y in range(h):
            r, g, b, a = px[x, y]
            if a >= 128 and r >= 170 and r - g >= 55 and b <= 205:
                foot_u = x
                break
        if foot_u < w:
            break
    avail_u = max(1, foot_u - 2)
    rows = []
    for y in range(h):
        if any(px[x, y][3] >= 128 for x in range(0, avail_u, 2)):
            rows.append(y)
    if not rows:
        raise SystemExit("rod: el vastago del mastil no tiene pixeles opacos")
    v0, v1 = rows[0], rows[-1]
    th = v1 - v0 + 1
    # ventana V alrededor del eje del vastago, limitada por el largo disponible del vastago
    max_win = int(avail_u * ROD_SIZE[0] / float(ROD_SIZE[1]))
    hwin = max(9, min(th + 2, max_win, h))
    wwin = int(round(hwin * ROD_SIZE[1] / float(ROD_SIZE[0])))
    if wwin > avail_u:
        wwin = avail_u
        hwin = max(9, int(round(wwin * ROD_SIZE[0] / float(ROD_SIZE[1]))))
    if hwin <= th:
        vy0 = max(0, v0 - 1)  # alinea al borde superior (contorno + teal + brillo)
    else:
        vc = (v0 + v1) / 2.0
        vy0 = int(round(vc - hwin / 2.0 + 0.5))
    vy0 = max(0, min(h - hwin, vy0))
    ux0 = 0
    cut = strip.crop((ux0, vy0, ux0 + wwin, vy0 + hwin))
    # horizontal (u largo x v ancho) -> vertical 9 de ancho x 134 de alto (giro, sin estirar)
    cut = _rotate_ccw(cut)  # (hwin ancho, wwin alto)
    nw, nh = ROD_SIZE
    if cut.size != ROD_SIZE:
        cut = cut.resize(ROD_SIZE, Image.LANCZOS)
    save_png(cut, out)
    a = cut.getchannel("A")
    fb = bbox_at(cut, 128)
    return {
        "mast_size": (w, h), "foot_u": foot_u, "shaft_v": (v0, v1),
        "window": (ux0, vy0, wwin, hwin), "mode": "mast-shaft",
        "opaque_bbox": fb, "alpha_extrema": a.getextrema(),
    }


# ----------------------------------------------------------------------------- proof / mockups


def _bg_swatch(w, h, color=PLUM, checker=False):
    im = Image.new("RGBA", (w, h), color + (255,))
    return im


def _place(canvas, im, x, y, scale=1.0, resample=Image.LANCZOS):
    if scale != 1.0:
        im = im.resize((max(1, int(round(im.width * scale))), max(1, int(round(im.height * scale)))), resample)
    canvas.alpha_composite(im, (int(round(x)), int(round(y))))
    return im


def _beam_tiled(beam, length_px, height_px):
    """Tira la viga en modo Tile a lo largo de length_px con altura height_px (uniforme:
    el tile mide 4 x height_px)."""
    tile_w = BEAM_ASPECT * height_px
    # escala uniforme de la textura 512x128 al tamano de tile pedido
    s = tile_w / float(beam.width)
    th = beam.height * s
    tile = beam.resize((max(1, int(round(tile_w))), max(1, int(round(th)))), Image.LANCZOS)
    out = Image.new("RGBA", (int(math.ceil(length_px)), max(tile.height, int(round(height_px)))), (0, 0, 0, 0))
    x = 0
    while x < length_px:
        out.alpha_composite(tile, (x, 0))
        x += tile.width
    return out


def _mast_vertical(mast, width_px, length_px):
    """Mastil vertical para dibujar en pantalla: tira 768x64 (U=largo) rotada 90 CW
    (U=0 arriba = mitad de la viga, U=1 abajo = pie)."""
    v = _rotate_cw(mast)  # 64x768: ancho = V, alto = U
    return v.resize((max(1, int(round(width_px))), max(1, int(round(length_px)))), Image.LANCZOS)


def make_proof(outdir, pan_p, column_p, beam_p, mast_p, rod_p, capture_p=None):
    os.makedirs(outdir, exist_ok=True)
    pan = Image.open(pan_p).convert("RGBA")
    column = Image.open(column_p).convert("RGBA")
    beam = Image.open(beam_p).convert("RGBA")
    mast = Image.open(mast_p).convert("RGBA")
    rod = Image.open(rod_p).convert("RGBA")
    assert pan.size == PAN_SIZE, pan.size
    assert column.size == COLUMN_SIZE, column.size
    assert beam.size == BEAM_SIZE, beam.size
    assert mast.size == MAST_SIZE, mast.size
    assert rod.size == ROD_SIZE, rod.size

    W, H = 1560, 1360
    sheet = Image.new("RGBA", (W, H), INK + (255,))
    d = ImageDraw.Draw(sheet)
    f16 = BA.tile_font(16)
    f18 = BA.tile_font(18)

    def label(x, y, s, small=False):
        d.text((x, y), s, fill=(235, 225, 240), font=(f16 if small else f18))

    # ============================ PAN (izq, fila 1) ================================
    x, y = 20, 16
    label(x, y, "PAN balanza 3.png 223x109 native (1x) | x2 zoom | game scale 0.7 @95px/u = 148x72 px")
    sw = _bg_swatch(243, 129)
    _place(sw, pan, 10, 10)
    sheet.alpha_composite(sw, (x, y + 26))
    sw2 = _bg_swatch(466, 238)
    _place(sw2, pan, 10, 10, 2.0)
    sheet.alpha_composite(sw2, (x + 255, y + 26))
    gp = pan.resize((int(round(223 * 0.7 * 0.95)), int(round(109 * 0.7 * 0.95))), Image.LANCZOS)
    swg = _bg_swatch(gp.width + 20, gp.height + 20)
    _place(swg, gp, 10, 10)
    sheet.alpha_composite(swg, (x + 740, y + 26))
    fb = bbox_at(pan, 128)
    label(x, y + 172, "opaque bbox %s  dx=%.1f dy=%.1f px (centerX 0)" % (str(fb), (fb[0] + fb[2] - 1) / 2 - 111.0, (fb[1] + fb[3] - 1) / 2 - 54.0), small=True)
    label(x, y + 196, "same path/GUID 9121157b..., meta untouched; Square(2) localScale 0.7 -> 1.561 x 0.763 u", small=True)

    # ============================ BEAM (izq, fila 2) ===============================
    bx, by = 20, 270
    label(bx, by, "BEAM balance_beam_strip.png 512x128 native (U=length x V=width, 4:1) | x1.5 zoom (768x192)")
    swb = _bg_swatch(788, 212)
    _place(swb, beam, 10, 10, 1.5)
    sheet.alpha_composite(swb, (bx, by + 26))
    label(bx, by + 248, "BEAM tiled at game scale: 2.4 u (228 px) x 0.22 u (20.9 px); tile 0.88 u = 83.6 px (red ticks = tile seams)", small=True)
    tiled = _beam_tiled(beam, PAN_SEP * 2 / 1.0, BEAM_W_PX)
    swt = _bg_swatch(260, 46)
    _place(swt, tiled, 16, 14)
    for k in range(1, 4):
        tx = 16 + int(round(BEAM_TILE_PX * k))
        if tx < 16 + tiled.width:
            ImageDraw.Draw(swt).line((tx, 6, tx, 38), fill=(255, 60, 60, 255))
    sheet.alpha_composite(swt, (bx, by + 272))
    # x1.67 zoom, 4 tiles
    zoom = 1.67
    tiled_z = _beam_tiled(beam, BEAM_TILE_PX * 4 / zoom, BEAM_W_PX / zoom)
    swt3 = _bg_swatch(tiled_z.width + 20, tiled_z.height + 20)
    _place(swt3, tiled_z, 10, 10)
    sheet.alpha_composite(swt3, (bx + 290, by + 272))
    for k in range(1, 5):
        tx = bx + 290 + 10 + int(round(BEAM_TILE_PX / zoom * k))
        if tx < bx + 290 + swt3.width - 2:
            ImageDraw.Draw(sheet).line((tx, by + 278, tx, by + 272 + swt3.height - 4), fill=(255, 60, 60, 255))
    label(bx + 290, by + 278 + swt3.height, "same x1.67 zoom (4 tiles, seams look continuous)", small=True)

    # ============================ MAST (izq, fila 3) ===============================
    mx, my = 20, 640
    label(mx, my, "MAST balance_mast_strip.png 768x64 native (U=length x V=width, 12:1; foot at U=1) | foot end x1.5 | game scale 3 u x 0.25 u")
    swm = _bg_swatch(788, 84)
    _place(swm, mast, 10, 10)
    sheet.alpha_composite(swm, (mx, my + 26))
    swm2 = _bg_swatch(404, 128)
    _place(swm2, mast.crop((512, 0, 768, 64)), 10, 10, 1.5)
    sheet.alpha_composite(swm2, (mx, my + 122))
    mv = _mast_vertical(mast, MAST_W_PX, MAST_LENGTH_PX)
    swv = _bg_swatch(60, 305)
    _place(swv, mv, 18, 10)
    sheet.alpha_composite(swv, (mx + 430, my + 122))
    label(mx + 430, my + 432, "vertical 285x24 px (as drawn)", small=True)

    # ============================ COLUMN (der, columna) ============================
    cx0, cy0 = 1130, 16
    label(cx0, cy0, "COLUMN balance_column_01.png", small=True)
    label(cx0, cy0 + 20, "64x1024 native (1x) | x2 zoom mid", small=True)
    swc = _bg_swatch(84, 1034)
    _place(swc, column, 10, 5)
    sheet.alpha_composite(swc, (cx0, cy0 + 44))
    seg = column.crop((0, 432, 64, 572)).resize((128, 280), Image.LANCZOS)
    swc2 = _bg_swatch(148, 300)
    _place(swc2, seg, 10, 10)
    sheet.alpha_composite(swc2, (cx0 + 92, cy0 + 44))
    cfb = bbox_at(column, 128)
    label(cx0 + 250, cy0 + 44, "opaque %dx%d" % (cfb[2] - cfb[0], cfb[3] - cfb[1]), small=True)
    label(cx0 + 250, cy0 + 66, "-> 0.643 x 10.97 u", small=True)
    label(cx0 + 250, cy0 + 88, "x1.0713 uniform", small=True)
    label(cx0 + 250, cy0 + 110, "(old: 0.1 x 10.97)", small=True)
    # rod block at (cx0+250, cy0+150)
    rx0, ry0 = cx0 + 250, cy0 + 150
    label(rx0, ry0, "ROD balanza 2.png", small=True)
    label(rx0, ry0 + 20, "9x134 | x3 zoom", small=True)
    swr = _bg_swatch(29, 154)
    _place(swr, rod, 10, 10)
    sheet.alpha_composite(swr, (rx0, ry0 + 44))
    swr2 = _bg_swatch(47, 422)
    _place(swr2, rod, 10, 10, 3.0)
    sheet.alpha_composite(swr2, (rx0 + 44, ry0 + 44))
    label(rx0, ry0 + 200, "opaque 9x134", small=True)
    label(rx0, ry0 + 222, "GUID 9d377ee7", small=True)
    # assembled unit mini at 0.42 scale
    unit = _render_unit(pan, column, beam, mast, rod, bg=PLUM)
    unit_small = unit.resize((int(round(unit.width * 0.42)), int(round(unit.height * 0.42))), Image.LANCZOS)
    label(cx0 + 170, 672, "ASSEMBLED unit 0.42x (95 px/u)", small=True)
    swu = _bg_swatch(unit_small.width + 12, unit_small.height + 12)
    _place(swu, unit_small, 6, 6)
    sheet.alpha_composite(swu, (cx0 + 170, 696))

    # footer
    label(20, 1290, "balanza-art P2 (v72 A) - raw: Layer seedream-5.5 transparency:true, reference raw_A (v72) w0.85; post: Pillow uniform crop/scale (no stretch), 0 CU", small=True)
    label(20, 1312, "pan 223x109 (in place) | rod 9x134 (in place) | column 64x1024 (new) | beam strip 512x128 (new, Repeat) | mast strip 768x64 (new, Clamp)", small=True)
    label(20, 1334, "column drawn in Pillow fallback with raw_A palette (Layer column batches 1:6.7 / 1:7.2 not 1:16); beam tile 0.88 u: _MainTex/_BaseMap scale.x 1.136364; mast Stretch 0.25 x 3 u = 1:12 = native", small=True)

    proof_path = os.path.join(outdir, "proof_pieces.png")
    save_png(sheet.convert("RGB"), proof_path)
    res = {"proof_pieces": proof_path}

    # --- MOCKUP over real capture ---------------------------------------------------
    if capture_p:
        cap = Image.open(capture_p)
        cap.load()
        base = BA.erase_old_balance(cap).convert("RGBA")
        # dibuja las dos sub-balanzas (izq/der) a escala de juego sobre la captura
        for mid in (LEFT_MID, RIGHT_MID):
            _paste_unit_on_capture(base, mid, pan, column, beam, mast, rod)
        d2 = ImageDraw.Draw(base)
        f28 = BA.tile_font(28)
        d2.rounded_rectangle((12, 12, 132, 54), radius=10, fill=INK, outline=(255, 255, 255), width=2)
        d2.text((26, 16), "P2 v72A", fill=(255, 255, 255), font=f28)
        mock_path = os.path.join(outdir, "mockup_p2_rest.png")
        save_png(base.convert("RGB"), mock_path)
        res["mockup_p2_rest"] = mock_path

    # --- MOCKUP assembled full unit ------------------------------------------------
    unit_full = _render_unit(pan, column, beam, mast, rod, bg=PLUM)
    ass_path = os.path.join(outdir, "mockup_p2_assembled.png")
    save_png(unit_full.convert("RGB"), ass_path)
    res["mockup_p2_assembled"] = ass_path
    return res


def _draw_balance_unit(canvas, mid_x, beam_y, pan, column, beam, mast, rod):
    """Dibuja una sub-balanza a escala de juego (px) en canvas RGBA (origen sup-izq)."""
    # columna detras de todo
    col = column.resize((int(round(64 * 1.0713 * PX_PER_UNIT / 100.0 * 1.0)),
                         int(round(COLUMN_H_PX))), Image.LANCZOS)
    col_w = int(round(0.64 * 1.0713 * PX_PER_UNIT))
    col = column.resize((col_w, int(round(COLUMN_H_PX))), Image.LANCZOS)
    canvas.alpha_composite(col, (int(round(mid_x - col_w / 2.0)), int(round(beam_y + COLUMN_TOP_DY))))
    # mastil (detras de la viga, delante de la columna)
    mv = _mast_vertical(mast, MAST_W_PX, MAST_LENGTH_PX)
    canvas.alpha_composite(mv, (int(round(mid_x - mv.width / 2.0)), int(round(beam_y))))
    # varillas + panes
    pan_w = int(round(223 * 0.7 * PX_PER_UNIT / 100.0))
    pan_h = int(round(109 * 0.7 * PX_PER_UNIT / 100.0))
    pan_r = pan.resize((pan_w, pan_h), Image.LANCZOS)
    pan_cy = beam_y + PAN_CENTER_DY
    rod_h = int(round(134 * PX_PER_UNIT / 100.0))  # el sprite de la varilla es 9x134 px a PPU100
    rod_w = int(round(9 * PX_PER_UNIT / 100.0))
    rod_r = rod.resize((max(1, rod_w), rod_h), Image.LANCZOS)
    for side in (-1, 1):
        px_ = mid_x + side * PAN_SEP
        # varilla desde el centro del pan hacia abajo (detras de la viga)
        canvas.alpha_composite(rod_r, (int(round(px_ - rod_r.width / 2.0)), int(round(pan_cy + pan_h * 0.35))))
    # viga (tiles) entre los centros de los panes
    length = PAN_SEP * 2
    tiled = _beam_tiled(beam, length, BEAM_W_PX)
    canvas.alpha_composite(tiled, (int(round(mid_x - length / 2.0)), int(round(beam_y - tiled.height / 2.0))))
    # panes encima
    for side in (-1, 1):
        px_ = mid_x + side * PAN_SEP
        canvas.alpha_composite(pan_r, (int(round(px_ - pan_w / 2.0)), int(round(pan_cy - pan_h / 2.0))))


def _render_unit(pan, column, beam, mast, rod, bg=PLUM):
    # lienzo: alto = columna top (1187) + mastil (285) + margenes; ancho = 2*pan + holgura
    W = 520
    H = 1520
    canvas = Image.new("RGBA", (W, H), bg + (255,))
    beam_y = 20 + 1187
    _draw_balance_unit(canvas, W / 2.0, beam_y, pan, column, beam, mast, rod)
    return canvas


def _paste_unit_on_capture(cap, mid_x, pan, column, beam, mast, rod):
    beam_y = 1790.0
    _draw_balance_unit(cap, mid_x, beam_y, pan, column, beam, mast, rod)


# ----------------------------------------------------------------------------- check


def check(outdir, pan_p=None, column_p=None, beam_p=None, mast_p=None, rod_p=None):
    """Verifica las piezas entregadas. Si no se pasan paths, los busca en OUTDIR."""
    names = {
        "pan": pan_p or os.path.join(outdir, "balanza_3.png"),
        "column": column_p or os.path.join(outdir, "balance_column_01.png"),
        "beam": beam_p or os.path.join(outdir, "balance_beam_strip.png"),
        "mast": mast_p or os.path.join(outdir, "balance_mast_strip.png"),
        "rod": rod_p or os.path.join(outdir, "balanza_2.png"),
    }
    rep = {"files": {}}
    ok = True
    for k, p in names.items():
        im = Image.open(p)
        im.load()
        rep["files"][k] = {"path": os.path.basename(p), "size": list(im.size), "mode": im.mode, "sha256": sha256_file(p)}
    im = Image.open(names["pan"])
    ok &= im.size == PAN_SIZE and im.mode == "RGBA"
    fb = bbox_at(im.convert("RGBA"), 128)
    dx = (fb[0] + fb[2] - 1) / 2.0 - (PAN_SIZE[0] - 1) / 2.0
    rep["pan"] = {"opaque_bbox": fb, "center_dx": round(dx, 2)}
    ok &= abs(dx) <= 1.0 and fb[1] > 0 and fb[3] < PAN_SIZE[1]
    im = Image.open(names["column"])
    ok &= im.size == COLUMN_SIZE and im.mode == "RGBA"
    fb = bbox_at(im.convert("RGBA"), 128)
    cw = fb[2] - fb[0]
    rep["column"] = {"opaque_bbox": fb, "opaque_w": cw, "opaque_h": fb[3] - fb[1]}
    ok &= COLUMN_MIN_W <= cw <= COLUMN_MAX_W and (fb[3] - fb[1]) >= COLUMN_SIZE[1] - 1
    im = Image.open(names["beam"]).convert("RGBA")
    ok &= im.size == BEAM_SIZE
    seam = col_diff(im, 0, im.width - 1)
    rep["beam"] = {"seam_mean_col0_vs_last": round(seam, 3)}
    ok &= seam <= SEAM_TOL
    im = Image.open(names["mast"]).convert("RGBA")
    ok &= im.size == MAST_SIZE
    a = im.getchannel("A")
    apx = a.load()
    tail = max(1, a.width // 20)
    cov0 = sum(1 for y in range(a.height) if apx[0, y] >= 128) / float(a.height)
    cov_tail = sum(sum(1 for y in range(a.height) if apx[x, y] >= 128) for x in range(a.width - tail, a.width)) / float(a.height * tail)
    rep["mast"] = {"u0_coverage": round(cov0, 3), "foot_tail_coverage": round(cov_tail, 3)}
    ok &= cov0 > 0.03 and cov_tail > 0.15
    im = Image.open(names["rod"])
    ok &= im.size == ROD_SIZE and im.mode == "RGBA"
    rep["rod"] = {"size": list(im.size)}
    rep["ok"] = bool(ok)
    return rep


# ----------------------------------------------------------------------------- selftest


def _selftest():
    tmp = tempfile.mkdtemp(prefix="balanza_pieces_")
    # pan sintetico: cuenco 800x420 opaco en marco transparente 1440x1440
    bowl = Image.new("RGBA", (1440, 1440), (0, 0, 0, 0))
    d = ImageDraw.Draw(bowl)
    d.ellipse((320, 500, 1120, 920), fill=(40, 30, 44, 255), outline=(255, 60, 160, 255), width=20)
    raw_pan = os.path.join(tmp, "raw_pan.png")
    save_png(bowl, raw_pan)
    pan_out = os.path.join(tmp, "pan.png")
    info = extract_pan(raw_pan, pan_out)
    pim = Image.open(pan_out)
    assert pim.size == PAN_SIZE and pim.mode == "RGBA", pim.size
    assert abs(info["center_dx"]) <= 1.0, info
    assert pim.getpixel((2, 2))[3] == 0, "esquina del pan debe ser transparente"
    # determinismo
    pan_out2 = os.path.join(tmp, "pan2.png")
    extract_pan(raw_pan, pan_out2)
    assert sha256_file(pan_out) == sha256_file(pan_out2), "pan no determinista"

    # columna: 300x1600 -> banda central a 62 px de ancho a 1024 de alto
    col = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(col)
    d.rectangle((390, 40, 690, 1880), fill=(40, 30, 44, 255), outline=(40, 220, 200, 255), width=16)
    raw_col = os.path.join(tmp, "raw_column.png")
    save_png(col, raw_col)
    col_out = os.path.join(tmp, "column.png")
    cinfo = extract_column(raw_col, col_out)
    cim = Image.open(col_out)
    assert cim.size == COLUMN_SIZE and cim.mode == "RGBA", cim.size
    assert cinfo["band_cropped"] and 36 <= cinfo["opaque_w"] <= 62, cinfo
    assert abs(cinfo["center_dx"]) <= 1.0, cinfo

    # columna redraw (fallback 0 CU): determinista, 36..62 px opacos, centrada
    rcol = os.path.join(tmp, "col_redraw.png")
    rinfo = redraw_column(rcol)
    rim = Image.open(rcol)
    assert rim.size == COLUMN_SIZE and rim.mode == "RGBA", rim.size
    assert COLUMN_MIN_W <= rinfo["opaque_w"] <= COLUMN_MAX_W and abs(rinfo["center_dx"]) <= 1.0, rinfo
    rcol2 = os.path.join(tmp, "col_redraw2.png")
    redraw_column(rcol2)
    assert sha256_file(rcol) == sha256_file(rcol2), "column-redraw no determinista"

    # divisor central (balanza-divisor): 64x1408, opaco 60x1408, teal a la izquierda,
    # cuerpo oscuro, sin pie magenta/naranja, determinista
    div = os.path.join(tmp, "divider.png")
    dinfo = redraw_divider(div)
    dim = Image.open(div)
    assert dim.size == DIVIDER_SIZE and dim.mode == "RGBA", dim.size
    assert DIVIDER_MIN_W <= dinfo["opaque_w"] <= DIVIDER_MAX_W, dinfo
    assert dinfo["opaque_h"] == DIVIDER_SIZE[1], dinfo
    assert abs(dinfo["center_dx"]) <= 1.0, dinfo
    assert dinfo["teal_px_mid_row"] >= 3, dinfo
    assert dinfo["body_px"] > 20000, dinfo
    assert dinfo["warm_px"] == 0, "divider no debe tener pie naranja/magenta: %s" % dinfo
    assert dim.getpixel((2, 2))[3] == 0, "esquina del divider debe ser transparente"
    div2 = os.path.join(tmp, "divider2.png")
    redraw_divider(div2)
    assert sha256_file(div) == sha256_file(div2), "divider no determinista"

    # viga: tira 1920x480 con bandas verticales de color (borde NO coincide)
    bw = Image.new("RGBA", (1920, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(bw)
    for x in range(0, 1920, 40):
        shade = (30 + (x // 40) % 3 * 12, 30, 44, 255)
        d.rectangle((x, 80, x + 39, 440), fill=shade)
    d.rectangle((0, 80, 1919, 140), fill=(40, 220, 200, 255))  # franja teal arriba
    raw_beam = os.path.join(tmp, "raw_beam.png")
    save_png(bw, raw_beam)
    beam_out = os.path.join(tmp, "beam.png")
    binfo = extract_beam(raw_beam, beam_out)
    bim = Image.open(beam_out)
    assert bim.size == BEAM_SIZE and bim.mode == "RGBA", bim.size
    assert binfo["seam_mean_after"] <= SEAM_TOL, binfo
    if binfo["fixed"]:
        assert col_diff(bim.convert("RGBA"), 0, 511) < 0.01, "seam-fix debe igualar los bordes"
    beam_out2 = os.path.join(tmp, "beam2.png")
    extract_beam(raw_beam, beam_out2)
    assert sha256_file(beam_out) == sha256_file(beam_out2), "beam no determinista"

    # mastil: tira 3840x320 con vastago horizontal y pie a la derecha
    ms = Image.new("RGBA", (3840, 320), (0, 0, 0, 0))
    d = ImageDraw.Draw(ms)
    d.rectangle((0, 140, 3600, 180), fill=(40, 30, 44, 255))
    d.ellipse((3300, 40, 3839, 280), fill=(255, 140, 40, 255), outline=(30, 20, 30, 255), width=10)
    raw_mast = os.path.join(tmp, "raw_mast.png")
    save_png(ms, raw_mast)
    mast_out = os.path.join(tmp, "mast.png")
    minfo = extract_mast(raw_mast, mast_out)
    mim = Image.open(mast_out)
    assert mim.size == MAST_SIZE and mim.mode == "RGBA", mim.size
    assert minfo["foot_tail_coverage"] > 0.15, minfo
    assert minfo["u0_coverage"] > 0.03, minfo
    mast_out2 = os.path.join(tmp, "mast2.png")
    extract_mast(raw_mast, mast_out2)
    assert sha256_file(mast_out) == sha256_file(mast_out2), "mast no determinista"

    # varilla 9x134
    rod_out = os.path.join(tmp, "rod.png")
    rinfo = extract_rod(mast_out, rod_out)
    rim = Image.open(rod_out)
    assert rim.size == ROD_SIZE and rim.mode == "RGBA", rim.size

    # proof (sin captura) + check sobre los archivos generados
    outdir = os.path.join(tmp, "out")
    res = make_proof(outdir, pan_out, col_out, beam_out, mast_out, rod_out)
    for p in res.values():
        assert os.path.exists(p), p
    rep = check(outdir, pan_p=pan_out, column_p=col_out, beam_p=beam_out, mast_p=mast_out, rod_p=rod_out)
    assert rep["ok"], rep
    # mockup con captura sintetica 900x1900
    cap = Image.new("RGB", (900, 1900), (57, 28, 59))
    cap_p = os.path.join(tmp, "cap.png")
    save_png(cap, cap_p)
    res2 = make_proof(outdir, pan_out, col_out, beam_out, mast_out, rod_out, cap_p)
    mk = Image.open(res2["mockup_p2_rest"])
    assert mk.size == (900, 1900), mk.size
    print("selftest PASS")
    print("  pan:", info["center_dx"], "column:", cinfo["opaque_w"], cinfo["center_dx"])
    print("  divider:", dinfo["opaque_w"], "x", dinfo["opaque_h"], "teal", dinfo["teal_px_mid_row"], "warm", dinfo["warm_px"])
    print("  beam seam before/after:", binfo["seam_mean_before"], binfo["seam_mean_after"], "fixed", binfo["fixed"])
    print("  mast u0/tail cov:", minfo["u0_coverage"], minfo["foot_tail_coverage"], "rod bbox", rinfo["opaque_bbox"])
    print("  check ok:", rep["ok"])


def _main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "pan":
        info = extract_pan(argv[2], argv[3])
        print("pan", argv[3], info, sha256_file(argv[3]))
        return 0 if abs(info["center_dx"]) <= 1.0 else 1
    if cmd == "column":
        info = extract_column(argv[2], argv[3])
        print("column", argv[3], info, sha256_file(argv[3]))
        return 0 if (COLUMN_MIN_W <= info["opaque_w"] <= COLUMN_MAX_W and abs(info["center_dx"]) <= 1.0) else 1
    if cmd == "column-redraw":
        info = redraw_column(argv[2])
        print("column-redraw", argv[2], info, sha256_file(argv[2]))
        return 0 if (COLUMN_MIN_W <= info["opaque_w"] <= COLUMN_MAX_W and abs(info["center_dx"]) <= 1.0) else 1
    if cmd == "divider":
        info = redraw_divider(argv[2])
        print("divider", argv[2], info, sha256_file(argv[2]))
        ok = (DIVIDER_MIN_W <= info["opaque_w"] <= DIVIDER_MAX_W
              and info["opaque_h"] == DIVIDER_SIZE[1]
              and abs(info["center_dx"]) <= 1.0
              and info["teal_px_mid_row"] >= 3 and info["warm_px"] == 0)
        return 0 if ok else 1
    if cmd == "beam":
        info = extract_beam(argv[2], argv[3])
        print("beam", argv[3], info, sha256_file(argv[3]))
        return 0 if info["seam_mean_after"] <= SEAM_TOL else 1
    if cmd == "mast":
        info = extract_mast(argv[2], argv[3])
        print("mast", argv[3], info, sha256_file(argv[3]))
        return 0 if (info["u0_coverage"] > 0.03 and info["foot_tail_coverage"] > 0.15) else 1
    if cmd == "rod":
        info = extract_rod(argv[2], argv[3])
        print("rod", argv[3], info, sha256_file(argv[3]))
        return 0
    if cmd == "proof":
        if len(argv) < 8:
            print("proof OUTDIR PAN COLUMN BEAM MAST ROD [CAPTURE]")
            return 2
        outdir, pan, col, beam, mast, rod = argv[2:8]
        cap = argv[8] if len(argv) > 8 else None
        res = make_proof(outdir, pan, col, beam, mast, rod, cap)
        for k, v in res.items():
            print(k, v, sha256_file(v))
        return 0
    if cmd == "check":
        rep = check(argv[2])
        print(json.dumps(rep, indent=1))
        return 0 if rep["ok"] else 1
    if cmd == "selftest":
        _selftest()
        return 0
    print("comando desconocido:", cmd)
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
