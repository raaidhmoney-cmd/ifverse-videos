"""Props and the baby for IF I WERE A BABY, drawn in the same ink style as the Girl video's stick engine."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
import skia  # noqa: E402

import stick as S  # noqa: E402
from stick import INK, WHITE, clamp, fill, lerp, stroke  # noqa: E402

PJ = '#a9d6ff'          # the hero's pyjama blue: the baby's onesie keeps it, so viewers know who he is
PJ_DARK = '#86aee8'
SKIN_BLUSH = '#ff9fb3'


def _arm(c, sh, hand, lw, col, bend=1.0):
    """A short chubby arm from shoulder to hand, with a sleeve on the upper half."""
    mx, my = (sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]
    L = math.hypot(dx, dy) or 1.0
    el = (mx - dy / L * 8 * bend, my + dx / L * 8 * bend)
    pts = [sh, el, hand]
    S._poly(c, pts, stroke(INK, lw))
    e = (lerp(sh[0], el[0], 0.75), lerp(sh[1], el[1], 0.75))
    c.drawLine(*sh, *e, stroke(INK, lw * 1.9 + 6))
    c.drawLine(*sh, *e, stroke(col, lw * 1.9))
    c.drawCircle(*hand, lw * 0.85, fill(INK))


def baby(c, x, y, s=1.0, t=0.0, legs='sit', hands=None, expr='normal', look=(0.0, 0.0), facing=0.0, jaw=0.0,
         eye_pop=0.0, tears=0.0, blush=0.55, tilt=0.0, top=PJ, squeeze=0.0, head_tilt=0.0, sweat=0.0, alpha=1.0,
         mouth=None):
    """Draw the baby with the BODY CENTRE at (x, y). Returns key points.

    legs: 'sit' (feet forward), 'dangle' (held up), 'none' (hidden in a sink or bed).
    hands: (left_xy, right_xy) in absolute coordinates, or a preset: 'down', 'up', 'look' (hands in front of the face),
           'out', 'clap'. squeeze 0..1 stretches the cheeks sideways (an auntie squeezing them).
    """
    R = 50.0 * s
    lw = 12.0 * s
    if alpha < 0.999:
        c.saveLayerAlpha(None, int(255 * clamp(alpha)))
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    bx, by = 0.0, 0.0
    hx, hy = 0.0, -(40 * s + R * 0.92)
    shl, shr = (-30 * s, -22 * s), (30 * s, -22 * s)
    presets = {
        'down': ((-44 * s, 18 * s), (44 * s, 18 * s)),
        'up': ((-58 * s, -96 * s), (58 * s, -96 * s)),
        'look': ((-50 * s, hy + R * 0.55), (50 * s, hy + R * 0.6)),
        'out': ((-70 * s, -30 * s), (70 * s, -30 * s)),
        'clap': ((-6 * s, -6 * s), (6 * s, -6 * s)),
    }
    if hands is None:
        hands = 'down'
    if isinstance(hands, str):
        hl, hr = presets[hands]
    else:
        # absolute -> local
        def loc(pt):
            px, py = pt[0] - x, pt[1] - y
            a = math.radians(-tilt)
            return (px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a))
        hl, hr = loc(hands[0]), loc(hands[1])
    # legs (footed pyjamas)
    if legs != 'none':
        for sd in (-1, 1):
            hip = (sd * 16 * s, 26 * s)
            if legs == 'sit':
                knee = (sd * 34 * s, 44 * s)
                foot = (sd * 42 * s, 58 * s)
            else:
                knee = (sd * 18 * s, 58 * s)
                foot = (sd * 20 * s, 84 * s)
            S._poly(c, [hip, knee, foot], stroke(INK, lw * 2.4 + 7))
            S._poly(c, [hip, knee, foot], stroke(top, lw * 2.4))
            S.oval(c, foot[0] + sd * 4 * s, foot[1] + 4 * s, 15 * s, 12 * s, top, 6 * s)
    # body
    S.oval(c, bx, by, 40 * s, 44 * s, top, 7 * s)
    S.oval(c, bx, by + 10 * s, 22 * s, 20 * s, None, 0)
    c.drawLine(bx - 10 * s, by - 30 * s, bx + 10 * s, by - 30 * s, stroke(INK, 4 * s))
    # arms
    _arm(c, shl, hl, lw, top, -1)
    _arm(c, shr, hr, lw, top, 1)
    # head
    c.save()
    c.translate(hx, hy)
    c.rotate(head_tilt)
    sx = 1.0 - 0.17 * squeeze      # cheeks pushed in: a 'fish face'
    sy = 1.0 + 0.06 * squeeze
    c.scale(sx, sy)
    c.drawCircle(0, 0, R, fill(WHITE))
    c.drawCircle(0, 0, R, stroke(INK, lw * 0.85))
    bl = min(1.0, blush + 0.6 * squeeze)
    if bl > 0:
        for sd in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(sd * R * 0.52 - R * 0.17, R * 0.22, R * 0.34, R * 0.2),
                       fill(SKIN_BLUSH, 0.55 * bl))
    if squeeze > 0.3 and mouth is None:
        mouth = 'o_small'
    p = S.pose(s=R / 58.0, expr=expr, look=look, facing=facing, jaw=jaw, eye_pop=eye_pop, tears=tears, hair='none',
               mouth=mouth)
    p['_t'] = t
    S.face(c, p, R, t)
    # the curl: one tuft of the hero's dark hair
    curl = skia.Path()
    curl.moveTo(-R * 0.05, -R * 0.98)
    curl.cubicTo(-R * 0.35, -R * 1.45, R * 0.35, -R * 1.5, R * 0.12, -R * 1.18)
    curl.cubicTo(R * 0.0, -R * 1.05, -R * 0.12, -R * 1.2, R * 0.02, -R * 1.28)
    c.drawPath(curl, stroke(INK, lw * 0.8))
    c.restore()
    c.restore()
    if sweat > 0:
        S.sweat(c, x + R * 1.1, y + hy - R * 0.4, s, t, sweat)
    if alpha < 0.999:
        c.restore()
    a = math.radians(tilt)

    def ab(pt):
        return (x + pt[0] * math.cos(a) - pt[1] * math.sin(a), y + pt[0] * math.sin(a) + pt[1] * math.cos(a))
    return dict(head=ab((hx, hy)), R=R, handl=ab(hl), handr=ab(hr), sides=(ab((-38 * s, -6 * s)), ab((38 * s, -6 * s))),
                body=(x, y), cheeks=(ab((hx - R * 0.95 * sx, hy + R * 0.2)), ab((hx + R * 0.95 * sx, hy + R * 0.2))))


def giant_pj(c, x, y, s=1.0, u=1.0):
    """The hero's grown-up pyjama top, now huge around the baby: drawn BEHIND the baby."""
    w = 190 * s
    S.shape(c, [(x - w, y + 40 * s), (x - w * 0.8, y - 70 * s), (x - 60 * s, y - 98 * s), (x + 60 * s, y - 98 * s),
                (x + w * 0.8, y - 70 * s), (x + w, y + 40 * s), (x + w * 0.6, y + 78 * s), (x - w * 0.6, y + 78 * s)],
            PJ, 7 * s, smooth_k=0.25)
    for sd in (-1, 1):
        S.shape(c, [(x + sd * w * 0.78, y - 60 * s), (x + sd * (w + 120 * s), y + 10 * s), (x + sd * (w + 140 * s), y + 70 * s),
                    (x + sd * (w + 60 * s), y + 70 * s), (x + sd * w * 0.9, y + 20 * s)], PJ, 7 * s, smooth_k=0.2)
    S.oval(c, x, y - 92 * s, 70 * s, 22 * s, PJ_DARK, 6 * s)


def giant_pj_front(c, x, y, s=1.0):
    """The collar and folds in front of the baby's tummy, so he looks lost inside the top."""
    S.shape(c, [(x - 120 * s, y + 30 * s), (x + 120 * s, y + 30 * s), (x + 150 * s, y + 80 * s), (x - 150 * s, y + 80 * s)],
            PJ, 7 * s, smooth_k=0.3)
    for k in (-1, 0, 1):
        c.drawLine(x + k * 60 * s, y + 44 * s, x + k * 70 * s, y + 72 * s, stroke(PJ_DARK, 5 * s))


def high_chair(c, x, ground, s=1.0, col='#f4f1ea'):
    """Seat height is returned (the baby's body centre sits about 40 px above it)."""
    seat = ground - 470 * s
    for sd in (-1, 1):
        S.line(c, x + sd * 70 * s, seat + 40 * s, x + sd * 110 * s, ground, 16 * s, '#c98b52')
    S.line(c, x - 95 * s, ground - 150 * s, x + 95 * s, ground - 150 * s, 12 * s, '#c98b52')
    S.rrect(c, x - 80 * s, seat - 150 * s, 160 * s, 160 * s, 26 * s, col, 7 * s)
    S.rrect(c, x - 90 * s, seat, 180 * s, 44 * s, 14 * s, col, 7 * s)
    return seat


def high_chair_tray(c, x, ground, s=1.0, col='#f4f1ea'):
    seat = ground - 470 * s
    S.rrect(c, x - 130 * s, seat - 40 * s, 260 * s, 36 * s, 14 * s, col, 7 * s)
    return seat - 40 * s


def bowl(c, x, y, s=1.0, col='#ffffff', peas=True):
    S.shape(c, [(x - 56 * s, y - 24 * s), (x + 56 * s, y - 24 * s), (x + 38 * s, y + 18 * s), (x - 38 * s, y + 18 * s)],
            col, 6 * s, smooth_k=0.3)
    if peas:
        S.oval(c, x, y - 24 * s, 50 * s, 12 * s, '#7bc043', 5 * s)


def spoon(c, x, y, ang=0.0, s=1.0, peas=True):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.line(c, 0, 0, 110 * s, 0, 10 * s, '#c9ced6')
    S.oval(c, -16 * s, 0, 24 * s, 15 * s, '#c9ced6', 5 * s)
    if peas:
        for k in range(3):
            c.drawCircle(-22 * s + k * 10 * s, -6 * s, 6.5 * s, fill('#7bc043'))
            c.drawCircle(-22 * s + k * 10 * s, -6 * s, 6.5 * s, stroke(INK, 2.5 * s))
    c.restore()


def pea_splat(c, x, y, r, u, seed=3):
    """Peas flying outwards from (x, y): u 0..1."""
    import random
    rnd = random.Random(seed)
    for _ in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        d = r * (0.3 + 0.7 * rnd.random()) * u
        px, py = x + math.cos(a) * d, y + math.sin(a) * d + 140 * u * u
        c.drawCircle(px, py, 8, fill('#7bc043'))
        c.drawCircle(px, py, 8, stroke(INK, 3))


def sink_back(c, x, ground, w=520):
    """Kitchen counter and the sink's back wall/tap. Returns the water line y."""
    top = ground - 520
    S.rrect(c, x - w / 2 - 40, top - 300, w + 80, 300, 10, '#e9f4f7', 0)
    for k in range(6):
        c.drawLine(x - w / 2 - 40 + k * (w + 80) / 6, top - 300, x - w / 2 - 40 + k * (w + 80) / 6, top,
                   stroke('#cfe3ea', 3))
    S.line(c, x + 40, top - 150, x + 40, top - 70, 14, '#b8c0cc')
    S.line(c, x + 40, top - 150, x - 30, top - 150, 14, '#b8c0cc')
    S.line(c, x - 30, top - 150, x - 30, top - 120, 14, '#b8c0cc')
    S.rrect(c, x - w / 2 + 30, top - 40, w - 60, 120, 20, '#cfd8e2', 6)
    return top + 10


def sink_front(c, x, ground, w=520, foam=1.0, t=0.0):
    top = ground - 520
    if foam > 0:
        for k in range(11):
            fx = x - w / 2 + 60 + k * (w - 120) / 10
            fy = top - 6 + 10 * math.sin(t * 3 + k)
            c.drawCircle(fx, fy, 26 * foam, fill('#ffffff'))
            c.drawCircle(fx, fy, 26 * foam, stroke('#b9d9ff', 3))
    S.rrect(c, x - w / 2, top, w, 520, 14, '#7fb3d5', 7)
    S.rrect(c, x - w / 2 - 20, top - 20, w + 40, 40, 12, '#f4f1ea', 7)
    for k in (0, 1):
        S.rrect(c, x - w / 2 + 30 + k * (w / 2 - 15), top + 70, w / 2 - 45, 400, 10, '#8ec2e0', 5)
        c.drawCircle(x - 20 + k * 40, top + 260, 9, fill(INK))


def rubber_duck(c, x, y, s=1.0, look=1.0, judge=1.0):
    """look: -1 faces left, 1 faces right; judge 0..1 half-closes the eye with a flat brow."""
    c.save()
    c.translate(x, y)
    c.scale(s * (1 if look >= 0 else -1), s)
    S.oval(c, 0, 10, 46, 32, '#ffd23f', 6)
    S.oval(c, 24, -24, 26, 24, '#ffd23f', 6)
    S.shape(c, [(44, -24), (70, -18), (44, -10)], '#ff9a3d', 5)
    c.drawCircle(30, -30, 5.5, fill(INK))
    if judge > 0:
        c.drawRect(skia.Rect.MakeLTRB(22, -42, 40, -30 + 4 * (1 - judge)), fill('#ffd23f'))
        c.drawLine(21, -34 + 2 * (1 - judge), 40, -33, stroke(INK, 4))
    S.shape(c, [(-28, 2), (-6, -6), (-16, 16)], '#ffc21f', 4)
    c.restore()


def rec_phone(c, x, y, s=1.0, ang=0.0, rec=True, t=0.0):
    """A phone held up to film: back to camera is boring, so we see its screen with a red REC dot."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -30 * s, -52 * s, 60 * s, 104 * s, 12 * s, '#23232b', 5 * s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-23 * s, -44 * s, 46 * s, 88 * s), 7 * s, 7 * s),
                fill('#9fd3ff'))
    if rec and (t * 2) % 1.0 < 0.65:
        c.drawCircle(-10 * s, -32 * s, 6 * s, fill('#ff2d55'))
    c.restore()


def flash(c, u):
    """Camera flash on the whole frame: u 0..1 (1 = brightest)."""
    if u > 0:
        c.drawRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, 5000), fill('#ffffff', 0.75 * clamp(u)))


def confetti(c, x0, x1, y0, t, t0, n=40, seed=5):
    import random
    if t < t0:
        return
    rnd = random.Random(seed)
    k = t - t0
    cols = ['#ff3d6e', '#ffd23f', '#4fc3c6', '#8e5cf0', '#7bc043', '#ff9f43']
    for i in range(n):
        px = rnd.uniform(x0, x1) + 40 * math.sin(k * 3 + i)
        py = y0 - rnd.uniform(0, 400) + k * rnd.uniform(380, 620)
        a = k * rnd.uniform(200, 500) + i * 37
        c.save()
        c.translate(px, py)
        c.rotate(a)
        c.drawRect(skia.Rect.MakeXYWH(-9, -5, 18, 10), fill(cols[i % len(cols)]))
        c.restore()


def bubble(c, txt, x, y, size, u, tail=-1, col='#ffffff', tcol='#141418'):
    """Speech bubble that pops in (u 0..1); tail -1 points down-left, 1 down-right, 0 down."""
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 1.2
    S.rrect(c, -w / 2, -size * 0.95, w, size * 1.7, size * 0.6, col, 6)
    if tail == 0:
        e0, e1, tip = -size * 0.28, size * 0.28, 0.0
    else:
        e0, e1, tip = tail * w * 0.12, tail * w * 0.28, tail * w * 0.36
    S.shape(c, [(e0, size * 0.66), (e1, size * 0.66), (tip, size * 1.55)], col, 0)
    c.drawLine(e0, size * 0.74, tip, size * 1.55, stroke(INK, 6))
    c.drawLine(e1, size * 0.74, tip, size * 1.55, stroke(INK, 6))
    S.text(c, txt, 0, size * 0.32, size, tcol, outline=0)
    c.restore()


def rug(c, x, ground, w=760):
    S.oval(c, x, ground + 6, w / 2, 46, '#ffcf8a', 6)
    S.oval(c, x, ground + 6, w / 2 - 40, 30, None, 0)
    c.drawOval(skia.Rect.MakeXYWH(x - w / 2 + 40, ground - 24, w - 80, 60), stroke('#ffb347', 5))
