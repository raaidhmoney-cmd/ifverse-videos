"""IF I WERE A BOY - the edit (same look as Ep 1): captions, PROBLEM banners, whips, flashes, the freeze-frame,
stickers, end card, and the sound mix.   python boy_edit.py sheet t1,t2,.. out.png [cols] | video K N out | audio out"""
import math
import sys
import wave

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import boy_ep as B  # noqa: E402
import boy_sfx as SX  # noqa: E402
import kit as K  # noqa: E402
import sfx3  # noqa: E402
import stick as S  # noqa: E402
from stick import C, back, clamp, eout, fill, lerp, seg  # noqa: E402

WD, ws, we = B.WD, B.ws, B.we
TOTAL = B.TOTAL
W, H = S.W, S.H

KEY = {'boy.', 'BOY.', 'phone', 'two.', 'everything.', 'hours.', 'Thirty', 'fifty-nine', 'REAL', 'disappeared.',
       'Gone.', 'chicken.', 'lunch.', 'four', 'two.', 'nap.', 'duck.', 'ten', 'ONE', 'Same', 'dish', 'easy?',
       'different.', 'ME', 'pockets,', 'screamed.', 'next!'}
BANNERS = [(ws(39) - 0.05, we(42) + 0.35, '#1'), (ws(65) - 0.05, we(68) + 0.35, '#2'),
           (ws(103) - 0.05, we(106) + 0.35, '#3'), (ws(132) - 0.05, we(135) + 0.35, '#4'),
           (ws(154) - 0.05, we(157) + 0.35, '#5')]
BANNER_WORDS = {39, 40, 65, 66, 103, 104, 132, 133, 154, 155}
WHIPS = [B.R1, B.P3_START, B.P4_START, B.P5_START, B.PAYOFF0, B.KEEP0, B.BRO0]
FLASH_CUTS = [B.C1, B.NIGHT0]
CAP_Y = 405


# ------------------------------------------------------------------------------------------------ captions
def chunks():
    out, cur = [], []
    for i, w in enumerate(WD):
        word = w['w']
        bare = word.strip('.,!?:')
        caps = bare.isupper() and len(bare) > 1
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


def captions(c, t):
    for t0, t1, ch in CHUNKS:
        if t0 <= t < t1:
            if ch[0] in BANNER_WORDS:
                return
            ups = [WD[i]['w'].upper() for i in ch]
            txt = ' '.join(ups)
            size = 112 if len(txt) <= 12 else (96 if len(txt) <= 17 else 82)
            gap = size * 0.3
            widths = [S.text_w(w, size) for w in ups]
            total = sum(widths) + gap * (len(ups) - 1)
            if total > W - 90:
                f = (W - 90) / total
                size *= f
                gap *= f
                widths = [w * f for w in widths]
                total = sum(widths) + gap * (len(ups) - 1)
            u = seg(t, t0, t0 + 0.14)
            sc = 0.55 + 0.45 * back(u)
            c.save()
            c.translate(W / 2, CAP_Y)
            c.scale(sc, sc)
            x = -total / 2
            for i, (w, wd) in enumerate(zip(ups, widths)):
                wi = ch[i]
                now = WD[wi]['s'] - 0.03 <= t < max(WD[wi]['e'], WD[wi]['s'] + 0.18)
                done = t >= WD[wi]['s'] - 0.03
                col = '#ffd23f' if now else ('#ffffff' if done else '#d9d9e3')
                c.save()
                if now:
                    k = 1.0 + 0.12 * back(seg(t, WD[wi]['s'] - 0.03, WD[wi]['s'] + 0.1))
                    c.translate(x + wd / 2, -size * 0.05)
                    c.scale(k, k)
                    c.translate(-(x + wd / 2), size * 0.05)
                S.text(c, w, x, size * 0.36, size, col, outline=size * 0.2, ocol='#141418', align='left')
                c.restore()
                x += wd + gap
            c.restore()
            return


def banner(c, t):
    for t0, t1, num in BANNERS:
        if t0 <= t < t1:
            u = seg(t, t0, t0 + 0.18)
            sc = 2.2 - 1.2 * eout(u)
            out = seg(t, t1 - 0.15, t1)
            c.save()
            c.translate(W / 2, 250)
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
        _VIG.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), H * 0.72,
                                                      [C('#000000', 0.0), C('#000000', 0.0), C('#000000', 0.3)],
                                                      [0.0, 0.62, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), _VIG)


def scene(c, t, drift=True):
    for t0, t1, fn in B.SHOTS:
        if t0 <= t < t1:
            c.clear(C('#ffffff'))
            c.save()
            if drift:
                dx = 6 * math.sin(t * 1.3) + 3 * math.sin(t * 2.7 + 1)
                dy = 5 * math.sin(t * 1.1 + 2) + 2 * math.sin(t * 3.1)
                c.translate(W / 2 + dx, H / 2 + dy)
                c.rotate(0.35 * math.sin(t * 0.9))
                c.scale(1.02, 1.02)
                c.translate(-W / 2, -H / 2)
            fn(c, t)
            c.restore()
            return
    c.clear(C('#ffffff'))


_SURF = {}


def surf(key):
    if key not in _SURF:
        _SURF[key] = skia.Surface(W, H)
    return _SURF[key]


def frame_img(fn, key):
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


def desat_paint(amount=0.45, warm=0.0):
    a = amount
    r, g, b = 0.299, 0.587, 0.114
    m = [lerp(1, r, a), lerp(0, g, a), lerp(0, b, a), 0, warm * 0.06,
         lerp(0, r, a), lerp(1, g, a), lerp(0, b, a), 0, warm * 0.03,
         lerp(0, r, a), lerp(0, g, a), lerp(1, b, a), 0, 0,
         0, 0, 0, 1, 0]
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    return p


_FROZEN = {}
FREEZE_FOCUS = (540, 900)


def picture(c, t):
    """The scene with whips and impacts (no overlays)."""
    if B.FREEZE0 <= t < B.FREEZE1:
        key = 'frz'
        if key not in _FROZEN:
            _FROZEN[key] = frame_img(lambda cc: scene(cc, B.FREEZE0 - 0.02), 'frz').makeNonTextureImage()
        img = _FROZEN[key]
        tau = t - B.FREEZE0
        z = lerp(1.0, 1.6, eout(seg(tau, 0.0, 0.16)))
        fx, fy = FREEZE_FOCUS
        zz = 1.6
        fx = clamp(fx, W / 2 / zz, W - W / 2 / zz)
        fy = clamp(fy, H / 2 / zz, H - H / 2 / zz)
        f = (z - 1.0) / (zz - 1.0)
        fx, fy = lerp(W / 2, fx, f), lerp(H / 2, fy, f)
        sx = 14 * math.exp(-tau * 14) * math.sin(tau * 90)
        c.clear(C('#000000'))
        c.save()
        c.translate(W / 2 + sx, H / 2)
        c.scale(z, z)
        c.translate(-fx, -fy)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.55, 1.0))
        c.restore()
        vignette(c)
        K.sticker(c, 'scream', W / 2 + 270, H / 2 - 360, 110 * seg(tau, 0.08, 0.26, back), 14)
        return
    whip = None
    for tc in WHIPS:
        if tc - 0.12 <= t < tc + 0.12:
            whip = tc
    if whip is not None:
        u = S.io(seg(t, whip - 0.12, whip + 0.12))
        a = frame_img(lambda cc: scene(cc, min(t, whip - 1 / 30.0)), 'a')
        b = frame_img(lambda cc: scene(cc, max(t, whip + 0.0001)), 'b')
        c.clear(C('#ffffff'))
        blur = skia.Paint()
        blur.setImageFilter(skia.ImageFilters.Blur(60 * math.sin(u * math.pi) + 0.1, 0))
        c.drawImage(a, -W * u, 0, skia.SamplingOptions(), blur)
        c.drawImage(b, W * (1 - u), 0, skia.SamplingOptions(), blur)
        return
    hit = None
    for ti in B.IMPACTS:
        if ti <= t < ti + 0.12:
            hit = (t - ti) / 0.12
    if hit is None:
        scene(c, t)
    else:
        img = frame_img(lambda cc: scene(cc, t), 'hit')
        rgb_split(c, img, 22 * (1 - hit))


def draw(c, t):
    if t >= B.END0:
        img = frame_img(lambda cc: scene(cc, B.END0 - 0.001), 'endbg')
        tau = t - B.END0
        bl = skia.Paint()
        bl.setImageFilter(skia.ImageFilters.Blur(1 + 13 * seg(tau, 0, 0.3), 1 + 13 * seg(tau, 0, 0.3)))
        c.drawImage(img, 0, 0, skia.SamplingOptions(), bl)
        B.end_card(c, t)
        captions(c, t)
        return
    picture(c, t)
    for tc in FLASH_CUTS:
        if tc - 0.08 <= t < tc + 0.25:
            a = 1 - abs(t - tc) / (0.08 if t < tc else 0.25)
            c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', clamp(a)))
    for ti in B.IMPACTS:
        if ti <= t < ti + 0.1:
            c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 0.4 * (1 - (t - ti) / 0.1)))
    if not (B.FREEZE0 <= t < B.FREEZE1):
        vignette(c)
    for t0, t1, kind, x, y, r, rot in B.STICKERS:
        if t0 <= t < t1:
            K.sticker(c, kind, x, y, r * seg(t, t0, t0 + 0.2, back), rot)
    if B.C1 - 0.45 <= t < B.C1:
        u = seg(t, B.C1 - 0.45, B.C1)
        for y in range(0, H, 8):
            c.drawRect(skia.Rect.MakeXYWH(0, y, W, 3), fill('#000000', 0.12 * u))
        S.text(c, '<< REWIND', W / 2, 1650, 70, '#ffffff', outline=12, alpha=u)
    banner(c, t)
    captions(c, t)


# ------------------------------------------------------------------------------------------------- audio
def events():
    out = list(B.EVENTS)
    for tc in WHIPS:
        out.append((tc - 0.14, 'whip', -2))
    for t0, t1, num in BANNERS:
        out.append((t0 + 0.02, 'slam', -5))
    for tc in FLASH_CUTS:
        out.append((tc - 0.1, 'whoosh_up', -8))
    out += [(B.FREEZE0, 'scratch_rec', -1), (B.FREEZE0 + 0.02, 'bass_hit', -6), (B.FREEZE0 + 0.1, 'pop', -8)]
    out.append((B.END0, 'whoosh_up', -8))
    return sorted(out)


def audio(out_path):
    SR = sfx3.SR
    n = int(TOTAL * SR)
    vo = sfx3.load_wav('/home/claude/stick/boy/vo/voice_final.wav')[:n].astype(np.float64)
    vo = np.pad(vo, (0, n - len(vo)))
    vr = np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2))
    fx = np.zeros(n)
    for t, name, g in events():
        if t < TOTAL:
            sfx3.place(fx, SX.S(name).astype(np.float64) * 10 ** (g / 20), t)
    fx *= vr * 10 ** (-7.0 / 20) / 0.25
    secs = [(0.0, 'suspense'), (B.C1, 'comedy'), (B.NIGHT0, 'dream'), (B.KEEP0, 'comedy')]
    m = sfx3.MU.compose(TOTAL + 0.5, mood='auto', seed=12, sections=secs, jingle_at=B.END0)[:n]
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    mr = np.sqrt(np.mean(m ** 2))
    hop = 480
    ve = np.sqrt(np.convolve(vo ** 2, np.ones(hop * 8) / (hop * 8), 'same'))
    duck = 1.0 - 0.45 * np.clip(ve / (vr * 0.5), 0, 1)
    gate = np.ones(n)
    gate[int(B.FREEZE0 * SR):int(B.FREEZE1 * SR)] = 0.15
    duck = np.convolve(duck * gate, np.ones(hop * 4) / (hop * 4), 'same')
    m = m * (vr * 10 ** (-13.0 / 20) / mr) * duck[:, None]
    fo = int(0.8 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = m + (vo + fx)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.98)
    with wave.open(out_path, 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
    return TOTAL


def sheet(ts, path, cols=4, scale=0.25):
    w, h = int(W * scale), int(H * scale)
    rows = (len(ts) + cols - 1) // cols
    sf = skia.Surface(w * cols, h * rows)
    cs = sf.getCanvas()
    cs.clear(C('#333333'))
    big = skia.Surface(W, H)
    for k, Tt in enumerate(ts):
        bc = big.getCanvas()
        bc.save()
        draw(bc, Tt)
        bc.restore()
        img = big.makeImageSnapshot().resize(w, h)
        x, y = (k % cols) * w, (k // cols) * h
        cs.drawImage(img, x, y)
        S.text(cs, '%.2f' % Tt, x + 8, y + 34, 30, '#ff2d55', outline=5, align='left')
    sf.makeImageSnapshot().save(path, skia.kPNG)


def video(k, n, out):
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    nfr = int(round(TOTAL * S.FPS))
    a, b = nfr * k // n, nfr * (k + 1) // n
    w = S.Writer(out, ff, crf=16)
    for i in range(a, b):
        w.frame(draw, i / S.FPS)
    w.close()


if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        sheet([float(x) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif sys.argv[1] == 'audio':
        print(audio(sys.argv[2]))
