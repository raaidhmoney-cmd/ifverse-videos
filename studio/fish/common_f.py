"""Shared bits for IF I WERE A FISH: word times, shot and sound registries, text helpers, the fisherman."""
import json
import math
import sys

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
sys.path.insert(0, '/home/claude/stick/fish')
import skia  # noqa: E402

import ep as E1  # noqa: E402
import fishkit as F  # noqa: E402
import stick as S  # noqa: E402
from stick import C, INK, back, clamp, fill, lerp, seg, stroke  # noqa: E402

WD = json.load(open('/home/claude/stick/fish/vo/words_final.json'))


def _word_map():
    """The scenes are written against the long (v2) script's word numbers; map them onto the current script."""
    import difflib
    old = [w['w'] for w in json.load(open('/home/claude/stick/fish/vo/v082/voice_words.json'))['words']]
    new = [w['w'] for w in WD]
    m = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
    # 'Rule four: never wake up a crab' is the old rule six: anchor it on 'never' (old 90)
    if 90 in m and 88 not in m:
        m.pop(65, None)
        m.pop(66, None)
        m[88], m[89] = m[90] - 2, m[90] - 1
    return m


WMAP = _word_map()
META = json.load(open('/home/claude/stick/fish/vo/meta.json'))
TOTAL = META['total']
COLD = META['cold']
RAPID0, RAPID1 = META['rapid0'], META['rapid1']
TAIL0, ASK0, END0 = META['tail0'], META['ask0'], META['end0']
GAG0 = RAPID0 + 1.0
GAG = 3.0           # each rapid-fire gag on the timeline
GB = 2.7            # ... written on a 2.7 s clock, played GAG / GB slower

SHOTS = []
EVENTS = []
FREEZES = []        # (t0, t1, label, (x, y))
REPLAYS = []        # (T0, T1, src, rate, (fx, fy), zoom)


def ws(i):
    return WD[WMAP[i]]['s']


def we(i):
    return WD[WMAP[i]]['e']


def shot(t0, t1):
    def deco(fn):
        SHOTS.append((t0, t1, fn))
        return fn
    return deco


def sfx(t, name, g=0.0):
    EVENTS.append((t, name, g))


def gag_t0(k):
    return GAG0 + k * GAG


RAPID_TITLES = ['OCTOPUS = INK BOMB', 'TREASURE?!', 'SEAGULL!', 'SLEEP = EYES OPEN']
N_GAGS = len(RAPID_TITLES)
N_RULES = 10
FIRST_GAG_RULE = 6


def say(c, txt, x, y, size=46, u=1.0, tail=(1, 1), col='#ffffff'):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    sc = back(clamp(u))
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size
    S.rrect(c, -w / 2, -size * 0.95, w, size * 1.7, size * 0.6, col, 6)
    tx, ty = tail
    if tx == 0:
        S.shape(c, [(-w * 0.07, size * 0.6), (w * 0.07, size * 0.6), (0, size * 1.45)], col, 0)
    else:
        S.shape(c, [(tx * w * 0.18, size * 0.6), (tx * w * 0.32, size * 0.6), (tx * w * 0.42, size * 1.5)], col, 0)
    S.text(c, txt, 0, size * 0.32, size, '#141418', outline=0)
    c.restore()


def big_text(c, txt, x, y, size, col='#ffd23f', rot=0.0, u=1.0, outline=None):
    if u <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    sc = back(clamp(u))
    c.scale(sc, sc)
    S.text(c, txt, 0, 0, size, col, outline=outline if outline is not None else size * 0.16, ocol='#141418')
    c.restore()


FISHER = dict(hair='boy', hair_col='#4a3526', top='#ffc22e', pants='#3f5a8a')


def fisher_hat(c, j, s=1.0, tilt=0.0):
    hx, hy = j['head']
    R = 54 * s
    c.save()
    c.translate(hx, hy - R * 0.55)
    c.rotate(tilt)
    S.shape(c, [(-R * 1.25, R * 0.15), (-R * 0.75, -R * 0.55), (R * 0.75, -R * 0.55), (R * 1.25, R * 0.15)],
            '#ffc22e', 6 * s, smooth_k=0.15)
    c.drawLine(-R * 1.25, R * 0.15, R * 1.25, R * 0.15, stroke(INK, 6 * s))
    c.restore()


def mustache(c, j, s=1.0, facing=0.0):
    hx, hy = j['head']
    R = 54 * s
    fx = hx + facing * R * 0.2
    S.shape(c, [(fx - R * 0.42, hy + R * 0.32), (fx, hy + R * 0.2), (fx + R * 0.42, hy + R * 0.32),
                (fx + R * 0.2, hy + R * 0.42), (fx, hy + R * 0.34), (fx - R * 0.2, hy + R * 0.42)], '#4a3526', 0)


def soft_shadow(c, x, y, w, a=0.22):
    p = skia.Paint(AntiAlias=True)
    p.setColor(C('#000000', a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawOval(skia.Rect.MakeLTRB(x - w, y - w * 0.12, x + w, y + w * 0.12), p)
