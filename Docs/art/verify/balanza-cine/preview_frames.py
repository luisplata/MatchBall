"""Offline analytic preview of BalanceResultCinematics poses (NOT Play captures).

Ports Evaluate()/Rig.Apply() from Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs
into Python, checks the design's reference values and rest endpoints, and renders schematic
frames of the balance rig (stem, beam, pans, balls) in board-local coordinates (x right, y up)
about the pan midpoint pivot. Run from the repo root:

    python Docs/art/verify/balanza-cine/preview_frames.py
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "previews")
W, H = 640, 640
BG = (17, 22, 36)
GRID = (38, 46, 70)
INK = (232, 236, 246)
DIM = (120, 132, 160)
ACCENT = {"Imbalance": (255, 138, 101), "Overflow": (255, 214, 102), "Objective": (110, 231, 183)}
BALLS = [(66, 133, 244), (234, 67, 53), (52, 168, 83), (251, 188, 5)]


def out_quad(x):
    return 1.0 - (1.0 - x) * (1.0 - x)


def out_cubic(x):
    return 1.0 - (1.0 - x) ** 3


def out_back(x):
    c1 = 1.70158
    c3 = c1 + 1.0
    t = x - 1.0
    return 1.0 + c3 * t ** 3 + c1 * t ** 2


def evaluate(cause, p, sign=1.0):
    """Mirror of Rig.Evaluate: returns (angle_deg, sx, sy, dx, dy)."""
    p = min(1.0, max(0.0, p))
    if p <= 0.0 or p >= 1.0:
        return (0.0, 1.0, 1.0, 0.0, 0.0)
    if cause == "Overflow":
        if p < 0.12:
            u = out_quad(p / 0.12)
            return (0.0, 1 - 0.015 * u, 1 + 0.03 * u, 0.0, 0.05 * u)
        if p < 0.40:
            k = ((p - 0.12) / 0.28) ** 2
            return (0.0, 0.985 + 0.075 * k, 1.03 - 0.19 * k, math.sin(p * 80) * 0.045 * k, 0.05 - 0.50 * k)
        if p < 0.55:
            return (0.0, 1.06, 0.84, math.sin(p * 80) * 0.055, -0.45)
        if p < 0.84:
            v = (p - 0.55) / 0.29
            cubic = out_cubic(v)
            return (0.0, 1.06 - 0.06 * cubic, 0.84 + 0.16 * out_back(v),
                    math.sin(p * 80) * 0.045 * (1 - v) ** 2, -0.45 * (1 - cubic))
        v = (p - 0.84) / 0.16
        return (0.0, 1.0, 1.0 - 0.02 * math.sin(math.pi * v), 0.0, 0.0)
    if cause == "Objective":
        w = math.sin(math.pi * p)
        dy = 0.55 * w
        if p > 0.55:
            dy -= 0.12 * math.sin(math.pi * (p - 0.55) / 0.45)
        return (6.0 * math.sin(2 * math.pi * p) * w, 1 + 0.05 * w, 1 + 0.09 * w, 0.0, dy)
    # Imbalance
    if p < 0.12:
        return (-5.0 * out_quad(p / 0.12) * sign, 1.0, 1.0, 0.0, 0.0)
    if p < 0.48:
        k = ((p - 0.12) / 0.36) ** 2
        return ((-5.0 + 72.0 * k) * sign, 1.0, 1.0, 0.0, -1.25 * k)
    if p < 0.62:
        return (67.0 * sign, 1.0, 1.0, 0.0, -1.25)
    inv = 1.0 - (p - 0.62) / 0.38
    return (67.0 * inv * inv * sign, 1.0, 1.0, 0.0, -1.25 * inv * inv)


def check_reference_values():
    """Reference checks from design section 6.4 plus exact rest endpoints and continuity."""
    a, sx, sy, dx, dy = evaluate("Imbalance", 0.12)
    assert abs(a + 5) < 1e-4 and abs(dy) < 1e-6, (a, dy)
    a, _, _, _, dy = evaluate("Imbalance", 0.48)
    assert abs(a - 67) < 1e-4 and abs(dy + 1.25) < 1e-6, (a, dy)
    a, _, _, _, dy = evaluate("Imbalance", 0.48, -1)
    assert abs(a + 67) < 1e-4 and abs(dy + 1.25) < 1e-6, (a, dy)
    sx, sy, dx, dy = evaluate("Overflow", 0.40)[1:]
    assert abs(sx - 1.06) < 1e-4 and abs(sy - 0.84) < 1e-4 and abs(dy + 0.45) < 1e-4, (sx, sy, dy)
    a, sx, sy, _, dy = evaluate("Objective", 0.25)
    assert abs(sy - 1.0636) < 1e-3 and abs(dy - 0.3889) < 1e-3 and abs(a - 4.2426) < 1e-3, (a, sy, dy)
    a, _, _, _, dy = evaluate("Objective", 0.75)
    assert abs(a + 4.2426) < 1e-3 and abs(dy - 0.271) < 2e-3, (a, dy)
    for cause in ("Imbalance", "Overflow", "Objective"):
        for p in (0.0, 1.0, 1.0000001, -0.01):
            assert evaluate(cause, p)[1:] == (1.0, 1.0, 0.0, 0.0) and evaluate(cause, p)[0] == 0.0
        prev = evaluate(cause, 0.0)
        for i in range(1, 1001):
            cur = evaluate(cause, i / 1000.0)
            assert abs(cur[0] - prev[0]) < 4.0 and abs(cur[1] - prev[1]) < 0.02 and abs(cur[2] - prev[2]) < 0.02
            assert abs(cur[4] - prev[4]) < 0.02, (cause, i, cur, prev)
            prev = cur


# Rig schematic in board units (pivot at origin, +y is board up). 1 unit ~ 110 px.
PX = 110.0
STEM_TOP = (0.0, 2.1)
BEAM_L = (-1.05, 0.0)
BEAM_R = (1.05, 0.0)
PAN_DROP = -0.55
STEM_BASE = (0.0, PAN_DROP)


def to_screen(world):
    return (W / 2 + world[0] * PX, H / 2 + 150 - world[1] * PX)


def transformed(point, pose, pivot=(0.0, 0.0)):
    angle, sx, sy, dx, dy = pose
    lx, ly = (point[0] - pivot[0]) * sx, (point[1] - pivot[1]) * sy
    r = math.radians(angle)
    rx = lx * math.cos(r) - ly * math.sin(r)
    ry = lx * math.sin(r) + ly * math.cos(r)
    return (pivot[0] + rx + dx, pivot[1] + ry + dy)


def draw_rig(draw, pose, ghost=False, balls=(3, 1)):
    color = DIM if ghost else INK
    stem = [to_screen(transformed(STEM_TOP, pose)), to_screen(transformed(STEM_BASE, pose))]
    beam = [to_screen(transformed(BEAM_L, pose)), to_screen(transformed(BEAM_R, pose))]
    draw.line(stem, fill=color, width=3 if not ghost else 1)
    draw.line(beam, fill=color, width=5 if not ghost else 1)
    for side, n in ((-1, balls[0]), (1, balls[1])):
        pan_pt = (side * 1.05, PAN_DROP)
        pan_world = transformed(pan_pt, pose)
        px_, py_ = to_screen(pan_world)
        pan_rot = pose[0]
        # Pan tray: short bar perpendicular to the rig's own up, rotated with the rig.
        half = 0.42 * PX * pose[1]
        r = math.radians(pan_rot)
        d = (half * math.cos(r), -half * math.sin(r))
        draw.line([(px_ - d[0], py_ - d[1]), (px_ + d[0], py_ + d[1])], fill=ACCENT_COLOR[0] if not ghost else DIM,
                  width=5 if not ghost else 1)
        if ghost:
            continue
        rr = 0.14 * PX
        for i in range(n):
            layer = 0 if i < 2 else 1
            ox = ((i % 2) - 0.5) * 2 * rr * 0.75 if n > 1 else 0.0
            cx = px_ + ox
            cy = py_ - rr - layer * 2 * rr * 0.9
            draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=BALLS[(i + (0 if side < 0 else 2)) % 4],
                         outline=INK, width=1)


ACCENT_COLOR = [INK]

FRAMES = [
    ("01_imbalance_p0.06_anticipation", "Imbalance", 0.06, 1.0),
    ("02_imbalance_p0.30_fall", "Imbalance", 0.30, 1.0),
    ("03_imbalance_p0.48_hold", "Imbalance", 0.48, 1.0),
    ("04_imbalance_p0.55_hold", "Imbalance", 0.55, 1.0),
    ("05_imbalance_p0.80_recover", "Imbalance", 0.80, 1.0),
    ("06_overflow_p0.08_swell", "Overflow", 0.08, 1.0),
    ("07_overflow_p0.30_squash", "Overflow", 0.30, 1.0),
    ("08_overflow_p0.48_hold_rattle", "Overflow", 0.48, 1.0),
    ("09_overflow_p0.70_rebound", "Overflow", 0.70, 1.0),
    ("10_overflow_p0.92_settle", "Overflow", 0.92, 1.0),
    ("11_objective_p0.25_lift", "Objective", 0.25, 1.0),
    ("12_objective_p0.50_top", "Objective", 0.50, 1.0),
    ("13_objective_p0.75_landing", "Objective", 0.75, 1.0),
]

DURATION = {"Imbalance": 0.85, "Overflow": 0.80, "Objective": 0.75}


def render_frame(name, cause, p, sign):
    pose = evaluate(cause, p, sign)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=GRID)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=GRID)
    try:
        title = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
        small = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 14)
    except OSError:
        title = small = ImageFont.load_default()
    ACCENT_COLOR[0] = ACCENT.get(cause, INK)
    # Board root frame + authored pan midpoint pivot marker.
    px_, py_ = to_screen((0.0, 0.0))
    d.rectangle([px_ - 1.55 * PX, py_ - 2.55 * PX, px_ + 1.55 * PX, py_ + 1.0 * PX], outline=(60, 72, 104), width=2)
    d.line([(px_ - 10, py_), (px_ + 10, py_)], fill=DIM)
    d.line([(px_, py_ - 10), (px_, py_ + 10)], fill=DIM)
    # Ghost rest pose (only when the pose is visibly away from rest).
    draw_rig(d, (0.0, 1.0, 1.0, 0.0, 0.0), ghost=True)
    draw_rig(d, pose, balls=(3, 1) if cause != "Imbalance" else (4, 1))
    d.text((18, 14), f"{cause}  p={p:.2f}  t={p * DURATION[cause]:.3f}s", font=title, fill=INK)
    d.text((18, 42), f"angle={pose[0]:+.2f}deg  sx={pose[1]:.3f}  sy={pose[2]:.3f}  dx={pose[3]:+.3f}  dy={pose[4]:+.3f}",
           font=small, fill=ACCENT_COLOR[0])
    d.text((18, H - 46), "OFFLINE ANALYTIC PREVIEW from Evaluate() formulas", font=small, fill=ACCENT_COLOR[0])
    d.text((18, H - 26), "NOT a Play capture: no game art, camera or HUD is rendered here", font=small, fill=DIM)
    img.save(os.path.join(OUT, name + ".png"))


def main():
    check_reference_values()
    os.makedirs(OUT, exist_ok=True)
    for name, cause, p, sign in FRAMES:
        render_frame(name, cause, p, sign)
    print("reference checks OK; rendered", len(FRAMES), "frames to", OUT)
    for cause in ("Imbalance", "Overflow", "Objective"):
        print("===", cause)
        for _, c, p, sign in FRAMES:
            if c == cause:
                a, sx, sy, dx, dy = evaluate(cause, p, sign)
                print(f"p={p:.2f} t={p * DURATION[cause]:.3f}s angle={a:+.3f} sx={sx:.4f} sy={sy:.4f} dx={dx:+.4f} dy={dy:+.4f}")


if __name__ == "__main__":
    main()
