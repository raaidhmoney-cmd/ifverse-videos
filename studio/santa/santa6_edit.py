"""I WOKE UP AS SANTA - the edit (same look as Ep 1): captions, whips, flashes, the rewind, the freeze-frame,
the instant replay, stickers, end card, and the sound mix.
python bill_edit.py sheet t1,t2,.. out.png [cols] | video K N out [scale] | audio out"""
import math
import re
import sys
import wave

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/billionaire')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/hero')
sys.path.insert(0, '/home/claude/stick/phone')
sys.path.insert(0, '/home/claude/stick/mom')
sys.path.insert(0, '/home/claude/stick/santa')
import numpy as np  # noqa: E402
import skia  # noqa: E402

import santa6_ep as B  # noqa: E402
import mom_sfx as SX  # noqa: E402
import kit as K  # noqa: E402
import sfx3  # noqa: E402
import stick as S  # noqa: E402
from stick import C, back, clamp, eout, fill, lerp, seg  # noqa: E402

WD, ws, we = B.WD, B.ws, B.we
TOTAL = B.TOTAL
W, H = S.W, S.H

KEY = set()
BANNERS = []                     # owner: no PROBLEM banners, the story flows
BANNER_WORDS = set()
WHIPS = [B.T_LETTERS, B.T_WORK, B.T_ASSEMBLY, B.REPLAY1 + 0.12, B.T_AWAKE]
FLASH_CUTS = [B.T_L1, B.T_L2, B.T_L3, B.FREEZE1 + 0.02]
REWIND = None
CAP_Y = 405
VOICE = '/home/claude/stick/santa/vo/voice_final.wav'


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
        bare_end = word.rstrip('"\'')
        end = bare_end[-1:] in ('.', ',', '!', '?', ':')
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
SPK = []
for _ln in open('/home/claude/stick/santa/script/santa_v6.txt'):
    _ln = _ln.strip()
    if _ln:
        _m = re.match(r'\[([a-z]+)(?::[a-z]+)?\]\s*(.*)', _ln)
        SPK += [_m.group(1) if _m else 'hero'] * len((_m.group(2) if _m else _ln).split())
SPK_COL = dict(boy='#8fe0ff', santa='#ffffff', bro='#ff9a4d', son='#ff9a4d', mom='#ff9fd2', sis='#d6b0ff', girl='#d6b0ff', dad='#8fe0ff')


def captions(c, t):
    if t < B.ws(8) - 0.1:          # the premise line: one big hook text instead of word captions
        return
    if B.REPLAY0 <= t < B.REPLAY1:
        return
    for t0, t1, ch in CHUNKS:
        if t0 <= t < t1:
            if ch[0] in BANNER_WORDS:
                return
            ups = [WD[i]['w'].upper().replace('"', '') for i in ch]
            txt = ' '.join(ups)
            size = 112 if len(txt) <= 12 else (96 if len(txt) <= 17 else 82)
            gap = size * 0.5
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
                sp = SPK[wi] if wi < len(SPK) else 'hero'
                if sp in SPK_COL:
                    col = SPK_COL[sp] if (now or done) else '#d9d9e3'
                c.save()
                if now:
                    k = 1.0 + 0.06 * back(seg(t, WD[wi]['s'] - 0.03, WD[wi]['s'] + 0.1))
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


# punch-zooms on the word that carries each line (fast in, slow out), like the Girl video's snap zooms
HITS = [i for i, w in enumerate(WD) if WD[i]['s'] < B.END0 - 0.3 and (w['w'][-1:] in '.!?' or (w['w'].strip('.,!?').isupper() and len(w['w'].strip('.,!?')) > 1))]   # 21 Dec: punch on each line's last (punch) word, per episode
HIT_T = [WD[i]['s'] for i in HITS]


def punch(t):
    k = 0.0
    for th in HIT_T:
        if th - 0.03 <= t < th + 0.45:
            u = t - (th - 0.03)
            k = max(k, (u / 0.06) if u < 0.06 else math.exp(-(u - 0.06) * 7.0))
    return 1.0 + 0.11 * k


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
                c.scale(1.02 * punch(t), 1.02 * punch(t))
                c.translate(-W / 2, -H / 2)
            fn(c, t)
            c.restore()
            return
    c.clear(C('#ffffff'))


_SURF = {}
OUT_K = 1.0        # output scale: 1.0 = 1080x1920, 4/3 = 1440x2560 (drawn natively, not upscaled)


def surf(key):
    k2 = (key, OUT_K)
    if k2 not in _SURF:
        _SURF[k2] = skia.Surface(int(round(W * OUT_K)), int(round(H * OUT_K)))
    return _SURF[k2]


def frame_img(fn, key):
    s = surf(key)
    cc = s.getCanvas()
    cc.save()
    cc.scale(OUT_K, OUT_K)
    fn(cc)
    cc.restore()
    return s.makeImageSnapshot()


def put(c, img, x, y, sampling=None, paint=None):
    """Draw a frame_img snapshot back in frame units, whatever the output scale."""
    c.save()
    c.translate(x, y)
    c.scale(1.0 / OUT_K, 1.0 / OUT_K)
    c.drawImage(img, 0, 0, sampling or skia.SamplingOptions(), paint)
    c.restore()


def channel(img, c, dx, ch):
    m = [0.0] * 20
    m[ch * 5 + ch] = 1.0
    m[18] = 1.0
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Matrix(m))
    p.setBlendMode(skia.BlendMode.kPlus)
    put(c, img, dx, 0, None, p)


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
FREEZE_FOCUS = B.FREEZE_FOCUS  # his giant morning face with the red X
FREEZE_ZOOM = 1.3


def replay(c, t):
    """Instant replay of the drop, like the Girl video's replay: slow motion, washed colours."""
    tau = t - B.REPLAY0
    ts = min(B.REP_T1 - 0.001, B.REP_T0 + max(0.0, tau - 0.2) * B.REP_RATE)
    B.IN_REPLAY[0] = True
    img = frame_img(lambda cc: scene(cc, ts), 'rep')
    B.IN_REPLAY[0] = False
    c.clear(C('#000000'))
    c.save()
    z = 1.12 + 0.05 * seg(tau, 0, B.REPLAY1 - B.REPLAY0)
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2 + 40)
    put(c, img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.35))
    c.restore()
    for y in range(0, H, 8):
        c.drawRect(skia.Rect.MakeXYWH(0, y, W, 3), fill('#000000', 0.12))
    if tau < 0.2:
        c.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 0.6 * (1 - tau / 0.2)))
    vignette(c)
    if (int(tau * 3) % 2) == 0:
        c.drawCircle(90, 330, 20, fill('#ff2d2d'))
    S.text(c, 'REPLAY', 125, 352, 64, '#ffffff', outline=10, align='left')
    S.text(c, '0.5x', W - 80, 352, 50, '#ffffff', outline=9, align='right')
    B.replay_overlay(c, ts)


def picture(c, t):
    """The scene with whips and impacts (no overlays)."""
    if B.REPLAY0 <= t < B.REPLAY1:
        replay(c, t)
        return
    if B.FREEZE0 <= t < B.FREEZE1:
        key = ('frz', OUT_K)
        if key not in _FROZEN:
            _FROZEN[key] = frame_img(lambda cc: scene(cc, B.FREEZE0 - 0.02), 'frz').makeNonTextureImage()
        img = _FROZEN[key]
        tau = t - B.FREEZE0
        z = lerp(1.0, FREEZE_ZOOM, eout(seg(tau, 0.0, 0.16)))
        fx, fy = FREEZE_FOCUS
        zz = FREEZE_ZOOM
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
        put(c, img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.55, 1.0))
        c.restore()
        vignette(c)
        K.sticker(c, 'skull', W / 2 + 270, H / 2 - 360, 110 * seg(tau, 0.08, 0.26, back), 14)
        B.label(c, B.FREEZE_LABEL, W / 2, 1560, 96, '#ffffff', '#ff2d55', -4, seg(tau, 0.05, 0.2, back))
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
        put(c, a, -W * u, 0, None, blur)
        put(c, b, W * (1 - u), 0, None, blur)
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
    if t >= B.END0 and getattr(B, 'END_LIVE', False):
        picture(c, t)
        B.end_card(c, t)
        captions(c, t)
        return
    if t >= B.END0:
        img = frame_img(lambda cc: scene(cc, B.END0 - 0.001), 'endbg')
        tau = t - B.END0
        bl = skia.Paint()
        bl.setImageFilter(skia.ImageFilters.Blur(1 + 13 * seg(tau, 0, 0.3), 1 + 13 * seg(tau, 0, 0.3)))
        c.save()
        zz = 1.0 + 0.05 * tau
        c.translate(W / 2, H / 2)
        c.scale(zz, zz)
        c.rotate(1.2 * math.sin(tau * 2.0))
        c.translate(-W / 2, -H / 2)
        put(c, img, 0, 0, None, bl)
        c.restore()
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
    if not (B.FREEZE0 <= t < B.FREEZE1) and not (B.REPLAY0 <= t < B.REPLAY1):
        vignette(c)
    for t0, t1, kind, x, y, r, rot in B.STICKERS:
        if t0 <= t < t1:
            K.sticker(c, kind, x, y, r * seg(t, t0, t0 + 0.2, back), rot)
    if REWIND and REWIND[0] <= t < REWIND[1]:
        u = seg(t, REWIND[0], REWIND[1])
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
    out += [(B.REPLAY0, 'rewind', -2), (B.REPLAY0 + 0.22, 'slowmo', -4)]
    out.append((B.END0, 'whoosh_up', -8))
    return sorted(out)


def audio(out_path):
    """Girl-video mix (music -13 dB under the voice, effects -7 dB, music out in the freeze), plus the OVERHIGH
    polish: a cleaner voice chain, and effects that dip ~4 dB while a word is spoken so nothing covers a word."""
    import audio_polish as AP
    SR = sfx3.SR
    n = int(TOTAL * SR)
    src = AP.polish_voice(VOICE, VOICE.replace('voice_final', 'voice_polished'))
    vo = sfx3.load_wav(src)[:n].astype(np.float64)
    vo = np.pad(vo, (0, n - len(vo)))
    fx = np.zeros(n)
    for t, name, g in events():
        if t < TOTAL:
            sfx3.place(fx, SX.S(name).astype(np.float64) * 10 ** (g / 20), t)
    secs = [(0.0, 'comedy'), (B.T_AWAKE, 'suspense'), (B.FREEZE1, 'bright')]
    m = sfx3.MU.compose(TOTAL + 0.5, mood='auto', seed=11, sections=secs, jingle_at=B.END0)[:n]
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    act, vr = AP.speech_activity(vo, SR)
    fx = fx * (vr * 10 ** (-7.0 / 20) / 0.25) * (1.0 - 0.37 * act)
    mr = np.sqrt(np.mean(m ** 2))
    duck = 1.0 - 0.5 * act
    duck[int(B.FREEZE0 * SR):int(B.FREEZE1 * SR)] = 0.0
    k = int(0.03 * SR)
    duck = np.convolve(duck, np.ones(k) / k, 'same')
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


def video(k, n, out, scale=1.0):
    """Frames k/n of the episode, drawn natively at scale x 1080x1920, near-lossless (the final encode is later)."""
    global OUT_K
    import subprocess
    import imageio_ffmpeg
    OUT_K = scale
    ww, hh = int(round(W * scale)), int(round(H * scale))
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    nfr = int(round(TOTAL * S.FPS))
    a, b = nfr * k // n, nfr * (k + 1) // n
    p = subprocess.Popen([ff, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (ww, hh),
                          '-r', str(S.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10',
                          '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    sf = skia.Surface(ww, hh)
    for i in range(a, b):
        c = sf.getCanvas()
        c.save()
        c.scale(scale, scale)
        draw(c, i / S.FPS)
        c.restore()
        p.stdin.write(sf.makeImageSnapshot().toarray().tobytes())
    p.stdin.close()
    p.wait()


if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        sheet([float(x) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5]) if len(sys.argv) > 5 else 1.0)
    elif sys.argv[1] == 'audio':
        print(audio(sys.argv[2]))
