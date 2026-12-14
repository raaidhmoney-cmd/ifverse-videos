"""The edit: the scene timeline played with speed ramps, freeze-frames, an instant replay, the 'NOT AGAIN' ending and
the end card. Maps every final-video time to what is drawn and builds the final audio to match."""
import math
import wave

import numpy as np
import skia

import ep
import ep2
import kit as K
import render
import sfx3
import stick as S
from stick import C, INK, back, clamp, elastic, eout, fill, io, lerp, seg, stroke

REPLAY = (29.05, 30.45, 0.45)
SEGS = [
    dict(kind='scene', t0=0.00, t1=4.92, rate=1.0),
    dict(kind='scene', t0=4.92, t1=5.24, rate=0.33),
    dict(kind='scene', t0=5.24, t1=30.62, rate=1.0),
    dict(kind='replay', dur=(REPLAY[1] - REPLAY[0]) / REPLAY[2] + 0.2),
    dict(kind='scene', t0=30.62, t1=53.86, rate=1.0),
    dict(kind='freeze', t=53.86, dur=0.95, focus=(250, 965), sticker='scream'),
    dict(kind='scene', t0=53.86, t1=65.78, rate=1.0),
    dict(kind='freeze', t=65.78, dur=0.8, focus=(965, 1215), sticker='skull'),
    dict(kind='scene', t0=65.78, t1=70.55, rate=1.0),
    dict(kind='loop', dur=3.8),
    dict(kind='end', dur=2.2),
]
T = 0.0
for sg in SEGS:
    sg['T0'] = T
    if sg['kind'] == 'scene':
        sg['dur'] = (sg['t1'] - sg['t0']) / sg['rate']
    T += sg['dur']
    sg['T1'] = T
TOTAL = T


def find(Tt):
    for sg in SEGS:
        if sg['T0'] <= Tt < sg['T1']:
            return sg
    return SEGS[-1]


def scene_time(Tt):
    sg = find(Tt)
    if sg['kind'] == 'scene':
        return sg['t0'] + (Tt - sg['T0']) * sg['rate']
    return None


# ------------------------------------------------------------------------------------------------ helpers
_S = {}


def surf(key):
    if key not in _S:
        _S[key] = skia.Surface(S.W, S.H)
    return _S[key]


def frame_image(fn, key):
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


def label(c, txt, x, y, size, col='#ffffff', bg='#141418', rot=-3.0, sc=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(sc, sc)
    w = S.text_w(txt, size) + size * 0.8
    S.rrect(c, -w / 2, -size * 0.85, w, size * 1.35, size * 0.3, bg, size * 0.1, '#141418')
    S.text(c, txt, 0, size * 0.25, size, col, outline=0)
    c.restore()


# --------------------------------------------------------------------------------------------- loop ending
LOOP_X = 440


def loop_clip(c, tau):
    """He is a dude again... for three seconds."""
    cam = S.Cam([(0, dict(zoom=0.97, cx=560, cy=1255)), (1.55, dict(zoom=1.05, cx=500, cy=1300)),
                 (1.7, dict(zoom=1.75, cx=430, cy=1330), 'eout'), (2.08, dict(zoom=1.78, cx=432, cy=1330)),
                 (2.3, dict(zoom=1.1, cx=640, cy=1320), 'io'), (3.8, dict(zoom=1.12, cx=640, cy=1320))],
                [(0.5, 10, 0.3), (1.65, 26, 0.9), (2.75, 14, 0.3)])
    c.save()
    cam.apply(c, tau)
    ep2.living_set(c, plant=False)
    # mom, still on the floor (and fainting again)
    pm = ep2.mom_pose(0, expr='dead', pivot='feet', rot=88, ground=None)
    j0 = ep.joints_of(dict(pm, rot=0, pivot='hip', y=0))
    pm['y'] = 1600 - max(j0['ftl'][1], j0['ftr'][1]) - 6
    if 2.15 <= tau < 2.75:
        pm.update(expr='shock', head=-35 * seg(tau, 2.15, 2.3, back))
    elif tau >= 2.75:
        k = tau - 2.75
        pm['y'] -= 10 * abs(math.sin(k * 16)) * math.exp(-k * 8)
    ep.shadow(c, ep2.MOMX + 200, 1600, 240)
    jm = S.figure(c, pm, tau + 60)
    if 2.2 <= tau < 2.75:
        S.icon(c, '!', jm['head'][0], jm['head'][1] - 110, 0.8, tau)
    if tau >= 2.8:
        S.stars_ring(c, jm['head'][0], jm['head'][1] - 70, 55, tau, 3, 14)
    # the boy
    if tau < 0.62:
        pb = ep.P(x=LOOP_X, y=0, s=0.86, ground=None, pivot='feet', rot=-88, expr='dead', back=True,
                  al1=-17, al2=-9, ar1=92, ar2=92, **ep.BOY_PJ)
        j0 = ep.joints_of(dict(pb, rot=0, pivot='hip', y=0))
        pb['y'] = 1610 - max(j0['ftl'][1], j0['ftr'][1]) - 6
        jb = S.figure(c, pb, tau)
        hx, hy = jb['handr']
        c.drawLine(hx, hy, hx, hy - 190, stroke('#8d5e3b', 9))
        w = math.sin(tau * 14) * 16
        S.shape(c, [(hx, hy - 190), (hx + 110, hy - 160 + w), (hx, hy - 125)], '#ffffff', 5)
        S.hands_on_top(c, pb, jb, 'r')
        if tau >= 0.05:
            for k in range(7):
                a = tau * 8 + k * 0.9
                S.sparkle(c, 330 + math.cos(a) * 180, 1530 + math.sin(a) * 70, 15 + 6 * math.sin(tau * 20 + k),
                          '#ffe36b')
    else:
        pg = ep.P(x=LOOP_X - 110, y=1588, s=0.9, ground=None, expr='blank', ll1=-82, ll2=-96, lr1=82, lr2=96,
                  **ep.HERO_PJ)
        j0 = ep.joints_of(pg)
        hx, hy = j0['head']
        R = 58 * 0.9
        if tau < 1.35:
            u = seg(tau, 0.8, 1.05, io)
            pg.update(hr=(hx + R * (1.2 + 0.6 * u), hy + R * (0.6 - 0.2 * u)), hr_w=u, look=(0.9 * u, 0.2),
                      expr='blank' if tau < 1.1 else 'confused')
            pg['_strand'] = u > 0.5
        else:
            k = tau - 1.35
            pop = elastic(seg(tau, 1.35, 1.75))
            pg.update(expr='scream' if tau >= 1.55 else 'shock', eye_pop=pop, jaw=40 * seg(tau, 1.55, 1.7),
                      wild=seg(tau, 1.55, 1.65), al1=-150 + 12 * math.sin(k * 40), al2=-170,
                      ar1=150 - 12 * math.sin(k * 40), ar2=170)
        ep.shadow(c, LOOP_X - 110, 1600, 150)
        jg = S.figure(c, pg, tau)
        if pg.get('_strand'):
            ep.hand_strand(c, jg['head'], jg['handr'], R)
            S.hands_on_top(c, pg, jg, 'r')
    ep.poof(c, 330, 1500, 250, seg(tau, 0.45, 0.95))
    c.restore()
    render.vignette(c)
    if tau >= 1.68:
        u = seg(tau, 1.68, 1.86, back)
        c.save()
        c.translate(S.W / 2, 520)
        c.rotate(-5 + 2 * math.sin(tau * 30) * (tau < 2.2))
        c.scale(lerp(2.4, 1.0, u), lerp(2.4, 1.0, u))
        S.text(c, 'NOT AGAIN!!', 0, 40, 150, '#ffd23f', outline=26)
        c.restore()
        K.sticker(c, 'scream', 880, 330, 90 * seg(tau, 1.9, 2.05, back), 12)


# ----------------------------------------------------------------------------------------------- drawing
_FROZEN = {}


def draw(c, Tt):
    sg = find(Tt)
    k = sg['kind']
    if k == 'scene':
        t = sg['t0'] + (Tt - sg['T0']) * sg['rate']
        hit = None
        for ti in render.IMPACTS:
            if ti <= t < ti + 0.12:
                hit = (t - ti) / 0.12
        if hit is None:
            render.draw(c, t)
        else:
            img = frame_image(lambda cc: render.draw(cc, t), 'hit')
            rgb_split(c, img, 22 * (1 - hit))
        return
    if k == 'freeze':
        key = sg['t']
        if key not in _FROZEN:
            def f(cc):
                render.scene(cc, sg['t'])
            _FROZEN[key] = frame_image(f, 'frz%.2f' % key).makeNonTextureImage()
        img = _FROZEN[key]
        tau = Tt - sg['T0']
        z = lerp(1.0, 1.75, eout(seg(tau, 0.0, 0.16)))
        fx, fy = sg['focus']
        zz = 1.75
        fx = clamp(fx, S.W / 2 / zz, S.W - S.W / 2 / zz)
        fy = clamp(fy, S.H / 2 / zz, S.H - S.H / 2 / zz)
        f = (z - 1.0) / (zz - 1.0)
        fx, fy = lerp(S.W / 2, fx, f), lerp(S.H / 2, fy, f)
        sx = 14 * math.exp(-tau * 14) * math.sin(tau * 90)
        c.clear(C('#000000'))
        c.save()
        c.translate(S.W / 2 + sx, S.H / 2)
        c.scale(z, z)
        c.translate(-fx, -fy)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), desat_paint(0.55, 1.0))
        c.restore()
        render.vignette(c)
        render.vignette(c)
        K.sticker(c, sg['sticker'], S.W / 2 + 250, S.H / 2 - 330, 110 * seg(tau, 0.08, 0.26, back), 14)
        return
    if k == 'replay':
        tau = Tt - sg['T0']
        t0, t1, rate = REPLAY
        t = min(t1 - 0.001, t0 + max(0.0, tau - 0.2) * rate)
        img = frame_image(lambda cc: render.scene(cc, t), 'rep')
        c.clear(C('#000000'))
        c.save()
        z = 1.12 + 0.05 * seg(tau, 0, sg['dur'])
        c.translate(S.W / 2, S.H / 2)
        c.scale(z, z)
        c.translate(-S.W / 2, -S.H / 2 + 40)
        p = desat_paint(0.35)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p)
        c.restore()
        for y in range(0, S.H, 8):
            c.drawRect(skia.Rect.MakeXYWH(0, y, S.W, 3), fill('#000000', 0.12))
        if tau < 0.2:
            c.drawRect(skia.Rect.MakeWH(S.W, S.H), fill('#ffffff', 0.6 * (1 - tau / 0.2)))
        render.vignette(c)
        blink = (int(tau * 3) % 2) == 0
        if blink:
            c.drawCircle(90, 330, 20, fill('#ff2d2d'))
        S.text(c, 'REPLAY', 125, 352, 64, '#ffffff', outline=10, align='left')
        S.text(c, '0.5x', S.W - 80, 352, 50, '#ffffff', outline=9, align='right')
        land = (ep2.LAND - t0) / rate + 0.2
        if tau >= land:
            K.sticker(c, 'skull', S.W / 2 + 260, 640, 120 * seg(tau, land, land + 0.2, back), -10)
            label(c, 'NAILED IT', S.W / 2, 1560, 80, '#ffffff', '#ff2d55', -4, seg(tau, land + 0.1, land + 0.3, back))
        return
    if k == 'loop':
        tau = Tt - sg['T0']
        c.clear(C('#ffffff'))
        loop_clip(c, tau)
        return
    if k == 'end':
        tau = Tt - sg['T0']
        img = frame_image(lambda cc: loop_clip(cc, SEGS[-2]['dur'] - 0.001), 'endbg')
        bl = skia.Paint()
        bl.setImageFilter(skia.ImageFilters.Blur(1 + 13 * seg(tau, 0, 0.3), 1 + 13 * seg(tau, 0, 0.3)))
        c.drawImage(img, 0, 0, skia.SamplingOptions(), bl)
        c.drawRect(skia.Rect.MakeWH(S.W, S.H), fill('#000000', 0.25 * seg(tau, 0, 0.3)))
        ep.end_card(c, ep.TOTAL - 2.05 + tau)
        return


# ------------------------------------------------------------------------------------------------- audio
def events():
    out = []
    base = []
    for t, name, g in ep.EVENTS:
        base.append((t, name, g))
    for tc in render.WHIPS:
        base.append((tc - 0.14, 'whip', -2))
    for t0, t1, num in render.BANNERS:
        base.append((t0 + 0.02, 'slam', -5))
    for tc in render.FLASH_CUTS:
        base.append((tc - 0.1, 'whoosh_up', -8))
    for sg in SEGS:
        if sg['kind'] == 'scene':
            for t, name, g in base:
                if sg['t0'] <= t < sg['t1']:
                    out.append((sg['T0'] + (t - sg['t0']) / sg['rate'], name, g))
            if sg['rate'] < 1:
                out.append((sg['T0'], 'slowmo', -6))
        elif sg['kind'] == 'freeze':
            out += [(sg['T0'], 'scratch_rec', -1), (sg['T0'] + 0.02, 'bass_hit', -6), (sg['T0'] + 0.1, 'pop', -8)]
        elif sg['kind'] == 'replay':
            t0, t1, rate = REPLAY
            land = sg['T0'] + 0.2 + (ep2.LAND - t0) / rate
            out += [(sg['T0'], 'rewind', -2), (sg['T0'] + 0.22, 'slowmo', -4),
                    (sg['T0'] + 0.2 + (ep2.JUMP0 - t0) / rate, 'whoosh_up', -6), (land, 'crash', -2),
                    (land + 0.02, 'sting', -4), (land + 0.25, 'pop', -6)]
        elif sg['kind'] == 'loop':
            T0 = sg['T0']
            out += [(T0 + 0.05, 'sparkle', -6), (T0 + 0.45, 'poof', -2), (T0 + 1.1, 'gasp_ding', -6),
                    (T0 + 1.55, 'scream', -1), (T0 + 1.68, 'slam', -3), (T0 + 2.2, 'boing', -10),
                    (T0 + 2.75, 'thud', -3)]
    return sorted(out)


def audio(out_path):
    SR = sfx3.SR
    n = int(TOTAL * SR)
    vs = sfx3.load_wav('/home/claude/stick/vo/voice_final.wav')
    vo = np.zeros(n, np.float32)
    for sg in SEGS:
        if sg['kind'] == 'scene' and sg['rate'] == 1.0:
            a, b = int(sg['t0'] * SR), int(sg['t1'] * SR)
            piece = vs[a:b]
            i = int(sg['T0'] * SR)
            m = min(len(piece), n - i)
            vo[i:i + m] += piece[:m]
    vr = np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2))
    sfx = np.zeros(n)
    for t, name, g in events():
        sfx3.place(sfx, sfx3.S_(name).astype(np.float64) * 10 ** (g / 20), t)
    sfx *= vr * 10 ** (-7.0 / 20) / 0.25
    end0 = SEGS[-1]['T0']
    m = sfx3.MU.compose(TOTAL + 0.5, mood='auto', seed=11,
                        sections=[(0.0, 'comedy'), (55.0, 'suspense'), (60.6, 'comedy')], jingle_at=end0)[:n]
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    mr = np.sqrt(np.mean(m ** 2))
    hop = 480
    ve = np.sqrt(np.convolve(vo.astype(np.float64) ** 2, np.ones(hop * 8) / (hop * 8), 'same'))
    duck = 1.0 - 0.45 * np.clip(ve / (vr * 0.5), 0, 1)
    gate = np.ones(n)
    for sg in SEGS:
        if sg['kind'] == 'freeze':
            a, b = int(sg['T0'] * SR), int(sg['T1'] * SR)
            gate[a:b] = 0.0
    duck = duck * gate
    duck = np.convolve(duck, np.ones(hop * 4) / (hop * 4), 'same')
    m = m * (vr * 10 ** (-13.0 / 20) / mr) * duck[:, None]
    fo = int(0.8 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = m + (vo + sfx)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.98)
    with wave.open(out_path, 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
    return TOTAL


def sheet(ts, path, cols=4, scale=0.25):
    w, h = int(S.W * scale), int(S.H * scale)
    rows = (len(ts) + cols - 1) // cols
    sf = skia.Surface(w * cols, h * rows)
    cs = sf.getCanvas()
    cs.clear(C('#333333'))
    big = skia.Surface(S.W, S.H)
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
    import sys
    if sys.argv[1] == 'sheet':
        sheet([float(x) for x in sys.argv[2].split(',')], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif sys.argv[1] == 'total':
        print('%.2f' % TOTAL)
        for sg in SEGS:
            print(sg['kind'], '%.2f-%.2f' % (sg['T0'], sg['T1']))
