"""Sounds for IF I WERE A BILLIONAIRE (all synthesised here), on top of the Baby / Old Man / Boy / Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
import baby_sfx  # noqa: E402
from sfx3 import SR, bell, bp, env, n_, noise, norm, place, tt  # noqa: E402


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'ka_ching':
        # cash register: a drawer clunk and two bright bells
        out = np.zeros(n_(1.1))
        m = n_(0.08)
        place(out, bp(noise(m, 601), 150, 2500) * np.exp(-np.arange(m) / SR / 0.02), 0)
        place(out, bell(2093, 0.9, decay=0.35) * 0.8 + bell(2637, 0.9, decay=0.3) * 0.5, 0.07)
        place(out, bell(3136, 0.6, decay=0.25) * 0.35, 0.12)
        return norm(out, 0.8)
    if name == 'money_flutter':
        d = 1.6
        t = tt(d)
        x = bp(noise(len(t), 602), 1500, 7000)
        x *= 0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 13 * t + np.sin(2 * np.pi * 3 * t)))
        return norm(x * env(len(t), 0.1, 0.5), 0.35)
    if name == 'dishes':
        out = np.zeros(n_(1.4))
        rng = np.random.default_rng(603)
        for k in range(14):
            f = rng.uniform(1800, 4200)
            place(out, bell(f, 0.25, decay=0.05) * rng.uniform(0.3, 0.8), rng.uniform(0, 1.2))
        return norm(out, 0.5)
    if name == 'scrub':
        d = 1.6
        t = tt(d)
        x = bp(noise(len(t), 604), 1200, 6000) * (0.3 + 0.7 * np.abs(np.sin(2 * np.pi * 5.5 * t)) ** 2)
        return norm(x * env(len(t), 0.05, 0.3), 0.4)
    if name == 'phone_clack':
        out = np.zeros(n_(0.5))
        for k, (at, g) in enumerate(((0.0, 1.0), (0.12, 0.45), (0.2, 0.2))):
            m = n_(0.05)
            place(out, bp(noise(m, 605 + k), 600, 7000) * np.exp(-np.arange(m) / SR / 0.008) * g, at)
            place(out, bell(1400 + 300 * k, 0.12, decay=0.03) * 0.3 * g, at)
        return norm(out, 0.85)
    if name == 'ringtone':
        out = np.zeros(n_(1.5))
        notes = [1319, 1568, 1976, 1568, 1319, 1568, 1976, 2349]
        for k, f in enumerate(notes):
            t = tt(0.14)
            tone = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.09)
            place(out, tone * 0.6, k * 0.16)
        return norm(out, 0.55)
    if name == 'buzz':
        d = 0.9
        t = tt(d)
        x = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.5 + 0.5 * np.sin(2 * np.pi * 300 * t)
        gate = ((t % 0.45) < 0.32).astype(float)
        return norm(bp(x, 100, 900) * gate * env(len(t), 0.01, 0.05), 0.4)
    if name == 'crowd_cheer':
        # many voices: excited "heyyy" (formant-filtered saws) plus noise
        d = 1.6
        t = tt(d)
        out = np.zeros(len(t))
        rng = np.random.default_rng(607)
        for k in range(9):
            f0 = rng.uniform(180, 330)
            f = f0 * (1 + 0.15 * np.sin(2 * np.pi * rng.uniform(0.6, 1.4) * t + k))
            saw = 2 * ((np.cumsum(f) / SR + rng.random()) % 1.0) - 1
            v = 0.6 * bp(saw, 500, 900) + 0.5 * bp(saw, 1500, 2300)
            out += v * env(len(t), rng.uniform(0.05, 0.25), 0.4) * rng.uniform(0.5, 1.0)
        out += 0.3 * bp(noise(len(t), 608), 800, 5000) * env(len(t), 0.1, 0.4)
        return norm(out, 0.5)
    if name == 'heli':
        d = 2.6
        t = tt(d)
        chop = np.abs(np.sin(np.pi * 11 * t)) ** 8
        x = bp(noise(len(t), 609), 60, 900) * (0.25 + 0.75 * chop)
        x += 0.3 * np.sin(2 * np.pi * 55 * t) * chop
        x += 0.15 * bp(noise(len(t), 610), 2000, 6000)
        return norm(x * env(len(t), 0.4, 0.6), 0.6)
    if name == 'rimshot':
        out = np.zeros(n_(1.3))
        for k, at in enumerate((0.0, 0.16)):
            m = n_(0.12)
            sn = bp(noise(m, 611 + k), 700, 6000) * np.exp(-np.arange(m) / SR / 0.03)
            tom = np.sin(2 * np.pi * 180 * np.arange(m) / SR) * np.exp(-np.arange(m) / SR / 0.05)
            place(out, (sn * 0.7 + tom * 0.5) * (0.8 if k == 0 else 0.9), at)
        cy = bp(noise(n_(1.0), 613), 5000, 12000) * np.exp(-np.arange(n_(1.0)) / SR / 0.35)
        place(out, cy * 0.6, 0.32)
        return norm(out, 0.8)
    return baby_sfx.S(name)


if __name__ == '__main__':
    import wave
    names = sys.argv[1:] or ['ka_ching', 'money_flutter', 'dishes', 'scrub', 'phone_clack', 'ringtone', 'buzz',
                             'crowd_cheer', 'heli', 'rimshot', 'crickets', 'creak', 'wobble', 'stamp', 'whistle_down',
                             'thud_soft', 'bass_hit', 'whoosh_up', 'ting', 'aww', 'tick', 'slowmo', 'rewind']
    out = np.zeros(1)
    for nm in names:
        x = np.asarray(S(nm), np.float64)
        out = np.concatenate([out, x, np.zeros(n_(0.3))])
        print(nm, round(len(x) / SR, 2), 's')
    with wave.open('/tmp/bill_sfx_test.wav', 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
