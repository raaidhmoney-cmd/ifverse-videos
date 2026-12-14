"""Props and sets for IF I WERE A BOY (same drawing style as the Ep 1 kit)."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, fill, lerp, seg, stroke  # noqa: E402

FLOOR_Y = 1560
GROUND = 1600
CEIL = 330
MIRROR = (720, 840, 280, 660)
AXIS = 720
LAV = '#b79cff'


# ------------------------------------------------------------------------------------------------ bedroom
def bedroom(c, t, mirror=True, blanket=True, clock=None):
    """Jessica's room: the Ep 1 bedroom layout in lavender."""
    K.room(c, FLOOR_Y, CEIL)
    K.window(c, 130, 560, 300, 330, curtains='#c9a7ff')
    K.frame_pic(c, 520, 560, 150, 190, 2)
    K.bed(c, 30, 600, FLOOR_Y, blanket=LAV, with_blanket=blanket)
    K.pillow(c, 70, 1250, 200, 80)
    if clock is not None:
        wall_clock(c, 860, 620, 74, *clock)
    return K.mirror(c, *MIRROR, ground=FLOOR_Y) if mirror else None


def wall_clock(c, x, y, r, hh, mm, ss=None):
    S.oval(c, x, y, r + 10, r + 10, '#b06cff', 7)
    S.oval(c, x, y, r, r, '#ffffff', 5)
    for k in range(12):
        a = math.radians(k * 30)
        L = 14 if k % 3 == 0 else 8
        c.drawLine(x + math.sin(a) * (r - 6), y - math.cos(a) * (r - 6), x + math.sin(a) * (r - 6 - L),
                   y - math.cos(a) * (r - 6 - L), stroke(INK, 4))
    ah = math.radians((hh % 12 + mm / 60.0) * 30)
    am = math.radians(mm * 6)
    c.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, stroke(INK, 8))
    c.drawLine(x, y, x + math.sin(am) * r * 0.78, y - math.cos(am) * r * 0.78, stroke(INK, 6))
    if ss is not None:
        a_s = math.radians(ss * 6)
        c.drawLine(x, y, x + math.sin(a_s) * r * 0.85, y - math.cos(a_s) * r * 0.85, stroke('#e5243b', 3))
    c.drawCircle(x, y, 7, fill(INK))


def hairbrush(c, x, y, ang=0.0, s=1.0):
    """Held at (x, y); the bristle head points along -y in its own frame."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -9, -16, 18, 74, 9, '#b06cff', 5)
    S.rrect(c, -34, -88, 68, 76, 30, '#b06cff', 5)
    for i in range(4):
        for j in range(3):
            c.drawCircle(-18 + i * 12, -70 + j * 18, 3.5, fill('#ffffff'))
    c.restore()


def ghost_pony(c, head, R, a=0.6, side=-1):
    """Dashed outline of the ponytail she no longer has."""
    if a <= 0:
        return
    hx, hy = head
    pa = skia.Path()
    x0, y0 = hx + side * R * 0.9, hy - R * 0.55
    pa.moveTo(x0, y0)
    pa.cubicTo(x0 + side * R * 1.2, y0 - R * 0.3, x0 + side * R * 1.5, y0 + R * 1.2, x0 + side * R * 0.7, y0 + R * 2.1)
    p = stroke('#6b3e26', 9, a)
    p.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
    c.drawPath(pa, p)


def crown(c, x, y, s=1.0, ang=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-46, 0), (-50, -46), (-24, -20), (0, -56), (24, -20), (50, -46), (46, 0)], '#ffd23f', 6, alpha=a)
    for k, cx in enumerate((-50, 0, 50)):
        c.drawCircle(cx, -50 if k != 1 else -60, 7, fill('#ff5d9e', a))
    c.restore()


def stopwatch(c, x, y, secs, s=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    S.rrect(c, -14, -112, 28, 22, 6, '#55535e', 5, alpha=a)
    S.oval(c, 0, 0, 96, 96, '#ffffff', 9, alpha=a)
    S.oval(c, 0, 0, 96, 96, None, 9, alpha=a)
    ang = math.radians(secs * 6)
    c.drawLine(0, 0, math.sin(ang) * 72, -math.cos(ang) * 72, stroke('#e5243b', 7, a))
    c.drawCircle(0, 0, 8, fill(INK, a))
    S.text(c, '0:%02d' % int(secs), 0, 62, 34, '#141418', outline=0, alpha=a)
    c.restore()


# ------------------------------------------------------------------------------------------- street things
def denim_leg(c, j, side, s=1.0, col='#3f5a8a'):
    """Re-draw a jeans leg on top of an arm, so the arm looks like it went into the pocket."""
    hip, kn, ft = j['hip' + side], j['kn' + side], j['ft' + side]
    for a, b in ((hip, kn), (kn, ft)):
        c.drawLine(a[0], a[1], b[0], b[1], stroke(INK, 44 * s))
    for a, b in ((hip, kn), (kn, ft)):
        c.drawLine(a[0], a[1], b[0], b[1], stroke(col, 30 * s))


def pocket_mouth(j, side='r', s=1.0):
    hp, kn = j['hip' + side], j['kn' + side]
    d = 1 if side == 'r' else -1
    return lerp(hp[0], kn[0], 0.2) + d * 10 * s, lerp(hp[1], kn[1], 0.2)


def pocket_line(c, j, side, s=1.0, open_=0.0):
    x, y = pocket_mouth(j, side, s)
    d = 1 if side == 'r' else -1
    pa = skia.Path()
    pa.moveTo(x - d * 24 * s, y - 16 * s)
    pa.quadTo(x + d * 2 * s, y + (14 + 18 * open_) * s, x + d * 22 * s, y + 4 * s)
    c.drawPath(pa, stroke(INK, 6 * s))
    if open_ > 0:
        c.drawOval(skia.Rect.MakeLTRB(x - 20 * s, y - 6 * s, x + 20 * s, y + 10 * s * open_ + 2), fill('#141418', 0.85))


def sock(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-14, -50), (14, -50), (14, 10), (40, 18), (40, 40), (-14, 40)], '#ffffff', 5, smooth_k=0.2)
    c.drawLine(-14, -40, 14, -40, stroke('#e5243b', 5))
    c.drawLine(-14, -30, 14, -30, stroke('#4fa3ff', 5))
    c.restore()


def sandwich(c, x, y, ang=0.0, s=1.0, bitten=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-46, 22), (46, 22), (0, -40)], '#f4d38a', 5)
    c.drawLine(-38, 14, 38, 14, stroke('#6fcf5a', 7))
    c.drawLine(-32, 6, 32, 6, stroke('#ff7a5a', 6))
    if bitten > 0:
        c.drawCircle(0, -36, 18 * bitten, fill('#ffffff'))
    c.restore()


def duck(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.oval(c, 0, 10, 52, 36, '#ffd23f', 6)
    S.oval(c, 30, -26, 28, 26, '#ffd23f', 6)
    S.shape(c, [(52, -26), (82, -20), (52, -12)], '#ff9a3d', 5)
    c.drawCircle(36, -32, 5, fill(INK))
    S.shape(c, [(-30, 2), (-6, -6), (-18, 18)], '#ffc21f', 4)
    c.restore()


def bench(c, x, ground, s=1.0):
    for lx in (x - 150 * s, x + 150 * s):
        S.line(c, lx, ground - 110 * s, lx, ground, 12 * s, '#55535e')
    S.rrect(c, x - 190 * s, ground - 125 * s, 380 * s, 28 * s, 10 * s, '#d99a5f', 6 * s)
    S.rrect(c, x - 190 * s, ground - 250 * s, 380 * s, 28 * s, 10 * s, '#c98b52', 6 * s)
    S.rrect(c, x - 190 * s, ground - 195 * s, 380 * s, 28 * s, 10 * s, '#c98b52', 6 * s)
    for lx in (x - 150 * s, x + 150 * s):
        S.line(c, lx, ground - 250 * s, lx, ground - 125 * s, 10 * s, '#55535e')


# ------------------------------------------------------------------------------------------- dining room
def table(c, x, ground, w=440, h=260, col='#c98b52'):
    top = ground - h
    for lx in (x - w / 2 + 30, x + w / 2 - 30):
        S.line(c, lx, top + 20, lx, ground, 16, '#8d5e3b')
    S.rrect(c, x - w / 2, top - 10, w, 34, 10, col, 6)
    return top - 10


def pizza(c, x, y, r=110, quarters=4, t=0.0, box=True, lid=False):
    """Pizza (seen from above, tilted) in an open box; quarters = slices left (0..4)."""
    if box:
        if lid:
            S.shape(c, [(x - r * 1.25, y - r * 0.62), (x + r * 1.25, y - r * 0.62), (x + r * 1.15, y - r * 1.55),
                        (x - r * 1.15, y - r * 1.55)], '#ead2a6', 6)
            S.text(c, 'PIZZA', x, y - r * 1.0, r * 0.32, '#e5243b', outline=0)
        S.rrect(c, x - r * 1.25, y - r * 0.62, r * 2.5, r * 1.24, 10, '#f2e1c2', 6)
    for q in range(int(quarters)):
        a0 = -90 + q * 90
        pa = skia.Path()
        pa.moveTo(x, y)
        pa.arcTo(skia.Rect.MakeLTRB(x - r, y - r * 0.5, x + r, y + r * 0.5), a0, 90, False)
        pa.close()
        c.drawPath(pa, fill('#ffd36b'))
        c.drawPath(pa, stroke('#d9922e', 9))
        c.drawPath(pa, stroke(INK, 4))
        am = math.radians(a0 + 45)
        for d in (0.45, 0.75):
            c.drawOval(skia.Rect.MakeXYWH(x + math.cos(am) * r * d - 11, y + math.sin(am) * r * 0.5 * d - 6, 22, 12),
                       fill('#e5483b'))


def slice_(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.shape(c, [(-38, -30), (38, -30), (0, 44)], '#ffd36b', 5)
    c.drawLine(-38, -30, 38, -30, stroke('#d9922e', 12))
    c.drawCircle(-8, -8, 7, fill('#e5483b'))
    c.drawCircle(10, 10, 6, fill('#e5483b'))
    c.restore()


# -------------------------------------------------------------------------------------------- bathroom
def bathroom(c, t):
    c.drawRect(skia.Rect.MakeLTRB(-600, -400, 1700, FLOOR_Y), fill('#dff2f7'))
    for y in range(-400, FLOOR_Y, 90):
        c.drawLine(-600, y, 1700, y, stroke('#bfe0ea', 4))
    for x in range(-600, 1700, 90):
        c.drawLine(x, -400, x, FLOOR_Y, stroke('#bfe0ea', 4))
    c.drawRect(skia.Rect.MakeLTRB(-600, FLOOR_Y, 1700, 2600), fill('#9fc7d6'))
    for x in range(-600, 1700, 120):
        c.drawLine(x, FLOOR_Y, x - 60, 2600, stroke('#8ab4c4', 4))
    c.drawLine(-600, FLOOR_Y, 1700, FLOOR_Y, stroke(INK, 6))
    # shower: rod and curtain on the right
    c.drawLine(640, 420, 1200, 420, stroke('#9aa3ad', 12))
    pa = skia.Path()
    pa.moveTo(900, 420)
    for k in range(9):
        x = 900 + k * 38
        pa.lineTo(x + 19, 440 + (k % 2) * 16)
    pa.lineTo(1250, 1500)
    pa.lineTo(930, 1500)
    pa.close()
    c.drawPath(pa, fill('#ffb3d1'))
    c.drawPath(pa, stroke(INK, 6))
    for k in range(4):
        c.drawLine(960 + k * 70, 470, 960 + k * 70 + 10, 1480, stroke('#ff8fbe', 5))
    # shelf
    S.rrect(c, 380, 1120, 360, 26, 8, '#ffffff', 6)
    for sx in (420, 700):
        S.shape(c, [(sx - 12, 1146), (sx + 12, 1146), (sx, 1190)], '#ffffff', 5)


def big_bottle(c, x, y, s=1.0, lines=(), stamp=None, back=0.0, shine=0.0, ang=0.0):
    """y = bottom of the bottle. lines: label text lines (front)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -62, -300, 124, 300, 34, '#3f7be0', 7)
    S.rrect(c, -30, -350, 60, 56, 12, '#ffffff', 6)
    S.rrect(c, -12, -380, 24, 34, 6, '#ffffff', 5)
    S.rrect(c, -50, -250, 100, 200, 14, '#ffffff', 5)
    if back < 0.5:
        S.text(c, 'BOYS', 0, -214, 26, '#3f7be0', outline=0)
        for i, (txt, a) in enumerate(lines):
            if a > 0:
                S.text(c, txt, 0, -178 + i * 34, 20 if len(txt) > 8 else 24, '#141418', outline=0, alpha=a)
    else:
        S.text(c, 'ALSO:', 0, -206, 24, '#3f7be0', outline=0)
        c.drawOval(skia.Rect.MakeLTRB(-34, -186, 34, -140), fill('#ffffff'))
        c.drawOval(skia.Rect.MakeLTRB(-34, -186, 34, -140), stroke(INK, 4))
        c.drawOval(skia.Rect.MakeLTRB(-16, -172, 16, -154), stroke('#9aa3ad', 3))
        S.text(c, 'DISH', 0, -104, 26, '#141418', outline=0)
        S.text(c, 'SOAP', 0, -74, 26, '#141418', outline=0)
    if stamp:
        c.save()
        c.translate(0, -150)
        c.rotate(-14)
        S.rrect(c, -78, -36, 156, 72, 12, None, 8, '#e5243b')
        S.text(c, stamp, 0, 20, 50, '#e5243b', outline=0)
        c.restore()
    if shine > 0:
        S.sparkle(c, 40, -280, 26 * shine, '#ffffff')
    c.restore()


def towel(c, j, col='#4fc3c6'):
    """A towel hanging over the left shoulder."""
    sx, sy = j['shl']
    S.shape(c, [(sx - 30, sy - 14), (sx + 26, sy - 18), (sx + 20, sy + 150), (sx - 34, sy + 140)], col, 5)
    for k in range(3):
        c.drawLine(sx - 30, sy + 110 + k * 10, sx + 20, sy + 116 + k * 10, stroke('#ffffff', 3))


def plates(c, x, y, s=1.0, n=4, soap=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(n):
        S.oval(c, 0, -k * 14, 70, 16, '#ffffff', 5)
    for k in range(3):
        c.drawCircle(-30 + k * 26, -n * 14 + 4, 6, fill('#a0723f'))
    if soap > 0:
        for k in range(6):
            a = k * 1.1
            c.drawCircle(math.cos(a) * 40 * soap, -n * 14 - 20 - abs(math.sin(a)) * 40 * soap, 10 + 6 * (k % 2),
                         fill('#e8f7ff', 0.9))
            c.drawCircle(math.cos(a) * 40 * soap, -n * 14 - 20 - abs(math.sin(a)) * 40 * soap, 10 + 6 * (k % 2),
                         stroke('#7fc8ee', 3))
    c.restore()


def conditioner(c, x, y, s=1.0, ang=0.0, shine=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -44, -210, 88, 210, 26, '#ff8fbe', 6)
    S.rrect(c, -26, -246, 52, 40, 10, '#ffffff', 5)
    S.rrect(c, -36, -160, 72, 110, 12, '#ffffff', 5)
    S.text(c, 'CONDI-', 0, -122, 18, '#141418', outline=0)
    S.text(c, 'TIONER', 0, -98, 18, '#141418', outline=0)
    S.heart(c, 0, -70, 10, '#ff3d6e', 3)
    if shine > 0:
        S.sparkle(c, 30, -200, 24 * shine, '#ffffff')
    c.restore()


# --------------------------------------------------------------------------------------------- living room
def living(c, t, tv_on=True):
    K.living(c, FLOOR_Y)
    K.plant(c, 90, FLOOR_Y, 1.1)
    # tv on a low stand (right)
    S.rrect(c, 760, FLOOR_Y - 150, 300, 150, 12, '#8d5e3b', 6)
    S.rrect(c, 740, FLOOR_Y - 470, 340, 220, 14, '#2b2b33', 7)
    scr = skia.Rect.MakeLTRB(756, FLOOR_Y - 454, 1064, FLOOR_Y - 266)
    if tv_on:
        c.drawRect(scr, fill('#4fa3ff'))
        for k in range(3):
            c.drawCircle(800 + k * 100 + 20 * math.sin(t * 2 + k), FLOOR_Y - 360 + 30 * math.sin(t * 3 + k * 2), 26,
                         fill(['#ffd23f', '#ff5d9e', '#6fcf5a'][k]))
    else:
        c.drawRect(scr, fill('#3b3b46'))
    S.line(c, 910, FLOOR_Y - 250, 910, FLOOR_Y - 150, 12, '#2b2b33')


def remote(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -14, -50, 28, 90, 10, '#2b2b33', 4)
    c.drawCircle(0, -32, 6, fill('#e5243b'))
    for k in range(3):
        c.drawCircle(-6, -10 + k * 14, 3.5, fill('#ffffff'))
        c.drawCircle(6, -10 + k * 14, 3.5, fill('#ffffff'))
    c.restore()


def controller(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    S.shape(c, [(-46, -14), (46, -14), (54, 20), (30, 26), (18, 10), (-18, 10), (-30, 26), (-54, 20)], '#55535e', 5,
            smooth_k=0.25)
    c.drawCircle(26, -2, 5, fill('#ffd23f'))
    c.drawCircle(-26, -2, 5, fill('#4fa3ff'))
    c.restore()


# ------------------------------------------------------------------------------------ deep pocket insert
def pocket_insert(c, t, d, top='#ff8fb8', pants='#4a78c9', expr='strain'):
    """Screen-space close-up: a huge jeans pocket swallowing an arm. d: 0 hand at the mouth .. 2 up to the shoulder."""
    W, H = 1080, 1920
    c.drawRect(skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200), fill(pants))
    c.save()
    c.translate(0, 300)
    rng = np.random.default_rng(5)
    for k in range(60):
        x = rng.uniform(-100, W + 100)
        y = rng.uniform(-100, H + 100)
        c.drawLine(x, y, x + 60, y + 60, stroke('#3f68b0', 3, 0.6))
    # belt line + loops
    c.drawRect(skia.Rect.MakeLTRB(-200, 300, W + 200, 420), fill('#3d66b4'))
    c.drawLine(-200, 420, W + 200, 420, stroke(INK, 8))
    for lx in (200, 880):
        S.rrect(c, lx - 22, 280, 44, 160, 12, '#3d66b4', 7)
    # seam
    c.drawLine(540, 420, 540, H + 200, stroke('#33589c', 10))
    for y in range(440, H + 200, 40):
        c.drawLine(556, y, 556, y + 20, stroke('#ffd23f', 4))
    # pocket mouth (a curve), the arm, then the denim in front of the arm
    mx, my = 640, 860
    mouth = skia.Path()
    mouth.moveTo(380, 780)
    mouth.quadTo(560, 1010, 900, 880)
    sh = (lerp(140, 560, clamp(d / 2)), lerp(-260, 690, clamp(d / 2)))
    hand = (mx + 10, my + 120 + 80 * d)
    ax, ay = hand[0] - sh[0], hand[1] - sh[1]
    L = math.hypot(ax, ay)
    ux, uy = ax / L, ay / L
    sleeve_end = (sh[0] + ux * 190, sh[1] + uy * 190)
    c.drawLine(*sh, *hand, stroke(INK, 44))
    c.drawLine(*sh, *sleeve_end, stroke(INK, 96))
    c.drawLine(*sh, *sleeve_end, stroke(top, 82))
    if d > 1.5:
        u = (d - 1.5) / 0.5
        hx, hy = sh[0] - 150 + 40 * u, sh[1] - 150 + 30 * u
        S.oval(c, hx, hy, 175, 175 * (1 - 0.12 * u), '#ffffff', 11)
        c.save()
        c.translate(hx, hy)
        c.rotate(-18)
        S.face(c, dict(expr=expr, look=(0.5, 0.6), facing=0.0, sweat=1.0), 175, t)
        c.restore()
    # front panel of the pocket over the arm
    front = skia.Path()
    front.moveTo(380, 780)
    front.quadTo(560, 1010, 900, 880)
    front.lineTo(980, 1500)
    front.quadTo(700, 1650, 360, 1500)
    front.close()
    c.drawPath(front, fill(pants))
    c.drawPath(front, stroke(INK, 9))
    for k in range(18):
        u = k / 17
        x = lerp(395, 885, u)
        y = 780 + (1010 - 780) * 2 * u * (1 - u) * 0.95 + (880 - 780) * u * u + 22
        c.drawLine(x, y, x + 12, y + 4, stroke('#ffd23f', 4))
    c.drawPath(mouth, stroke(INK, 12))
    S.rrect(c, 700, 1200, 120, 60, 14, '#c98b52', 6)
    c.restore()
