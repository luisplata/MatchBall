#!/usr/bin/env python3
"""MatchBallance — assets finales de marca (logo + icono) a partir de la tipografia propia.

Deriva del Wordmark C elegido por el cliente (v50-logo/wordmark_candidate_c_d52d04f3: "MATCH"
naranja arriba + "BALL" [bola] "ANCE" teal abajo, sobre splash magenta) y del Monograma A
(primera M liquida, v50-logo/monogram_candidate_a_d63b2d44) para el logo chico / icono.
Usa los contornos de la fuente propia MatchBallance Display (tools/art/typography/build_typography.py)
para que logo y tipografia sean el mismo sistema. Todo vectorial, 0 CU.

NOTA (change icono-cliente, 2027-01-01): los SVG del icono de app (app_icon_1024.svg,
app_icon_512.svg, app_icon_rounded_512.svg, icon_foreground_1024.svg, app_icon_bg_1024.svg)
son HISTORICOS (v66, monograma viejo). El icono vigente es la mascota M del cliente y se
construye con tools/icons/build_client_icon_masters.py desde el PNG crudo
Docs/art/brand/src/app_icon_cliente_1024.png + export/icon_background_1024.png; generate_icons.py
NO lee estos SVG. El logo/monograma si siguen siendo vectoriales y vigentes. No re-generar
los exports del icono desde estos SVG.

Uso (desde la raiz del repo):
    python tools/art/brand/build_brand_assets.py src      # escribe Docs/art/brand/src/*.svg
    (rasterizado: ver Docs/art/brand/README.md; Chrome headless -> Docs/art/brand/export/*.png)
"""
import importlib.util, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

def load_fm():
    p = os.path.join(ROOT, "tools", "art", "typography", "build_typography.py")
    spec = importlib.util.spec_from_file_location("mb_font", p)
    fm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fm)
    return fm

FM = load_fm()

INK = "#1A0E10"
PLUM = "#46324F"
ORANGE = "#F17B10"
MAGENTA = "#EC0E4D"
TEAL = "#09A9B0"
BONE = "#C6BBBE"


def fmt_path(contours, xf):
    parts = []
    for segs in contours:
        p0 = xf(segs[0][0])
        parts.append(f"M {p0[0]:.1f} {p0[1]:.1f}")
        for (a, c1, c2, b) in segs:
            q1 = xf(c1); q2 = xf(c2); q3 = xf(b)
            parts.append(f"C {q1[0]:.1f} {q1[1]:.1f} {q2[0]:.1f} {q2[1]:.1f} {q3[0]:.1f} {q3[1]:.1f}")
        parts.append("Z")
    return " ".join(parts)


def rot(p, c, ang):
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * ca - dy * sa, c[1] + dx * sa + dy * ca)


def layout(letters, s, baseline, x_start, angles, dys, tracking=0.0):
    """Devuelve (d, ancho_total). letters: lista de (char) o ('BALL', radio)."""
    x = x_start
    ds = []
    for i, item in enumerate(letters):
        if isinstance(item, tuple) and item[0] == "BALL":
            x += item[1] * 2 + item[2] * 2
            continue
        ch = item
        contours, adv, bb = FM.normalized(ch)
        ang = angles[i] if i < len(angles) else 0.0
        dy = dys[i] if i < len(dys) else 0.0
        center = (x + adv * s / 2.0, baseline - 350.0 * s + dy)

        def xf(p, x=x, ang=ang, dy=dy, center=center):
            q = (x + p[0] * s, baseline - p[1] * s + dy)
            return rot(q, center, ang)

        ds.append(fmt_path(contours, xf))
        x += adv * s + tracking
    return " ".join(ds), x - x_start - (tracking if letters else 0)


def line_width(chars, s, tracking=0.0):
    return sum(FM.normalized(c)[1] for c in chars) * s + tracking * (len(chars) - 1)


# ------------------------------------------------------------------ LOCKUP
def build_logo(with_bg=False):
    W, H = 2200, 1300
    # Fila 1: MATCH (naranja, arqueada/juguetona)
    s1 = 0.4571            # cap 320px
    track1 = -6.0
    ang1 = [-7.0, -3.0, 1.0, 4.0, 7.0]
    dy1 = [14.0, 0.0, -10.0, -4.0, 10.0]
    w1 = line_width("MATCH", s1, track1)
    x1 = (W - w1) / 2.0
    base1 = 610.0
    d_top, _ = layout(list("MATCH"), s1, base1, x1, ang1, dy1, track1)

    # Fila 2: BALL [bola] ANCE (teal)
    s2 = 0.3571            # cap 250px
    track2 = -5.0
    R = 142.0
    gap = 18.0
    ball_w = 2 * R + 2 * gap
    chars2 = list("BALL") + [("BALL", R, gap)] + list("ANCE")
    w2 = line_width("BALLANCE", s2, track2) + ball_w
    x2 = (W - w2) / 2.0
    base2 = 1050.0
    ang2 = [-4.0, -1.0, 0.0, 1.0, 0.0, 1.0, 2.0, 3.0, 5.0]
    dy2 = [8.0, 0.0, -4.0, -2.0, 0.0, -2.0, 0.0, 3.0, 8.0]
    d_bot, _ = layout(chars2, s2, base2, x2, ang2, dy2, track2)
    # posicion de la bola en la fila inferior
    ball_cx = x2 + (line_width("BALL", s2, track2) + track2 + gap + R)
    ball_cy = base2 - 250.0 * 0.52 - 6.0

    ow = 15.0   # semiancho del contorno de tinta
    sh = 18.0   # offset de sombra
    defs = f'''
  <defs>
    <linearGradient id="gTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFA33F"/><stop offset="0.55" stop-color="{ORANGE}"/><stop offset="1" stop-color="#E96A05"/>
    </linearGradient>
    <linearGradient id="gBot" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#39CBD0"/><stop offset="0.55" stop-color="{TEAL}"/><stop offset="1" stop-color="#068A90"/>
    </linearGradient>
    <radialGradient id="gBall" cx="0.36" cy="0.28" r="0.85">
      <stop offset="0" stop-color="#FFB23F"/><stop offset="0.45" stop-color="{ORANGE}"/>
      <stop offset="0.78" stop-color="{MAGENTA}"/><stop offset="1" stop-color="#A50B3A"/>
    </radialGradient>
    <radialGradient id="gHalo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#7A2B5E" stop-opacity="0.55"/>
      <stop offset="0.6" stop-color="{PLUM}" stop-opacity="0.25"/>
      <stop offset="1" stop-color="{INK}" stop-opacity="0"/>
    </radialGradient>
  </defs>'''

    bg = ""
    if with_bg:
        bg = f'''<rect width="{W}" height="{H}" fill="url(#bgInk)"/>
  <ellipse cx="{W/2:.0f}" cy="{H*0.5:.0f}" rx="980" ry="620" fill="url(#gHalo)"/>'''

    def_bg = f'''<defs>
    <linearGradient id="bgInk" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1E0A1A"/><stop offset="1" stop-color="#2A1228"/>
    </linearGradient>
  </defs>''' if with_bg else ""

    # splash magenta detras (blobs + brazos), gotas naranja/teal
    splashes = []
    # blob magenta principal (detras de la fila inferior y centro)
    blobs = [
        (1100, 800, 520, 150, 0), (760, 830, 170, 130, 0), (980, 770, 210, 140, 0),
        (1280, 770, 220, 135, 0), (1490, 835, 170, 115, 0), (600, 885, 120, 90, 0),
        (1640, 890, 125, 85, 0), (880, 660, 130, 95, 0), (1340, 660, 140, 90, 0),
    ]
    for cx, cy, rx, ry, _ in blobs:
        splashes.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{MAGENTA}"/>')
    # brazos/chorros magenta
    arms = [
        (720, 660, 610, 500, 92), (860, 620, 800, 470, 70), (1360, 610, 1470, 492, 86),
        (1530, 670, 1650, 540, 76), (560, 880, 470, 960, 70), (1680, 880, 1800, 940, 66),
        (1000, 800, 950, 1030, 70), (1280, 800, 1350, 1020, 64),
    ]
    for x1_, y1_, x2_, y2_, sw in arms:
        splashes.append(f'<line x1="{x1_}" y1="{y1_}" x2="{x2_}" y2="{y2_}" stroke="{MAGENTA}" stroke-width="{sw}" stroke-linecap="round"/>')
    # gotas naranja
    drops_o = [(470, 790, 36), (1780, 760, 30), (980, 1150, 40), (1240, 1140, 34),
               (690, 1090, 30), (1600, 1070, 28), (520, 1010, 24), (1830, 880, 26),
               (850, 470, 24), (1450, 456, 26)]
    for cx, cy, r in drops_o:
        splashes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ORANGE}"/>')
    # gotas teal
    drops_t = [(560, 610, 30), (1720, 620, 32), (1490, 1130, 28), (800, 1120, 22),
               (1900, 780, 22), (410, 860, 22), (1120, 452, 22)]
    for cx, cy, r in drops_t:
        splashes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TEAL}"/>')
    splash_svg = "\n  ".join(splashes)

    ball = f'''<g>
    <circle cx="{ball_cx:.1f}" cy="{ball_cy:.1f}" r="{R+ow}" fill="{INK}"/>
    <circle cx="{ball_cx:.1f}" cy="{ball_cy:.1f}" r="{R:.1f}" fill="url(#gBall)"/>
    <ellipse cx="{ball_cx - R*0.30:.1f}" cy="{ball_cy - R*0.42:.1f}" rx="{R*0.34:.1f}" ry="{R*0.17:.1f}" fill="{BONE}" opacity="0.92" transform="rotate(-32 {ball_cx - R*0.30:.1f} {ball_cy - R*0.42:.1f})"/>
    <circle cx="{ball_cx + R*0.36:.1f}" cy="{ball_cy - R*0.12:.1f}" r="{R*0.12:.1f}" fill="{ORANGE}"/>
    <circle cx="{ball_cx - R*0.28:.1f}" cy="{ball_cy + R*0.30:.1f}" r="{R*0.13:.1f}" fill="{TEAL}"/>
    <circle cx="{ball_cx + R*0.26:.1f}" cy="{ball_cy + R*0.38:.1f}" r="{R*0.075:.1f}" fill="{BONE}"/>
  </g>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {defs}
  {def_bg}
  {bg}
  <g>
  {splash_svg}
  </g>
  <!-- sombra -->
  <g transform="translate(0 {sh:.0f})">
    <path d="{d_top}" fill="{INK}" stroke="{INK}" stroke-width="{2*(ow+4):.0f}" stroke-linejoin="round"/>
    <path d="{d_bot}" fill="{INK}" stroke="{INK}" stroke-width="{2*(ow+4):.0f}" stroke-linejoin="round"/>
  </g>
  <!-- contorno tinta -->
  <path d="{d_top}" fill="none" stroke="{INK}" stroke-width="{2*ow:.0f}" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="{d_bot}" fill="none" stroke="{INK}" stroke-width="{2*ow:.0f}" stroke-linejoin="round" stroke-linecap="round"/>
  <!-- relleno -->
  <path d="{d_top}" fill="url(#gTop)"/>
  <path d="{d_bot}" fill="url(#gBot)"/>
  {ball}
</svg>'''
    return svg


# ------------------------------------------------------------------ ICONO / MONOGRAMA
def build_icon(with_bg=True, rounded=False, size=1024, drops=None, target_h=410.0):
    R = 1024.0
    W = H = size
    # glifo M centrado, altura 410px + contorno/sombra/gotas dentro del circulo 66% (r 313px en 1024)
    contours, adv, bb = FM.normalized("M")
    gw = bb[2] - bb[0]
    gh = bb[3] - bb[1]
    use_drops = with_bg if drops is None else drops
    s = target_h / gh
    x0 = (R - gw * s) / 2.0 - bb[0] * s
    y0 = (R + target_h) / 2.0 + bb[1] * s
    def xf(p):
        return (x0 + p[0] * s, y0 - p[1] * s)
    d = fmt_path(contours, xf)
    ow = 24.0
    sh = 20.0
    defs = f'''<defs>
    <linearGradient id="bgPlum" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#56395E"/><stop offset="0.55" stop-color="{PLUM}"/><stop offset="1" stop-color="#221222"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.46" r="0.55">
      <stop offset="0" stop-color="{MAGENTA}" stop-opacity="0.42"/>
      <stop offset="0.55" stop-color="{MAGENTA}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{MAGENTA}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gM" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFA33F"/><stop offset="0.48" stop-color="{ORANGE}"/>
      <stop offset="0.8" stop-color="{MAGENTA}"/><stop offset="1" stop-color="#C40C40"/>
    </linearGradient>
    <clipPath id="roundClip"><rect x="0" y="0" width="{R}" height="{R}" rx="228" ry="228"/></clipPath>
  </defs>'''
    bg = f'''<rect x="0" y="0" width="{R}" height="{R}" fill="url(#bgPlum)"/>
    <rect x="0" y="0" width="{R}" height="{R}" fill="url(#glow)"/>''' if with_bg else ""
    # gotitas alrededor (dentro de la safe zone)
    drops = f'''
    <circle cx="330" cy="330" r="30" fill="{TEAL}"/>
    <circle cx="695" cy="318" r="24" fill="{MAGENTA}"/>
    <circle cx="712" cy="676" r="32" fill="{ORANGE}"/>
    <circle cx="322" cy="684" r="22" fill="{BONE}" opacity="0.92"/>
    <circle cx="520" cy="232" r="16" fill="{BONE}" opacity="0.85"/>
    <ellipse cx="520" cy="776" rx="18" ry="26" fill="{BONE}" opacity="0.8"/>'''
    content = f'''
  <g clip-path="url(#roundClip)">
    {bg}
    {drops if use_drops else ""}
    <path d="{d}" transform="translate(0 {sh:.0f})" fill="{INK}" stroke="{INK}" stroke-width="{2*(ow+4):.0f}" stroke-linejoin="round"/>
    <path d="{d}" fill="none" stroke="{INK}" stroke-width="{2*ow:.0f}" stroke-linejoin="round" stroke-linecap="round"/>
    <path d="{d}" fill="url(#gM)"/>
  </g>'''
    if not rounded:
        content = f'''<g>
    {bg}
    {drops if use_drops else ""}
    <path d="{d}" transform="translate(0 {sh:.0f})" fill="{INK}" stroke="{INK}" stroke-width="{2*(ow+4):.0f}" stroke-linejoin="round"/>
    <path d="{d}" fill="none" stroke="{INK}" stroke-width="{2*ow:.0f}" stroke-linejoin="round" stroke-linecap="round"/>
    <path d="{d}" fill="url(#gM)"/>
  </g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 1024 1024">
  {defs}
  {content}
</svg>'''


def build_icon_bg(size=1024):
    """Capa 0 del icono adaptativo: solo fondo plum + glow (sin M ni gotas)."""
    R = 1024.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 1024 1024">
  <defs>
    <linearGradient id="bgPlum" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#56395E"/><stop offset="0.55" stop-color="{PLUM}"/><stop offset="1" stop-color="#221222"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.46" r="0.55">
      <stop offset="0" stop-color="{MAGENTA}" stop-opacity="0.42"/>
      <stop offset="0.55" stop-color="{MAGENTA}" stop-opacity="0.10"/>
      <stop offset="1" stop-color="{MAGENTA}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="{R}" height="{R}" fill="url(#bgPlum)"/>
  <rect x="0" y="0" width="{R}" height="{R}" fill="url(#glow)"/>
</svg>'''


def main():
    out = os.path.join(ROOT, "Docs", "art", "brand", "src")
    os.makedirs(out, exist_ok=True)
    files = {
        "logo_primary.svg": build_logo(False),
        "logo_on_ink.svg": build_logo(True),
        "app_icon_1024.svg": build_icon(True, False, 1024),
        "app_icon_512.svg": build_icon(True, False, 512),
        "app_icon_rounded_512.svg": build_icon(True, True, 512),
        "monogram_1024.svg": build_icon(False, False, 1024, drops=False),
        "icon_foreground_1024.svg": build_icon(False, False, 1024, drops=True),
        "app_icon_bg_1024.svg": build_icon_bg(1024),
    }
    for name, svg in files.items():
        p = os.path.join(out, name)
        open(p, "w", encoding="utf-8").write(svg)
        print("wrote", os.path.relpath(p, ROOT), len(svg))


if __name__ == "__main__":
    main()
