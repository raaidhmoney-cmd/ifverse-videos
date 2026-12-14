"""Characters, sets and props for 'If I Were a Ghost'. Same stickman world as the Girl video; while the hero is a ghost
the house is seen in spooky night colours (owner, 14 Dec 2026: the world changes with the hero)."""
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import props_cat as PC  # noqa: E402
import quad as Q  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, eout, fill, figure, lerp, stroke  # noqa: E402

P = E1.P
J = E1.joints_of
G = 1600            # where people stand
FLOOR_Y = 1560
BOY_PJ = E1.BOY_PJ
MOM = dict(E1.MOM)
DAD = dict(hair='boy', hair_col='#3b2a20', top='#f4f4f4', pants='#3f5a8a')
GLOW = '#9fe8ff'
NIGHT = '#1a1f4a'


# ------------------------------------------------------------------------------------------------- the ghost
def _blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


def tint_filter(tint=(0.94, 0.98, 1.0), k=0.5):
    """Colour filter for a ghost: every colour (ink too) is mixed k of the way toward a pale tint."""
    r, g, b = tint
    return skia.ColorFilters.Matrix([1 - k, 0, 0, 0, r * k,
                                     0, 1 - k, 0, 0, g * k,
                                     0, 0, 1 - k, 0, b * k,
                                     0, 0, 0, 1, 0])


_PALE = tint_filter()


def ghost_pose(x, y, s=1.0, t=0.0, legs=False, **kw):
    """A floating ghost: (x, y) = hip position, a gentle bob. legs=True: the hero (a NEW ghost still has his legs,
    dangling); otherwise the legs are tucked into a wispy tail (ghosts born in the ghost world)."""
    sw = math.sin(t * 2.3)
    if legs:
        lg = dict(ll1=-6 + 4 * sw, ll2=-14 + 6 * sw, lr1=7 + 4 * sw, lr2=-2 + 6 * sw)
    else:
        lg = dict(ll1=176, ll2=4, lr1=-176, lr2=-4)       # folded away under the shirt; the tail is the body
    p = P(x=x + 6 * math.sin(t * 1.7), y=y + 12 * math.sin(t * 3.1), s=s, ground=None, facing=kw.pop('facing', 0.2),
          expr=kw.pop('expr', 'happy'), **lg)
    if 'style' in kw:
        p.update(kw.pop('style'))
    else:
        p.update(BOY_PJ)
    p.update(kw)
    return p


def tail_path(j, s, t, wave=1.0):
    """A wispy ghost tail from the waist down, tapering to a point that sways."""
    hx, hy = j['hip']
    top = hy - 40 * s
    ln = 270 * s
    n = 22
    left, right = [], []
    for k in range(n + 1):
        u = k / n
        cx = hx + wave * 46 * s * u ** 1.6 * math.sin(t * 3.0 + 0.6 + u * 2.2)
        cy = top + ln * u
        hw = s * (40 + 16 * math.sin(math.pi * min(1.0, u * 1.25))) * (1 - u) ** 1.15 + 2 * s
        left.append((cx - hw, cy))
        right.append((cx + hw, cy))
    return S.path_of(left + right[::-1], True, 0.2)


def ghost_hero(c, p, t, alpha=0.9, glow=1.0, wave=1.0, tail=True, tint=None, glow_col=GLOW, extras=None):
    """A ghost: the person's own face and hair, a pale see-through glowing body; tail=True for a wispy tail
    (born ghosts), tail=False keeps the legs (the hero). extras(c, p, j) draws props inside the ghost layer."""
    j = J(p)
    s = p['s']
    rot = p.get('rot', 0.0) + p.get('torso', 0.0)

    def body_frame():
        c.save()
        c.translate(j['hip'][0], j['hip'][1])
        c.rotate(rot)
        c.translate(-j['hip'][0], -j['hip'][1])

    if glow > 0:
        gp = fill(glow_col, 0.55 * glow)
        gp.setMaskFilter(_blur(34 * s))
        c.drawCircle(j['head'][0], j['head'][1], 92 * s, gp)
        if tail:
            body_frame()
            c.drawPath(tail_path(j, s * 1.12, t, wave), gp)
            c.restore()
        else:
            fx = (j['ftl'][0] + j['ftr'][0]) / 2
            fy = max(j['ftl'][1], j['ftr'][1])
            c.drawOval(skia.Rect.MakeLTRB(min(j['hip'][0], fx) - 80 * s, j['hip'][1] - 30 * s,
                                          max(j['hip'][0], fx) + 80 * s, fy + 30 * s), gp)
        c.drawOval(skia.Rect.MakeLTRB(j['hip'][0] - 90 * s, j['neck'][1] - 20 * s, j['hip'][0] + 90 * s,
                                      j['hip'][1] + 60 * s), gp)
    lay = skia.Paint(ColorFilter=_PALE if tint is None else tint_filter(tint, 0.42 if not tail else 0.5))
    lay.setAlphaf(alpha)
    c.saveLayer(None, lay)
    figure(c, p, t, j)
    if tail:
        body_frame()
        pa = tail_path(j, s, t, wave)
        hx, hy = j['hip']
        y0, y1 = hy - 40 * s, hy + 230 * s
        fp = skia.Paint(AntiAlias=True)
        fp.setShader(skia.GradientShader.MakeLinear([skia.Point(hx, y0), skia.Point(hx, y1)],
                                                    [C('#ffffff', 1.0), C('#ffffff', 0.85), C('#ffffff', 0.12)],
                                                    [0.0, 0.45, 1.0]))
        c.drawPath(pa, fp)
        sp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6 * s)
        sp.setStrokeJoin(skia.Paint.kRound_Join)
        sp.setShader(skia.GradientShader.MakeLinear([skia.Point(hx, y0), skia.Point(hx, y1)],
                                                    [C(INK, 1.0), C(INK, 0.8), C(INK, 0.0)], [0.0, 0.5, 1.0]))
        c.drawPath(pa, sp)
        c.restore()
    if extras is not None:
        extras(c, p, j)
    c.restore()
    return j


def ghost_burst(c, x, y, u, r0=120, r1=520):
    """The change just happened: a cold blue ring and sparkles."""
    if not 0 <= u < 1:
        return
    r = lerp(r0, r1, eout(u))
    c.drawCircle(x, y, r, stroke('#bff3ff', 18 * (1 - u) + 2, 1 - u))
    c.drawCircle(x, y, r * 0.78, stroke('#ffffff', 8 * (1 - u) + 1, 0.8 * (1 - u)))
    for k in range(10):
        a = k * 0.628 + 0.3
        d = lerp(r0 * 0.9, r1 * 0.7, eout(u))
        S.sparkle(c, x + math.cos(a) * d, y + math.sin(a) * d * 0.75, 22 * (1 - u) + 6, '#bff3ff', 1 - u)


# ------------------------------------------------------------------------------------------------------ sets
# Owner, 14 Dec 2026 16:20: only the hero is a ghost. The family is normal, so the house stays the normal, bright
# family home of the Girl video (no cobwebs, fog or night tint). The ghost glow is on the hero only.
def bedroom(c, t, **kw):
    """His bedroom in the morning; the bed is empty (where he slept there is no body: that is why he is 'missing')."""
    E1.bedroom_set(c, t, mirror=False, **kw)


def living(c, t, x0=-800, x1=1900, clock=None):
    PC.living_hq(c, night=False, t=t, sunbeam=True, x0=x0, x1=x1, clock=clock)


def living_night(c, t, x0=-800, x1=1900):
    """The same living room at night: warm lamp light, the moon in the window (a normal home at night)."""
    PC.living_hq(c, night=False, t=t, sunbeam=False, x0=x0, x1=x1)
    K.window(c, 640, 520, 300, 360, curtains=None, night=True)
    PC.curtain(c, 600, 470, 1500, False)
    PC.curtain(c, 960, 470, 1500, False)
    S.line(c, 540, 470, 1030, 470, 12, '#8d5e3b')
    c.drawRect(skia.Rect.MakeLTRB(x0, -900, x1, 2600), fill('#2b2f5c', 0.16))
    lamp = fill('#ffc766', 0.30)
    lamp.setMaskFilter(_blur(90))
    c.drawCircle(-40, 900, 420, lamp)


def floor_lamp(c, x, ground=FLOOR_Y + 40, on=True):
    S.line(c, x, ground, x, ground - 760, 9, '#5a4636')
    S.oval(c, x, ground - 6, 70, 14, '#5a4636', 5)
    if on:
        gp = fill('#ffd27a', 0.5)
        gp.setMaskFilter(_blur(40))
        c.drawCircle(x, ground - 800, 120, gp)
    S.shape(c, [(x - 90, ground - 760), (x + 90, ground - 760), (x + 60, ground - 880), (x - 60, ground - 880)],
            '#ffe08a' if on else '#e8d7b0', 6)


def street(c, t, ground=G):
    """The sidewalk outside: the neighbourhood street, a lamppost and a tree for the posters."""
    K.street(c, ground, -700, 1800, t)


def poster_slap(c, x, y, s, u, rot=0.0, t=0.0):
    """A poster flying onto a surface: u 0..1 (scale and spin in, then a little settle)."""
    if u <= 0:
        return
    k = S.back(clamp(u))
    poster(c, x, y, s * k, rot + 30 * (1 - clamp(u)), t)


def bathroom(c, t):
    """Bathroom wall with a mirror over the sink; returns the mirror glass rect."""
    K.room(c, FLOOR_Y, 330, wall='#d9eef6', floor='#c7d3df', plank='#b3c1cf')
    for yy in range(700, FLOOR_Y, 70):
        S.line(c, -600, yy, 1700, yy, 2, '#b9d6e2')
    for xx in range(-600, 1700, 70):
        S.line(c, xx, 700, xx, FLOOR_Y, 2, '#b9d6e2')
    glass = skia.Rect.MakeXYWH(300, 520, 480, 520)
    S.rrect(c, 280, 500, 520, 560, 22, '#e3c38d', 9)
    c.drawRect(glass, fill('#e8f6ff'))
    S.rrect(c, 330, 1120, 420, 70, 20, '#ffffff', 7)
    S.rrect(c, 380, 1190, 320, 300, 18, '#ffffff', 7)
    c.drawCircle(540, 1115, 14, fill('#b0b8c4'))
    S.line(c, 540, 1100, 540, 1070, 8, '#b0b8c4')
    return glass


def mirror_inside(c, glass, t, brush=None):
    """What the mirror shows: the tiles behind, NO ghost, only a floating toothbrush if he holds one."""
    c.save()
    c.clipRect(glass)
    c.drawRect(glass, fill('#cfe8f3'))
    for yy in range(int(glass.top()) + 40, int(glass.bottom()), 70):
        S.line(c, glass.left(), yy, glass.right(), yy, 2, '#a9cddd')
    sh = skia.Paint(AntiAlias=True)
    sh.setShader(skia.GradientShader.MakeLinear([skia.Point(glass.left(), glass.top()), skia.Point(glass.right(), glass.bottom())],
                                                [C('#ffffff', 0.0), C('#ffffff', 0.55), C('#ffffff', 0.0)], [0.2, 0.45, 0.7]))
    c.drawRect(glass, sh)
    if brush is not None:
        bx, by, ang = brush
        toothbrush(c, bx, by, ang, 1.0)
    c.restore()


def toothbrush(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.rrect(c, -90 * s, -9 * s, 150 * s, 18 * s, 9 * s, '#4fb3ff', 5 * s)
    S.rrect(c, 50 * s, -22 * s, 44 * s, 18 * s, 4 * s, '#ffffff', 4 * s)
    c.restore()


def fridge(c, x0, ground, w=300, h=1000, open_u=0.0):
    S.rrect(c, x0, ground - h, w, h, 22, '#e8eef5', 8)
    if open_u > 0:
        S.rrect(c, x0 + 14, ground - h + 14, w - 28, h - 28, 14, '#fff9e6', 5)
        for k, yy in enumerate((0.25, 0.5, 0.75)):
            S.line(c, x0 + 14, ground - h + h * yy, x0 + w - 14, ground - h + h * yy, 6, '#c8d3de')
        S.rrect(c, x0 + 40, ground - h + h * 0.25 - 90, 70, 90, 10, '#ff8f6b', 5)
        S.rrect(c, x0 + 150, ground - h + h * 0.5 - 70, 110, 70, 10, '#ffe066', 5)
        c.drawCircle(x0 + 90, ground - h + h * 0.75 - 40, 36, fill('#7ed37e'))
        c.drawCircle(x0 + 90, ground - h + h * 0.75 - 40, 36, stroke(INK, 5))
        dw = w * 0.9 * open_u
        S.shape(c, [(x0 + w, ground - h), (x0 + w + dw, ground - h + 40), (x0 + w + dw, ground - 40), (x0 + w, ground)],
                '#dfe6ee', 8)
    else:
        S.line(c, x0, ground - h * 0.58, x0 + w, ground - h * 0.58, 6)
        S.rrect(c, x0 + w - 40, ground - h * 0.52, 18, 150, 8, '#9aa3ad', 4)
        S.rrect(c, x0 + w - 40, ground - h + 60, 18, 120, 8, '#9aa3ad', 4)


def thermostat(c, x, y, s=1.0, temp='60', cold=0.0):
    S.rrect(c, x - 70 * s, y - 90 * s, 140 * s, 180 * s, 24 * s, '#f4f6f8', 7 * s)
    S.rrect(c, x - 50 * s, y - 66 * s, 100 * s, 70 * s, 12 * s, '#1d2b3a' if cold <= 0 else '#1f4a7a', 0)
    S.text(c, temp + '°F', x, y - 18 * s, 40 * s, '#9fe8ff' if cold > 0 else '#7dffb0', outline=0)
    c.drawCircle(x - 26 * s, y + 46 * s, 14 * s, fill('#d3d9df'))
    c.drawCircle(x + 26 * s, y + 46 * s, 14 * s, fill('#d3d9df'))
    S.text(c, '-', x - 26 * s, y + 58 * s, 30 * s, INK, outline=0)
    S.text(c, '+', x + 26 * s, y + 58 * s, 30 * s, INK, outline=0)


def mug(c, x, y, s=1.0, glow=0.0, steam=1.0, t=0.0):
    if glow > 0:
        gp = fill(GLOW, 0.6 * glow)
        gp.setMaskFilter(_blur(24 * s))
        c.drawCircle(x, y - 22 * s, 70 * s, gp)
    PC.cup(c, x, y, 0.0, s * 1.15, '#ff8f6b')
    if steam > 0:
        for k in range(3):
            u = (t * 0.9 + k / 3) % 1.0
            xx = x - 14 * s + k * 14 * s + 8 * s * math.sin(t * 4 + k)
            c.drawLine(xx, y - 56 * s - u * 60 * s, xx + 6 * s, y - 70 * s - u * 60 * s, stroke('#ffffff', 5 * s, steam * (1 - u)))


# --------------------------------------------------------------------------------------- MISSING posters
def worst_photo(c, x, y, w, h, t=0.0):
    """His worst photo: mid-sneeze, eyes squeezed, mouth wide, a snot bubble."""
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), fill('#ffe9b8'))
    s = h / 360.0
    p = P(x=x, y=0, s=s * 1.9, ground=None, facing=0.0, expr='scream', head=-8, **BOY_PJ)
    j0 = J(dict(p, y=0))
    p['y'] = y + h * 0.18 - j0['head'][1]
    j = figure(c, p, t)
    hx, hy = j['head']
    R = 58 * p['s']
    for sx in (-1, 1):
        c.drawLine(hx + sx * R * 0.48, hy - R * 0.18, hx + sx * R * 0.18, hy - R * 0.05, stroke(INK, R * 0.1))
        c.drawLine(hx + sx * R * 0.48, hy + R * 0.08, hx + sx * R * 0.18, hy - R * 0.05, stroke(INK, R * 0.1))
    bub = R * (0.2 + 0.04 * math.sin(t * 6))
    c.drawCircle(hx + R * 0.16, hy + R * 0.1 + bub, bub, fill('#c9f7d0', 0.85))
    c.drawCircle(hx + R * 0.16, hy + R * 0.1 + bub, bub, stroke(INK, R * 0.05))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), stroke(INK, 6))


def poster(c, x, y, s=1.0, rot=0.0, t=0.0):
    """MISSING poster (centre x, y), with his worst photo."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    S.rrect(c, -170, -230, 340, 460, 6, '#fffdf5', 6)
    S.text(c, 'MISSING', 0, -168, 70, '#e5243b', outline=0)
    worst_photo(c, 0, -20, 250, 220, t)
    S.text(c, 'HAVE YOU SEEN', 0, 140, 34, INK, outline=0)
    S.text(c, 'THIS BOY?', 0, 182, 34, INK, outline=0)
    S.text(c, 'CALL MOM', 0, 218, 26, '#e5243b', outline=0)
    c.drawCircle(0, -236, 11, fill('#e5243b'))
    c.drawCircle(0, -236, 11, stroke(INK, 4))
    c.restore()


# ------------------------------------------------------------------------------------------------------ dog
def dog(c, x, ground, t, s=0.95, dir=1, mode='stare', u=0.0):
    """The family dog. mode: 'stare' (sees the ghost), 'bark', 'sad' (Dad yelled), 'sit', 'walk'."""
    kw = dict(x=x, y=0, s=s, dir=dir, ground=ground, expr='normal', tongue_out=0.0)
    if mode == 'bark':
        ph = (t * 4.2) % 1.0
        op = 1.0 if ph < 0.45 else 0.0
        kw.update(expr='angry', mouth='open' if op else 'flat', jaw=10 * op, ears=0.6, head_tilt=-6 * op,
                  head_dy=-6 * op, **Q.stand())
    elif mode == 'sad':
        kw.update(expr='sad', ears=-0.4, head_dy=10, **Q.sit(tail_a=-150, tail_curl=10))
    elif mode == 'stare':
        kw.update(expr='shock', eye_pop=0.4, ears=0.8, head_tilt=-10 * math.sin(t * 2), **Q.stand())
    elif mode == 'walk':
        kw.update(expr='happy', tongue_out=1.0, gait='walk', phase=t * 2.2, **Q.stand())
    else:
        kw.update(expr='happy', tongue_out=1.0, **Q.sit())
    p = Q.qpose(Q.DOG, **kw)
    return Q.cat(c, p, t)


def woof(c, x, y, u, rot=-10, size=56):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    S.text(c, 'WOOF!', 0, 0, size, '#ffd23f', outline=size * 0.18)
    c.restore()


def stamp(c, txt, x, y, u, col='#e5243b', rot=-14, size=96):
    if u <= 0:
        return
    sc = lerp(2.2, 1.0, eout(clamp(u)))
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc * 0.6, sc * 0.6)
    w = S.text_w(txt, size) + 60
    S.rrect(c, -w / 2, -62, w, 124, 18, None, 12, col, alpha=min(1, u * 2))
    S.text(c, txt, 0, 34, size, col, outline=0, alpha=min(1, u * 2))
    c.restore()
