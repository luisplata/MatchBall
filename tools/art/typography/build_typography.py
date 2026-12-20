#!/usr/bin/env python3
"""MatchBallance Display — generador de la tipografia propia del juego.

Diseno derivado del Wordmark C elegido por el cliente (v50-logo/wordmark_candidate_c_d52d04f3):
letras burbuja redondeadas, trazo grueso monolineal (radio 82 sobre UPM 1000), sin contorno
horneado (el borde/brillo se hace con material TMP). Primitivas vectoriales (capsulas, bandas de
arco, anillos) -> contornos cubicos -> SVG / TTF (fontTools + Cu2QuPen).

Uso (desde la raiz del repo):
    python tools/art/typography/build_typography.py sheet   # hoja SVG de especimen (Temp/typo/sheet.svg)
    python tools/art/typography/build_typography.py ttf [salida.ttf]
        # por defecto: Assets/Fonts/MatchBallance/MatchBallanceDisplay-Regular.ttf

Cobertura (142 glifos): ASCII basico usado por la UI, digitos, puntuacion, Latin-1 y acentos
es/fr/it (agudos, graves, circunflejos, dieresis, tilde, cedula) en mayus/minus.
Despues de generar el TTF hay que rehacer el TMP Font Asset en Unity (ver Docs/art/typography/README.md).
"""
import math, json, os, sys

S = 82          # radio de trazo (semiancho) mayus/minus
CAP = 700
XH = 500
T = CAP - S     # 618 centrolinea tope mayus
B = S           # 82 centrolinea base
X = XH - S      # 418 tope plano x-height
XR = XH - S + 6 # 424 tope redondo
D = -200 + S    # -118 centrolinea descendente
SB = 56         # side bearing

def rad(a): return math.radians(a)

def arc(cx, cy, rx, ry, a0, a1, n_max=90.0):
    """Cubics a lo largo de elipse de a0 a a1 grados (direccion por signo)."""
    segs = []
    total = a1 - a0
    if abs(total) < 1e-9: return segs
    n = max(1, int(math.ceil(abs(total) / n_max)))
    da = total / n
    kr = (4.0/3.0) * math.tan(math.radians(abs(da)) / 4.0) * (1 if da > 0 else -1)
    a = a0
    def pt(ang, sx=1, sy=1):
        return (cx + rx*sx*math.cos(rad(ang)), cy + ry*sy*math.sin(rad(ang)))
    p0 = pt(a)
    for i in range(n):
        b = a + da
        p1 = pt(b)
        d0 = (-rx*math.sin(rad(a)), ry*math.cos(rad(a)))
        d1 = (-rx*math.sin(rad(b)), ry*math.cos(rad(b)))
        c1 = (p0[0] + kr*d0[0], p0[1] + kr*d0[1])
        c2 = (p1[0] - kr*d1[0], p1[1] - kr*d1[1])
        segs.append((p0, c1, c2, p1))
        a = b; p0 = p1
    return segs

def line_seg(p0, p1):
    return [(p0, (p0[0]+(p1[0]-p0[0])/3, p0[1]+(p1[1]-p0[1])/3),
             (p0[0]+2*(p1[0]-p0[0])/3, p0[1]+2*(p1[1]-p0[1])/3), p1)]

def ellipse(cx, cy, rx, ry, cw=True):
    segs = arc(cx, cy, rx, ry, 90, -270) if cw else arc(cx, cy, rx, ry, 90, 450)
    return [segs]

def disc(cx, cy, r, ry=None):
    return ellipse(cx, cy, r, r if ry is None else ry, True)

def ring(cx, cy, rx, ry, r):
    return ellipse(cx, cy, rx+r, ry+r, True) + ellipse(cx, cy, rx-r, ry-r, False)

def capsule(x1, y1, x2, y2, r=S):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy)
    if L < 1e-6:
        return ellipse(x1, y1, r, r, True)
    th = math.degrees(math.atan2(dy, dx))
    ux, uy = dx/L, dy/L
    nx, ny = -uy, ux
    p1a = (x1+nx*r, y1+ny*r); p2a = (x2+nx*r, y2+ny*r)
    p1b = (x1-nx*r, y1-ny*r); p2b = (x2-nx*r, y2-ny*r)
    segs = []
    segs += line_seg(p1a, p2a)
    segs += arc(x2, y2, r, r, th+90, th-90)
    segs += line_seg(p2b, p1b)
    segs += arc(x1, y1, r, r, th-90, th-270)
    return [segs]

def band_arc(cx, cy, rx, ry, a0, a1, r=S):
    """Banda de arco eliptico (trazo redondo) entre a0 y a1 (se normaliza el sentido)."""
    hi, lo = (a0, a1) if a0 > a1 else (a1, a0)
    if rx - r <= 1e-6 or ry - r <= 1e-6:
        # demasiado estrecho: devolver ellipse llena
        return ellipse(cx, cy, rx, ry, True)
    segs = []
    segs += arc(cx, cy, rx+r, ry+r, hi, lo)
    clo = (cx + rx*math.cos(rad(lo)), cy + ry*math.sin(rad(lo)))
    segs += arc(clo[0], clo[1], r, r, lo, lo-180)
    segs += arc(cx, cy, rx-r, ry-r, lo, hi)
    chi = (cx + rx*math.cos(rad(hi)), cy + ry*math.sin(rad(hi)))
    segs += arc(chi[0], chi[1], r, r, hi+180, hi)
    return [segs]

def poly_capsule(points, r=S):
    cs = []
    for i in range(len(points)-1):
        cs += capsule(points[i][0], points[i][1], points[i+1][0], points[i+1][1], r)
    return cs

# ------------------------------------------------------------------ MAYUSCULAS
def U_A():
    w, mid = 420.0, 210.0
    c = capsule(0, B, mid, T) + capsule(w, B, mid, T)
    t = (300 - B)/(T - B)
    xl = t*mid
    c += capsule(xl, 300, w-xl, 300)
    return c

def U_B():
    c = capsule(0, B, 0, T)
    c += capsule(0, T, 190, T) + band_arc(190, (T+345)/2.0, 140, (T-345)/2.0, 90, -90) + capsule(0, 345, 190, 345)
    c += band_arc(190, (345+B)/2.0, 150, (345-B)/2.0, 90, -90) + capsule(0, B, 190, B)
    return c

def U_C():
    return band_arc(200, 350, 200, 268, 305, 55)

def U_D():
    c = capsule(0, B, 0, T) + capsule(0, T, 150, T) + capsule(0, B, 150, B)
    c += band_arc(150, 350, 170, 268, 90, -90)
    return c

def U_E():
    return capsule(0, B, 0, T) + capsule(0, T, 340, T) + capsule(0, 352, 285, 352) + capsule(0, B, 340, B)

def U_F():
    return capsule(0, B, 0, T) + capsule(0, T, 330, T) + capsule(0, 352, 275, 352)

def U_G():
    c = band_arc(210, 350, 210, 268, 360, 55)
    c += capsule(420, 350, 265, 350)
    return c

def U_H():
    return capsule(0, B, 0, T) + capsule(380, B, 380, T) + capsule(0, 350, 380, 350)

def U_I():
    return capsule(0, B, 0, T)

def U_J():
    return capsule(300, T, 300, 232) + band_arc(150, 232, 150, 150, 0, -180)

def U_K():
    return capsule(0, B, 0, T) + capsule(40, 340, 390, T) + capsule(40, 340, 390, B)

def U_L():
    return capsule(0, B, 0, T) + capsule(0, B, 310, B)

def U_M():
    w = 500.0
    return capsule(0, B, 0, T) + capsule(w, B, w, T) + capsule(0, T, 250, B+110) + capsule(w, T, 250, B+110)

def U_N():
    return capsule(0, B, 0, T) + capsule(390, B, 390, T) + capsule(0, T, 390, B)

def U_O():
    return ring(0, 350, 225, 268, S)

def U_P():
    c = capsule(0, B, 0, T) + capsule(0, T, 150, T) + capsule(0, 340, 150, 340)
    c += band_arc(150, (T+340)/2.0, 150, (T-340)/2.0, 90, -90)
    return c

def U_Q():
    return ring(0, 350, 225, 268, S) + capsule(110, 170, 320, -90, 78)

def U_R():
    c = U_P() + capsule(155, 330, 345, B)
    return c

def U_S():
    c = band_arc(0, 490, 150, 128, 250, 30)
    c += band_arc(0, 210, 150, 128, 80, -160)
    pA = (150*math.cos(rad(250)), 490 + 128*math.sin(rad(250)))
    pB = (150*math.cos(rad(80)), 210 + 128*math.sin(rad(80)))
    c += capsule(pA[0], pA[1], pB[0], pB[1])
    return c

def U_T():
    return capsule(0, T, 340, T) + capsule(170, T, 170, B)

def U_U():
    return (capsule(0, T, 0, 272) + capsule(380, T, 380, 272)
            + band_arc(190, 272, 190, 190, 0, -180))

def U_V():
    return capsule(0, T, 200, B) + capsule(400, T, 200, B)

def U_W():
    return (capsule(0, T, 130, B) + capsule(130, B, 260, 300)
            + capsule(260, 300, 390, B) + capsule(390, B, 520, T))

def U_X():
    return capsule(0, T, 380, B) + capsule(0, B, 380, T)

def U_Y():
    return capsule(0, T, 190, 330) + capsule(380, T, 190, 330) + capsule(190, 330, 190, B)

def U_Z():
    return capsule(0, T, 350, T) + capsule(350, T, 0, B) + capsule(0, B, 350, B)

# ------------------------------------------------------------------ MINUSCULAS
def L_a():
    return ring(0, 250, 135, 168, S) + capsule(135, B, 135, X)

def L_b():
    return ring(135, 250, 135, 168, S) + capsule(0, B, 0, T)

def L_c():
    return band_arc(135, 250, 140, 168, 305, 55)

def L_d():
    return ring(-135, 250, 135, 168, S) + capsule(0, B, 0, T)

def L_e():
    # bowl ancho con abertura inferior derecha (300..10 grados) y barra media mas fina
    cx, rx, ry = 140.0, 158.0, 176.0
    c = band_arc(cx, 250, rx, ry, 300, 10)
    c += capsule(cx - rx + 70, 262, cx + rx - 4, 262, 44)
    return c

def L_f():
    return (capsule(0, B, 0, T-20) + band_arc(60, T-60, 60, 60, 180, 15)
            + capsule(-100, X, 115, X))

def L_g():
    return (ring(0, 250, 135, 168, S) + capsule(135, X, 135, -38)
            + band_arc(55, -38, 80, 80, 0, -165))

def L_h():
    yc = 293.0
    return (capsule(0, B, 0, T) + capsule(250, B, 250, yc)
            + band_arc(125, yc, 125, 125, 180, 0))

def L_i():
    return capsule(0, B, 0, X) + disc(0, 605, 80)

def L_j():
    return capsule(0, X, 0, -38) + band_arc(-80, -38, 80, 80, 0, -165) + disc(0, 605, 80)

def L_k():
    return capsule(0, B, 0, T) + capsule(30, 250, 270, T) + capsule(30, 250, 270, B)

def L_l():
    return capsule(0, B, 0, T)

def L_m():
    yc = 300.5
    return (capsule(0, B, 0, X) + capsule(235, B, 235, yc) + capsule(470, B, 470, yc)
            + band_arc(117.5, yc, 117.5, 117.5, 180, 0)
            + band_arc(352.5, yc, 117.5, 117.5, 180, 0))

def L_n():
    yc = 293.0
    return (capsule(0, B, 0, X) + capsule(250, B, 250, yc)
            + band_arc(125, yc, 125, 125, 180, 0))

def L_o():
    return ring(0, 250, 140, 168, S)

def L_p():
    return ring(140, 250, 140, 168, S) + capsule(0, D, 0, X)

def L_q():
    return ring(-140, 250, 140, 168, S) + capsule(0, D, 0, X)

def L_r():
    return capsule(0, B, 0, X) + band_arc(125, 293, 125, 125, 180, 60)

def L_s():
    # trazo 64 (correccion optica): dos bandas con counters visibles en x-height 500
    r, rx, ry = 64.0, 132.0, 96.0
    yU, yL = 338.0, 162.0
    c = band_arc(0, yU, rx, ry, 250, 30, r)
    c += band_arc(0, yL, rx, ry, 80, -160, r)
    pA = (rx*math.cos(rad(250)), yU + ry*math.sin(rad(250)))
    pB = (rx*math.cos(rad(80)), yL + ry*math.sin(rad(80)))
    c += capsule(pA[0], pA[1], pB[0], pB[1], r)
    return c

def L_t():
    return capsule(0, B, 0, 585) + capsule(-115, X, 115, X)

def L_u():
    yc = 207.0
    return (capsule(0, X, 0, yc) + capsule(250, X, 250, yc)
            + band_arc(125, yc, 125, 125, 0, -180))

def L_v():
    return capsule(0, X, 145, B) + capsule(290, X, 145, B)

def L_w():
    return (capsule(0, X, 105, B) + capsule(105, B, 215, 250)
            + capsule(215, 250, 325, B) + capsule(325, B, 430, X))

def L_x():
    return capsule(0, X, 290, B) + capsule(0, B, 290, X)

def L_y():
    return capsule(0, X, 145, 120) + capsule(290, X, 80, D)

def L_z():
    return capsule(0, X, 270, X) + capsule(270, X, 0, B) + capsule(0, B, 270, B)

# ------------------------------------------------------------------ DIGITOS
def N_0():
    return ring(0, 350, 170, 268, S)

def N_1():
    return capsule(0, B, 0, T) + capsule(-100, 525, 0, T)

def N_2():
    c = band_arc(0, 505, 150, 113, 210, -40)
    p = (150*math.cos(rad(-40)), 505 + 113*math.sin(rad(-40)))
    c += capsule(p[0], p[1], -160, B)
    c += capsule(-160, B, 180, B)
    return c

def N_3():
    return (band_arc(0, 500, 140, 118, 155, -75)
            + band_arc(0, 245, 160, 163, 75, -155))

def N_4():
    return (capsule(170, B, 170, T) + capsule(120, T, -120, 232)
            + capsule(-120, 232, 190, 232))

def N_5():
    c = capsule(-150, T, 160, T) + capsule(-150, T, -150, 430)
    c += band_arc(0, 270, 160, 188, 155, -150)
    c += capsule(-150, 430, -145, 349)
    return c

def N_6():
    c = ring(0, 250, 175, 168, S)
    c += band_arc(0, 420, 175, 198, 200, 60)
    return c

def N_7():
    return capsule(-170, T, 170, T) + capsule(170, T, 10, B)

def N_8():
    return ring(0, 505, 150, 113, S) + ring(0, 235, 175, 153, S)

def N_9():
    c = ring(0, 440, 175, 168, S)
    c += band_arc(0, 280, 175, 198, 35, -150)
    return c

# ------------------------------------------------------------------ PUNTUACION
def P_period():
    return disc(0, 84, 80)

def P_comma():
    return disc(0, 110, 78) + capsule(0, 90, -50, -70, 46)

def P_colon():
    return disc(0, 100, 78) + disc(0, 390, 78)

def P_semicolon():
    return disc(0, 390, 78) + disc(0, 110, 78) + capsule(0, 90, -50, -70, 46)

def P_exclam():
    return capsule(0, 260, 0, T) + disc(0, 84, 80)

def P_question():
    c = band_arc(0, 520, 125, 98, 200, -55)
    p = (125*math.cos(rad(-55)), 520 + 98*math.sin(rad(-55)))
    c += capsule(p[0], p[1], 0, 260)
    c += disc(0, 84, 80)
    return c

def P_iexclam():
    return disc(0, 560, 76) + capsule(0, B, 0, 400)

def P_iquestion():
    c = band_arc(0, 180, 125, 98, 20, -235)
    c += capsule(-72, 260, 0, 440)
    c += disc(0, 616, 76)
    return c

def P_quote():
    return capsule(-10, 610, -30, 690, 56)

def P_dquote():
    return capsule(-75, 610, -95, 690, 56) + capsule(55, 610, 35, 690, 56)

def P_lparen():
    return band_arc(190, 350, 240, 260, 235, 125, 70)

def P_rparen():
    return band_arc(-190, 350, 240, 260, 55, -55, 70)

def P_lbracket():
    return (capsule(-20, 82, -20, 618, 60) + capsule(-20, 618, 90, 618, 56)
            + capsule(-20, 82, 90, 82, 56))

def P_rbracket():
    return (capsule(20, 82, 20, 618, 60) + capsule(-90, 618, 20, 618, 56)
            + capsule(-90, 82, 20, 82, 56))

def P_hyphen():
    return capsule(-110, 330, 110, 330, 62)

def P_plus():
    return capsule(0, 200, 0, 460, 62) + capsule(-130, 330, 130, 330, 62)

def P_equals():
    return capsule(-130, 260, 130, 260, 58) + capsule(-130, 400, 130, 400, 58)

def P_slash():
    return capsule(-90, 40, 90, 660, 64)

def P_backslash():
    return capsule(-90, 660, 90, 40, 64)

def P_lt():
    return capsule(80, 190, -80, 330, 62) + capsule(-80, 330, 80, 470, 62)

def P_gt():
    return capsule(-80, 190, 80, 330, 62) + capsule(80, 330, -80, 470, 62)

def P_percent():
    return (ring(-60, 530, 62, 62, 40) + ring(60, 170, 62, 62, 40)
            + capsule(-90, 60, 90, 640, 58))

def P_underscore():
    return capsule(-140, -60, 140, -60, 60)

def P_pipe():
    return capsule(0, 40, 0, 660, 60)

def P_amp():
    c = ring(-60, 530, 80, 80, 52) + ring(0, 300, 120, 150, 52)
    c += capsule(60, 180, 130, 300, 52)
    return c

def P_dollar():
    c = band_arc(0, 500, 115, 125, 200, 20) + band_arc(0, 220, 140, 150, 160, -20)
    c += capsule(0, 60, 0, 660, 46)
    return c

def P_star():
    c = []
    import itertools
    for k in range(5):
        a = rad(90 + k*72); b = rad(90 + k*72 + 180)
        c += capsule(0, 350, 150*math.cos(a), 350+150*math.sin(a), 34)
    return c

# ------------------------------------------------------------------ ACENTOS
def accent_acute(cx, ty):
    return capsule(cx-34, ty, cx+36, ty+88, 44)

def accent_grave(cx, ty):
    return capsule(cx+34, ty, cx-36, ty+88, 44)

def accent_circ(cx, ty):
    return capsule(cx-52, ty, cx, ty+84, 42) + capsule(cx, ty+84, cx+52, ty, 42)

def accent_diaer(cx, ty):
    return disc(cx-46, ty+44, 44) + disc(cx+46, ty+44, 44)

def accent_tilde(cx, ty):
    return (capsule(cx-80, ty+34, cx-25, ty+74, 38)
            + capsule(cx-25, ty+74, cx+25, ty+28, 38)
            + capsule(cx+25, ty+28, cx+80, ty+68, 38))

def accent_cedilla(cx, bot):
    return capsule(cx-4, bot+20, cx-30, bot-70, 38) + disc(cx-34, bot-82, 32)

SIMPLE = {}
for ch, fn in {
    'A': U_A, 'B': U_B, 'C': U_C, 'D': U_D, 'E': U_E, 'F': U_F, 'G': U_G, 'H': U_H, 'I': U_I,
    'J': U_J, 'K': U_K, 'L': U_L, 'M': U_M, 'N': U_N, 'O': U_O, 'P': U_P, 'Q': U_Q, 'R': U_R,
    'S': U_S, 'T': U_T, 'U': U_U, 'V': U_V, 'W': U_W, 'X': U_X, 'Y': U_Y, 'Z': U_Z,
    'a': L_a, 'b': L_b, 'c': L_c, 'd': L_d, 'e': L_e, 'f': L_f, 'g': L_g, 'h': L_h, 'i': L_i,
    'j': L_j, 'k': L_k, 'l': L_l, 'm': L_m, 'n': L_n, 'o': L_o, 'p': L_p, 'q': L_q, 'r': L_r,
    's': L_s, 't': L_t, 'u': L_u, 'v': L_v, 'w': L_w, 'x': L_x, 'y': L_y, 'z': L_z,
    '0': N_0, '1': N_1, '2': N_2, '3': N_3, '4': N_4, '5': N_5, '6': N_6, '7': N_7, '8': N_8, '9': N_9,
    '.': P_period, ',': P_comma, ':': P_colon, ';': P_semicolon, '!': P_exclam, '?': P_question,
    '\u00a1': P_iexclam, '\u00bf': P_iquestion, "'": P_quote, '"': P_dquote,
    '(': P_lparen, ')': P_rparen, '[': P_lbracket, ']': P_rbracket,
    '-': P_hyphen, '+': P_plus, '=': P_equals, '/': P_slash, '\\': P_backslash,
    '<': P_lt, '>': P_gt, '%': P_percent, '_': P_underscore, '|': P_pipe,
    '&': P_amp, '$': P_dollar, '*': P_star,
}.items():
    SIMPLE[ch] = fn

# acentos: (base, tipo)
ACCENTED = {
    # lowercase Latin-1
    'á': ('a', 'acute'), 'à': ('a', 'grave'), 'â': ('a', 'circ'), 'ä': ('a', 'diaer'), 'ã': ('a', 'tilde'),
    'é': ('e', 'acute'), 'è': ('e', 'grave'), 'ê': ('e', 'circ'), 'ë': ('e', 'diaer'),
    'í': ('i', 'acute'), 'ì': ('i', 'grave'), 'î': ('i', 'circ'), 'ï': ('i', 'diaer'),
    'ó': ('o', 'acute'), 'ò': ('o', 'grave'), 'ô': ('o', 'circ'), 'ö': ('o', 'diaer'), 'õ': ('o', 'tilde'),
    'ú': ('u', 'acute'), 'ù': ('u', 'grave'), 'û': ('u', 'circ'), 'ü': ('u', 'diaer'),
    'ñ': ('n', 'tilde'), 'ç': ('c', 'cedilla'), 'ý': ('y', 'acute'), 'ÿ': ('y', 'diaer'),
    # uppercase
    'Á': ('A', 'acute'), 'À': ('A', 'grave'), 'Â': ('A', 'circ'), 'Ä': ('A', 'diaer'), 'Ã': ('A', 'tilde'),
    'É': ('E', 'acute'), 'È': ('E', 'grave'), 'Ê': ('E', 'circ'), 'Ë': ('E', 'diaer'),
    'Í': ('I', 'acute'), 'Ì': ('I', 'grave'), 'Î': ('I', 'circ'), 'Ï': ('I', 'diaer'),
    'Ó': ('O', 'acute'), 'Ò': ('O', 'grave'), 'Ô': ('O', 'circ'), 'Ö': ('O', 'diaer'), 'Õ': ('O', 'tilde'),
    'Ú': ('U', 'acute'), 'Ù': ('U', 'grave'), 'Û': ('U', 'circ'), 'Ü': ('U', 'diaer'),
    'Ñ': ('N', 'tilde'), 'Ç': ('C', 'cedilla'), 'Ý': ('Y', 'acute'), 'Ÿ': ('Y', 'diaer'),
}

def bbox(contours):
    xs, ys = [], []
    for segs in contours:
        for (p0, c1, c2, p1) in segs:
            for t in (0, 0.25, 0.5, 0.75, 1.0):
                mt = 1-t
                x = mt**3*p0[0] + 3*mt*mt*t*c1[0] + 3*mt*t*t*c2[0] + t**3*p1[0]
                y = mt**3*p0[1] + 3*mt*mt*t*c1[1] + 3*mt*t*t*c2[1] + t**3*p1[1]
                xs.append(x); ys.append(y)
    return min(xs), min(ys), max(xs), max(ys)

def build_raw(ch):
    if ch in SIMPLE:
        return SIMPLE[ch]()
    if ch in ACCENTED:
        base, kind = ACCENTED[ch]
        if base == 'i':
            cs = capsule(0, B, 0, X)  # i sin punto: el acento reemplaza al punto
        elif base == 'j':
            cs = capsule(0, X, 0, -38) + band_arc(-80, -38, 80, 80, 0, -165)
        else:
            cs = SIMPLE[base]()
        xmin, ymin, xmax, ymax = bbox(cs)
        cx = (xmin + xmax) / 2.0
        if kind == 'cedilla':
            cs = cs + accent_cedilla(cx, ymin)
        else:
            ty = ymax + 20
            fn = {'acute': accent_acute, 'grave': accent_grave, 'circ': accent_circ,
                  'diaer': accent_diaer, 'tilde': accent_tilde}[kind]
            cs = cs + fn(cx, ty)
        return cs
    raise KeyError(ch)

SPACE_ADV = 300

def normalized(ch):
    """Devuelve (contours desplazados, advance, bbox)."""
    if ch == ' ':
        return [], SPACE_ADV, None
    cs = build_raw(ch)
    xmin, ymin, xmax, ymax = bbox(cs)
    dx = SB - xmin
    out = []
    for segs in cs:
        out.append([((p0[0]+dx, p0[1]), (c1[0]+dx, c1[1]), (c2[0]+dx, c2[1]), (p1[0]+dx, p1[1]))
                    for (p0, c1, c2, p1) in segs])
    adv = int(round(xmax + dx + SB))
    return out, adv, (xmin+dx, ymin, xmax+dx, ymax)

def svg_path(contours, flip_y=None, scale=1.0, ox=0.0, oy=0.0):
    parts = []
    for segs in contours:
        def X(p): return ox + p[0]*scale
        def Y(p): return oy + ((flip_y - p[1]*scale) if flip_y is not None else p[1]*scale)
        p0 = segs[0][0]
        parts.append(f"M {X(p0):.1f} {Y(p0):.1f}")
        for (a, c1, c2, b) in segs:
            parts.append(f"C {X(c1):.1f} {Y(c1):.1f} {X(c2):.1f} {Y(c2):.1f} {X(b):.1f} {Y(b):.1f}")
        parts.append("Z")
    return " ".join(parts)

def build_ttf(path, family="MatchBallance Display"):
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.pens.cu2quPen import Cu2QuPen

    chars = [' '] + sorted([c for c in list(SIMPLE.keys()) + list(ACCENTED.keys())])
    cmap = {ord(c): c for c in chars}
    names = {'.notdef': 'uni0000'}
    for c in chars:
        name = 'space' if c == ' ' else 'uni%04X' % ord(c)
        names[c] = name
    glyph_order = ['.notdef'] + [names[c] for c in chars]

    glyphs = {}
    metrics = {}
    cmap_final = {}
    # .notdef: rounded box
    nd = capsule(250, 40, 250, 660, 70) + capsule(100, 350, 400, 350, 0.01)
    pen = TTGlyphPen(None)
    cpen = Cu2QuPen(pen, max_err=1.0)
    for segs in nd:
        (p0, _, _, _) = segs[0]
        cpen.moveTo((p0[0], p0[1]))
        for (a, c1, c2, b) in segs:
            cpen.curveTo((c1[0], c1[1]), (c2[0], c2[1]), (b[0], b[1]))
        cpen.closePath()
    glyphs['.notdef'] = pen.glyph()
    metrics['.notdef'] = (500, 30)

    for c in chars:
        cs, adv, bb = normalized(c)
        pen = TTGlyphPen(None)
        cpen = Cu2QuPen(pen, max_err=1.0, reverse_direction=False)
        for segs in cs:
            p0 = segs[0][0]
            cpen.moveTo((p0[0], p0[1]))
            for (a, c1, c2, b) in segs:
                cpen.curveTo((c1[0], c1[1]), (c2[0], c2[1]), (b[0], b[1]))
            cpen.closePath()
        glyphs[names[c]] = pen.glyph()
        lsb = 0 if bb is None else int(round(bb[0]))
        metrics[names[c]] = (adv, lsb)
        cmap_final[ord(c)] = names[c]

    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(glyph_order)
    fb.setupCharacterMap(cmap_final)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=900, descent=-240, lineGap=0)
    fb.setupNameTable({
        "familyName": family,
        "styleName": "Regular",
        "uniqueFontIdentifier": family.replace(" ", "") + "-Regular-1.000",
        "fullName": family + " Regular",
        "psName": family.replace(" ", "") + "-Regular",
        "version": "Version 1.000",
    })
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-240, sTypoLineGap=0,
                usWinAscent=900, usWinDescent=240, sxHeight=500, sCapHeight=700,
                achVendID="MBAL", fsType=0)
    fb.setupPost()
    try:
        fb.setupMaxp()
    except Exception:
        pass
    fb.save(path)
    return len(chars)

if __name__ == "__main__":
    outdir = os.path.join('Temp', 'typo') if os.path.isdir(os.path.join('Temp','typo')) else '.'
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if cmd == "sheet":
        # hoja de especimen SVG (y-down)
        rows = [
            "MATCHBALLANCE",
            "ABCDEFGHIJKLM",
            "NOPQRSTUVWXYZ",
            "abcdefghijklm",
            "nopqrstuvwxyz",
            "0123456789 .,:;!?¡¿()[]-+=/\u005c<>%_|&$*",
            "áéíóúüñàèìòùâêîôûäëïöç",
            "ÁÉÍÓÚÜÑÇÀÈÌÒÙÂÊÎÔÛÄËÏÖ",
            "Elegí tus power-ups x2 +1 100 GOLD",
        ]
        scale, x0, y0, lh = 0.27, 40, 220, 280
        W = 2400
        H = y0 + lh*len(rows) - 100
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
                 f'<rect width="100%" height="100%" fill="#1A0E10"/>']
        for ri, text in enumerate(rows):
            x = x0
            base_y = y0 + ri*lh
            for ch in text:
                cs, adv, bb = normalized(ch)
                if cs:
                    d = svg_path(cs, flip_y=base_y, scale=scale, ox=x, oy=0)
                    col = "#09A9B0" if ri in (2, 4, 7) else "#F17B10"
                    parts.append(f'<path d="{d}" fill="{col}"/>')
                x += adv*scale
        parts.append('</svg>')
        open(os.path.join(outdir, 'sheet.svg'), 'w', encoding='utf-8').write('\n'.join(parts))
        print("sheet.svg written")
    elif cmd == "ttf":
        if len(sys.argv) > 2:
            ttf = sys.argv[2]
        else:
            ttf = os.path.join("Assets", "Fonts", "MatchBallance", "MatchBallanceDisplay-Regular.ttf")
        os.makedirs(os.path.dirname(os.path.abspath(ttf)), exist_ok=True)
        n = build_ttf(ttf)
        print("ttf written", ttf, "glyphs:", n)
    elif cmd == "json":
        print(json.dumps(sorted(normalized(c)[1] for c in SIMPLE)))
EOF_MARKER = None
