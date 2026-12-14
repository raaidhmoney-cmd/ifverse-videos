"""IF I WERE A CAT - edit layer: shots + captions, rule counter, banners, whips, impacts, freeze/replay, audio.
python edit_cat.py sheet t1,t2,... out.png [cols]  |  video K N out.mp4  |  audio out.wav"""
import math
import os
import sys
import wave

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import common as CM  # noqa: E402
import ep_cat as A  # noqa: E402
try:
    import ep_cat2 as B  # noqa: E402
except ImportError:  # part B not written yet
    B = None
import kit as K  # noqa: E402
import sfx3  # noqa: E402
import sfx_cat as SX  # noqa: E402
import stick as S  # noqa: E402
from stick import C, back, clamp, eout, fill, io, lerp, seg, stroke  # noqa: E402

WD, ws, we = CM.WD, CM.ws, CM.we
TOTAL = CM.TOTAL
W, H = S.W, S.H

# ------------------------------------------------------------------------------------------------ timeline data
WHIPS = [A.A2_END, A.R1C_END, A.R2_END, A.R3_END, A.R4_END, A.R5_END, A.R6_END]
FLASH_CUTS = [A.A1_END, CM.RAPID0] + [CM.gag_t0(k) for k in range(12)] + [CM.RAPID1]
IMPACTS = [A.CUP_LAND, A.TV_LAND, A.RIP, A.STUCK_T, A.FLEE, A.SCREAM5, A.SPLAT, A.LEAP7]
STICKERS = [(A.SCREAM + 0.12, A.SCREAM + 1.0, 'shock', 870, 470, 92, 12),
            (A.TV_LAND + 0.12, A.R1C_END, 'skull', 600, 740, 108, -10),
            (ws(41) - 0.05, ws(45) - 0.1, 'laugh', 840, 800, 98, 10),
            (A.STUCK_T + 0.15, 30.78, 'skull', 830, 700, 108, 8),
            (A.FLEE + 0.75, A.R4_END, 'scream', 860, 1330, 98, -8),
            (A.SPLAT + 0.1, A.SLIDE1, 'laugh', 290, 800, 98, -10),
            (A.FZ0 + 0.05, A.FZ1, 'shock', 850, 700, 104, 10)]
LABELS = [(0.0, CM.COLD, 'HOW DID I GET HERE?', 540, 560, 70, '#ffffff', '#ff2d55', -3)]
for _t0, _t1, _txt, _f in A.FREEZES:
    LABELS.append((_t0 + 0.04, _t1, _txt, 540, 1480, 88, '#141418', '#ffd23f', -4))
if B is not None:
    IMPACTS += B.IMPACTS
    STICKERS += B.STICKERS
    LABELS += B.LABELS

RULE_STARTS = [(ws(16) - 0.05, 1), (ws(34) - 0.05, 2), (ws(48) - 0.05, 3), (ws(59) - 0.05, 4), (ws(66) - 0.05, 5),
               (ws(76) - 0.05, 6), (A.R6_END, 7)] + [(CM.gag_t0(k), 8 + k) for k in range(12)] + [(CM.TAIL0, 20)]
BANNERS = [(ws(16) - 0.05, we(19) + 0.35, 1), (ws(34) - 0.05, we(35) + 0.35, 2), (ws(48) - 0.05, we(49) + 0.35, 3),
           (ws(59) - 0.05, we(60) + 0.3, 4), (ws(66) - 0.05, we(67) + 0.3, 5), (ws(76) - 0.05, we(77) + 0.3, 6),
           (A.R6_END + 0.05, A.R6_END + 1.0, 7)]
BANNER_WORDS = {16, 17, 18, 19, 34, 35, 48, 49, 59, 60, 66, 67, 76, 77}
BOSS_UI = (A.BOSS - 0.02, A.FLEE + 1.25)
END_BADGE = B.END0 if B is not None else CM.TOTAL - 1.6


# ------------------------------------------------------------------------------------------------ the picture
def grade(c, t):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)],
                                               [C('#fff1d6', 0.07), C('#000000', 0.05)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)


_VIG = []


def vignette(c):
    if not _VIG:
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), H * 0.72,
                                                   [C('#000000', 0.0), C('#000000', 0.0), C('#000000', 0.32)],
                                                   [0.0, 0.6, 1.0]))
        _VIG.append(p)
    c.drawRect(skia.Rect.MakeWH(W, H), _VIG[0])


def find_shot(t):
    for t0, t1, fn in CM.SHOTS:
        if t0 <= t < t1:
            return fn
    return None


def scene(c, t, drift=True):
    fn = find_shot(min(t, CM.SCENE_TOTAL - 1e-3))
    c.clear(C('#ffffff'))
    if fn is None:
        return
    c.save()
    if drift:
        dx = 6 * math.sin(t * 1.3) + 3 * math.sin(t * 2.7 + 1)
        dy = 5 * math.sin(t * 1.1 + 2) + 2 * math.sin(t * 3.1)
        c.translate(W / 2 + dx, H / 2 + dy)
        c.rotate(0.35 * math.sin(t * 0.9))
        c.scale(1.025, 1.025)
        c.translate(-W / 2, -H / 2)
    fn(c, t)
    c.restore()
    grade(c, t)


_SURF = {}


def surf(key):
    if key not in _SURF:
        _SURF[key] = skia.Surface(W, H)
    return _SURF[key]


def snap(fn, key):
    s = surf(key)
    cc = s.getCanvas()
    cc.save()
    fn(cc)
    cc.restore()
    return s.makeImageSnapshot()


def channel(img, c, dx, ch):
    m = [0.0] * 20
    m[ch * 5 + ch] = 1.0
    m[18] = 1.0
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    p.setBlendMode(skia.BlendMode.kPlus)
    c.drawImage(img, dx, 0, skia.SamplingOptions(), p)


def rgb_split(c, img, amt):
    c.clear(C('#000000'))
    channel(img, c, amt, 0)
    channel(img, c, 0, 1)
    channel(img, c, -amt, 2)


def desat_paint(a=0.5, warm=0.0):
    r, g, b = 0.299, 0.587, 0.114
    m = [lerp(1, r, a), lerp(0, g, a), lerp(0, b, a), 0, warm * 0.05,
         lerp(0, r, a), lerp(1, g, a), lerp(0, b, a), 0, warm * 0.02,
         lerp(0, r, a), lerp(0, g, a), lerp(1, b, a), 0, 0, 0, 0, 0, 1, 0]
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    return p


def picture(c, t):
    """Scene with whips, replays, freeze looks and impact splits."""
    for T0, T1, src, rate, (fx, fy), zz in A.REPLAYS:
        if T0 <= t < T1:
            tau = t - T0
            img = snap(lambda cc: scene(cc, src + tau * rate, False), 'rep')
            c.clear(C('#000000'))
            c.save()
            z = zz + 0.05 * tau
            fx = clamp(fx, W / 2 / z, W - W / 2 / z)
            fy = clamp(fy, H / 2 / z, H - H / 2 / z)
            c.translate(W / 2, H / 2)
            c.scale(z, z)
            c.translate(-fx, -fy)
            c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.4))
            c.restore()
            for y in range(0, H, 8):
                c.drawRect(skia.Rect.MakeXYWH(0, y, W, 3), fill('#000000', 0.1))
            if tau < 0.18:
                c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 0.6 * (1 - tau / 0.18)))
            if int(tau * 3) % 2 == 0:
                c.drawCircle(92, 410, 20, fill('#ff2d2d'))
            S.text(c, 'REPLAY', 128, 432, 64, '#ffffff', outline=10, align='left')
            S.text(c, '%.1fx' % rate, W - 70, 432, 52, '#ffffff', outline=9, align='right')
            return
    whip = None
    for tc in WHIPS:
        if tc - 0.12 <= t < tc + 0.12:
            whip = tc
    if whip is not None:
        u = io(seg(t, whip - 0.12, whip + 0.12))
        a = snap(lambda cc: scene(cc, min(t, whip - 1 / 60.0)), 'wa')
        b = snap(lambda cc: scene(cc, max(t, whip)), 'wb')
        c.clear(C('#ffffff'))
        bl = skia.Paint()
        bl.setImageFilter(skia.ImageFilters.Blur(70 * math.sin(u * math.pi) + 0.1, 0))
        c.drawImage(a, -W * u, 0, skia.SamplingOptions(), bl)
        c.drawImage(b, W * (1 - u), 0, skia.SamplingOptions(), bl)
        return
    hit = None
    for ti in IMPACTS:
        if ti <= t < ti + 0.12:
            hit = (t - ti) / 0.12
    frz = None
    for t0, t1, txt, focus in A.FREEZES:
        if t0 <= t < t1:
            frz = (t0, t1, focus)
    if frz is not None:
        t0, t1, (fx, fy) = frz
        tau = t - t0
        img = snap(lambda cc: scene(cc, t), 'frz')
        z = lerp(1.0, 1.16, eout(seg(tau, 0, 0.15)))
        sx = 12 * math.exp(-tau * 14) * math.sin(tau * 90)
        c.clear(C('#000000'))
        c.save()
        c.translate(W / 2 + sx, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.55, 1.0))
        c.restore()
        return
    if hit is None:
        scene(c, t)
    else:
        img = snap(lambda cc: scene(cc, t), 'hit')
        rgb_split(c, img, 24 * (1 - hit))
        c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 0.35 * (1 - hit)))


# ------------------------------------------------------------------------------------------------ overlays
def chunks():
    out, cur = [], []
    for i, w in enumerate(WD):
        word = w['w']
        core = word.strip('.,!?:')
        caps = core.isupper() and len(core) > 1 and core not in ('A.M',)
        if caps and cur:
            out.append(cur)
            cur = []
        cur.append(i)
        end = word[-1] in '.,!?:' or word.endswith('...')
        if caps or end or len(cur) >= 3:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    res = []
    for k, ch in enumerate(out):
        t0 = WD[ch[0]]['s'] - 0.04
        t1 = WD[ch[-1]]['e'] + 0.3
        if k + 1 < len(out):
            t1 = min(t1, WD[out[k + 1][0]]['s'] - 0.04)
        res.append((t0, max(t1, t0 + 0.25), ch))
    return res


CHUNKS = chunks()
KEY_WORDS = {'CAT.', 'TV.', 'ZOOMIES', 'Ceiling?!', 'boss.', 'scream...', 'WILL', 'cucumber...', 'cucumber.',
             'Everything.', 'floor.', 'anyway.', 'servants.', 'ten.', 'girl.'}


def cap_y(t):
    if t < A.A1_END:
        return 1770
    return 560


def captions(c, t):
    if B is not None and t >= B.BANNER20[0]:
        return
    for t0, t1, ch in CHUNKS:
        if t0 <= t < t1:
            if ch[0] in BANNER_WORDS:
                return
            ups = [WD[i]['w'].upper() for i in ch]
            txt = ' '.join(ups)
            size = 112 if len(txt) <= 12 else (98 if len(txt) <= 17 else 84)
            gap = size * 0.42
            widths = [S.text_w(w, size) for w in ups]
            total = sum(widths) + gap * (len(ups) - 1)
            if total > W - 110:
                f = (W - 110) / total
                size *= f
                gap *= f
                widths = [w * f for w in widths]
                total = sum(widths) + gap * (len(ups) - 1)
            sc = 0.55 + 0.45 * back(seg(t, t0, t0 + 0.14))
            c.save()
            c.translate(W / 2, cap_y(t))
            c.scale(sc, sc)
            x = -total / 2
            cur = None
            for wi in ch:
                if WD[wi]['s'] - 0.03 <= t:
                    cur = wi
            if cur is not None and t >= max(WD[cur]['e'], WD[cur]['s'] + 0.18) + 0.05:
                cur = None
            for i, (w, wd) in enumerate(zip(ups, widths)):
                wi = ch[i]
                now = wi == cur
                done = t >= WD[wi]['s'] - 0.03
                hot = WD[wi]['w'] in KEY_WORDS
                col = ('#ff5d5d' if hot else '#ffd23f') if now else ('#ffffff' if done else '#d9d9e3')
                c.save()
                if now:
                    kmax = min(0.2 if hot else 0.12, 1.4 * gap / max(wd, 1.0))
                    k = 1.0 + kmax * back(seg(t, WD[wi]['s'] - 0.03, WD[wi]['s'] + 0.1))
                    c.translate(x + wd / 2, -size * 0.05)
                    c.scale(k, k)
                    c.translate(-(x + wd / 2), size * 0.05)
                S.text(c, w, x, size * 0.36, size, col, outline=size * 0.2, ocol='#141418', align='left')
                c.restore()
                x += wd + gap
            c.restore()
            return


def rule_no(t):
    n = 0
    for ts, k in RULE_STARTS:
        if t >= ts:
            n = k
    return n


def badge(c, t):
    n = rule_no(t)
    if n == 0 or t >= END_BADGE:
        return
    pop = 0.0
    for ts, k in RULE_STARTS:
        if ts <= t < ts + 0.3:
            pop = 1 - (t - ts) / 0.3
    x, y = 36, 214
    c.save()
    c.translate(x, y)
    c.scale(1 + 0.18 * pop, 1 + 0.18 * pop)
    S.rrect(c, 0, -52, 300, 82, 22, '#141418', 0)
    S.text(c, 'RULE', 22, 6, 40, '#ffd23f', outline=0, align='left')
    S.text(c, '%d/20' % n, 140, 8, 50, '#ffffff', outline=0, align='left')
    S.rrect(c, 0, 42, 300, 20, 10, '#3a3a46', 0)
    prev = n - 1
    for ts, k in RULE_STARTS:
        if k == n:
            prog = lerp(prev, n, eout(seg(t, ts, ts + 0.4))) / 20.0
    S.rrect(c, 0, 42, max(20, 300 * prog), 20, 10, '#ff2d55', 0)
    c.restore()


def banner(c, t):
    for t0, t1, n in BANNERS:
        if t0 <= t < t1:
            u = seg(t, t0, t0 + 0.18)
            sc = (2.2 - 1.2 * eout(u)) * (1 - seg(t, t1 - 0.15, t1))
            c.save()
            c.translate(W / 2, 400)
            c.rotate(-4)
            c.scale(sc, sc)
            S.rrect(c, -300, -82, 600, 158, 32, '#ff2d55', 12, '#141418')
            S.text(c, 'RULE #%d' % n, 0, 32, 104, '#ffffff', outline=0)
            c.restore()
            return True
    return False


def rapid_title(c, t):
    if not (CM.GAG0 <= t < CM.RAPID1):
        return
    k = int((t - CM.GAG0) // CM.GAG)
    t0 = CM.gag_t0(k)
    txt = CM.RAPID_TITLES[k]
    u = seg(t, t0, t0 + 0.16)
    sc = (1.8 - 0.8 * eout(u))
    c.save()
    c.translate(W / 2, 400)
    c.rotate(-3 if k % 2 else 3)
    c.scale(sc, sc)
    size = 84 if len(txt) <= 14 else 66
    w = S.text_w(txt, size) + 60
    S.rrect(c, -w / 2 - 70, -70, w + 140, 128, 30, '#141418', 0)
    S.rrect(c, -w / 2 - 64, -64, 128, 116, 26, '#ffd23f', 0)
    S.text(c, '#%d' % (8 + k), -w / 2, 22, 62, '#141418', outline=0)
    S.text(c, txt, 64, 26, size, '#ffffff', outline=0)
    c.restore()


def hook(c, t):
    if A.A1_END <= t < A.A2_END - 0.3:
        u = seg(t, A.A1_END + 0.15, A.A1_END + 0.35)
        c.save()
        c.translate(W / 2, 175)
        c.scale(back(u), back(u))
        S.text(c, '20 CAT RULES', 0, 20, 96, '#ffd23f', outline=16)
        c.restore()
        v = seg(t, A.A1_END + 0.6, A.A1_END + 0.8)
        if v > 0:
            c.save()
            c.translate(W / 2, 262)
            c.scale(back(v), back(v))
            S.rrect(c, -230, -40, 460, 66, 33, '#ff2d55', 0)
            S.text(c, 'WAIT FOR #20', 0, 10, 42, '#ffffff', outline=0)
            c.restore()


def boss_ui(c, t):
    t0, t1 = BOSS_UI
    if not (t0 <= t < t1):
        return
    u = seg(t, t0, t0 + 0.2)
    out = seg(t, t1 - 0.2, t1)
    y = 300 - 260 * (1 - eout(u)) - 260 * out
    hp_cat = 1.0 - seg(t, A.FLEE - 0.02, A.FLEE + 0.25)
    for side, name, hp, col in ((-1, 'CAT', hp_cat, '#5bd17a'), (1, 'VACUUM 9000', 1.0, '#ff2d55')):
        x0 = 40 if side < 0 else W / 2 + 20
        S.text(c, name, x0 if side < 0 else W - 40, y - 18, 40, '#ffffff', outline=8, align='left' if side < 0 else 'right')
        S.rrect(c, x0, y, W / 2 - 60, 34, 10, '#141418', 0)
        w = (W / 2 - 72) * hp
        if w > 2:
            S.rrect(c, x0 + 6 if side < 0 else x0 + 6 + (W / 2 - 72) * (1 - hp), y + 6, w, 22, 8, col, 0)
    S.text(c, 'VS', W / 2, y + 30, 46, '#ffd23f', outline=9)
    if A.FLEE <= t < t1:
        v = seg(t, A.FLEE + 0.2, A.FLEE + 0.4)
        c.save()
        c.translate(400, 930)
        c.rotate(-6)
        c.scale(back(v), back(v))
        S.text(c, 'K.O.', 0, 0, 150, '#ff2d55', outline=22)
        c.restore()


def label(c, txt, x, y, size, col, bg, rot, sc):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 0.8
    S.rrect(c, -w / 2, -size * 0.85, w, size * 1.35, size * 0.3, bg, size * 0.1, '#141418')
    S.text(c, txt, 0, size * 0.25, size, col, outline=0)
    c.restore()


def overlays(c, t):
    for t0, t1, kind, x, y, r, rot in STICKERS:
        if t0 <= t < t1:
            K.sticker(c, kind, x, y, r * back(seg(t, t0, t0 + 0.18)), rot + 6 * math.sin(t * 6))
    for t0, t1, txt, x, y, size, col, bg, rot in LABELS:
        if t0 <= t < t1:
            label(c, txt, x, y, size, col, bg, rot, back(seg(t, t0, t0 + 0.18)))


def draw(c, out_time):
    draw_scene(c, CM.scene_t(out_time))


def draw_scene(c, t):
    picture(c, t)
    for tc in FLASH_CUTS:
        if tc - 0.06 <= t < tc + 0.2:
            a = 1 - abs(t - tc) / (0.06 if t < tc else 0.2)
            c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 0.85 * clamp(a)))
    if t < CM.COLD:
        if t >= 1.0:
            rng = np.random.default_rng(int(t * 60))
            for _ in range(9):
                yy = rng.uniform(0, H)
                c.drawRect(skia.Rect.MakeXYWH(0, yy, W, rng.uniform(6, 26)), fill('#ffffff', 0.22))
            for k in range(2):
                S.shape(c, [(W - 210 + k * 60, 470), (W - 260 + k * 60, 500), (W - 210 + k * 60, 530)], '#ffffff', 0)
        else:
            c.drawRect(skia.Rect.MakeWH(W, H), fill('#000000', 0.12))
    vignette(c)
    hook(c, t)
    badge(c, t)
    boss_ui(c, t)
    banner(c, t)
    rapid_title(c, t)
    captions(c, t)
    overlays(c, t)
    if B is not None and hasattr(B, 'overlay'):
        B.overlay(c, t)


# ------------------------------------------------------------------------------------------------ outputs
def sheet(ts, path, cols=4, scale=0.25):
    w, h = int(W * scale), int(H * scale)
    rows = (len(ts) + cols - 1) // cols
    sf = skia.Surface(w * cols, h * rows)
    cs = sf.getCanvas()
    cs.clear(C('#333333'))
    big = skia.Surface(W, H)
    for k, t in enumerate(ts):
        bc = big.getCanvas()
        bc.save()
        draw(bc, t)
        bc.restore()
        img = big.makeImageSnapshot().resize(w, h)
        x, y = (k % cols) * w, (k // cols) * h
        cs.drawImage(img, x, y)
        S.text(cs, '%.2f' % t, x + 8, y + 34, 30, '#ff2d55', outline=5, align='left')
    sf.makeImageSnapshot().save(path, skia.kPNG)


def still(t, path):
    sf = skia.Surface(W, H)
    c = sf.getCanvas()
    draw(c, t)
    sf.makeImageSnapshot().save(path, skia.kJPEG, 92)


def video(k, n, out):
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    nfr = int(round(TOTAL * S.FPS))
    a, b = nfr * k // n, nfr * (k + 1) // n
    w = S.Writer(out, ff, crf=16)
    for i in range(a, b):
        w.frame(draw, i / S.FPS)
    w.close()


# ------------------------------------------------------------------------------------------------ sound
def events():
    ev = list(CM.EVENTS)
    for tc in WHIPS:
        ev.append((tc - 0.14, 'whip', -3))
    for t0, t1, n in BANNERS:
        ev.append((t0 + 0.02, 'slam', -6))
    for ts, k in RULE_STARTS:
        if k >= 8:
            ev.append((ts, 'pop', -6))
    for ti in IMPACTS:
        ev.append((ti, 'bass_hit', -8))
    for t0, t1, txt, f in A.FREEZES:
        ev += [(t0, 'scratch_rec', -1), (t0 + 0.04, 'pop', -8)]
    for T0, T1, src, rate, f, zz in A.REPLAYS:
        ev += [(T0, 'rewind', -4), (T0 + 0.15, 'slowmo', -6)]
    for t0, t1, kind, x, y, r, rot in STICKERS:
        ev.append((t0, 'pop', -12))
    for t0, t1, txt, x, y, size, col, bg, rot in LABELS:
        ev.append((t0, 'pop', -10))
    ev.append((BOSS_UI[0] + 0.05, 'whoosh', -10))
    ev.append((A.FLEE + 0.22, 'buzzer', -8))
    return sorted(ev)


def audio(out_path):
    SR = sfx3.SR
    n = int(TOTAL * SR)
    raw = sfx3.load_wav('/home/claude/stick/cat/vo/voice_final.wav').astype(np.float64)
    c0, c1 = int(CM.CUT0 * SR), int(CM.CUT1 * SR)
    fade = int(0.01 * SR)
    head = raw[:c0].copy()
    tail = raw[c1:].copy()
    head[-fade:] *= np.linspace(1, 0, fade)
    tail[:fade] *= np.linspace(0, 1, fade)
    vo = np.concatenate([head, tail])[:n]
    vo = np.pad(vo, (0, n - len(vo)))
    vr = np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2))
    fx = np.zeros(n)
    for t, name, g in events():
        to = CM.out_t(t)
        if to is None or to >= TOTAL:
            continue
        sfx3.place(fx, SX.S(name).astype(np.float64) * 10 ** (g / 20), to)

    def o(x):
        return CM.out_t(x)
    fx *= vr * 10 ** (-7.0 / 20) / 0.25
    boost = np.ones(n)
    boost[int(o(CM.RAPID0) * SR):int(o(CM.RAPID1) * SR)] = 10 ** (2.0 / 20)
    boost[int(o(CM.TAIL0) * SR):] = 10 ** (2.0 / 20)
    fx *= boost
    end0 = o(B.END0)
    secs = [(0.0, 'suspense'), (o(A.A1_END), 'comedy'), (o(A.R2_END), 'night'), (o(A.R3_END), 'suspense'),
            (o(A.R4_END), 'night'), (o(A.R5A_END), 'comedy'), (o(CM.RAPID0), 'festive'), (o(CM.RAPID1), 'warm'),
            (o(CM.TAIL0), 'dream'), (o(B.REVEAL), 'comedy')]
    m = sfx3.MU.compose(TOTAL + 0.5, mood='auto', seed=21, sections=secs, jingle_at=end0)[:n]
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    mr = np.sqrt(np.mean(m ** 2))
    hop = 480
    ve = np.sqrt(np.convolve(vo ** 2, np.ones(hop * 8) / (hop * 8), 'same'))
    duck = 1.0 - 0.45 * np.clip(ve / (vr * 0.5), 0, 1)
    gain = np.ones(n)
    gain[int(o(CM.RAPID0) * SR):int(o(CM.RAPID1) * SR)] = 10 ** (8.0 / 20)
    gain[int(o(CM.TAIL0) * SR):] = 10 ** (3.0 / 20)
    for t0, t1, txt, f in A.FREEZES:
        gain[int(o(t0) * SR):int(o(t1) * SR)] = 0.25
    gain[:int(CM.COLD * SR)] = 0.8
    duck = np.convolve(duck * gain, np.ones(hop * 6) / (hop * 6), 'same')
    m = m * (vr * 10 ** (-13.0 / 20) / mr) * duck[:, None]
    fo = int(0.6 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = m + (vo + fx)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.98)
    with wave.open(out_path, 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
    return TOTAL


if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        sheet([float(x) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    elif sys.argv[1] == 'still':
        still(float(sys.argv[2]), sys.argv[3])
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif sys.argv[1] == 'audio':
        print(audio(sys.argv[2]))
