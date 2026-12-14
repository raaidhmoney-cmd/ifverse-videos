"""I WOKE UP AS MY FRIEND'S PHONE - the friend's own world. The hero IS his friend's phone all day: the hero's face
on its screen, a status bar (five bars), heat, oil smudges, cracks, and the phone's own screens (keypad, reels, a
call from Mom, the chat with "Don't Answer", the contact edit). The friend (ginger hair, green hoodie, red cap), his
room, bathroom and kitchen, the school bus, the classroom, the hallway, the schoolyard, the back pocket and the life
flash. Same stickman look as the Girl video, bright Billionaire-level light and colour. No brands, no real apps."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/hero')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/billionaire')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import hero_kit as H  # noqa: E402
import kit as K  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, eout, fill, figure, io, lerp, stroke  # noqa: E402

P = E1.P
J = E1.joints_of
G = 1600
FLOOR_Y = 1560
X0, X1 = -1200, 2300

HERO = dict(E1.BOY_PJ)                       # the hero's own look (same colours every episode)
FRIEND = dict(hair='boy', hair_col='#e07b2a', top='#2fbf71', pants='#2e3a59', shoe_col='#ff4d4d')
FMOM = dict(hair='bun', hair_col='#c0602a')  # the friend's mom (only on the call screen)
CAP, CAP_D = '#ff4d4d', '#c93636'
CASE, CASE_D = '#7b5cff', '#5a3fd6'
KIDS = H.KIDS
PW, PH = 300, 600                             # the phone at s=1
CLOCK = ['6:00']                              # the time on the status bar (set per shot)
SCR = (-PW / 2 + 22, -PH / 2 + 22, PW - 44, PH - 44)


# ------------------------------------------------------------------------------------------------------- helpers
def _blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def glow(c, x, y, r, col, a=0.6):
    p = fill(col, a)
    p.setMaskFilter(_blur(r * 0.6))
    c.drawCircle(x, y, r, p)


def grad(c, x, y, w, h, c0, c1, vertical=True):
    pa = skia.Paint(AntiAlias=True)
    p1 = skia.Point(x, y + h) if vertical else skia.Point(x + w, y)
    pa.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), p1], [C(c0), C(c1)]))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pa)


def soft_shadow(c, x, y, w, a=0.18):
    p = fill('#000000', a)
    p.setMaskFilter(_blur(12))
    c.drawOval(skia.Rect.MakeXYWH(x - w / 2, y - w * 0.09, w, w * 0.18), p)


def clip_rrect(c, x, y, w, h, r):
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), skia.ClipOp.kIntersect, True)


def hero_head(c, x, y, s, t, expr='normal', look=(0.0, 0.0), tilt=0.0, **kw):
    kw.setdefault('facing', 0.0)
    p = P(s=s, expr=expr, look=look, **HERO)
    p.update(kw)
    S.head_only(c, p, x, y, tilt, t)
    return p


def tears(c, x, y, R, t, a=1.0):
    for sx in (-1, 1):
        ex = x + sx * R * 0.36
        for k in range(2):
            u = (t * 1.7 + k * 0.5) % 1.0
            S.oval(c, ex + sx * R * 0.06, y + R * 0.08 + u * R * 0.95, R * 0.075, R * 0.11, '#6fc8ff', 0,
                   alpha=a * (1 - u * 0.7))


# --------------------------------------------------------------------------------------------------- the phone
def wallpaper(c, t):
    x, y, w, h = SCR
    grad(c, x, y, w, h, '#6ec6ff', '#b38cff')
    for k in range(5):
        bx = x + (k * 97 + t * 14) % w
        c.drawCircle(bx, y + 90 + k * 105, 24 + k * 6, fill('#ffffff', 0.13))


def status_bar(c, clock='6:00', bars=5, batt=0.9, col='#ffffff'):
    x, y, w, h = SCR
    S.text(c, clock, x + 40, y + 38, 22, col, outline=0)
    S.rrect(c, -38, y + 12, 76, 26, 13, '#000000', 0)
    bx = x + w - 100
    for k in range(5):
        hh = 6 + k * 3.6
        c.drawRect(skia.Rect.MakeXYWH(bx + k * 8, y + 34 - hh, 5.5, hh), fill(col, 1.0 if k < bars else 0.28))
    c.drawRoundRect(skia.Rect.MakeXYWH(x + w - 50, y + 17, 32, 16), 4, 4, stroke(col, 2.6))
    bcol = '#35d07f' if batt > 0.2 else '#ff3b30'
    c.drawRect(skia.Rect.MakeXYWH(x + w - 47, y + 20, 26 * clamp(batt), 10), fill(bcol))


def banner(c, txt, u, col='#ff3b30', mark='!', size=16):
    if u <= 0:
        return
    x, y, w, h = SCR
    yy = y + 52 - (1 - eout(clamp(u))) * 150
    S.rrect(c, x + 8, yy, w - 16, 64, 20, '#ffffff', 0, alpha=0.97)
    c.drawCircle(x + 40, yy + 32, 18, fill(col))
    S.text(c, mark, x + 40, yy + 42, 26, '#ffffff', outline=0)
    S.text(c, txt, x + 64, yy + 38, size, '#141418', outline=0, align='left')


def keypad(c, t, n=0, pressed=None, expr='focus'):
    x, y, w, h = SCR
    grad(c, x, y, w, h, '#22305a', '#0d1220')
    hero_head(c, 0, y + 118, 0.82, t, expr, look=(0.0, 0.9))
    S.text(c, 'Enter Passcode', 0, y + 214, 18, '#ffffff', outline=0)
    for k in range(4):
        cx = -54 + k * 36
        if k < n:
            c.drawCircle(cx, y + 246, 9, fill('#ffffff'))
        else:
            c.drawCircle(cx, y + 246, 9, stroke('#ffffff', 3))
    for i, ch in enumerate('123456789 0 '):
        if ch == ' ':
            continue
        r, col = divmod(i, 3)
        cx, cy = -76 + col * 76, y + 310 + r * 60
        on = pressed == ch
        c.drawCircle(cx, cy, 26, fill('#ffffff', 0.6 if on else 0.15))
        S.text(c, ch, cx, cy + 10, 27, '#141418' if on else '#ffffff', outline=0)


REEL_COLS = [('#ff9a5a', '#ff4f8b'), ('#5ad1ff', '#4f6bff'), ('#7ee07e', '#1fae6b'), ('#ffd23f', '#ff8a00'),
             ('#c78bff', '#6a3fe0'), ('#ff6b6b', '#c7254e')]


def reel_card(c, k, x, y, w, h, t):
    c0, c1 = REEL_COLS[k % 6]
    grad(c, x, y, w, h, c0, c1)
    cx, cy = x + w / 2, y + h * 0.5
    kind = k % 6
    sc = w / 256.0
    if kind == 0:      # someone dancing
        sw = math.sin(t * 12)
        p = P(x=cx, y=0, s=0.62 * sc, ground=y + h * 0.78, expr='happy', facing=0.0, al1=150 + 25 * sw,
              ar1=-150 + 25 * sw, al2=170, ar2=-170, rot=6 * sw, **KIDS[k % 5])
        figure(c, p, t)
    elif kind == 1:    # a giant cake
        S.rrect(c, cx - 80 * sc, cy, 160 * sc, 90 * sc, 14 * sc, '#ffffff', 6 * sc)
        S.rrect(c, cx - 60 * sc, cy - 60 * sc, 120 * sc, 64 * sc, 12 * sc, '#ff8fb8', 6 * sc)
        for d in (-30, 0, 30):
            S.line(c, cx + d * sc, cy - 60 * sc, cx + d * sc, cy - 95 * sc, 7 * sc, '#ffd23f')
            S.oval(c, cx + d * sc, cy - 108 * sc + math.sin(t * 20 + d) * 2, 7 * sc, 12 * sc, '#ff7a2a', 0)
    elif kind == 2:    # a cat that fits in a box
        S.rrect(c, cx - 85 * sc, cy, 170 * sc, 100 * sc, 6 * sc, '#d9a066', 6 * sc)
        c.drawCircle(cx, cy - 10 * sc, 52 * sc, fill('#9aa0aa'))
        c.drawCircle(cx, cy - 10 * sc, 52 * sc, stroke(INK, 6 * sc))
        for d in (-1, 1):
            S.shape(c, [(cx + d * 20 * sc, cy - 52 * sc), (cx + d * 46 * sc, cy - 82 * sc),
                        (cx + d * 50 * sc, cy - 36 * sc)], '#9aa0aa', 6 * sc)
            c.drawCircle(cx + d * 18 * sc, cy - 14 * sc, 6 * sc, fill(INK))
    elif kind == 3:    # a skateboard fail
        p = P(x=cx, y=0, s=0.58 * sc, ground=y + h * 0.74, expr='scream', facing=0.4, rot=-35 + 10 * math.sin(t * 8),
              al1=120, ar1=-120, **KIDS[(k + 2) % 5])
        figure(c, p, t)
        S.rrect(c, cx + 20 * sc, y + h * 0.76, 110 * sc, 16 * sc, 8 * sc, '#ff4d4d', 5 * sc)
    elif kind == 4:    # a burger taller than the plate
        for i, col in enumerate(('#e0a050', '#5a3a1a', '#7ed37e', '#ffd23f', '#5a3a1a', '#e0a050')):
            S.rrect(c, cx - 70 * sc, cy + (40 - i * 24) * sc, 140 * sc, 26 * sc, 12 * sc, col, 5 * sc)
    else:              # laughing face
        c.drawCircle(cx, cy, 70 * sc, fill('#ffd23f'))
        c.drawCircle(cx, cy, 70 * sc, stroke(INK, 6 * sc))
        for d in (-1, 1):
            c.drawArc(skia.Rect.MakeXYWH(cx + d * 26 * sc - 14 * sc, cy - 26 * sc, 28 * sc, 20 * sc), 180, 180, False,
                      stroke(INK, 6 * sc))
        c.drawArc(skia.Rect.MakeXYWH(cx - 34 * sc, cy - 4 * sc, 68 * sc, 52 * sc), 0, 180, True, fill(INK))
    for i in range(3):     # the side icons of a reels app (generic)
        ix, iy = x + w - 26 * sc, y + h * 0.56 + i * 52 * sc
        if i == 0:
            S.heart(c, ix, iy, 14 * sc, '#ffffff', 0)
        else:
            c.drawCircle(ix, iy, 13 * sc, stroke('#ffffff', 4 * sc))
    for i in range(2):
        c.drawRoundRect(skia.Rect.MakeXYWH(x + 16 * sc, y + h - (52 - i * 20) * sc, (120 - i * 40) * sc, 9 * sc),
                        4, 4, fill('#ffffff', 0.75))


def reels(c, t, scroll):
    x, y, w, h = SCR
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#000000'))
    k = int(math.floor(scroll))
    f = scroll - k
    off = -eout(clamp((f - 0.7) / 0.3)) * h
    for d in (0, 1):
        reel_card(c, k + d, x, y + off + d * h, w, h, t)


def call_screen(c, t, missed=0):
    x, y, w, h = SCR
    grad(c, x, y, w, h, '#2b9a7a', '#0f3a2f')
    ring = (t * 1.5) % 1.0
    c.drawCircle(0, y + 190, 80 + ring * 40, stroke('#ffffff', 5, 0.5 * (1 - ring)))
    c.drawCircle(0, y + 190, 78, fill('#ffffff', 0.25))
    mp = P(s=1.05, expr='angry' if missed >= 6 else 'worried', facing=0.0, **FMOM)
    S.head_only(c, mp, 0, y + 190, 0, t)
    S.text(c, 'MOM', 0, y + 330, 46, '#ffffff', outline=0)
    S.text(c, 'calling...', 0, y + 366, 18, '#d8fff0', outline=0)
    if missed:
        S.rrect(c, -86, y + 388, 172, 40, 20, '#ff3b30', 0)
        S.text(c, f'{missed} MISSED', 0, y + 416, 20, '#ffffff', outline=0)
    for d, col in ((-1, '#ff3b30'), (1, '#34c759')):
        bx, by = d * 72, y + h - 92
        c.drawCircle(bx, by, 34, fill(col))
        c.save()
        c.translate(bx, by)
        c.rotate(135 if d < 0 else 0)
        c.drawArc(skia.Rect.MakeXYWH(-14, -14, 28, 28), 200, 140, False, stroke('#ffffff', 7))
        c.restore()


def chat(c, t, typed=1.0, name="Don't Answer", text='Bro, where are you?', sent=0.0, kb=True):
    x, y, w, h = SCR
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#eef1f7'))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 128), fill('#ffffff'))
    S.line(c, x, y + 128, x + w, y + 128, 3, '#d6dbe6')
    S.text(c, '<', x + 20, y + 98, 30, '#2f6bff', outline=0)
    c.drawCircle(x + 64, y + 88, 25, fill('#dfe9ff'))
    hero_head(c, x + 64, y + 88, 0.4, t, 'smile')
    if name:
        S.text(c, name, x + 98, y + 97, 20, '#141418', outline=0, align='left')
    else:
        S.rrect(c, x + 98, y + 80, 60, 24, 6, '#141418', 0)
        S.rrect(c, x + 164, y + 80, 74, 24, 6, '#141418', 0)
    n = int(round(len(text) * clamp(typed)))
    if n > 0:
        s_ = text[:n]
        tw = S.text_w(s_, 17) + 28
        by = y + 190 if sent > 0 else (y + h - 250 if kb else y + h - 90)
        by = lerp(y + h - 250 if kb else y + h - 90, y + 190, eout(clamp(sent)))
        bcol = '#2f80ff' if sent > 0 else '#ffffff'
        tcol = '#ffffff' if sent > 0 else '#141418'
        S.rrect(c, x + w - 14 - tw, by, tw, 46, 20, bcol, 0 if sent > 0 else 3, ink='#c9d0dd')
        S.text(c, s_, x + w - 14 - tw / 2, by + 30, 17, tcol, outline=0)
    if kb:
        c.drawRect(skia.Rect.MakeXYWH(x, y + h - 196, w, 196), fill('#d5dae3'))
        for r, nkeys in enumerate((10, 9, 7)):
            kw_ = (w - 16) / 10.0
            ox = x + 8 + (10 - nkeys) * kw_ / 2
            for i in range(nkeys):
                S.rrect(c, ox + i * kw_ + 2, y + h - 186 + r * 52, kw_ - 4, 44, 6, '#ffffff', 0)
        S.rrect(c, x + 60, y + h - 30, w - 120, 22, 8, '#ffffff', 0)


def edit_contact(c, t, u):
    """0-0.45: "Don't Answer" is deleted letter by letter; 0.45-1: "Always Answer" is typed."""
    x, y, w, h = SCR
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#ffffff'))
    S.text(c, 'Edit Contact', 0, y + 92, 22, '#141418', outline=0)
    c.drawCircle(0, y + 190, 62, fill('#dfe9ff'))
    hero_head(c, 0, y + 190, 0.92, t, 'smug')
    S.text(c, 'Name', x + 24, y + 300, 16, '#7a8294', outline=0, align='left')
    S.rrect(c, x + 16, y + 312, w - 32, 56, 14, '#eef1f7', 3, ink='#c9d0dd')
    old, new = "Don't Answer", 'Always Answer'
    if u < 0.45:
        s_ = old[:int(round(len(old) * (1 - u / 0.45)))]
        col = '#ff3b30'
    else:
        s_ = new[:int(round(len(new) * clamp((u - 0.45) / 0.45)))]
        col = '#1fae6b'
    S.text(c, s_, x + 30, y + 349, 20, col, outline=0, align='left')
    if (t * 3) % 1 < 0.6:
        cx = x + 32 + S.text_w(s_, 20)
        S.line(c, cx, y + 326, cx, y + 356, 3, '#2f6bff')
    S.rrect(c, x + 40, y + 410, w - 80, 50, 25, '#2f80ff', 0)
    S.text(c, 'SAVE', 0, y + 443, 20, '#ffffff', outline=0)


def search_screen(c, t, typed=1.0, cleared=0.0):
    x, y, w, h = SCR
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill('#ffffff'))
    S.rrect(c, x + 14, y + 70, w - 28, 50, 25, '#eef1f7', 3, ink='#c9d0dd')
    c.drawCircle(x + 40, y + 93, 9, stroke('#7a8294', 3))
    c.drawLine(x + 46, y + 100, x + 53, y + 107, stroke('#7a8294', 3))
    q = 'how to look cool'
    n = int(round(len(q) * clamp(typed)))
    S.text(c, q[:n], x + 62, y + 101, 16, '#141418', outline=0, align='left')
    items = ('how to look cool', 'how to look cool fast', 'cool hair in 5 min', 'am i cool? quiz')
    S.text(c, 'Recent', x + 22, y + 160, 15, '#7a8294', outline=0, align='left')
    for i, it in enumerate(items):
        off = eout(clamp(cleared * 1.8 - i * 0.18)) * (w + 60)
        yy = y + 196 + i * 56
        c.drawCircle(x + 32 + off, yy - 6, 9, stroke('#9aa0aa', 2.5))
        S.text(c, it, x + 52 + off, yy, 15, '#2a2f3a', outline=0, align='left')
    if cleared > 0:
        u = clamp(cleared)
        bx, by = 0, y + h - 120
        S.rrect(c, bx - 34, by - 30, 68, 74, 10, '#ff3b30', 5)
        S.rrect(c, bx - 42, by - 44, 84, 16, 6, '#ff3b30', 5)
        if u > 0.75:
            S.text(c, 'History cleared', 0, by + 86, 16, '#ff3b30', outline=0)


def contact_screen(c, t, hidden=1.0):
    x, y, w, h = SCR
    grad(c, x, y, w, h, '#ffffff', '#eef1f7')
    c.drawCircle(0, y + 170, 70, fill('#dfe9ff'))
    hero_head(c, 0, y + 170, 1.0, t, 'worried', look=(0.3, -0.3))
    S.text(c, 'Contact', 0, y + 290, 18, '#7a8294', outline=0)
    for i, ww in enumerate((70, 104)):
        S.rrect(c, -92 + i * 82, y + 312, ww, 36, 8, '#141418', 0)
    S.text(c, '?', 0, y + 450, 120, '#ff3b30', outline=10)


def bokeh_bg(c, t, c0='#7b5cff', c1='#ff8fb8', x0=-600, x1=1700):
    grad(c, x0, -800, x1 - x0, 3600, c0, c1)
    for k in range(16):
        bx = 540 + math.sin(k * 2.3 + t * 0.95) * 640
        by = 960 + math.cos(k * 1.7 + t * 0.8) * 950
        r = (50 + (k * 37) % 90) * (1.0 + 0.15 * math.sin(t * 2.0 + k))
        c.drawCircle(bx, by, r, fill('#ffffff', 0.10 + 0.05 * (k % 3)))


def scan_brackets(c, cx, cy, r, u, fail=0.0, t=0.0):
    col = '#ff3b30' if fail > 0 else '#ffffff'
    L = r * 0.38
    for sx in (-1, 1):
        for sy in (-1, 1):
            x0, y0 = cx + sx * r, cy + sy * r
            c.drawLine(x0, y0, x0 - sx * L, y0, stroke(col, 16))
            c.drawLine(x0, y0, x0, y0 - sy * L, stroke(col, 16))
    if fail <= 0:
        yy = cy - r + (2 * r) * ((t * 1.4) % 1.0)
        c.drawLine(cx - r * 0.9, yy, cx + r * 0.9, yy, stroke('#5ad1ff', 10, 0.85))
    else:
        a = clamp(fail)
        c.drawLine(cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5, stroke('#ff3b30', 26, a))
        c.drawLine(cx + r * 0.5, cy - r * 0.5, cx - r * 0.5, cy + r * 0.5, stroke('#ff3b30', 26, a))


def finger(c, x, y, ang, s=1.0, oily=True):
    """A big cartoon finger coming in from the edge (for close-ups of the screen)."""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -46 * s, 0, 92 * s, 520 * s, 46 * s, '#ffffff', 9 * s)
    c.drawArc(skia.Rect.MakeXYWH(-30 * s, 18 * s, 60 * s, 54 * s), 180, 180, False, stroke('#d9d9e0', 6 * s))
    if oily:
        S.oval(c, 0, 30 * s, 30 * s, 16 * s, '#ffcf6a', 0, alpha=0.8)
        S.sparkle(c, 16 * s, 20 * s, 12 * s, '#ffffff', 0.9)
    c.restore()


def chair_front(c, x, seat_y, s=1.0, col='#ff8a3a', back=True):
    if back:
        S.rrect(c, x - 110 * s, seat_y - 300 * s, 220 * s, 260 * s, 18 * s, col, 7 * s)
    S.rrect(c, x - 130 * s, seat_y - 10 * s, 260 * s, 36 * s, 12 * s, col, 7 * s)
    for lx in (x - 110 * s, x + 110 * s):
        S.line(c, lx, seat_y + 26 * s, lx, G - 10, 12 * s, '#5a5f6e')


def oil_marks(c, a):
    for ox, oy, r in ((-58, -130, 40), (52, -40, 46), (-34, 70, 36), (66, 160, 42), (-70, 210, 30), (18, -210, 32)):
        c.drawOval(skia.Rect.MakeXYWH(ox - r, oy - r * 0.8, 2 * r, 1.6 * r), fill('#ffcf6a', 0.34 * a))
        for k in range(3):
            rr = r * (0.32 + 0.22 * k)
            c.drawOval(skia.Rect.MakeXYWH(ox - rr, oy - rr * 0.8, 2 * rr, 1.6 * rr), stroke('#b97a1a', 2.6, 0.5 * a))
        S.sparkle(c, ox + r * 0.4, oy - r * 0.4, 10, '#ffffff', 0.8 * a)


def crack_lines(c, a, ox=40, oy=-40):
    if a <= 0:
        return
    for k in range(9):
        ang = k * 0.7 + 0.3
        pts = [(ox, oy)]
        r = 0
        for i in range(4):
            r += 40 + (k * 13 + i * 29) % 40
            ang2 = ang + (0.18 if i % 2 else -0.18)
            pts.append((ox + math.cos(ang2) * r, oy + math.sin(ang2) * r))
        c.drawPath(S.path_of(pts), stroke('#ffffff', 3.5, 0.9 * a))


def steam(c, t, a, top=-PH / 2):
    for k in range(3):
        x0 = -70 + k * 70
        pts = [(x0 + math.sin(t * 6 + k + i * 0.8) * 16, top - 20 - i * 34) for i in range(6)]
        c.drawPath(S.path_of(pts, False, 0.3), stroke('#ffffff', 9, 0.65 * a * (0.6 + 0.4 * math.sin(t * 4 + k))))
    if a > 0.6:
        for k in range(4):
            fx = -110 + k * 73
            fh = 50 + 18 * math.sin(t * 22 + k * 1.7)
            S.shape(c, [(fx - 22, top + 6), (fx, top - fh), (fx + 22, top + 6)], '#ff8a00', 0, smooth_k=0.3)
            S.shape(c, [(fx - 11, top + 6), (fx, top - fh * 0.55), (fx + 11, top + 6)], '#ffd23f', 0,
                    smooth_k=0.3)


def phone(c, x, y, s=1.0, t=0.0, ang=0.0, mode='face', expr='normal', look=(0.0, 0.0), tilt=0.0, heat=0.0,
          oil=0.0, crack=0.0, squash=1.0, cry=0.0, sweat=0.0, shake=0.0, bars=5, batt=0.9, clock=None,
          banner_txt=None, banner_u=0.0, screen_on=1.0, back=False, **ui):
    """The hero as his friend's phone. mode: face, keypad, reels, call, chat, edit, search, contact, faceid, off."""
    clock = clock or CLOCK[0]
    c.save()
    if shake:
        c.translate(math.sin(t * 95) * 9 * shake * s, math.cos(t * 83) * 5 * shake * s)
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s * squash)
    soft = fill('#000000', 0.18)
    soft.setMaskFilter(_blur(18))
    c.drawRoundRect(skia.Rect.MakeXYWH(-PW / 2 + 10, -PH / 2 + 18, PW, PH), 58, 58, soft)
    S.rrect(c, -PW / 2, -PH / 2, PW, PH, 58, CASE, 9)
    S.rrect(c, -PW / 2 - 9, -PH / 2 + 130, 12, 70, 5, CASE_D, 5)
    S.rrect(c, -PW / 2 - 9, -PH / 2 + 220, 12, 70, 5, CASE_D, 5)
    if back:            # seen from the back (the camera bump)
        S.rrect(c, -PW / 2 + 26, -PH / 2 + 26, 120, 120, 30, CASE_D, 6)
        for cx, cy in ((-PW / 2 + 60, -PH / 2 + 60), (-PW / 2 + 112, -PH / 2 + 60), (-PW / 2 + 60, -PH / 2 + 112)):
            c.drawCircle(cx, cy, 18, fill('#1b1b24'))
            c.drawCircle(cx, cy, 18, stroke(INK, 5))
        c.restore()
        return
    S.rrect(c, -PW / 2 + 12, -PH / 2 + 12, PW - 24, PH - 24, 48, '#16161d', 0)
    sx, sy, sw, sh = SCR
    c.save()
    clip_rrect(c, sx, sy, sw, sh, 38)
    if screen_on <= 0 or mode == 'off':
        c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), fill('#0b0b10'))
    else:
        R = 58 * 1.75
        if mode == 'keypad':
            keypad(c, t, ui.get('n', 0), ui.get('pressed'), expr)
        elif mode == 'reels':
            reels(c, t, ui.get('scroll', t * 1.6))
        elif mode == 'call':
            call_screen(c, t, ui.get('missed', 0))
        elif mode == 'chat':
            chat(c, t, ui.get('typed', 1.0), ui.get('name', "Don't Answer"), ui.get('text', 'Bro, where are you?'),
                 ui.get('sent', 0.0), ui.get('kb', True))
        elif mode == 'edit':
            edit_contact(c, t, ui.get('u', 0.0))
        elif mode == 'search':
            search_screen(c, t, ui.get('typed', 1.0), ui.get('cleared', 0.0))
        elif mode == 'contact':
            contact_screen(c, t, ui.get('hidden', 1.0))
        elif mode == 'faceid':
            wallpaper(c, t)
            S.text(c, clock, 0, -150, 86, '#ffffff', outline=0)
            fu = ui.get('fail', 0.0)
            ok = ui.get('ok', 0.0)
            col = '#ff3b30' if fu > 0 else ('#34c759' if ok > 0 else '#ffffff')
            S.rrect(c, -46, 0, 92, 92, 24, None if False else '#ffffff', 0, alpha=0.18)
            c.drawRoundRect(skia.Rect.MakeXYWH(-46, 0, 92, 92), 24, 24, stroke(col, 6))
            for sx in (-1, 1):
                c.drawCircle(sx * 16, 34, 5, fill(col))
            c.drawArc(skia.Rect.MakeXYWH(-18, 40, 36, 28), 20 if ok > 0 or fu <= 0 else 200, 140, False,
                      stroke(col, 5))
            if fu > 0:
                S.text(c, 'Not recognized', 0, 140, 22, '#ffffff', outline=0)
            if ok > 0:
                S.text(c, 'Welcome back!', 0, 140, 22, '#ffffff', outline=0)
        else:
            wallpaper(c, t)
            hero_head(c, 0, 50, 1.75, t, expr, look, tilt, **ui.get('head_kw', {}))
            if cry > 0:
                tears(c, 0, 50, R, t, cry)
            if sweat > 0:
                S.sweat(c, R * 0.9, 50 - R * 0.62, 1.5, t, sweat)
        if heat > 0:
            c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), fill('#ff3b1f', 0.38 * clamp(heat)))
        if oil > 0:
            oil_marks(c, clamp(oil))
        if crack > 0:
            crack_lines(c, clamp(crack))
        if screen_on < 1:
            c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), fill('#0b0b10', 1 - screen_on))
        status_bar(c, clock, bars, batt, '#ffffff' if mode not in ('chat', 'edit') else '#141418')
        if banner_txt:
            banner(c, banner_txt, banner_u)
        shine = fill('#ffffff', 0.10)
        c.drawPath(S.path_of([(sx, sy + 120), (sx + sw, sy - 40), (sx + sw, sy + 40), (sx, sy + 200)], True), shine)
    c.restore()
    if heat > 0.3:
        steam(c, t, clamp((heat - 0.3) / 0.7))
    c.restore()


def mini_phone(c, x, y, s, t, ang=0.0, **kw):
    """The phone small, in a hand (s ~ 0.2 of a close-up)."""
    phone(c, x, y, s, t, ang, **kw)


# ------------------------------------------------------------------------------------------------- the friend
def friend_pose(x, s=1.0, ground=G, **kw):
    kw.setdefault('facing', 0.3)
    kw.setdefault('expr', 'normal')
    p = P(x=x, y=0, s=s, ground=ground, **FRIEND)
    p.update(kw)
    return p


def cap(c, p, j):
    s = p['s']
    R = 58 * s
    hx, hy = j['head']
    d = -1.0 if p.get('facing', 0.0) >= 0 else 1.0
    c.save()
    c.translate(hx, hy)
    c.rotate(p.get('rot', 0.0) + p.get('torso', 0.0) + p.get('head', 0.0))
    for sx in (-1, 1):       # ginger hair sticking out under the cap
        S.shape(c, [(sx * R * 0.86, -R * 0.52), (sx * R * 1.12, -R * 0.36), (sx * R * 0.92, -R * 0.22)],
                FRIEND['hair_col'], 5 * s)
    pa = skia.Path()
    pa.addArc(skia.Rect.MakeLTRB(-R * 1.07, -R * 1.2, R * 1.07, R * 0.72), 180, 180)
    pa.close()
    c.drawPath(pa, fill(CAP))
    c.drawPath(pa, stroke(INK, 10 * s))
    c.drawLine(0, -R * 1.18, 0, -R * 0.26, stroke(CAP_D, 5 * s))
    bx0 = d * R * 0.5
    bx1 = d * R * 1.62
    S.rrect(c, min(bx0, bx1), -R * 0.36, abs(bx1 - bx0), R * 0.22, R * 0.11, CAP_D, 8 * s)
    c.drawCircle(0, -R * 1.18, 8 * s, fill(CAP_D))
    c.restore()


def friend(c, t, x, s=1.0, ground=G, cap_on=True, **kw):
    p = friend_pose(x, s, ground, **kw)
    j = J(p)
    figure(c, p, t, j)
    if cap_on:
        cap(c, p, j)
    return p, j


def seated(style, x, seat_y, s=1.0, **kw):
    p = P(x=x, y=seat_y - 6, s=s, ground=None, thk=0.32, ll1=-30, ll2=-4, lr1=30, lr2=4, al1=-30, al2=-8, ar1=30,
          ar2=8, expr='normal', facing=0, **style)
    p.update(kw)
    return p


def friend_seated(c, t, x, seat_y, s=1.0, cap_on=True, **kw):
    p = seated(FRIEND, x, seat_y, s, **kw)
    j = J(p)
    figure(c, p, t, j)
    if cap_on:
        cap(c, p, j)
    return p, j


def phone_at_face(p, j, dist=110.0):
    """Hand targets that hold the phone in front of the chest, screen toward his face."""
    s = p['s']
    f = 1 if p.get('facing', 0) >= 0 else -1
    cx = j['sh'][0] + f * dist * 0.55 * s
    cy = j['sh'][1] + 50 * s
    return cx, cy


def morning_face(c, t, x, y, s=4.2, expr='yawn', tilt=-6.0, drool=1.0):
    """The friend at 6 AM, close: hair everywhere, eye bags, drool, a pillow crease."""
    R = 58 * s
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    for k in range(11):
        a = math.radians(-170 + k * 16)
        L = R * (0.45 + 0.25 * ((k * 37) % 5) / 5.0)
        bx, by = math.cos(a) * R * 0.92, math.sin(a) * R * 0.92
        tip = (math.cos(a + 0.15 * (-1) ** k) * (R * 0.92 + L), math.sin(a + 0.15 * (-1) ** k) * (R * 0.92 + L))
        S.shape(c, [(bx - math.sin(a) * R * 0.14, by + math.cos(a) * R * 0.14), tip,
                    (bx + math.sin(a) * R * 0.14, by - math.cos(a) * R * 0.14)], FRIEND['hair_col'], 6)
    c.restore()
    p = P(s=s, expr=expr, facing=0.0, **FRIEND)
    S.head_only(c, p, x, y, tilt, t)
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    for sx in (-1, 1):
        c.drawArc(skia.Rect.MakeXYWH(sx * R * 0.33 - R * 0.17, R * 0.02, R * 0.34, R * 0.16), 10, 160, False,
                  stroke('#8a5ad6', R * 0.04, 0.8))
    for k in range(3):
        c.drawLine(-R * 0.72, R * (0.1 + k * 0.09), -R * 0.42, R * (0.16 + k * 0.09), stroke('#e88a8a', R * 0.025))
    if drool > 0:
        dl = R * (0.25 + 0.12 * math.sin(t * 3)) * drool
        c.drawLine(R * 0.22, R * 0.52, R * 0.24, R * 0.52 + dl, stroke('#9ad7ff', R * 0.05, 0.9))
        c.drawCircle(R * 0.24, R * 0.52 + dl, R * 0.045, fill('#9ad7ff', 0.9))
    c.restore()


# ----------------------------------------------------------------------------------------------------- the sets
def room(c, wall, wain, floor, x0=X0, x1=X1, stripes=True):
    c.drawRect(skia.Rect.MakeLTRB(x0, -1200, x1, FLOOR_Y), fill(wall))
    if stripes:
        for xx in range(int(x0), int(x1), 84):
            c.drawRect(skia.Rect.MakeXYWH(xx, -1200, 30, FLOOR_Y + 1200), fill('#ffffff', 0.07))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y - 260, x1, FLOOR_Y), fill(wain))
    S.line(c, x0, FLOOR_Y - 260, x1, FLOOR_Y - 260, 6)
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 900), fill(floor))
    for k in range(1, 9):
        yy = FLOOR_Y + k * k * 9 + 14 * k
        c.drawLine(x0, yy, x1, yy, stroke('#000000', 4, 0.12))
    S.line(c, x0, FLOOR_Y, x1, FLOOR_Y, 6)
    sh = fill('#000000', 0.16)
    sh.setMaskFilter(_blur(10))
    c.drawRect(skia.Rect.MakeLTRB(x0, FLOOR_Y, x1, FLOOR_Y + 16), sh)


def sunbeam(c, x0, x1, y0, fx0, fx1, a=0.22, col='#fff1b8'):
    pa = fill(col, a)
    pa.setMaskFilter(_blur(18))
    c.drawPath(S.path_of([(x0, y0), (x1, y0), (fx1, FLOOR_Y + 40), (fx0, FLOOR_Y + 40)], True), pa)


def poster(c, x, y, w, h, kind, rot, c0, c1):
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.rotate(rot)
    c.save()
    clip_rrect(c, -w / 2, -h / 2, w, h, 10)
    grad(c, -w / 2, -h / 2, w, h, c0, c1)
    if kind == 'rocket':
        S.shape(c, [(0, -h * 0.36), (w * 0.16, -h * 0.05), (w * 0.16, h * 0.2), (-w * 0.16, h * 0.2),
                    (-w * 0.16, -h * 0.05)], '#ffffff', 6, smooth_k=0.2)
        c.drawCircle(0, -h * 0.06, w * 0.07, fill('#5ad1ff'))
        S.shape(c, [(-w * 0.1, h * 0.2), (0, h * 0.38), (w * 0.1, h * 0.2)], '#ffd23f', 5)
    elif kind == 'planet':
        c.drawCircle(0, 0, w * 0.24, fill('#ffd23f'))
        c.drawCircle(0, 0, w * 0.24, stroke(INK, 6))
        c.drawOval(skia.Rect.MakeXYWH(-w * 0.42, -h * 0.05, w * 0.84, h * 0.1), stroke('#ffffff', 7))
    else:   # a lightning bolt
        S.shape(c, [(w * 0.08, -h * 0.36), (-w * 0.2, h * 0.04), (0, h * 0.04), (-w * 0.08, h * 0.36),
                    (w * 0.22, -h * 0.06), (w * 0.02, -h * 0.06)], '#ffd23f', 6)
    c.restore()
    c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 10, 10, stroke(INK, 7))
    c.drawCircle(0, -h / 2 + 14, 7, fill('#ff4d4d'))
    c.restore()


NIGHTSTAND = (560, FLOOR_Y - 250)    # top centre of the nightstand (the phone charges here)


def f_bedroom(c, t, sun=1.0):
    room(c, '#ffd0a3', '#ffb46e', '#c98a5a')
    K.window(c, 700, 380, 330, 400, sky='#ffc2a0', sun=True, curtains='#7b5cff')
    sunbeam(c, 700, 1030, 420, 300, 980, 0.2 * sun)
    poster(c, -60, 470, 210, 290, 'rocket', -5, '#3b2a8a', '#ff4f8b')
    poster(c, 250, 560, 190, 240, 'planet', 4, '#1fae6b', '#5ad1ff')
    poster(c, 1120, 520, 180, 250, 'bolt', -3, '#ff8a00', '#ff3b30')
    K.bed(c, x0=-260, x1=360, ground=FLOOR_Y, blanket='#2fbf71', with_blanket=False)
    nx, ny = NIGHTSTAND
    S.rrect(c, nx - 95, ny, 190, 250, 14, '#b77b4b', 7)
    S.line(c, nx - 80, ny + 110, nx + 80, ny + 110, 5)
    c.drawCircle(nx, ny + 70, 9, fill(INK))
    c.drawCircle(nx, ny + 170, 9, fill(INK))
    S.rrect(c, nx + 40, ny - 40, 40, 40, 8, '#ffd23f', 6)
    S.shape(c, [(nx + 20, ny - 40), (nx + 100, ny - 40), (nx + 82, ny - 120), (nx + 38, ny - 120)], '#ffe9a8', 6)
    glow(c, nx + 60, ny - 80, 90, '#fff3b0', 0.35)
    S.line(c, nx - 40, ny + 2, nx - 140, ny + 240, 5, '#ffffff')
    for i, (cx_, col) in enumerate(((860, '#5a7fd6'), (930, '#ff8fb8'), (900, '#ffd23f'))):
        S.oval(c, cx_, FLOOR_Y - 14 - i * 16, 80 - i * 14, 30, col, 6)
    c.drawCircle(1060, FLOOR_Y - 55, 55, fill('#ff8a3a'))
    c.drawCircle(1060, FLOOR_Y - 55, 55, stroke(INK, 7))
    S.line(c, 1005, FLOOR_Y - 55, 1115, FLOOR_Y - 55, 5)
    c.drawArc(skia.Rect.MakeXYWH(1030, FLOOR_Y - 110, 60, 110), 90, 180, False, stroke(INK, 5))


def bathroom(c, t):
    c.drawRect(skia.Rect.MakeLTRB(X0, -1200, X1, FLOOR_Y), fill('#c4f1ea'))
    for xx in range(X0, X1, 96):
        c.drawLine(xx, -1200, xx, FLOOR_Y, stroke('#8fd8cf', 4))
    for yy in range(-1200, FLOOR_Y, 96):
        c.drawLine(X0, yy, X1, yy, stroke('#8fd8cf', 4))
    c.drawRect(skia.Rect.MakeLTRB(X0, FLOOR_Y, X1, FLOOR_Y + 900), fill('#ffffff'))
    for i, xx in enumerate(range(X0, X1, 120)):
        for r in range(6):
            if (i + r) % 2 == 0:
                c.drawRect(skia.Rect.MakeXYWH(xx, FLOOR_Y + r * 70, 120, 70), fill('#7fd6c2'))
    S.line(c, X0, FLOOR_Y, X1, FLOOR_Y, 6)
    S.rrect(c, 700, 330, 230, 190, 14, '#eafcff', 7)
    for k in range(4):
        c.drawLine(720 + k * 50, 350, 700 + k * 50 + 40, 500, stroke('#ffffff', 10, 0.8))
    S.line(c, 30, 980, 260, 980, 10, '#c0c6d0')
    S.shape(c, [(50, 980), (240, 980), (230, 1200), (60, 1200)], '#ff8a3a', 6)
    for k in range(3):
        S.line(c, 70, 1130 + k * 18, 220, 1130 + k * 18, 4, '#ffb27a')
    tx = 520
    S.rrect(c, tx - 120, FLOOR_Y - 600, 240, 190, 20, '#ffffff', 7)
    S.rrect(c, tx - 40, FLOOR_Y - 560, 80, 18, 9, '#c0c6d0', 4)
    S.rrect(c, tx - 150, FLOOR_Y - 420, 300, 46, 23, '#f4f6fa', 7)
    S.shape(c, [(tx - 140, FLOOR_Y - 380), (tx + 140, FLOOR_Y - 380), (tx + 100, FLOOR_Y - 230),
                (tx + 60, FLOOR_Y - 200), (tx + 70, FLOOR_Y), (tx - 70, FLOOR_Y), (tx - 60, FLOOR_Y - 200),
                (tx - 100, FLOOR_Y - 230)], '#ffffff', 7, smooth_k=0.15)
    S.line(c, 860, 1180, 860, 1240, 8, '#c0c6d0')
    c.drawCircle(860, 1268, 44, fill('#ffffff'))
    c.drawCircle(860, 1268, 44, stroke(INK, 6))
    c.drawCircle(860, 1268, 14, fill('#c0c6d0'))
    S.rrect(c, 860, 1268, 40, 150, 6, '#ffffff', 5)
    K.plant(c, -60, FLOOR_Y, 0.9)


TOILET_SEAT = FLOOR_Y - 400        # where he sits


def kitchen(c, t):
    room(c, '#fff3a8', '#7fd6c2', '#e3b27e')
    for xx in range(X0, X1, 64):
        c.drawLine(xx, FLOOR_Y - 260, xx, FLOOR_Y, stroke('#5fbfa8', 3))
    K.window(c, 160, 420, 300, 300, sky='#bfe6ff', sun=True, curtains='#ff8a3a')
    S.rrect(c, 640, 520, 520, 150, 12, '#7fd6c2', 7)
    for k in range(3):
        S.line(c, 640 + 173 * (k + 1), 520, 640 + 173 * (k + 1), 670, 5)
    S.rrect(c, -330, 640, 260, FLOOR_Y - 640, 22, '#ffffff', 7)
    S.line(c, -330, 960, -70, 960, 6)
    S.line(c, -100, 760, -100, 900, 9, '#c0c6d0')
    S.line(c, -100, 1010, -100, 1150, 9, '#c0c6d0')
    for i, col in enumerate(('#ff4d4d', '#ffd23f', '#5ad1ff')):
        c.drawCircle(-260 + i * 70, 720, 18, fill(col))
        c.drawCircle(-260 + i * 70, 720, 18, stroke(INK, 4))
    for k, (hx, r) in enumerate(((700, 46), (820, 56), (950, 40))):
        S.line(c, hx, 380, hx, 440, 5)
        c.drawCircle(hx, 440 + r, r, fill('#8a8f9c'))
        c.drawCircle(hx, 440 + r, r, stroke(INK, 6))


def table_top(c, x0, x1, top, col='#ff8a3a'):
    S.rrect(c, x0, top, x1 - x0, 34, 12, col, 7)
    for lx in (x0 + 50, x1 - 50):
        S.line(c, lx, top + 34, lx, FLOOR_Y + 30, 14, '#b06a2a')


def pizza_box(c, x, y, s=1.0, slices=5):
    S.shape(c, [(x - 150 * s, y), (x + 150 * s, y), (x + 120 * s, y - 40 * s), (x - 120 * s, y - 40 * s)],
            '#e8c49a', 6 * s)
    S.shape(c, [(x - 120 * s, y - 40 * s), (x + 120 * s, y - 40 * s), (x + 100 * s, y - 200 * s),
                (x - 100 * s, y - 200 * s)], '#d9b07a', 6 * s)
    S.text(c, 'PIZZA', x, y - 105 * s, 40 * s, '#e5243b', outline=0)
    S.oval(c, x, y - 18 * s, 118 * s, 20 * s, '#ffcf6a', 5 * s)
    for k in range(slices):
        S.oval(c, x - 80 * s + k * 40 * s, y - 20 * s, 9 * s, 6 * s, '#e5243b', 0)


def slice_(c, x, y, s=1.0, ang=0.0, bitten=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.shape(c, [(0, 0), (-34 * s, -110 * s), (34 * s, -110 * s)], '#ffcf6a', 6 * s)
    S.rrect(c, -40 * s, -126 * s, 80 * s, 22 * s, 10 * s, '#d98a3a', 6 * s)
    for px, py in ((-8, -80), (10, -60), (-4, -40)):
        c.drawCircle(px * s, py * s, 8 * s, fill('#e5243b'))
    if bitten > 0:
        c.drawCircle(0, -128 * s, 22 * s * bitten, fill('#fff3a8'))
    c.restore()


def bus_inside(c, t, speed=1.0, kids=True):
    c.drawRect(skia.Rect.MakeLTRB(X0, -1200, X1, FLOOR_Y + 900), fill('#ffe39a'))
    c.drawRect(skia.Rect.MakeLTRB(X0, -1200, X1, 330), fill('#f4f6fa'))
    S.line(c, X0, 330, X1, 330, 6)
    off = (t * 700 * speed) % 600
    for k in range(-3, 6):
        wx = k * 440 + 40
        c.save()
        clip_rrect(c, wx, 420, 380, 380, 26)
        grad(c, wx, 420, 380, 380, '#4fb6ff', '#c9efff')
        for i in range(-1, 4):
            hx = wx + i * 300 - off * 0.5 % 300
            S.oval(c, hx, 800, 220, 110, '#7ed37e', 0)
        for i in range(-1, 5):
            tx = wx + i * 200 - off % 200
            S.line(c, tx, 800, tx, 690, 14, '#8a5a2a')
            c.drawCircle(tx, 670, 46, fill('#2fbf71'))
            c.drawCircle(tx, 670, 46, stroke(INK, 5))
        c.restore()
        c.drawRoundRect(skia.Rect.MakeXYWH(wx, 420, 380, 380), 26, 26, stroke(INK, 8))
        S.line(c, wx, 610, wx + 380, 610, 7, '#c0c6d0')
    c.drawRect(skia.Rect.MakeLTRB(X0, 880, X1, 900), fill('#e0b85a'))


def bus_seat(c, x, top=1150, w=300, col='#2f9e6b'):
    S.rrect(c, x - w / 2, top, w, FLOOR_Y + 60 - top, 40, col, 8)
    S.rrect(c, x - w / 2 + 16, top + 16, w - 32, 30, 15, '#5fc28f', 0)


def classroom(c, t, board=('PHONES', 'IN BAGS!')):
    room(c, '#cfe8ff', '#7fb8ff', '#d9a066')
    S.rrect(c, 40, 470, 600, 340, 14, '#2f6b4f', 10)
    S.rrect(c, 40, 810, 600, 20, 6, '#b77b4b', 5)
    for i, ln in enumerate(board):
        S.text(c, ln, 340, 600 + i * 90, 64, '#ffffff', outline=0)
    K.window(c, 760, 450, 300, 360, sky='#bfe6ff', sun=True, curtains=None)
    c.drawCircle(560, 340, 54, fill('#fff6e0'))
    c.drawCircle(560, 340, 54, stroke(INK, 6))
    c.drawLine(560, 340, 560, 306, stroke(INK, 6))
    c.drawLine(560, 340, 586, 352, stroke(INK, 5))
    for k, (px, col) in enumerate(((-260, '#ffd23f'), (-140, '#ff8fb8'))):
        S.rrect(c, px, 520 + k * 40, 100, 130, 6, col, 5)


def desk(c, x, ground=G, s=1.0):
    top = ground - 260 * s
    S.rrect(c, x - 120 * s, top, 240 * s, 26 * s, 8 * s, '#e0a060', 6 * s)
    S.rrect(c, x - 104 * s, top + 26 * s, 208 * s, 110 * s, 8 * s, '#c48040', 6 * s)
    for lx in (x - 92 * s, x + 92 * s):
        S.line(c, lx, top + 136 * s, lx, ground - 6, 12 * s, '#7a4a20')
    return top


def chair(c, x, ground=G, s=1.0, col='#ff8a3a'):
    seat = ground - 200 * s
    S.rrect(c, x - 80 * s, seat - 220 * s, 26 * s, 230 * s, 8 * s, col, 6 * s)
    S.rrect(c, x - 90 * s, seat, 180 * s, 26 * s, 8 * s, col, 6 * s)
    for lx in (x - 74 * s, x + 74 * s):
        S.line(c, lx, seat + 26 * s, lx, ground, 10 * s, '#5a5f6e')
    return seat


def hallway(c, t):
    room(c, '#fff0cf', '#ffd59a', '#d6c2a4', stripes=False)
    for k in range(-9, 18):
        x = k * 132
        col = '#4f8dff' if k % 2 else '#3a78ee'
        S.rrect(c, x, 700, 124, FLOOR_Y - 700, 8, col, 6)
        for v in range(3):
            S.line(c, x + 30, 760 + v * 22, x + 94, 760 + v * 22, 5, '#2a5bc4')
        S.rrect(c, x + 96, 1040, 14, 60, 6, '#c0c6d0', 4)
    S.rrect(c, 140, 420, 520, 150, 16, '#ff4f8b', 8)
    S.text(c, 'GO TEAM!', 400, 520, 78, '#ffffff', outline=0)


def schoolyard(c, t):
    H.school_front(c, t)


def pocket(c, t, light=1.0):
    grad(c, X0, -1200, X1 - X0, 4000, '#4a6fc0', '#1f2c5c')
    for k in range(-60, 80):
        x = k * 40
        c.drawLine(x, -1200, x + 1400, 2800, stroke('#ffffff', 3, 0.05))
    pts = [(80, 500), (80, 1500), (540, 1760), (1000, 1500), (1000, 500)]
    c.drawPath(S.path_of(pts, False, 0.25), stroke('#ffb347', 7, 0.9))
    pa = stroke('#ffb347', 7, 0.9)
    pa.setPathEffect(skia.DashPathEffect.Make([26, 18], 0))
    c.drawPath(S.path_of([(120, 520), (120, 1480), (540, 1710), (960, 1480), (960, 520)], False, 0.25), pa)
    glow(c, 540, 260, 420, '#ffe9b0', 0.45 * light)


def flash_bg(c, t):
    pa = skia.Paint(AntiAlias=True)
    pa.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1300, [C('#ffffff'), C('#d9c8ff'),
                                                                               C('#8a5cff')]))
    c.drawRect(skia.Rect.MakeLTRB(-600, -800, 1700, 2800), pa)
    for k in range(24):
        a = k * math.tau / 24 + t * 0.6
        c.drawPath(S.path_of([(540, 960), (540 + math.cos(a) * 2400, 960 + math.sin(a) * 2400),
                              (540 + math.cos(a + 0.09) * 2400, 960 + math.sin(a + 0.09) * 2400)], True),
                   fill('#ffffff', 0.25))


def flying_cards(c, t, n=12, k0=0):
    for i in range(n):
        u = (t * 0.9 + i / n) % 1.0
        a = i * 2.39
        d = 60 + 900 * u ** 1.6
        x, y = 540 + math.cos(a) * d, 960 + math.sin(a) * d * 1.2
        s = 0.18 + 0.9 * u
        c.save()
        c.translate(x, y)
        c.rotate(math.degrees(a) * 0.1 + (i % 3 - 1) * 12)
        c.scale(s, s)
        w, h = 256, 456
        c.save()
        clip_rrect(c, -w / 2, -h / 2, w, h, 26)
        reel_card(c, k0 + i, -w / 2, -h / 2, w, h, t)
        c.restore()
        c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26, 26, stroke('#ffffff', 12))
        c.restore()


def pie_90(c, x, y, r, u=1.0):
    c.drawCircle(x, y, r, fill('#ffffff'))
    c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 324 * clamp(u), True, fill('#7b5cff'))
    c.drawCircle(x, y, r, stroke(INK, 8))
    S.text(c, '90%', x, y + r * 0.18, r * 0.6, '#ffffff', outline=8)


def ground_close(c, t):
    grad(c, X0, -1200, X1 - X0, 2400, '#7fd0ff', '#d9f3ff')
    c.drawRect(skia.Rect.MakeLTRB(X0, 1300, X1, 3000), fill('#b9bec9'))
    for k in range(-8, 20):
        c.drawLine(k * 160, 1300, k * 160 - 300, 3000, stroke('#9aa0aa', 5))
    S.line(c, X0, 1300, X1, 1300, 7)
    c.drawRect(skia.Rect.MakeLTRB(X0, 1180, X1, 1300), fill('#6cc56c'))
    for k in range(-30, 60):
        x = k * 38
        S.shape(c, [(x, 1300), (x + 12, 1250 - (k % 3) * 12), (x + 24, 1300)], '#4fae4f', 0)
