"""Props for IF I WERE AN OLD MAN (same flat ink style as the Ep 1 kit)."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
import skia  # noqa: E402

import stick as S  # noqa: E402
from stick import INK, fill, lerp, stroke  # noqa: E402

WHITE_HAIR = '#f1f1f1'


def head_frame(p, j):
    hx, hy = j['head']
    tilt = p['torso'] + p['head'] + p['rot']
    R = 58 * p['s']
    fx = p.get('facing', 0.0) * R * 0.2
    return hx, hy, tilt, R, fx


def old_face(c, p, j, glasses='eyes', gummy=0.0, brows=True):
    """Old-man details on top of a stick figure's head: bushy white brows, forehead lines, white mustache,
    glasses (on the eyes, pushed up on the head, or none) and a toothless mouth when gummy > 0."""
    if p.get('back'):
        return
    hx, hy, tilt, R, fx = head_frame(p, j)
    c.save()
    c.translate(hx, hy)
    c.rotate(tilt)
    lw = max(3.0, R * 0.07)
    # forehead wrinkles
    for k, yy in enumerate((-0.66, -0.78)):
        pa = skia.Path()
        pa.moveTo(fx - R * 0.26, R * yy)
        pa.quadTo(fx, R * (yy - 0.06), fx + R * 0.26, R * yy)
        c.drawPath(pa, stroke(INK, lw * 0.6))
    if brows:
        for sx in (-1, 1):
            S.rrect(c, fx + sx * R * 0.33 - R * 0.2, -R * 0.5, R * 0.4, R * 0.13, R * 0.06, WHITE_HAIR, lw * 0.7)
    if gummy > 0:
        c.drawOval(skia.Rect.MakeLTRB(fx - R * 0.2, R * 0.34, fx + R * 0.2, R * 0.34 + R * 0.26 * gummy),
                   fill('#5b1a24'))
        c.drawOval(skia.Rect.MakeLTRB(fx - R * 0.2, R * 0.34, fx + R * 0.2, R * 0.34 + R * 0.26 * gummy),
                   stroke(INK, lw * 0.8))
        c.drawOval(skia.Rect.MakeLTRB(fx - R * 0.15, R * 0.36, fx + R * 0.15, R * 0.36 + R * 0.08), fill('#ff8fa3'))
    # mustache
    m = [(fx - R * 0.42, R * 0.3), (fx - R * 0.2, R * 0.16), (fx, R * 0.22), (fx + R * 0.2, R * 0.16),
         (fx + R * 0.42, R * 0.3), (fx + R * 0.22, R * 0.36), (fx, R * 0.3), (fx - R * 0.22, R * 0.36)]
    S.shape(c, m, WHITE_HAIR, lw * 0.8, smooth_k=0.25)
    if glasses == 'eyes':
        for sx in (-1, 1):
            c.drawCircle(fx + sx * R * 0.33, -R * 0.06, R * 0.25, stroke(INK, lw * 0.9))
            c.drawCircle(fx + sx * R * 0.33, -R * 0.06, R * 0.25, fill('#cfe9ff', 0.25))
        c.drawLine(fx - R * 0.08, -R * 0.08, fx + R * 0.08, -R * 0.08, stroke(INK, lw * 0.9))
    elif glasses == 'head':
        for sx in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(fx + sx * R * 0.3 - R * 0.22, -R * 1.08, R * 0.44, R * 0.3),
                       fill('#cfe9ff', 0.6))
            c.drawOval(skia.Rect.MakeXYWH(fx + sx * R * 0.3 - R * 0.22, -R * 1.08, R * 0.44, R * 0.3),
                       stroke(INK, lw * 0.9))
        c.drawLine(fx - R * 0.08, -R * 0.95, fx + R * 0.08, -R * 0.95, stroke(INK, lw * 0.9))
    c.restore()


def flat_cap(c, p, j, col='#7a6a58', off=None):
    """A flat cap on the head (or at off=(x, y) when it is held)."""
    if off is None:
        hx, hy, tilt, R, fx = head_frame(p, j)
        c.save()
        c.translate(hx, hy)
        c.rotate(tilt)
        c.translate(0, -R * 0.72)
    else:
        R = 58 * p['s']
        c.save()
        c.translate(*off)
    S.shape(c, [(-R * 1.0, R * 0.2), (-R * 0.9, -R * 0.25), (-R * 0.2, -R * 0.42), (R * 0.75, -R * 0.2),
                (R * 1.0, R * 0.1)], col, 6, smooth_k=0.2)
    S.shape(c, [(R * 0.55, R * 0.08), (R * 1.4, R * 0.18), (R * 1.0, R * 0.32), (R * 0.4, R * 0.22)], '#5e5143', 5)
    c.restore()


def cane(c, hand, ground, s=1.0):
    hx, hy = hand
    c.drawLine(hx, hy + 6, hx + 6, ground, stroke(INK, 18 * s))
    c.drawLine(hx, hy + 6, hx + 6, ground, stroke('#8d5e3b', 10 * s))
    pa = skia.Path()
    pa.moveTo(hx, hy + 8)
    pa.quadTo(hx - 4, hy - 30 * s, hx - 34 * s, hy - 22 * s)
    c.drawPath(pa, stroke(INK, 18 * s))
    c.drawPath(pa, stroke('#8d5e3b', 10 * s))


def corn(c, x, y, s=1.0, ang=0.0, bitten=0.0, teeth=False):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -110, -34, 220, 68, 34, '#ffd23f', 6)
    for i in range(10):
        for jy in (-16, 0, 16):
            c.drawCircle(-90 + i * 20, jy, 6, fill('#f0b417'))
    S.shape(c, [(-108, 0), (-160, -40), (-150, 0), (-160, 40)], '#7cc46a', 5)
    if bitten > 0:
        c.drawOval(skia.Rect.MakeLTRB(60 - 40 * bitten, -40, 120, 40), fill('#ffe9a0'))
    if teeth:
        S.shape(c, [(30, -38), (86, -38), (92, -22), (24, -22)], '#ff8fa3', 4)
        for k in range(5):
            S.rrect(c, 30 + k * 12, -26, 11, 16, 4, '#ffffff', 2.5)
        S.shape(c, [(30, 38), (86, 38), (92, 22), (24, 22)], '#ff8fa3', 4)
        for k in range(5):
            S.rrect(c, 30 + k * 12, 10, 11, 16, 4, '#ffffff', 2.5)
    c.restore()


def plate(c, x, y, s=1.0):
    S.oval(c, x, y, 120 * s, 28 * s, '#ffffff', 6)
    S.oval(c, x, y, 80 * s, 16 * s, None, 3)


def newspaper(c, x, y, s=1.0, ang=0.0, blur=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -110, -80, 220, 160, 6, '#f4f1e8', 5)
    c.drawLine(0, -80, 0, 80, stroke('#cfc8b6', 3))
    S.text(c, 'NEWS', -55, -44, 28, '#141418', outline=0)
    for k in range(6):
        for col in (-1, 1):
            w = 70 if k % 2 else 85
            y0 = -20 + k * 16
            if blur > 0.5:
                c.drawLine(col * 55 - w / 2, y0, col * 55 + w / 2, y0 + 3 * math.sin(k * 3), stroke('#9a968c', 7))
            else:
                c.drawLine(col * 55 - w / 2, y0, col * 55 + w / 2, y0, stroke('#55524a', 3))
    c.restore()


def armchair(c, x, ground, s=1.0, col='#7e9c6a'):
    """Armchair facing the camera; returns the seat height."""
    S.rrect(c, x - 170 * s, ground - 420 * s, 340 * s, 260 * s, 60 * s, col, 7)
    S.rrect(c, x - 190 * s, ground - 200 * s, 380 * s, 150 * s, 40 * s, col, 7)
    for sx in (-1, 1):
        S.rrect(c, x + sx * 175 * s - 45 * s, ground - 290 * s, 90 * s, 220 * s, 40 * s, '#6c8a59', 7)
        S.line(c, x + sx * 150 * s, ground - 50 * s, x + sx * 150 * s, ground, 14 * s, '#8d5e3b')
    return ground - 190 * s


def armchair_front(c, x, ground, s=1.0, col='#7e9c6a'):
    """The seat cushion edge and arms drawn over the sitter's legs."""
    S.rrect(c, x - 150 * s, ground - 200 * s, 300 * s, 60 * s, 26 * s, '#8fae7a', 6)
    for sx in (-1, 1):
        S.rrect(c, x + sx * 175 * s - 45 * s, ground - 290 * s, 90 * s, 220 * s, 40 * s, '#6c8a59', 7)


def tv_eyes(c, cx, cy, look=(-0.6, 0.3), u=1.0):
    """Big cartoon eyes on the TV screen."""
    if u <= 0:
        return
    for sx in (-1, 1):
        x = cx + sx * 50
        S.oval(c, x, cy, 36 * u, 42 * u, '#ffffff', 5)
        c.drawCircle(x + look[0] * 14, cy + look[1] * 14, 14 * u, fill(INK))


def shop(c, t):
    """Corner shop: shelves behind, the counter and the till."""
    c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 1560), fill('#fff4dc'))
    c.drawRect(skia.Rect.MakeLTRB(-600, 1560, 1700, 2600), fill('#d9b58c'))
    c.drawLine(-600, 1560, 1700, 1560, stroke(INK, 6))
    for row in range(3):
        y = 720 + row * 200
        S.rrect(c, 80, y, 920, 22, 8, '#c98b52', 5)
        for k in range(9):
            col = ['#ff6f6f', '#4fa3ff', '#ffd23f', '#6fcf5a', '#b06cff'][(k + row) % 5]
            S.rrect(c, 110 + k * 100, y - 110 + (k % 2) * 20, 70, 110 - (k % 2) * 20, 10, col, 5)
    S.rrect(c, 420, 1260, 760, 320, 16, '#8fb6d9', 7)
    S.rrect(c, 400, 1240, 800, 40, 12, '#6f97bd', 6)
    S.rrect(c, 820, 1120, 170, 120, 14, '#55535e', 6)
    S.rrect(c, 840, 1140, 130, 50, 8, '#a8f0b0', 4)


def sign(c, x, y, txt1, txt2, u=1.0, rot=-4):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(u, u)
    w = max(S.text_w(txt1, 56), S.text_w(txt2, 70)) + 70
    S.rrect(c, -w / 2, -90, w, 190, 22, '#ffd23f', 9)
    S.text(c, txt1, 0, -20, 56, '#141418', outline=0)
    S.text(c, txt2, 0, 62, 70, '#e5243b', outline=0)
    c.restore()


def coins(c, x, y, n=3):
    for k in range(n):
        S.oval(c, x + k * 18, y - k * 8, 22, 22, '#ffd23f', 4)


def phone_bubble(c, x, y, txt, u=1.0, w=520):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(u, u)
    S.rrect(c, -w / 2, -70, w, 120, 40, '#ffffff', 6)
    S.shape(c, [(-w * 0.3, 44), (-w * 0.38, 110), (-w * 0.16, 46)], '#ffffff', 0)
    S.text(c, txt, 0, 12, 40, '#141418', outline=0)
    c.restore()


def cushion(c, x, y, s=1.0, ang=0.0, col='#ff8f8f'):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    S.rrect(c, -70, -30, 140, 60, 20, col, 6)
    c.restore()


def popcorn(c, x, y, r, u):
    """White pops around the back (back cracking like popcorn)."""
    if u <= 0 or u >= 1:
        return
    for k in range(6):
        a = k * 1.05 + 0.4
        d = r * (0.4 + 0.8 * u)
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * 0.7 - 40 * u
        sz = 14 * (1 - u * 0.5)
        for dx, dy in ((-sz * 0.5, 0), (sz * 0.5, 0), (0, -sz * 0.5)):
            c.drawCircle(px + dx, py + dy, sz * 0.7, fill('#fffbe8', 1 - u * 0.6))
            c.drawCircle(px + dx, py + dy, sz * 0.7, stroke(INK, 2.5, 1 - u * 0.6))
