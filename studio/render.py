"""Frame composer: shots + captions + transitions. python render.py stills t1,t2,...  |  python render.py video K N"""
import json
import math
import os
import subprocess
import sys

import skia

import stick as S
from stick import C, INK, back, clamp, eout, fill, seg, stroke

sys.path.insert(0, '/home/claude/stick')
import ep  # noqa: E402
import ep2  # noqa: E402,F401  (registers the later shots)

WD = ep.WD
KEY = {'SO.', 'MUCH.', 'HAIR.', 'BACKFLIP.', 'FAKE.', 'DRAWINGS', 'COUCH?!', 'EVERY', 'dandelion.', 'stilts...',
       'caveman.', 'fainted.', 'respect.', 'dude', 'dream!', 'purse', 'heels.', 'jeans.', 'hair.', 'girl', 'man.',
       'back.', 'door.', 'ten.', 'recommend.'}


def chunks():
    out = []
    cur = []
    for i, w in enumerate(WD):
        word = w['w']
        caps = word.strip('.,!?:') .isupper() and len(word.strip('.,!?:')) > 1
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
        t1 = WD[ch[-1]]['e'] + 0.35
        if k + 1 < len(out):
            t1 = min(t1, WD[out[k + 1][0]]['s'] - 0.04)
        res.append((t0, max(t1, t0 + 0.25), ch))
    return res


CHUNKS = chunks()
CAP_Y = 405


def captions(c, t):
    for t0, t1, ch in CHUNKS:
        if t0 <= t < t1:
            if ch[0] in BANNER_WORDS:
                return
            words = [WD[i]['w'] for i in ch]
            ups = [w.upper() for w in words]
            txt = ' '.join(ups)
            hot = any(w in KEY for w in words)
            size = 112 if len(txt) <= 12 else (96 if len(txt) <= 17 else 82)
            gap = size * 0.3
            widths = [S.text_w(w, size) for w in ups]
            total = sum(widths) + gap * (len(ups) - 1)
            if total > S.W - 90:
                f = (S.W - 90) / total
                size *= f
                gap *= f
                widths = [w * f for w in widths]
                total = sum(widths) + gap * (len(ups) - 1)
            u = seg(t, t0, t0 + 0.14)
            sc = 0.55 + 0.45 * back(u)
            c.save()
            c.translate(S.W / 2, CAP_Y)
            c.scale(sc, sc)
            x = -total / 2
            for i, (w, wd) in enumerate(zip(ups, widths)):
                wi = ch[i]
                now = WD[wi]['s'] - 0.03 <= t < max(WD[wi]['e'], WD[wi]['s'] + 0.18)
                done = t >= WD[wi]['s'] - 0.03
                col = '#ffd23f' if now else ('#ffffff' if done else '#d9d9e3')
                c.save()
                if now:
                    k = 1.0 + 0.12 * S.back(seg(t, WD[wi]['s'] - 0.03, WD[wi]['s'] + 0.1))
                    c.translate(x + wd / 2, -size * 0.05)
                    c.scale(k, k)
                    c.translate(-(x + wd / 2), size * 0.05)
                S.text(c, w, x, size * 0.36, size, col, outline=size * 0.2, ocol='#141418', align='left')
                c.restore()
                x += wd + gap
            c.restore()
            return


BANNERS = [(ep.ws(17) - 0.05, ep.we(20) + 0.35, '#1'), (ep.ws(44) - 0.05, ep.we(46) + 0.35, '#2'),
           (ep.ws(77) - 0.05, ep.we(80) + 0.35, '#3'), (ep.ws(102) - 0.05, ep.we(105) + 0.35, '#4')]
BANNER_WORDS = {17, 18, 44, 45, 77, 78, 102, 103}
WHIPS = [15.40, 18.20, 33.95, 45.10, 61.50]
FLASH_CUTS = [58.40]
IMPACTS = [5.13, 17.46, 23.05, 30.32, 44.46, 53.3, 65.21]


def banner(c, t):
    for t0, t1, num in BANNERS:
        if t0 <= t < t1:
            u = seg(t, t0, t0 + 0.18)
            sc = 2.2 - 1.2 * S.eout(u)
            out = seg(t, t1 - 0.15, t1)
            c.save()
            c.translate(S.W / 2, 250)
            c.rotate(-4)
            c.scale(sc * (1 - out), sc * (1 - out))
            S.rrect(c, -330, -78, 660, 150, 30, '#ff2d55', 12, '#141418')
            S.text(c, 'PROBLEM ' + num, 0, 30, 92, '#ffffff', outline=0)
            c.restore()
            return True
    return False


_VIG = None


def vignette(c):
    global _VIG
    if _VIG is None:
        _VIG = skia.Paint(AntiAlias=True)
        _VIG.setShader(skia.GradientShader.MakeRadial(skia.Point(S.W / 2, S.H / 2), S.H * 0.72,
                                                      [C('#000000', 0.0), C('#000000', 0.0), C('#000000', 0.3)],
                                                      [0.0, 0.62, 1.0]))
    c.drawRect(skia.Rect.MakeWH(S.W, S.H), _VIG)


def scene(c, t, drift=True):
    for t0, t1, fn in ep.SHOTS:
        if t0 <= t < t1:
            c.clear(C('#ffffff'))
            c.save()
            if drift:
                dx = 6 * math.sin(t * 1.3) + 3 * math.sin(t * 2.7 + 1)
                dy = 5 * math.sin(t * 1.1 + 2) + 2 * math.sin(t * 3.1)
                c.translate(S.W / 2 + dx, S.H / 2 + dy)
                c.rotate(0.35 * math.sin(t * 0.9))
                c.scale(1.02, 1.02)
                c.translate(-S.W / 2, -S.H / 2)
            fn(c, t)
            c.restore()
            return
    c.clear(C('#ffffff'))


_SURF = {}


def frame_img(t, key):
    if key not in _SURF:
        _SURF[key] = skia.Surface(S.W, S.H)
    s = _SURF[key]
    cc = s.getCanvas()
    cc.save()
    scene(cc, t)
    cc.restore()
    return s.makeImageSnapshot()


def draw(c, t):
    whip = None
    for tc in WHIPS:
        if tc - 0.12 <= t < tc + 0.12:
            whip = tc
    if whip is None:
        scene(c, t)
    else:
        u = S.io(seg(t, whip - 0.12, whip + 0.12))
        a = frame_img(whip - 0.12 + 0.0001 if t < whip else whip - 1 / 30.0, 'a') if t < whip else None
        b = frame_img(whip + 0.0001 if t < whip else t, 'b')
        a = frame_img(min(t, whip - 1 / 30.0), 'a')
        c.clear(C('#ffffff'))
        blur = skia.Paint()
        blur.setImageFilter(skia.ImageFilters.Blur(60 * math.sin(u * math.pi) + 0.1, 0))
        c.drawImage(a, -S.W * u, 0, skia.SamplingOptions(), blur)
        c.drawImage(b, S.W * (1 - u), 0, skia.SamplingOptions(), blur)
    for tc in FLASH_CUTS:
        if tc - 0.08 <= t < tc + 0.25:
            a = 1 - abs(t - tc) / (0.08 if t < tc else 0.25)
            c.drawRect(skia.Rect.MakeWH(S.W, S.H), fill('#ffffff', clamp(a)))
    for ti in IMPACTS:
        if ti <= t < ti + 0.1:
            c.drawRect(skia.Rect.MakeWH(S.W, S.H), fill('#ffffff', 0.45 * (1 - (t - ti) / 0.1)))
    vignette(c)
    has_banner = banner(c, t)
    captions(c, t)
    if t >= ep.TOTAL - 2.05:
        ep.end_card(c, t)


def stills(ts, scale=0.5, prefix='qa/f'):
    for t in ts:
        S.still(draw, t, '/home/claude/stick/%s_%05.2f.png' % (prefix, t), scale)


def sheet(ts, path, cols=4, scale=0.25):
    """Contact sheet of several times."""
    w, h = int(S.W * scale), int(S.H * scale)
    rows = (len(ts) + cols - 1) // cols
    surf = skia.Surface(w * cols, h * rows + 0)
    cs = surf.getCanvas()
    cs.clear(C('#333333'))
    big = skia.Surface(S.W, S.H)
    for k, t in enumerate(ts):
        bc = big.getCanvas()
        bc.save()
        draw(bc, t)
        bc.restore()
        img = big.makeImageSnapshot().resize(w, h)
        x, y = (k % cols) * w, (k // cols) * h
        cs.drawImage(img, x, y)
        S.text(cs, '%.2f' % t, x + 8, y + 34, 30, '#ff2d55', outline=5, align='left')
    surf.makeImageSnapshot().save(path, skia.kPNG)


def video(k, n, out):
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    nfr = int(round(ep.TOTAL * S.FPS))
    a, b = nfr * k // n, nfr * (k + 1) // n
    w = S.Writer(out, ff, crf=16)
    for i in range(a, b):
        w.frame(draw, i / S.FPS)
    w.close()


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        stills([float(x) for x in sys.argv[2].split(',')], float(sys.argv[3]) if len(sys.argv) > 3 else 0.5)
    elif sys.argv[1] == 'sheet':
        ts = [float(x) for x in sys.argv[2].split(',')]
        sheet(ts, sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
