"""Life for the stick figures (21 Dec, owner: "more animation"): breathing, head bob, idle arm sway, and talking
(jaw from the voice's loudness + a hand gesture while that character speaks). Also light and colour helpers."""
import math
import re
import wave

import numpy as np
import skia

import stick as S
from stick import fill


class Voice:
    """Loudness envelope of the final voice track and who speaks each word (from the tagged script)."""

    def __init__(self, wav, words, tagged):
        w = wave.open(wav)
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
        if w.getnchannels() > 1:
            a = a.reshape(-1, w.getnchannels()).mean(1)
        hop = sr // 100
        n = len(a) // hop
        r = np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, axis=1))
        self.env = np.clip(r / (np.percentile(r, 95) + 1e-6), 0, 1.2)
        self.words = words
        spk = []
        for line in open(tagged):
            line = line.strip()
            if not line:
                continue
            m = re.match(r'\[([a-z]+)(?::[a-z]+)?\]\s*(.*)', line)
            who, txt = (m.group(1), m.group(2)) if m else ('narrator', line)
            spk += [who] * len(txt.split())
        self.spk = spk

    def level(self, t):
        i = int(t * 100)
        return float(self.env[i]) if 0 <= i < len(self.env) else 0.0

    def speaker(self, t):
        for i, w in enumerate(self.words):
            if w['s'] - 0.05 <= t <= w['e'] + 0.05:
                return self.spk[i] if i < len(self.spk) else None
        return None

    def talking(self, who, t):
        return self.speaker(t) == who


def alive(t, seed=0.0, amt=1.0, kw=None):
    """Idle life: breathing torso, a slow head bob and small arm sway. Merged under explicit pose values."""
    out = dict(torso=1.6 * amt * math.sin(t * 1.4 + seed), head=3.5 * amt * math.sin(t * 1.9 + seed * 2))
    for k, base, a, f in (('al1', -17, 5, 1.4), ('ar1', 17, -5, 1.4), ('al2', -9, 6, 1.1), ('ar2', 9, -6, 1.1)):
        out[k] = base + a * amt * math.sin(t * f + seed)
    if kw:
        out.update(kw)
    return out


def talk(t, level, seed=0.0, side='r', big=1.0):
    """Jaw follows the voice; the free hand gestures on the beat."""
    g = math.sin(t * 6.0 + seed)
    d = dict(jaw=min(1.0, 0.15 + 1.1 * level))
    if side == 'r':
        d.update(ar1=40 * big + 25 * big * g, ar2=70 * big + 30 * big * g)
    else:
        d.update(al1=-40 * big - 25 * big * g, al2=-70 * big - 30 * big * g)
    return d


def sunbeams(c, x, y, t, n=5, length=1600, col='#fff6c8', a=0.16, spread=30):
    for i in range(n):
        ang = math.radians(90 + (i - (n - 1) / 2) * spread / max(1, n - 1) * 2 + 3 * math.sin(t * 0.5 + i))
        w = 90 + 40 * i % 3
        dx, dy = math.cos(ang), math.sin(ang)
        px, py = -dy * w, dx * w
        path = skia.Path()
        path.moveTo(x, y)
        path.lineTo(x + dx * length + px, y + dy * length + py)
        path.lineTo(x + dx * length - px, y + dy * length - py)
        path.close()
        c.drawPath(path, fill(col, a * (0.7 + 0.3 * math.sin(t * 1.3 + i))))


def glow(c, x, y, r, col, a=0.5):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((x, y), r, [S.C(col, a), S.C(col, 0.0)]))
    c.drawCircle(x, y, r, p)


def grade(c, col, a=0.12, mode=skia.BlendMode.kSoftLight):
    p = fill(col, a)
    p.setBlendMode(mode)
    c.drawRect(skia.Rect.MakeLTRB(-3000, -3000, 4000, 5000), p)


def dust(c, t, x0=-300, x1=1400, y0=200, y1=1600, n=26, seed=3, col='#fff3c0'):
    rs = np.random.RandomState(seed)
    xs, ys, sp = rs.rand(n), rs.rand(n), rs.rand(n)
    for i in range(n):
        x = x0 + (x1 - x0) * ((xs[i] + 0.01 * t * (0.5 + sp[i])) % 1.0)
        y = y0 + (y1 - y0) * ((ys[i] + 0.02 * math.sin(t * 0.7 + i)) % 1.0)
        c.drawCircle(x, y, 3 + 3 * sp[i], fill(col, 0.35 + 0.3 * math.sin(t * 2 + i)))


def fg_blur(c, fn, sigma=14):
    """Draw a foreground object blurred (depth)."""
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(sigma, sigma))
    c.saveLayer(None, p)
    fn(c)
    c.restore()


def squash(c, x, y, u, amt=0.25):
    """Squash-and-stretch around a ground point for an impact at u in 0..1 (call before drawing, restore after)."""
    k = amt * math.sin(math.pi * min(1.0, u)) * (1 - u)
    c.save()
    c.translate(x, y)
    c.scale(1 + k, 1 - k)
    c.translate(-x, -y)


def moustache(c, j, s=1.0, facing=0.0, col='#3b2a20'):
    hx, hy = j['head']
    R = 58 * s
    x = hx + facing * 0.3 * R
    y = hy + 0.38 * R
    for d in (-1, 1):
        S.shape(c, [(x, y - 4 * s), (x + d * 0.42 * R, y + 2 * s), (x + d * 0.36 * R, y + 0.16 * R),
                    (x, y + 0.08 * R)], col, 3 * s, smooth_k=0.3)


def glasses(c, j, s=1.0, facing=0.0):
    hx, hy = j['head']
    R = 58 * s
    x = hx + facing * 0.28 * R
    for d in (-1, 1):
        c.drawCircle(x + d * 0.33 * R, hy + 0.02 * R, 0.25 * R, S.stroke(S.INK, 5 * s))
    S.line(c, x - 0.08 * R, hy, x + 0.08 * R, hy, 4 * s)
