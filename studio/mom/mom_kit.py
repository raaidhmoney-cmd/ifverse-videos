"""I WOKE UP AS MY MOM - kit: the family (hero-as-mom keeps the hero's blue pajama colours), the family house
(warm suburban American home: master bedroom, upstairs hallway, kitchen, living room, laundry room) and props."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/phone')
sys.path.insert(0, '/home/claude/stick/hero')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402
from stick import INK, fill, stroke  # noqa: E402

G = 1560
X0, X1 = -1200, 2300
# hero as Mom: Mom's body and messy bun, the hero's own pyjama colours (so viewers know it is him)
HM = dict(hair='bun', hair_col='#3b2a20', top='#a9d6ff', pants='#86aee8', wild=0.35)
MOMS = dict(hair='bun', hair_col='#3b2a20', dress='#ff8fb8')          # the real Mom, fresh, next morning
SON = dict(hair='boy', hair_col='#c0602a', top='#ff8a3a', pants='#2e3a59', shoe_col='#2f9e6b')
SIS = dict(hair='pony', hair_col='#7a3b1d', dress='#b06cff', shoe_col='#ff4f9a')
DAD = dict(hair='boy', hair_col='#3b2a20', top='#5ad1ff', pants='#3f5a8a')
BOY = dict(E1.BOY_PJ)


def person(c, t, style, x, s=1.0, ground=G, shadow=True, **kw):
    p = E1.P(x=x, y=0, s=s, ground=ground, **style)
    p.update(kw)
    j = E1.joints_of(p)
    if shadow:
        E1.shadow(c, x, ground, 120 * s)
    S.figure(c, p, t, j)
    return p, j


def eyebags(c, j, s=1.0, a=1.0, facing=0.0):
    hx, hy = j['head']
    R = 58 * s
    for d in (-1, 1):
        x = hx + d * 0.33 * R + facing * 0.25 * R
        c.drawArc(skia.Rect.MakeXYWH(x - 0.2 * R, hy + 0.1 * R, 0.4 * R, 0.3 * R), 20, 140, False,
                  stroke('#8a5ab8', 5 * s, 0.75 * a))


def mug(c, x, y, s=1.0, steam=1.0, t=0.0, col='#ff4f8b', txt='MOM'):
    S.rrect(c, x - 34 * s, y - 40 * s, 68 * s, 80 * s, 12 * s, col, 6 * s)
    c.drawArc(skia.Rect.MakeXYWH(x + 22 * s, y - 22 * s, 40 * s, 40 * s), -90, 180, False, stroke(INK, 8 * s))
    S.text(c, txt, x, y + 8 * s, 22 * s, '#ffffff', outline=0)
    for k in range(3):
        if steam <= 0:
            break
        xx = x - 18 * s + k * 18 * s + 6 * math.sin(t * 4 + k) * s
        c.drawLine(xx, y - 50 * s, xx + 8 * s * math.sin(t * 3 + k), y - 90 * s, stroke('#ffffff', 5 * s, 0.7 * steam))


def wall_clock(c, x, y, r, hh, mm, label=None):
    c.drawCircle(x, y, r, fill('#ffffff'))
    c.drawCircle(x, y, r, stroke(INK, 8))
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78, x + math.sin(a) * r * 0.9,
                   y - math.cos(a) * r * 0.9, stroke(INK, 5))
    am = mm / 60 * math.tau
    ah = ((hh % 12) + mm / 60) / 12 * math.tau
    c.drawLine(x, y, x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5, stroke(INK, 10))
    c.drawLine(x, y, x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75, stroke('#ff2d55', 6))
    c.drawCircle(x, y, 9, fill(INK))


def time_stamp(c, txt, x, y, u=1.0, col='#ff2d55'):
    """The trend's time stamp: a big digital-clock chip."""
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(u, u)
    w = S.text_w(txt, 74) + 70
    S.rrect(c, -w / 2, -64, w, 108, 26, '#141418', 8, '#ffffff')
    S.text(c, txt, 0, 12, 74, col, outline=0)
    c.restore()


# ------------------------------------------------------------------------------------------------- sets
def master_bedroom(c, t, dawn=1.0):
    PK.room(c, '#c9d8ff', '#a9bdf2', '#b98a64')
    K.window(c, 700, 360, 330, 400, sky='#ffb68a' if dawn else '#bfe6ff', sun=not dawn, curtains='#ff8fb8')
    K.frame_pic(c, 150, 520, 230, 170, 2)
    K.bed(c, x0=-200, x1=520, ground=G, blanket='#ff8fb8', with_blanket=False)
    S.rrect(c, 600, G - 250, 190, 250, 14, '#b77b4b', 7)
    S.line(c, 615, G - 140, 775, G - 140, 5)
    PK.glow(c, 700, G - 330, 110, '#fff3b0', 0.4)
    S.shape(c, [(660, G - 250), (740, G - 250), (722, G - 330), (678, G - 330)], '#ffe9a8', 6)


def upstairs_hall(c, t):
    K.room(c, G, None, X0, X1, wall='#fde2c8', floor='#c9a37c', plank='#b48c63')
    for i, (x, col, sign) in enumerate(((-120, '#5ad1ff', 'MAX'), (420, '#b06cff', 'LILY'), (960, '#2fbf71', None))):
        S.rrect(c, x, 880, 300, G - 880, 10, col, 8)
        c.drawCircle(x + 250, 1240, 14, fill('#ffd23f'))
        c.drawCircle(x + 250, 1240, 14, stroke(INK, 5))
        if sign:
            S.rrect(c, x + 60, 960, 180, 70, 12, '#ffffff', 6)
            S.text(c, sign, x + 150, 1010, 40, '#141418', outline=0)
    K.frame_pic(c, 260, 600, 160, 140, 1)
    K.frame_pic(c, 780, 560, 160, 200, 0)
    c.drawRect(skia.Rect.MakeLTRB(X0, 0, X1, 2000), fill('#3a4a9a', 0.10))


def kitchen(c, t):
    PK.kitchen(c, t)


def counter(c, x0, x1, top=1150, col='#ffffff', front='#7fd6c2'):
    S.rrect(c, x0, top, x1 - x0, 40, 10, col, 7)
    S.rrect(c, x0 + 20, top + 40, x1 - x0 - 40, G - top - 40, 8, front, 7)
    for k in range(1, 4):
        xx = x0 + 20 + (x1 - x0 - 40) * k / 4
        S.line(c, xx, top + 40, xx, G, 5)


def lunchbox(c, x, y, col, s=1.0, lid=0.0):
    S.rrect(c, x - 80 * s, y - 70 * s, 160 * s, 70 * s, 12 * s, col, 6 * s)
    c.save()
    c.translate(x - 80 * s, y - 70 * s)
    c.rotate(-70 * lid)
    S.rrect(c, 0, -26 * s, 160 * s, 26 * s, 10 * s, col, 6 * s)
    c.restore()
    c.drawArc(skia.Rect.MakeXYWH(x - 30 * s, y - 100 * s, 60 * s, 50 * s), 180, 180, False, stroke(INK, 7 * s))


def sandwich(c, x, y, s=1.0, ang=0.0, kind=0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.shape(c, [(-60 * s, 30 * s), (60 * s, 30 * s), (0, -60 * s)], '#f3d08a', 6 * s)
    S.line(c, -45 * s, 18 * s, 45 * s, 18 * s, 8 * s, ('#c0504d', '#8a5a2b', '#ff4f8b')[kind % 3])
    S.line(c, -35 * s, 6 * s, 35 * s, 6 * s, 7 * s, '#7ed37e')
    c.restore()


def crust(c, x, y, s=1.0, ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.drawArc(skia.Rect.MakeXYWH(-50 * s, -40 * s, 100 * s, 80 * s), 200, 140, False, stroke('#c98a3a', 16 * s))
    c.drawArc(skia.Rect.MakeXYWH(-50 * s, -40 * s, 100 * s, 80 * s), 200, 140, False, stroke(INK, 3 * s))
    c.restore()


def plate(c, x, y, s=1.0, food=1.0):
    S.oval(c, x, y, 110 * s, 30 * s, '#ffffff', 6 * s)
    if food > 0:
        S.oval(c, x - 20 * s, y - 14 * s, 40 * s * food, 20 * s * food, '#ffd23f', 5 * s)
        S.oval(c, x + 30 * s, y - 12 * s, 34 * s * food, 16 * s * food, '#7ed37e', 5 * s)


def shoe(c, x, y, s=1.0, col='#2f9e6b', ang=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.shape(c, [(-50 * s, 0), (60 * s, 0), (60 * s, -20 * s), (10 * s, -30 * s), (-10 * s, -56 * s), (-50 * s, -56 * s)],
            col, 6 * s)
    S.line(c, -50 * s, -4 * s, 60 * s, -4 * s, 8 * s, '#ffffff')
    c.restore()


def living(c, t):
    K.living(c, G, X0, X1)
    K.plant(c, 1060, G, 1.0)


def dining(c, t):
    PK.room(c, '#ffe6b8', '#ffc98a', '#c98a5a')
    K.window(c, 640, 400, 340, 380, sky='#ff9f6b', sun=True, curtains='#2fbf71')
    K.frame_pic(c, 120, 520, 220, 170, 1)
    PK.glow(c, 540, 300, 260, '#fff3b0', 0.35)
    S.line(c, 540, -200, 540, 260, 6)
    S.shape(c, [(440, 330), (640, 330), (590, 260), (490, 260)], '#ffd23f', 7)


def fridge(c, x, ground, open_u=0.0, t=0.0):
    S.rrect(c, x - 170, ground - 820, 340, 820, 26, '#eef2f8', 8)
    if open_u > 0:
        c.drawRect(skia.Rect.MakeLTRB(x - 150, ground - 800, x + 150, ground - 20), fill('#fff9d8'))
        PK.glow(c, x, ground - 420, 260, '#fff7c0', 0.7 * open_u)
        for k, yy in enumerate((ground - 600, ground - 380, ground - 160)):
            S.line(c, x - 150, yy, x + 150, yy, 5, '#c0c6d0')
        S.rrect(c, x - 120, ground - 700, 80, 100, 10, '#ffffff', 5)
        S.oval(c, x + 40, ground - 420, 60, 36, '#ff4d4d', 5)
        S.rrect(c, x - 110, ground - 280, 120, 110, 12, '#7ed37e', 5)
        S.shape(c, [(x - 170, ground - 820), (x - 170 - 260 * open_u, ground - 780), (x - 170 - 260 * open_u,
                                                                                         ground - 40),
                    (x - 170, ground)], '#dfe5ee', 8)
    else:
        S.line(c, x - 170, ground - 540, x + 170, ground - 540, 6)
        S.line(c, x + 130, ground - 700, x + 130, ground - 600, 10, '#c0c6d0')
        S.line(c, x + 130, ground - 480, x + 130, ground - 300, 10, '#c0c6d0')
        for k, col in enumerate(('#ff4f8b', '#5ad1ff', '#ffd23f')):
            S.rrect(c, x - 110 + k * 70, ground - 760 + k * 30, 54, 70, 6, col, 4)


def laundry_room(c, t):
    PK.room(c, '#c8f0e6', '#94dcc8', '#b0b8c8')
    for k, x in enumerate((60, 520)):
        S.rrect(c, x, G - 520, 400, 520, 30, '#ffffff', 8)
        c.drawCircle(x + 200, G - 260, 140, fill('#bfe6ff'))
        c.drawCircle(x + 200, G - 260, 140, stroke(INK, 8))
        c.drawCircle(x + 200, G - 260, 100, stroke('#8aa0c0', 5))
        for i in range(3):
            c.drawCircle(x + 60 + i * 50, G - 470, 12, fill(('#ff4d4d', '#2fbf71', '#ffd23f')[i]))


SOCK_COLS = ('#ff4d4d', '#5ad1ff', '#ffd23f', '#b06cff', '#2fbf71', '#ff8a3a', '#ff8fb8', '#ffffff', '#141418',
             '#8a5a2b', '#7b5cff', '#c0c6d0')


def sock(c, x, y, s=1.0, ang=0.0, col='#ff4d4d'):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.shape(c, [(-18 * s, -70 * s), (18 * s, -70 * s), (18 * s, 10 * s), (60 * s, 18 * s), (60 * s, 46 * s),
                (-18 * s, 46 * s)], col, 6 * s)
    S.line(c, -18 * s, -52 * s, 18 * s, -52 * s, 6 * s, '#ffffff' if col != '#ffffff' else '#c0c6d0')
    c.restore()


def laundry_pile(c, x, ground, s=1.0, t=0.0):
    cols = ('#ff8fb8', '#5ad1ff', '#ffd23f', '#2fbf71', '#b06cff', '#ff8a3a', '#ffffff', '#86aee8')
    for i in range(26):
        a = i * 2.39
        rr = (i % 7) * 0.13
        px = x + math.cos(a) * 260 * rr * s * 1.6
        py = ground - 40 * s - (1 - rr) * 330 * s - (i % 3) * 20 * s
        S.oval(c, px, py, 95 * s, 48 * s, cols[i % len(cols)], 6 * s)


def basket(c, x, ground, s=1.0, full=1.0):
    S.shape(c, [(x - 150 * s, ground - 220 * s), (x + 150 * s, ground - 220 * s), (x + 120 * s, ground),
                (x - 120 * s, ground)], '#e8c49a', 7 * s)
    for k in range(4):
        S.line(c, x - 130 * s, ground - 50 * s - k * 45 * s, x + 130 * s, ground - 50 * s - k * 45 * s, 4 * s,
               '#b98a5a')
    if full > 0:
        for i in range(5):
            S.oval(c, x - 100 * s + i * 50 * s, ground - 225 * s - (i % 2) * 20 * s, 60 * s, 34 * s,
                   ('#ff8fb8', '#5ad1ff', '#ffd23f', '#2fbf71', '#ffffff')[i], 5 * s)


def pancakes(c, x, y, s=1.0, n=4, t=0.0):
    S.oval(c, x, y + 20 * s, 150 * s, 34 * s, '#ffffff', 6 * s)
    for k in range(n):
        S.oval(c, x, y - k * 26 * s, 110 * s, 30 * s, '#e8a85a', 6 * s)
    S.rrect(c, x - 30 * s, y - n * 26 * s - 18 * s, 60 * s, 26 * s, 6 * s, '#fff3a8', 4 * s)
    for k in range(3):
        xx = x - 30 * s + k * 30 * s + 6 * math.sin(t * 4 + k) * s
        c.drawLine(xx, y - n * 26 * s - 40 * s, xx + 8 * s * math.sin(t * 3 + k), y - n * 26 * s - 100 * s,
                   stroke('#ffffff', 5 * s, 0.7))


def heart(c, x, y, r, a=1.0):
    S.heart(c, x, y, r)
