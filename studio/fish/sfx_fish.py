"""Fish-episode sound effects (synthesised), on top of the cat and Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
import sfx3  # noqa: E402
import sfx_cat  # noqa: E402
from sfx3 import SR, bell, bp, env, n_, noise, norm, place, sweep, tt  # noqa: E402


def _bubble(f0, f1, d=0.07):
    m = n_(d)
    tm = np.arange(m) / SR
    f = f0 + (f1 - f0) * tm / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm / (d * 0.45))


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'bubbles':
        out = np.zeros(n_(0.9))
        rng = np.random.default_rng(1)
        for k in range(14):
            f0 = rng.uniform(250, 600)
            place(out, _bubble(f0, f0 * rng.uniform(2.0, 3.2), rng.uniform(0.04, 0.09)) * rng.uniform(0.4, 1.0),
                  rng.uniform(0, 0.8))
        return norm(out, 0.7)
    if name == 'whale':
        d = 1.6
        t = tt(d)
        f = 140 + 60 * np.sin(np.pi * t / d)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return norm(bp(x, 80, 900) * env(len(t), 0.3, 0.5), 0.5)
    if name == 'zap':
        d = 0.7
        t = tt(d)
        saw = 2 * ((t * 120) % 1.0) - 1
        x = saw * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 37 * t)))
        x += 0.6 * bp(noise(len(t), 61), 2000, 8000) * (np.sin(2 * np.pi * 17 * t) > 0)
        return norm(bp(x, 80, 9000) * env(len(t), 0.01, 0.15), 0.9)
    if name == 'cough':
        out = np.zeros(n_(0.6))
        for k in range(2):
            m = n_(0.16)
            place(out, bp(noise(m, 62 + k), 300, 2500) * np.exp(-np.arange(m) / SR / 0.05), k * 0.22)
        return norm(out, 0.6)
    if name == 'plop':
        return norm(_bubble(300, 900, 0.12) * 1.0, 0.7)
    if name == 'reel':
        out = np.zeros(n_(0.8))
        for k in range(18):
            m = n_(0.015)
            place(out, bp(noise(m, 63 + k), 2000, 7000) * np.exp(-np.arange(m) / SR / 0.003), k * 0.04)
        return norm(out, 0.7)
    if name == 'puff':
        d = 0.35
        x = sweep(200, 900, d, 'sine') * 0.6 + 0.4 * bp(noise(n_(d), 64), 500, 3000)
        return norm(x * env(n_(d), 0.02, 0.1), 0.8)
    if name == 'giggle':
        out = np.zeros(n_(0.9))
        for k in range(6):
            place(out, sfx_cat.meow_synth(0.09, 900 + k * 40, 1200, 950, 0.9, 0.6) * 0.8, k * 0.13)
        return norm(out, 0.6)
    if name == 'net':
        out = np.zeros(n_(0.8))
        place(out, sfx_cat.S('creak').astype(np.float64) * 0.6, 0.1)
        place(out, sfx3.S_('swish').astype(np.float64) * 0.8, 0.0)
        return norm(out, 0.8)
    if name == 'current':
        d = 4.5
        t = tt(d)
        x = bp(noise(len(t), 65), 200, 2500) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.8 * t))
        return norm(x * env(len(t), 0.5, 0.8), 0.5)
    if name == 'pinch':
        out = np.zeros(n_(0.5))
        m = n_(0.03)
        place(out, bp(noise(m, 66), 1500, 7000) * np.exp(-np.arange(m) / SR / 0.006), 0)
        place(out, sweep(1400, 2200, 0.25, 'sine', vib=0.05, vf=20) * 0.6, 0.03)
        return norm(out, 0.9)
    if name == 'shark_theme':
        d = 3.0
        t = tt(d)
        drone = np.sin(2 * np.pi * 41.2 * t) + 0.5 * np.sin(2 * np.pi * 61.7 * t + 0.4)
        pulse = (np.sin(2 * np.pi * 2.2 * t) > 0.6).astype(float) * np.exp(-((t * 2.2) % 1.0) * 6)
        thump = np.sin(2 * np.pi * 55 * t) * pulse
        swell = bp(noise(len(t), 67), 300, 2000) * (t / d) ** 2 * 0.3
        return norm((drone * 0.5 + thump + swell) * env(len(t), 0.4, 0.4), 0.85)
    if name == 'chomp_air':
        m = n_(0.12)
        x = bp(noise(m, 68), 400, 3500) * np.exp(-np.arange(m) / SR / 0.02)
        return norm(x, 0.8)
    if name == 'chomp':
        out = np.zeros(n_(0.5))
        place(out, sfx3.S_('bass_hit').astype(np.float64) * 0.6, 0)
        for k in range(3):
            m = n_(0.06)
            place(out, bp(noise(m, 69 + k), 600, 4000) * np.exp(-np.arange(m) / SR / 0.015), 0.02 + k * 0.06)
        return norm(out, 0.95)
    if name == 'kick':
        return sfx3.S_('kick')
    if name == 'caw':
        out = np.zeros(n_(0.7))
        for k in range(2):
            d = 0.25
            tm = np.arange(n_(d)) / SR
            f = 700 - 250 * tm / d
            x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tm / 0.12)
            place(out, bp(x, 500, 4000), k * 0.3)
        return norm(out, 0.7)
    if name == 'disco':
        out = np.zeros(n_(2.6))
        notes = (261.6, 329.6, 392.0, 523.3, 392.0, 329.6, 261.6, 196.0)
        for k in range(16):
            f = notes[k % len(notes)]
            place(out, sweep(f, f, 0.12, 'saw') * np.exp(-np.arange(n_(0.12)) / SR / 0.05) * 0.4, k * 0.16)
            if k % 2 == 0:
                place(out, sfx3.S_('kick').astype(np.float64) * 0.5, k * 0.16)
        return norm(out, 0.7)
    if name == 'ink':
        # wet squirt: a falling filtered noise burst with a low "fwump"
        d = 0.55
        m = n_(d)
        tm = np.arange(m) / SR
        x = bp(noise(m, 81), 300, 2600) * np.exp(-tm / 0.16)
        f = 160 - 90 * tm / d
        x += 0.8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm / 0.12)
        return norm(x, 0.85)
    if name == 'stomach':
        # low wobbling growl of an empty stomach
        d = 0.9
        t = tt(d)
        f = 70 + 25 * np.sin(2 * np.pi * 5 * t) + 30 * t
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
        return norm(bp(x, 60, 700) * env(len(t), 0.08, 0.25), 0.7)
    if name == 'yawn':
        # rising then falling hum, breathy
        d = 1.0
        t = tt(d)
        f = 180 + 140 * np.sin(np.pi * np.clip(t / d * 1.3, 0, 1)) - 60 * t
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        x = x * 0.7 + 0.3 * bp(noise(len(t), 83), 400, 3000)
        return norm(bp(x, 120, 3000) * env(len(t), 0.25, 0.35), 0.55)
    return sfx_cat.S(name)


def ambience(d, seed=5):
    """Underwater bed: low rumble plus a slow trickle of bubbles."""
    n = int(d * SR)
    t = np.arange(n) / SR
    x = bp(noise(n, seed), 40, 400) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * t))
    rng = np.random.default_rng(seed)
    for k in range(int(d * 1.5)):
        at = rng.uniform(0, d - 0.2)
        f0 = rng.uniform(300, 700)
        place(x, _bubble(f0, f0 * 2.4, 0.06) * rng.uniform(0.2, 0.5), at)
    return x
