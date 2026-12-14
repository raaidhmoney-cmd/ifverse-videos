"""I WOKE UP AS SANTA - the worlds: the North Pole (workshop, gift mountain, the list office, the reindeer barn),
space with the globe, Christmas Eve night (big moon, aurora, rooftops, a modern house with no chimney, the back
door with the dog flap, a cosy living room, the chimney of house one million and its cross-section), the hero's own
house (with a little snowman in the yard), and the next morning. Bright, rich colour like the Billionaire episode."""
import math
import sys

sys.path.insert(0, '/home/claude/stick/santa')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import santa_kit as SK  # noqa: E402
from santa_kit import GOLD, GREEN, INK, RED, S, clamp, fill, glow, grad, lerp, stroke  # noqa: E402

X0, X1 = -1200, 2300
G = SK.G


def _blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def mixc(a, b, u):
    ca, cb = SK.C(a), SK.C(b)
    r = lambda v, k: (v >> k) & 255  # noqa: E731
    out = [int(lerp(r(ca, k), r(cb, k), u)) for k in (16, 8, 0)]
    return '#%02x%02x%02x' % tuple(out)


def sky(c, top, bot, y0=-700, y1=1700):
    grad(c, X0, y0, X1 - X0, y1 - y0, top, bot)


def stars(c, t, n=70, seed=4, a=1.0, y1=1100):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x, y = rng.uniform(X0, X1), rng.uniform(-600, y1)
        tw = 0.55 + 0.45 * math.sin(t * rng.uniform(2, 5) + i)
        r = rng.uniform(4, 10)
        if i % 5 == 0:
            S.sparkle(c, x, y, r * 2.2, '#ffffff', a * tw)
        else:
            c.drawCircle(x, y, r * 0.5, fill('#ffffff', a * tw))


def aurora(c, t, a=1.0, y=300):
    for k, (col, amp, off) in enumerate((('#49f2a8', 90, 0.0), ('#7af7ff', 70, 1.3), ('#ff7ad9', 60, 2.4))):
        pa = skia.Path()
        pts = []
        for i in range(30):
            x = X0 + i * (X1 - X0) / 29
            yy = y + k * 70 + amp * math.sin(x / 260 + t * 0.6 + off) + 40 * math.sin(x / 120 - t + off)
            pts.append((x, yy))
        pa.moveTo(*pts[0])
        for p in pts[1:]:
            pa.lineTo(*p)
        for p in reversed(pts):
            pa.lineTo(p[0], p[1] + 220)
        pa.close()
        pt = fill(col, 0.22 * a)
        pt.setMaskFilter(_blur(40))
        c.drawPath(pa, pt)


def snowfall(c, t, n=60, seed=3, a=0.9, x0=X0, x1=X1, y0=-600, y1=2000, speed=1.0, size=1.0):
    rng = np.random.default_rng(seed)
    h = y1 - y0
    for i in range(n):
        x = rng.uniform(x0, x1) + 30 * math.sin(t * rng.uniform(0.5, 1.5) + i)
        v = rng.uniform(60, 160) * speed
        y = y0 + (rng.uniform(0, h) + t * v) % h
        r = rng.uniform(4, 11) * size
        c.drawCircle(x, y, r, fill('#ffffff', a * rng.uniform(0.6, 1.0)))


def snow_ground(c, top, x0=X0, x1=X1, col='#f4f9ff', shade='#d3e5f7', y1=2600):
    pa = skia.Path()
    pa.moveTo(x0, top + 20)
    for i in range(40):
        x = x0 + i * (x1 - x0) / 39
        pa.lineTo(x, top + 14 * math.sin(x / 140) + 8 * math.sin(x / 47))
    pa.lineTo(x1, y1)
    pa.lineTo(x0, y1)
    pa.close()
    c.drawPath(pa, fill(col))
    c.drawPath(pa, stroke(INK, 8))
    for i in range(14):
        x = x0 + 120 + i * 260
        S.oval(c, x, top + 90 + 50 * (i % 3), 120, 16, shade, 0)


def mountains(c, base, col='#e6f3ff', shade='#c7def5'):
    for k, (x, w, h) in enumerate(((-500, 900, 620), (250, 1100, 760), (1150, 1000, 640), (-1100, 800, 520),
                                   (1900, 900, 560))):
        S.shape(c, [(x - w / 2, base), (x, base - h), (x + w / 2, base)], col, 7)
        S.shape(c, [(x, base - h), (x + w * 0.18, base - h * 0.62), (x + w * 0.05, base - h * 0.55),
                    (x - w * 0.08, base - h * 0.7)], shade, 0)


def candy_pole(c, x, ground, h=520, s=1.0):
    w = 34 * s
    S.rrect(c, x - w / 2, ground - h, w, h, w / 2, '#ffffff', 7)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - w / 2, ground - h, w, h))
    for k in range(int(h / 50) + 2):
        y = ground - h + k * 50
        S.shape(c, [(x - w, y), (x + w, y - 30), (x + w, y - 10), (x - w, y + 20)], RED, 0)
    c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, ground - h, w, h), w / 2, w / 2),
                stroke(INK, 7))
    c.drawCircle(x, ground - h - 16, 26, fill(GOLD))
    c.drawCircle(x, ground - h - 16, 26, stroke(INK, 6))


def string_lights(c, t, x0, y0, x1, y1, sag=60, n=12, phase=0.0):
    cols = ('#ff4d4d', '#ffd23f', '#2fbf71', '#4f8bff', '#ff8fb8')
    pts = []
    for i in range(n + 1):
        u = i / n
        pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + sag * math.sin(math.pi * u)))
    for a, b in zip(pts, pts[1:]):
        c.drawLine(*a, *b, stroke(INK, 4))
    for i, (x, y) in enumerate(pts[1:-1]):
        col = cols[(i + int(phase)) % 5]
        on = 0.6 + 0.4 * math.sin(t * 5 + i * 1.7)
        glow(c, x, y + 14, 26, col, 0.55 * on)
        S.oval(c, x, y + 14, 9, 13, col, 3)


def workshop(c, t, x=520, ground=G, board=None):
    w, h = 980, 640
    x0 = x - w / 2
    S.rrect(c, x0, ground - h, w, h, 10, '#c8553d', 9)
    for k in range(9):
        c.drawLine(x0 + 10, ground - h + 70 * k + 40, x0 + w - 10, ground - h + 70 * k + 40, stroke('#a8432f', 4))
    S.shape(c, [(x0 - 80, ground - h + 10), (x, ground - h - 330), (x0 + w + 80, ground - h + 10)], '#2f9e6b', 9)
    S.shape(c, [(x0 - 90, ground - h + 14), (x0 - 40, ground - h - 30), (x, ground - h - 340), (x0 + w + 40,
                                                                                               ground - h - 30),
                (x0 + w + 90, ground - h + 14), (x0 + w + 20, ground - h - 6), (x, ground - h - 290),
                (x0 - 20, ground - h - 6)], '#ffffff', 7)
    for px in (x0 + 10, x0 + w - 10):
        candy_pole(c, px, ground, h + 10, 1.3)
    S.rrect(c, x - 110, ground - 330, 220, 330, 100, '#7a3e1d', 9)
    c.drawCircle(x + 70, ground - 170, 12, fill(GOLD))
    for wx in (x0 + 170, x0 + w - 170):
        S.rrect(c, wx - 90, ground - 470, 180, 170, 80, '#ffd36b', 9)
        glow(c, wx, ground - 390, 120, '#ffe9a8', 0.5)
        c.drawLine(wx, ground - 470, wx, ground - 300, stroke(INK, 6))
        c.drawLine(wx - 90, ground - 385, wx + 90, ground - 385, stroke(INK, 6))
    if board:
        bw, bh = 760, 200
        by = ground - h - 60
        S.rrect(c, x - bw / 2, by - bh, bw, bh, 22, '#141418', 9)
        S.text(c, board[0], x, by - bh + 70, 50, '#ffffff', outline=0)
        S.text(c, board[1], x, by - 26, 92, '#ffd23f', outline=0)
    SK.string_lights = string_lights
    string_lights(c, t, x0 - 60, ground - h + 10, x0 + w + 60, ground - h + 10, 50, 14)


def north_pole(c, t, dusk=0.0, board=None, pile=True, ground=G):
    sky(c, mixc('#5cc2ff', '#28368f', dusk), mixc('#d9f3ff', '#ff9f8a', dusk))
    if dusk > 0:
        stars(c, t, 50, 4, dusk)
        aurora(c, t, dusk, 150)
    mountains(c, ground - 150)
    snow_ground(c, ground - 40)
    workshop(c, t, 300, ground, board)
    if pile:
        SK.gift_pile(c, 900, 1600, ground, 5, 3, t)
    candy_pole(c, -330, ground + 30, 460)
    candy_pole(c, 1750, ground + 30, 460)
    snowfall(c, t, 70, 3, 0.85)


def space(c, t):
    sky(c, '#0f1650', '#3a4fc4', -700, 2600)
    stars(c, t, 120, 8, 1.0, 2400)
    for k in range(3):
        glow(c, -200 + k * 700, 300 + k * 600, 300, ('#7b5cff', '#ff7ad9', '#49f2a8')[k], 0.18)


def office(c, t, ground=1560):
    grad(c, X0, -600, X1 - X0, ground + 600, '#ffd9a8', '#f2b779')
    for k in range(-8, 22):
        c.drawLine(k * 110, -600, k * 110, ground, stroke('#e5a466', 4))
    for sy in (520, 900):
        S.rrect(c, -500, sy, 900, 26, 8, '#9b5a2b', 6)
        for i in range(6):
            col, rib = SK.GIFT_COLS[(i + sy) % 7]
            SK.gift(c, -430 + i * 150, sy, 110, 120, col, rib)
    S.rrect(c, 620, 380, 380, 420, 30, '#bfe6ff', 10)
    snowfall(c, t, 18, 9, 0.9, 630, 990, 390, 790, 0.6, 0.8)
    c.drawLine(810, 380, 810, 800, stroke(INK, 8))
    c.drawLine(620, 590, 1000, 590, stroke(INK, 8))
    grad(c, X0, ground, X1 - X0, 800, '#c98b5a', '#a86c3f')
    c.drawLine(X0, ground, X1, ground, stroke(INK, 9))
    for k in range(-6, 20):
        c.drawLine(k * 160, ground, k * 160 - 90, ground + 500, stroke('#9a5f33', 4))
    string_lights(c, t, -600, 140, 1700, 140, 70, 16)


def barn(c, t, x=700, ground=G, dusk=0.6):
    sky(c, mixc('#5cc2ff', '#3346b0', dusk), mixc('#d9f3ff', '#ffab8a', dusk))
    stars(c, t, 30, 6, dusk * 0.8)
    mountains(c, ground - 120)
    snow_ground(c, ground - 30)
    w, h = 900, 600
    x0 = x - w / 2
    S.shape(c, [(x0, ground), (x0, ground - h), (x, ground - h - 260), (x0 + w, ground - h), (x0 + w, ground)],
            '#d6453b', 9)
    S.shape(c, [(x0 - 60, ground - h + 20), (x, ground - h - 300), (x0 + w + 60, ground - h + 20), (x0 + w + 10,
                                                                                                  ground - h + 30),
                (x, ground - h - 230), (x0 - 10, ground - h + 30)], '#ffffff', 7)
    S.rrect(c, x - 200, ground - 400, 400, 400, 8, '#a83229', 8)
    for a, b in (((x - 200, ground - 400), (x + 200, ground)), ((x + 200, ground - 400), (x - 200, ground))):
        c.drawLine(*a, *b, stroke('#ffffff', 14))
    S.rrect(c, x - 230, ground - 520, 460, 90, 14, '#fff4d6', 8)
    S.text(c, 'REINDEER', x, ground - 455, 58, '#7a3e1d', outline=0)
    for k in range(6):
        fx = -700 + k * 70
        c.drawLine(fx, ground - 160, fx, ground, stroke('#8a5528', 16))
    c.drawLine(-720, ground - 120, -330, ground - 120, stroke('#8a5528', 12))
    string_lights(c, t, x0 - 20, ground - h + 10, x, ground - h - 250, 30, 8)
    string_lights(c, t, x, ground - h - 250, x0 + w + 20, ground - h + 10, 30, 8, 2)
    snowfall(c, t, 50, 5, 0.85)


def night(c, t, moon=(820, 420), moon_r=170, aur=1.0, y1=1700):
    sky(c, '#16246e', '#4f78e6', -700, y1)
    stars(c, t, 90, 11, 1.0, y1)
    if aur > 0:
        aurora(c, t, aur, 220)
    mx, my = moon
    glow(c, mx, my, moon_r * 1.9, '#fff3c4', 0.35)
    c.drawCircle(mx, my, moon_r, fill('#fff6d6'))
    for dx, dy, rr in ((-0.35, -0.2, 0.22), (0.3, 0.25, 0.16), (0.1, -0.45, 0.1), (-0.1, 0.4, 0.12)):
        c.drawCircle(mx + dx * moon_r, my + dy * moon_r, rr * moon_r, fill('#f0e0b0'))
    c.drawCircle(mx, my, moon_r, stroke(INK, 8))


def house(c, x, ground, w, h, wall='#ffd98a', roof='#4f5bd5', chimney=True, lights=True, t=0.0, k=0,
          door='#e3262f', flat=False, snowman=False):
    x0 = x - w / 2
    S.rrect(c, x0, ground - h, w, h, 8, wall, 8)
    if flat:
        S.rrect(c, x0 - 30, ground - h - 40, w + 60, 50, 10, '#ffffff', 8)
    else:
        if chimney:
            S.rrect(c, x0 + w * 0.68, ground - h - w * 0.42, w * 0.13, w * 0.3, 4, '#b5523b', 7)
            S.rrect(c, x0 + w * 0.66, ground - h - w * 0.45, w * 0.17, w * 0.06, 6, '#ffffff', 6)
        S.shape(c, [(x0 - 40, ground - h + 10), (x, ground - h - w * 0.42), (x0 + w + 40, ground - h + 10)], roof, 8)
        S.shape(c, [(x0 - 46, ground - h + 12), (x, ground - h - w * 0.45), (x0 + w + 46, ground - h + 12),
                    (x0 + w, ground - h - 10), (x, ground - h - w * 0.36), (x0, ground - h - 10)], '#ffffff', 6)
    nwin = max(1, int(w / 220))
    for i in range(nwin):
        wx = x0 + (i + 0.5) * w / nwin
        S.rrect(c, wx - 55, ground - h + 70, 110, 120, 10, '#ffd36b', 7)
        glow(c, wx, ground - h + 130, 80, '#ffe9a8', 0.45)
        c.drawLine(wx, ground - h + 70, wx, ground - h + 190, stroke(INK, 5))
    S.rrect(c, x - 60, ground - 200, 120, 200, 10, door, 8)
    c.drawCircle(x, ground - 245, 34, stroke('#2fbf71', 16))
    c.drawCircle(x, ground - 245, 34, stroke(INK, 3))
    c.drawCircle(x + 30, ground - 100, 8, fill(GOLD))
    if lights:
        string_lights(c, t, x0 - 30, ground - h + 4, x0 + w + 30, ground - h + 4, 26, int(w / 70), k)
    if snowman:
        sx = x0 + w + 160
        S.oval(c, sx, ground - 70, 80, 72, '#ffffff', 7)
        S.oval(c, sx, ground - 185, 58, 52, '#ffffff', 7)
        c.drawCircle(sx, ground - 268, 40, fill('#ffffff'))
        c.drawCircle(sx, ground - 268, 40, stroke(INK, 7))
        for ex in (-14, 14):
            c.drawCircle(sx + ex, ground - 276, 6, fill(INK))
        S.shape(c, [(sx, ground - 264), (sx + 46, ground - 258), (sx, ground - 252)], '#ff8a1f', 4)
        S.rrect(c, sx - 34, ground - 330, 68, 40, 6, '#25252e', 5)
        c.drawLine(sx - 50, ground - 228, sx + 50, ground - 222, stroke('#e3262f', 14))


def rooftops(c, t, ground=1850, scale=1.0):
    cols = [('#ffd98a', '#4f5bd5'), ('#ffb3c7', '#2f9e6b'), ('#bfe6ff', '#e3262f'), ('#c9f2c0', '#7b5cff'),
            ('#ffe0b3', '#14a8a0')]
    for k in range(7):
        x = -900 + k * 520
        w = 420 * scale
        h = (280 + 60 * (k % 3)) * scale
        wall, roof = cols[k % 5]
        house(c, x, ground, w, h, wall, roof, chimney=(k % 2 == 0), t=t, k=k)


def modern_roof(c, t, ground=1900):
    """A white cube house with a flat snowy roof: no chimney anywhere."""
    night(c, t, (860, 360), 150)
    rooftops(c, t, 2150, 0.9)
    x0, x1, top = -300, 1400, 1180
    S.rrect(c, x0, top, x1 - x0, ground + 400 - top, 6, '#f7f7fb', 9)
    for i in range(4):
        wx = x0 + 120 + i * 400
        S.rrect(c, wx, top + 140, 300, 380, 8, '#8fd4ff', 7)
        glow(c, wx + 150, top + 330, 160, '#fff2c4', 0.35)
        c.drawLine(wx + 150, top + 140, wx + 150, top + 520, stroke(INK, 5))
    S.rrect(c, x0 - 40, top - 70, x1 - x0 + 80, 90, 14, '#ffffff', 9)
    for i in range(10):
        S.oval(c, x0 + 60 + i * 170, top - 70, 70, 22, '#ffffff', 0)
    string_lights(c, t, x0 - 30, top + 20, x1 + 30, top + 20, 30, 20)


def back_door_room(c, t, ground=1560, flap_open=0.0):
    """Inside a dark-blue night kitchen-living room by the back door, with the dog flap; the tree glows on the right."""
    grad(c, X0, -600, X1 - X0, ground + 600, '#b8d4ff', '#8fb3f0')
    for k in range(-10, 24):
        c.drawLine(k * 90, -600, k * 90, ground, stroke('#a5c4f7', 5))
    grad(c, X0, ground, X1 - X0, 800, '#e0b07a', '#c98b5a')
    c.drawLine(X0, ground, X1, ground, stroke(INK, 9))
    dx = 120
    S.rrect(c, dx, ground - 860, 420, 860, 10, '#ffffff', 9)
    S.rrect(c, dx + 40, ground - 820, 340, 380, 8, '#20306e', 7)
    night_mini(c, t, dx + 40, ground - 820, 340, 380)
    c.drawCircle(dx + 380, ground - 420, 14, fill(GOLD))
    fw, fh = 190, 170
    fx, fy = dx + 210 - fw / 2, ground - fh - 30
    S.rrect(c, fx - 14, fy - 14, fw + 28, fh + 28, 18, '#7a8394', 7)
    c.save()
    c.translate(fx, fy)
    c.scale(1, 1 - 0.9 * flap_open)
    S.rrect(c, 0, 0, fw, fh, 10, '#9aa6bd', 6)
    c.restore()
    S.text(c, 'DOG', dx + 210, fy - 40, 40, '#7a8394', outline=0)
    tree(c, t, 1350, ground, 1.0)


def night_mini(c, t, x, y, w, h):
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    grad(c, x, y, w, h, '#1d2c7a', '#4f78e6')
    c.drawCircle(x + w * 0.7, y + h * 0.3, 40, fill('#fff6d6'))
    snowfall(c, t, 14, 21, 0.9, x, x + w, y, y + h, 0.7, 0.7)
    c.restore()


def tree(c, t, x, ground, s=1.0, lights=True):
    S.rrect(c, x - 40 * s, ground - 120 * s, 80 * s, 120 * s, 8, '#8a5528', 7)
    tiers = [(ground - 100 * s, 330), (ground - 300 * s, 270), (ground - 480 * s, 200), (ground - 640 * s, 130)]
    for k, (by, w) in enumerate(tiers):
        w *= s
        S.shape(c, [(x - w, by), (x, by - 280 * s), (x + w, by)], '#1f9e5a' if k % 2 else '#22b35e', 8,
                smooth_k=0.04)
    if lights:
        rng = np.random.default_rng(13)
        cols = ('#ff4d4d', '#ffd23f', '#4f8bff', '#ff8fb8', '#ffffff')
        for i in range(26):
            k = i % 4
            by, w = tiers[k]
            u = rng.uniform(-0.8, 0.8)
            yy = by - rng.uniform(20, 200) * s
            xx = x + u * w * s * (1 - (by - yy) / (290 * s))
            col = cols[i % 5]
            on = 0.6 + 0.4 * math.sin(t * 4 + i * 1.3)
            glow(c, xx, yy, 22 * s, col, 0.6 * on)
            c.drawCircle(xx, yy, 11 * s, fill(col))
            c.drawCircle(xx, yy, 11 * s, stroke(INK, 3))
    top = ground - 900 * s
    glow(c, x, top, 90 * s, '#ffe066', 0.6)
    S.sparkle(c, x, top, 60 * s, GOLD, 1.0)


def living_room(c, t, ground=1560, morning=False, tree_x=850, plate=True, window_x=-150):
    wall0, wall1 = ('#fff0d6', '#ffd9b0') if morning else ('#ffd2b8', '#f2a98a')
    grad(c, X0, -600, X1 - X0, ground + 600, wall0, wall1)
    for k in range(-10, 26):
        for j in range(-3, 14):
            c.drawCircle(k * 120 + (j % 2) * 60, j * 140, 8, fill('#ffffff', 0.25))
    S.rrect(c, X0, ground - 260, X1 - X0, 30, 4, '#c96f4a', 5)
    grad(c, X0, ground, X1 - X0, 800, '#c98b5a', '#a86c3f')
    c.drawLine(X0, ground, X1, ground, stroke(INK, 9))
    for k in range(-8, 24):
        c.drawLine(k * 150, ground, k * 150 - 80, ground + 500, stroke('#9a5f33', 4))
    wx, wy, ww, wh = window_x, 420, 420, 520
    S.rrect(c, wx - 20, wy - 20, ww + 40, wh + 40, 16, '#ffffff', 9)
    if morning:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(wx, wy, ww, wh))
        grad(c, wx, wy, ww, wh, '#8fd4ff', '#e6f7ff')
        c.drawCircle(wx + ww * 0.75, wy + 120, 60, fill('#fff1a8'))
        S.oval(c, wx + ww / 2, wy + wh, ww * 0.8, 120, '#ffffff', 0)
        c.restore()
    else:
        night_mini(c, t, wx, wy, ww, wh)
    c.drawLine(wx + ww / 2, wy, wx + ww / 2, wy + wh, stroke(INK, 7))
    c.drawLine(wx, wy + wh / 2, wx + ww, wy + wh / 2, stroke(INK, 7))
    for sx, cx_ in ((-1, wx - 10), (1, wx + ww + 10)):
        S.shape(c, [(cx_, wy - 40), (cx_ + sx * 90, wy - 40), (cx_ + sx * 60, wy + wh + 60), (cx_, wy + wh + 60)],
                '#e3262f', 7)
    S.oval(c, 450, ground + 150, 520, 90, '#e3262f', 7)
    S.oval(c, 450, ground + 150, 420, 60, '#ff6b6b', 0)
    tree(c, t, tree_x, ground, 1.0)
    for i, (gx, w_, h_) in enumerate(((tree_x - 230, 150, 130), (tree_x + 220, 130, 150), (tree_x - 60, 110, 100))):
        col, rib = SK.GIFT_COLS[i + 2]
        SK.gift(c, gx, ground + 40, w_, h_, col, rib)
    if plate:
        S.rrect(c, -480, ground - 330, 300, 22, 6, '#9b5a2b', 6)
        for lx in (-460, -220):
            c.drawLine(lx, ground - 310, lx, ground, stroke('#7a3e1d', 14))
        SK.cookie_plate(c, -370, ground - 345, 0.7)
    if morning:
        PKsun(c)


def PKsun(c):
    for k in range(3):
        pa = skia.Path()
        pa.moveTo(-150 + k * 150, 420)
        pa.lineTo(120 + k * 150, 420)
        pa.lineTo(700 + k * 250, 1700)
        pa.lineTo(300 + k * 250, 1700)
        pa.close()
        c.drawPath(pa, fill('#fff1b8', 0.16))


def chimney_roof(c, t, ground=1900, number='HOUSE #1,000,000', ox=540):
    night(c, t, (250, 380), 140)
    rooftops(c, t, 2250, 0.9)
    S.shape(c, [(-900, ground), (540, 1050), (2000, ground)], '#4f5bd5', 9)
    S.shape(c, [(-920, ground + 5), (540, 1020), (2020, ground + 5), (1900, ground - 20), (540, 1080),
                (-800, ground - 20)], '#ffffff', 7)
    cx, top = ox + 120, 980
    S.rrect(c, cx - 150, top, 300, 700, 8, '#b5523b', 9)
    for r in range(10):
        y = top + 30 + r * 66
        c.drawLine(cx - 150, y, cx + 150, y, stroke('#8e3d2b', 5))
        for b in range(3):
            bx = cx - 150 + (b + 0.5 * (r % 2)) * 100
            c.drawLine(bx, y, bx, y + 66, stroke('#8e3d2b', 5))
    S.rrect(c, cx - 175, top - 40, 350, 70, 10, '#ffffff', 8)
    if number:
        S.rrect(c, cx - 250, top + 200, 500, 110, 16, '#ffd23f', 8)
        S.text(c, number, cx, top + 275, 52, INK, outline=0)


def chimney_cut(c, t, cx=540, top=720, bottom=1700, inner=200):
    """Cross-section: night sky above the roof, the chimney shaft, a living room fireplace below."""
    night(c, t, (880, 300), 120, 0.6, 900)
    S.shape(c, [(-900, 1060), (cx, top + 120), (2000, 1060), (2000, 1100), (-900, 1100)], '#4f5bd5', 8)
    grad(c, X0, 1100, X1 - X0, 1400, '#ffd2b8', '#f2a98a')
    c.drawLine(X0, 1100, X1, 1100, stroke(INK, 9))
    w = inner + 160
    S.rrect(c, cx - w / 2, top, w, bottom - top, 8, '#b5523b', 9)
    for r in range(int((bottom - top) / 60)):
        y = top + 20 + r * 60
        c.drawLine(cx - w / 2, y, cx + w / 2, y, stroke('#8e3d2b', 5))
    S.rrect(c, cx - inner / 2, top - 4, inner, bottom - top - 160, 6, '#2a1d2a', 0)
    S.rrect(c, cx - w / 2 - 20, top - 40, w + 40, 60, 10, '#ffffff', 8)
    S.rrect(c, cx - 230, bottom - 220, 460, 240, 20, '#7a3e1d', 9)
    S.rrect(c, cx - 150, bottom - 180, 300, 200, 60, '#2a1d2a', 6)
    for i, sx in enumerate((-300, 300)):
        S.shape(c, [(cx + sx - 40, bottom - 280), (cx + sx + 40, bottom - 280), (cx + sx + 40, bottom - 160),
                    (cx + sx + 80, bottom - 130), (cx + sx + 20, bottom - 110), (cx + sx - 40, bottom - 160)],
                ('#e3262f', '#22b35e')[i], 6)
        S.rrect(c, cx + sx - 48, bottom - 300, 96, 34, 10, '#ffffff', 6)
    grad(c, X0, bottom + 20, X1 - X0, 600, '#c98b5a', '#a86c3f')
    c.drawLine(X0, bottom + 20, X1, bottom + 20, stroke(INK, 9))


def hero_house(c, t, ground=1620):
    night(c, t, (880, 330), 150, 0.8)
    rooftops(c, t, 1500, 0.6)
    snow_ground(c, ground - 30)
    house(c, 380, ground, 820, 560, '#bfe6ff', '#e3262f', chimney=True, t=t, k=1, door='#22b35e', snowman=True)
    S.rrect(c, 980, ground - 210, 26, 180, 6, '#7a3e1d', 5)
    S.rrect(c, 940, ground - 270, 110, 70, 14, '#4f8bff', 6)
    snowfall(c, t, 55, 31, 0.85)


def window_inside(c, t, ground=1560, x=540, y=880, w=760, h=860):
    """Inside the hero's living room, looking at the big window (morning snow outside)."""
    grad(c, X0, -600, X1 - X0, ground + 600, '#fff0d6', '#ffd9b0')
    grad(c, X0, ground, X1 - X0, 800, '#c98b5a', '#a86c3f')
    c.drawLine(X0, ground, X1, ground, stroke(INK, 9))
    S.rrect(c, x - w / 2 - 30, y - h / 2 - 30, w + 60, h + 60, 20, '#ffffff', 10)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h))
    grad(c, x - w / 2, y - h / 2, w, h, '#8fd4ff', '#e6f7ff')
    S.oval(c, x, y + h / 2 + 40, w, 260, '#ffffff', 6)
    snowfall(c, t, 25, 41, 0.9, x - w / 2, x + w / 2, y - h / 2, y + h / 2, 0.6)
    c.restore()
    S.rrect(c, x - w / 2 - 50, y + h / 2 + 10, w + 100, 50, 10, '#ffffff', 8)
