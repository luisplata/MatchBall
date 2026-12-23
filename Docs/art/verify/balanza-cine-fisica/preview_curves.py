"""Offline analytic check of the `balanza-cine-fisica` DOTween curves (NOT Play captures).

Ports Evaluate()/DetachProgress() from Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs
(P2, commit 6db2d69) into Python, checks the reference values of design #4927 §4.3, rest/hold
endpoints and continuity at step 0.001, and renders schematic rig frames of the DOTween-owned pose
(stem, pans, beam, balls). At/after the detach point the spilling pan and its balls are drawn as a
dashed ghost at their last DOTween pose, labelled "detached -> Physics2D" (the real motion after
detach is runtime physics, verified only by the Play smoke).

Run from the repo root:

    python Docs/art/verify/balanza-cine-fisica/preview_curves.py
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "previews")
W, H = 720, 620
BG = (17, 22, 36)
GRID = (38, 46, 70)
INK = (232, 236, 246)
DIM = (120, 132, 160)
ACCENT = {"Imbalance": (255, 138, 101), "Overflow": (255, 214, 102), "Objective": (110, 231, 183)}
BALLS = [(66, 133, 244), (234, 67, 53), (52, 168, 83), (251, 188, 5)]

IMBALANCE_SECONDS, OVERFLOW_SECONDS, OBJECTIVE_SECONDS = 1.50, 1.40, 1.00
TILT_SECONDS, SQUASH_SECONDS = 0.45, 0.35
TILT_END = TILT_SECONDS / IMBALANCE_SECONDS      # 0.30
SQUASH_END = SQUASH_SECONDS / OVERFLOW_SECONDS   # 0.25


def clamp01(x):
    return max(0.0, min(1.0, x))


def out_quad(x):
    return 1.0 - (1.0 - x) * (1.0 - x)


def rest():
    return dict(angle=0.0, sx=1.0, sy=1.0, dx=0.0, dy=0.0)


def evaluate(cause, p, sign=1.0):
    p = clamp01(p)
    if p <= 0.0:
        return rest()
    if cause == "Overflow":
        return evaluate_overflow(p)
    if cause == "Objective":
        return evaluate_objective(p)
    return evaluate_imbalance(p, sign)


def evaluate_imbalance(p, sign=1.0):
    if p >= TILT_END:
        angle, dy = 67.0, -1.25
    else:
        tp = p / TILT_END
        if tp < 0.15:
            angle, dy = -5.0 * out_quad(tp / 0.15), 0.0
        else:
            k = ((tp - 0.15) / 0.85) ** 2
            angle, dy = -5.0 + 72.0 * k, -1.25 * k
    return dict(angle=angle * sign, sx=1.0, sy=1.0, dx=0.0, dy=dy)


def evaluate_overflow(p):
    if p >= SQUASH_END:
        return dict(angle=0.0, sx=1.06, sy=0.84, dx=0.0, dy=-0.45)
    tp = p / SQUASH_END
    if tp < 0.15:
        u = out_quad(tp / 0.15)
        sx, sy, dy, dx = 1.0 - 0.015 * u, 1.0 + 0.03 * u, 0.05 * u, 0.0
    else:
        k = ((tp - 0.15) / 0.85) ** 2
        sx = 0.985 + 0.075 * k
        sy = 1.03 - 0.19 * k
        dy = 0.05 - 0.50 * k
        dx = math.sin(p * 140.0) * 0.05 * k * clamp01((1.0 - tp) / 0.15)
    return dict(angle=0.0, sx=sx, sy=sy, dx=dx, dy=dy)


def evaluate_objective(p):
    w = math.sin(math.pi * p)
    dy = 0.55 * w
    if p > 0.55:
        dy -= 0.12 * math.sin(math.pi * (p - 0.55) / 0.45)
    return dict(angle=6.0 * math.sin(2.0 * math.pi * p) * w,
                sx=1.0 + 0.05 * w, sy=1.0 + 0.09 * w, dx=0.0, dy=dy)


def detach_progress(cause):
    if cause == "Imbalance":
        return TILT_END
    if cause == "Overflow":
        return SQUASH_END
    return 1.0


def check(name, got, want, tol=1e-4):
    ok = abs(got - want) <= tol
    lines.append("%-4s %-42s got=%-10.5f want=%-10.5f" % ("PASS" if ok else "FAIL", name, got, want))
    return ok


lines = []


def section(title):
    lines.append("")
    lines.append("== " + title + " ==")


section("Constants")
ok = True
ok &= check("ImbalanceSeconds", IMBALANCE_SECONDS, 1.50)
ok &= check("OverflowSeconds", OVERFLOW_SECONDS, 1.40)
ok &= check("ObjectiveSeconds", OBJECTIVE_SECONDS, 1.00)
ok &= check("TiltSeconds", TILT_SECONDS, 0.45)
ok &= check("SquashSeconds", SQUASH_SECONDS, 0.35)
ok &= check("DetachProgress(Imbalance)", detach_progress("Imbalance"), 0.30)
ok &= check("DetachProgress(Overflow)", detach_progress("Overflow"), 0.25)
ok &= check("DetachProgress(Objective)", detach_progress("Objective"), 1.0)

section("Imbalance (sign=+1): design #4927 §4.3 checks")
ref = [
    (0.045, -5.0, 0.0, "p=0.045 (tp=0.15 anticipation)"),
    (0.150, 7.2, -0.212, "p=0.15 (tp=0.5 fall)"),
    (0.300, 67.0, -1.25, "p=0.30 (detach hold)"),
    (0.500, 67.0, -1.25, "p=0.5 (hold)"),
    (1.000, 67.0, -1.25, "p=1 (hold, no recovery)"),
]
for p, ang, dy, label in ref:
    pose = evaluate("Imbalance", p, 1.0)
    ok &= check(label + " angle", pose["angle"], ang, 0.11 if p == 0.150 else 1e-4)
    ok &= check(label + " dy", pose["dy"], dy, 0.001 if p == 0.150 else 1e-4)
mirror = evaluate("Imbalance", 0.30, -1.0)
ok &= check("sign=-1 mirrors angle", mirror["angle"], -67.0)
ok &= check("sign=-1 keeps dy", mirror["dy"], -1.25)
prev = evaluate("Imbalance", 0.0, 1.0)
ok &= check("p=0 exact rest angle", prev["angle"], 0.0)
ok &= check("p=0 exact rest sx", prev["sx"], 1.0)
ok &= check("p=0 exact rest sy", prev["sy"], 1.0)
ok &= check("p=0 exact rest dy", prev["dy"], 0.0)

section("Overflow: design #4927 §4.3 checks")
ref = [
    (0.25, 1.06, 0.84, -0.45, 0.0, "p=0.25 (detach hold)"),
    (0.50, 1.06, 0.84, -0.45, 0.0, "p=0.5 (hold)"),
    (1.00, 1.06, 0.84, -0.45, 0.0, "p=1 (hold, no rebound)"),
]
for p, sx, sy, dy, dx, label in ref:
    pose = evaluate("Overflow", p)
    ok &= check(label + " sx", pose["sx"], sx)
    ok &= check(label + " sy", pose["sy"], sy)
    ok &= check(label + " dy", pose["dy"], dy)
    ok &= check(label + " dx", pose["dx"], dx)
swell = evaluate("Overflow", 0.15 * SQUASH_END)
ok &= check("swell peak sx (tp=0.15)", swell["sx"], 0.985)
ok &= check("swell peak sy (tp=0.15)", swell["sy"], 1.03)
ok &= check("swell peak dy (tp=0.15)", swell["dy"], 0.05)
mid = evaluate("Overflow", 0.5 * SQUASH_END)
k = ((0.5 - 0.15) / 0.85) ** 2
ok &= check("squash mid sx (p=0.125)", mid["sx"], 0.985 + 0.075 * k)
ok &= check("squash mid sy (p=0.125)", mid["sy"], 1.03 - 0.19 * k)
ok &= check("squash mid dy (p=0.125)", mid["dy"], 0.05 - 0.50 * k)
ok &= check("squash mid dx (rattle, p=0.125)", mid["dx"],
            math.sin(0.125 * 140.0) * 0.05 * k * clamp01((1.0 - 0.5) / 0.15))
ok &= check("p=0 exact rest", evaluate("Overflow", 0.0)["sy"], 1.0)

section("Objective: design #4927 §4.3 checks (unchanged curve)")
for p, sy, dy, ang, label in [
    (0.25, 1.0 + 0.09 * math.sin(math.pi * 0.25), 0.55 * math.sin(math.pi * 0.25),
     6.0 * math.sin(2 * math.pi * 0.25) * math.sin(math.pi * 0.25), "p=0.25"),
    (0.50, 1.09, 0.55, 0.0, "p=0.50 (top)"),
    (0.75, 1.0 + 0.09 * math.sin(math.pi * 0.75),
     0.55 * math.sin(math.pi * 0.75) - 0.12 * math.sin(math.pi * 0.20 / 0.45),
     6.0 * math.sin(2 * math.pi * 0.75) * math.sin(math.pi * 0.75), "p=0.75 (landing)"),
]:
    pose = evaluate("Objective", p)
    ok &= check(label + " sy", pose["sy"], sy)
    ok &= check(label + " dy", pose["dy"], dy)
    ok &= check(label + " angle", pose["angle"], ang)
end = evaluate("Objective", 1.0)
for key, want in (("angle", 0.0), ("sx", 1.0), ("sy", 1.0), ("dy", 0.0)):
    ok &= check("p=1 rest " + key, end[key], want)

section("Continuity at p step 0.001 (max |delta| per cause)")
for cause in ("Imbalance", "Overflow", "Objective"):
    max_da = max_ds = max_dp = 0.0
    prev = evaluate(cause, 0.0, 1.0)
    n = 1000
    for i in range(1, n + 1):
        cur = evaluate(cause, i / n, 1.0)
        max_da = max(max_da, abs(cur["angle"] - prev["angle"]))
        max_ds = max(max_ds, abs(cur["sx"] - prev["sx"]), abs(cur["sy"] - prev["sy"]))
        max_dp = max(max_dp, abs(cur["dx"] - prev["dx"]), abs(cur["dy"] - prev["dy"]))
        prev = cur
    lines.append("%-4s %-10s max|dAngle|=%.4f deg max|dScale|=%.5f max|dShift|=%.5f" %
                 ("PASS" if max_da < 1.0 and max_ds < 0.01 and max_dp < 0.02 else "FAIL",
                  cause, max_da, max_ds, max_dp))
    ok &= max_da < 1.0 and max_ds < 0.01 and max_dp < 0.02

section("Summary")
lines.append("RESULT: " + ("PASS" if ok else "FAIL"))


# ---- schematic frames (offline analytic preview of the DOTween pose; NOT Play) ----
def map_pt(x, y):
    return (W * 0.50 + x * 58.0, H * 0.66 - y * 58.0)


def xf(pose, x, y):
    lx, ly = x * pose["sx"], y * pose["sy"]
    a = math.radians(pose["angle"])
    rx = lx * math.cos(a) - ly * math.sin(a)
    ry = lx * math.sin(a) + ly * math.cos(a)
    return (rx + pose["dx"], ry + pose["dy"])


def draw_frame(cause, p, filename):
    pose = evaluate(cause, p, 1.0)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
        small = ImageFont.truetype("arial.ttf", 14)
    except Exception:
        font = small = ImageFont.load_default()
    for gx in range(-6, 7):
        d.line([map_pt(gx, -7), map_pt(gx, 5)], fill=GRID)
    for gy in range(-7, 6):
        d.line([map_pt(-6, gy), map_pt(6, gy)], fill=GRID)

    # Rig in board-local coordinates about the pan-midpoint pivot: stem from pivot down, pans apart.
    stem_a, stem_b = (0.0, 0.0), (0.0, -3.0)
    pan_l, pan_r = (-2.3, 1.0), (2.3, 1.0)
    balls = [(-2.3, 1.9), (-2.3, 2.55), (2.3, 1.9), (2.3, 2.55)]
    detached = cause != "Objective" and p >= detach_progress(cause) - 1e-9
    dash = DIM

    def line(a, b, color, width=5):
        d.line([map_pt(*xf(pose, *a)), map_pt(*xf(pose, *b))], fill=color, width=width)

    def dot(c, radius, color, outline=None):
        cx, cy = map_pt(*xf(pose, *c))
        d.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=color, outline=outline, width=2)

    # stem (always owned by the beat)
    line(stem_a, stem_b, INK, 7)
    dot(stem_a, 7, ACCENT[cause])
    # beam: on detach the spilling (left) end is cut to the midpoint between the pans
    if detached:
        mid = (0.0, 1.0)
        line(pan_r, mid, DIM, 3)
        line(mid, pan_l, dash, 2)
    else:
        line(pan_l, pan_r, INK, 3)
    # right pan and its balls (owned by the beat)
    dot(pan_r, 22, (90, 100, 130), INK)
    for i, b in enumerate(balls):
        if b[0] > 0:
            dot(b, 12, BALLS[i % 4])
    # left pan and its balls
    if detached:
        cx, cy = map_pt(*xf(pose, *pan_l))
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=ACCENT[cause], width=3)
        for i, b in enumerate(balls):
            if b[0] < 0:
                cx, cy = map_pt(*xf(pose, *b))
                d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=ACCENT[cause], width=2)
    else:
        dot(pan_l, 22, (90, 100, 130), INK)
        for i, b in enumerate(balls):
            if b[0] < 0:
                dot(b, 12, BALLS[i % 4])

    d.rectangle([0, 0, W, 66], fill=(10, 14, 24))
    d.text((16, 10), "balanza-cine-fisica  |  %s  p=%.2f  (t=%.2f s)" %
           (cause, p, p * {"Imbalance": IMBALANCE_SECONDS, "Overflow": OVERFLOW_SECONDS,
                           "Objective": OBJECTIVE_SECONDS}[cause]), fill=INK, font=font)
    d.text((16, 38), "offline ANALYTIC preview of the DOTween pose - NOT a Play capture", fill=DIM, font=small)
    if detached:
        d.text((16, H - 44), "detached side (dashed): pan + its balls are owned by Physics2D from here on", fill=ACCENT[cause], font=small)
    d.text((16, H - 24), "angle=%.2f  sx=%.3f  sy=%.3f  dx=%.3f  dy=%.3f" %
           (pose["angle"], pose["sx"], pose["sy"], pose["dx"], pose["dy"]), fill=INK, font=small)
    os.makedirs(OUT, exist_ok=True)
    img.save(os.path.join(OUT, filename))


FRAMES = [
    ("Imbalance", 0.10, "01_imbalance_p0.10_fall.png"),
    ("Imbalance", 0.30, "02_imbalance_p0.30_detach_hold.png"),
    ("Overflow", 0.15, "03_overflow_p0.15_squash.png"),
    ("Overflow", 0.25, "04_overflow_p0.25_detach_hold.png"),
    ("Objective", 0.25, "05_objective_p0.25_lift.png"),
    ("Objective", 0.50, "06_objective_p0.50_top.png"),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for cause, p, name in FRAMES:
        draw_frame(cause, p, name)
    lines.append("")
    lines.append("frames written: " + ", ".join(name for _, _, name in FRAMES))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(OUT, "curve_checks.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
