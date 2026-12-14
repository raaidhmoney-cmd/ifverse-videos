"""Shared bits for IF I WERE A CAT: word times, shot registry, Mom, cat helpers, extra props."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import ep as E1  # noqa: E402
import kit as K  # noqa: E402
import props_cat as PC  # noqa: E402
import quad as Q  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, clamp, fill, lerp, seg, stroke  # noqa: E402

WD = json.load(open('/home/claude/stick/cat/vo/words_final.json'))
META = json.load(open('/home/claude/stick/cat/vo/meta.json'))
TOTAL = META['total']
COLD = META['cold']
RAPID0, RAPID1, TAIL0 = META['rapid0'], META['rapid1'], META['tail0']
GAG0 = RAPID0 + 1.0          # first rapid-fire gag
GAG = 2.7                    # each rapid-fire gag

SHOTS = []
EVENTS = []                  # (t, sound, gain_db)


def ws(i):
    return WD[i]['s']


def we(i):
    return WD[i]['e']


def shot(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


CG = 1625                    # where the cat and Mom stand in the living room
MOM = dict(E1.MOM)
BOY = dict(E1.BOY_PJ)


def mom(**kw):
    d = dict(x=760, y=0, s=1.0, ground=CG + 5, facing=-1, expr='normal')
    d.update(MOM)
    d.update(kw)
    return E1.P(**d)


def kitty(**kw):
    return Q.qpose(**kw)


def solve_cat(p, t):
    return Q.solve(dict(p, _t=t))


def tv_foot(c, x, base_y, s=1.0):
    S.rrect(c, x - 60 * s, base_y - 24 * s, 120 * s, 24 * s, 8 * s, '#2a2a33', 6 * s)


def lump(c, x, top, w, h, col='#7fa8ff'):
    """A bump under the blanket: same colour, outline only on its top."""
    c.drawOval(skia.Rect.MakeLTRB(x - w, top - h, x + w, top + h * 0.9), fill(col))
    pa = skia.Path()
    pa.addArc(skia.Rect.MakeLTRB(x - w, top - h, x + w, top + h * 0.9), 195, 150)
    c.drawPath(pa, stroke(INK, 7))


def glow_eyes(c, x, y, r, a=1.0):
    p = fill('#d9ff6a', 0.35 * a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.8))
    for sx in (-1, 1):
        c.drawCircle(x + sx * r * 0.8, y, r * 0.9, p)
        S.oval(c, x + sx * r * 0.8, y, r * 0.42, r * 0.55, '#e6ff8a', 3, alpha=a)
        S.oval(c, x + sx * r * 0.8, y, r * 0.1, r * 0.45, '#141418', 0, alpha=a)


def shards(c, x, y, k, n=9, col='#ff8f6b', spread=260, seed=2):
    """Pieces bouncing away from (x, y) k seconds after the break."""
    if k <= 0 or k > 0.9:
        return
    rng = np.random.default_rng(seed)
    a = 1 - k / 0.9
    for i in range(n):
        ang = rng.uniform(-math.pi * 0.95, -math.pi * 0.05)
        sp = rng.uniform(0.4, 1.0) * spread
        px = x + math.cos(ang) * sp * k * 2
        py = min(y, y + math.sin(ang) * sp * k * 2.4 + 1500 * k * k)
        c.save()
        c.translate(px, py)
        c.rotate(k * rng.uniform(-700, 700))
        S.shape(c, [(-10, -7), (11, -4), (2, 10)], col, 3, alpha=a)
        c.restore()


def bookcase(c, x0, ground, w=280, h=760):
    """Tall bookcase standing on the floor (its left side at x0)."""
    S.rrect(c, x0, ground - h, w, h, 10, '#b5743f', 7)
    for k in range(1, 4):
        y = ground - h + k * h / 4
        S.line(c, x0 + 14, y, x0 + w - 14, y, 9, '#8d5e3b')
    cols = ('#e5243b', '#5b8def', '#ffb020', '#4caf7a', '#9b6fd8', '#ff8f6b')
    for k in range(4):
        y1 = ground - h + (k + 1) * h / 4 - 6
        xx = x0 + 24
        for i in range(5 + (k % 2)):
            bw = 26 + (i * 7 + k * 3) % 12
            bh = h / 4 - 40 - ((i * 13 + k * 5) % 30)
            if xx + bw > x0 + w - 20:
                break
            S.rrect(c, xx, y1 - bh, bw, bh, 4, cols[(i + k) % len(cols)], 4)
            xx += bw + 4


def fridge(c, x0, ground, w=300, h=1000):
    S.rrect(c, x0, ground - h, w, h, 22, '#e8eef5', 8)
    S.line(c, x0, ground - h * 0.58, x0 + w, ground - h * 0.58, 6)
    S.rrect(c, x0 + w - 40, ground - h * 0.52, 18, 150, 8, '#9aa3ad', 4)
    S.rrect(c, x0 + w - 40, ground - h + 60, 18, 120, 8, '#9aa3ad', 4)
    for k, (col, dx, dy) in enumerate((('#ff5d5d', 60, 150), ('#5b8def', 120, 230), ('#ffd23f', 80, 320))):
        S.rrect(c, x0 + dx, ground - h + dy, 60, 70, 6, '#ffffff', 4)
        c.drawCircle(x0 + dx + 30, ground - h + dy + 6, 7, fill(col))


def food_bag(c, x, y, ang=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    S.shape(c, [(-46 * s, -70 * s), (46 * s, -70 * s), (52 * s, 64 * s), (-52 * s, 64 * s)], '#ff8f3f', 6 * s)
    S.line(c, -46 * s, -54 * s, 46 * s, -54 * s, 4 * s, '#c8641f')
    S.text(c, 'CAT', 0, 8 * s, 34 * s, '#ffffff', outline=0)
    S.text(c, 'FOOD', 0, 40 * s, 24 * s, '#ffffff', outline=0)
    c.restore()


def bag_point(x, y, ang, lx, ly):
    """World position of the bag-local point (lx, ly)."""
    r = math.radians(ang)
    return x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r)


def say(c, txt, x, y, size=46, u=1.0, tail=(1, 1), col='#ffffff'):
    """Speech bubble that pops in (u 0..1)."""
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size
    S.rrect(c, -w / 2, -size * 0.95, w, size * 1.7, size * 0.6, col, 6)
    tx, ty = tail
    S.shape(c, [(tx * w * 0.18, size * 0.6), (tx * w * 0.32, size * 0.6), (tx * w * 0.42, size * 1.5)], col, 0)
    S.text(c, txt, 0, size * 0.32, size, '#141418', outline=0)
    c.restore()


def big_text(c, txt, x, y, size, col='#ffd23f', rot=0.0, u=1.0, outline=None):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = S.back(clamp(u))
    c.scale(sc, sc)
    S.text(c, txt, 0, 0, size, col, outline=outline if outline is not None else size * 0.16, ocol='#141418')
    c.restore()


def night(c, a=0.45):
    c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3400), fill('#0b1030', a))


RAPID_TITLES = ['BATH = WAR', 'THE DOOR', 'DOG NEXT DOOR', 'VET = BETRAYAL', 'COSTUME DAY', 'LAPTOP = MY BED',
                'BIRD TV', 'BELLY = TRAP', 'YOUR WATER > MY WATER', '4 AM FEET ATTACK', '$100 BED', 'FELL? ACT COOL']


def gag_t0(k):
    return GAG0 + k * GAG


# v2 edit: the Ep 1 recap (scene 1.4 - 4.25) is cut; the tail grows by the same amount, so the video stays 1:40
CUT0 = COLD
CUT1 = ws(8) - 0.08
SHIFT = CUT1 - CUT0
SCENE_TOTAL = TOTAL + SHIFT


def scene_t(out_t):
    return out_t if out_t < CUT0 else out_t + SHIFT


def out_t(scene_time):
    """None for scene times that were cut."""
    if scene_time < CUT0:
        return scene_time
    if scene_time < CUT1:
        return None
    return scene_time - SHIFT
