"""Sounds for IF I WERE A BABY (all synthesised here), on top of the Old Man / Boy / Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
import old_sfx  # noqa: E402
import sfx2  # noqa: E402
from sfx3 import SR, bell, bp, env, n_, noise, norm, place, tt  # noqa: E402


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'airplane':
        # a grown-up's mouth airplane: "nyeeeoooww" with a wobble
        d = 1.15
        t = tt(d)
        f = 330 + 260 * np.sin(np.pi * np.clip(t / d, 0, 1)) + 25 * np.sin(2 * np.pi * 7 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
        x = bp(x, 200, 2600) + 0.12 * bp(noise(len(t), 301), 800, 4000)
        return norm(x * env(len(t), 0.06, 0.25) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.2 * t)), 0.6)
    if name == 'baby_burp':
        d = 0.32
        t = tt(d)
        f = 210 * (1 - 0.25 * t / d) * (1 + 0.06 * np.sin(2 * np.pi * 37 * t))
        saw = 2 * ((np.cumsum(f) / SR) % 1.0) - 1
        x = bp(saw, 120, 1800) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 19 * t)))
        x += 0.15 * bp(noise(len(t), 302), 300, 2500)
        return norm(x * env(len(t), 0.01, 0.1), 0.75)
    if name == 'applause':
        d = 1.9
        out = np.zeros(n_(d))
        rng = np.random.default_rng(303)
        for k in range(150):
            at = rng.uniform(0, d - 0.06)
            dens = np.sin(np.pi * min(1.0, at / d * 1.15)) ** 0.6
            if rng.random() > dens:
                continue
            m = n_(0.035)
            clap = bp(noise(m, 400 + k), 700, 5500) * np.exp(-np.arange(m) / SR / 0.007)
            place(out, clap * rng.uniform(0.35, 1.0), at)
        return norm(out * env(len(out), 0.05, 0.4), 0.7)
    if name == 'party_pop':
        out = np.zeros(n_(0.9))
        m = n_(0.06)
        place(out, bp(noise(m, 304), 400, 6000) * np.exp(-np.arange(m) / SR / 0.012), 0)
        cr = bp(noise(n_(0.7), 305), 2500, 9000) * np.exp(-np.arange(n_(0.7)) / SR / 0.25) * 0.35
        cr *= 0.6 + 0.4 * np.sin(2 * np.pi * 31 * np.arange(len(cr)) / SR) ** 2
        place(out, cr, 0.03)
        return norm(out, 0.8)
    if name == 'splash':
        d = 0.7
        out = np.zeros(n_(d))
        t = tt(0.5)
        place(out, bp(noise(len(t), 306), 300, 6000) * np.exp(-t / 0.11), 0)
        rng = np.random.default_rng(307)
        for k in range(7):
            dt = tt(0.05)
            f0 = rng.uniform(700, 1500)
            place(out, np.sin(2 * np.pi * np.cumsum(f0 + 900 * dt / 0.05) / SR) * np.exp(-dt / 0.015) * 0.4,
                  0.08 + rng.uniform(0, 0.45))
        return norm(out, 0.8)
    if name == 'shutter':
        out = np.zeros(n_(0.16))
        for k, at in enumerate((0.0, 0.055)):
            m = n_(0.025)
            place(out, bp(noise(m, 308 + k), 1500, 8000) * np.exp(-np.arange(m) / SR / 0.004), at)
        return norm(out, 0.75)
    if name == 'drumroll':
        out = np.zeros(n_(1.7))
        place(out, np.asarray(sfx2.drumroll(1.45), np.float64), 0)
        return norm(out, 0.7)
    if name == 'cute_chime':
        out = np.zeros(n_(1.2))
        for k, f in enumerate((1047, 1319, 1568, 2093, 2637)):
            place(out, bell(f, 0.7, decay=0.2) * (0.8 - 0.08 * k), k * 0.055)
        sp = np.asarray(old_sfx.S('sparkle'), np.float64) * 0.35
        place(out, sp, 0.25)
        return norm(out, 0.7)
    if name == 'tweet':
        out = np.zeros(n_(1.0))
        for k in range(4):
            d = 0.09
            t = tt(d)
            f = 2600 + 1100 * (t / d) + 300 * np.sin(2 * np.pi * 40 * t)
            place(out, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2, k * 0.2 + (0.05 if k % 2 else 0))
        return norm(out, 0.45)
    if name == 'aunties_aww':
        # a soft group "awww": a few voices on the vowel 'aw', falling in pitch
        d = 1.0
        t = tt(d)
        out = np.zeros(len(t))
        for k, f0 in enumerate((262, 294, 330, 392)):
            f = f0 * (1.06 - 0.16 * t / d) * (1 + 0.012 * np.sin(2 * np.pi * (5 + k) * t))
            saw = 2 * ((np.cumsum(f) / SR + k * 0.25) % 1.0) - 1
            v = 0.6 * bp(saw, 550, 900) + 0.45 * bp(saw, 950, 1300) + 0.15 * bp(saw, 2300, 2800)
            out += v * env(len(t), 0.08 + 0.03 * k, 0.3)
        return norm(out, 0.5)
    return old_sfx.S(name)


if __name__ == '__main__':
    import wave
    names = sys.argv[1:] or ['airplane', 'baby_burp', 'applause', 'party_pop', 'splash', 'shutter', 'drumroll',
                             'cute_chime', 'tweet', 'aunties_aww']
    out = np.zeros(1)
    for nm in names:
        x = np.asarray(S(nm), np.float64)
        out = np.concatenate([out, x, np.zeros(n_(0.35))])
        print(nm, round(len(x) / SR, 2), 's peak', round(float(np.abs(x).max()), 2))
    with wave.open('/tmp/baby_sfx_test.wav', 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
