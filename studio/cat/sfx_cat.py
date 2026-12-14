"""Cat-episode sound effects, all synthesised here (falls back to the Ep 1 library for the rest)."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
import sfx3  # noqa: E402
from sfx3 import SR, bell, bp, env, n_, noise, norm, place, sweep, tt  # noqa: E402


def _contour(d, f0, f1, f2, peak=0.35):
    t = tt(d)
    u = t / d
    f = np.where(u < peak, f0 + (f1 - f0) * np.sin(np.clip(u / peak, 0, 1) * np.pi / 2),
                 f1 + (f2 - f1) * np.clip((u - peak) / (1 - peak), 0, 1) ** 1.2)
    return t, u, f


def meow_synth(d, f0, f1, f2, b0=0.85, b1=0.2, growl=0.0, seed=1, vib=0.02):
    t, u, f = _contour(d, f0, f1, f2)
    f = f * (1 + vib * np.sin(2 * np.pi * 6.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.zeros_like(t)
    for k in range(1, 15):
        x += np.sin(k * ph) / k ** 1.05
    if growl:
        x *= 1 + growl * np.sin(2 * np.pi * 33 * t) * np.random.default_rng(seed).uniform(0.7, 1.0)
        x += growl * 0.25 * bp(noise(len(t), seed), 300, 3000)
    hi = bp(x, 1500, 4800)
    lo = bp(x, 250, 1300)
    w = b0 + (b1 - b0) * u
    y = hi * w * 1.4 + lo * (1 - w) * 1.2
    e = np.clip(t / 0.035, 0, 1) * np.clip((d - t) / 0.14, 0, 1)
    return y * e


def clicks(d, n, lo, hi, dec=0.008, seed=0, amp=(0.5, 1.0)):
    out = np.zeros(n_(d))
    rng = np.random.default_rng(seed)
    for k in range(n):
        at = rng.uniform(0, d - 0.03)
        m = n_(0.03)
        c = noise(m, seed * 100 + k) * np.exp(-np.arange(m) / SR / dec) * rng.uniform(*amp)
        place(out, c, at)
    return bp(out, lo, hi)


@functools.lru_cache(maxsize=None)
def S(name):
    if name in ('bark', 'splash', 'chirp'):
        return norm(sfx3.toon(name), 0.85)
    if name == 'mew':
        return norm(meow_synth(0.34, 760, 1080, 840, 0.95, 0.55), 0.7)
    if name == 'meow_loud':
        return norm(meow_synth(1.0, 430, 640, 400, 0.9, 0.12, growl=0.35, seed=3), 0.95)
    if name in ('meow_scared', 'yowl'):
        return norm(meow_synth(0.85 if name == 'yowl' else 0.6, 560, 980, 720, 0.95, 0.4, growl=0.5, seed=5,
                               vib=0.05), 0.9)
    if name == 'meow_short':
        return norm(meow_synth(0.45, 600, 820, 560, 0.85, 0.25, seed=7), 0.85)
    if name == 'hiss':
        d = 0.75
        t = tt(d)
        x = bp(noise(len(t), 11), 2600, 9500) * np.clip(t / 0.03, 0, 1) * np.exp(-np.clip(t - 0.4, 0, None) / 0.15)
        return norm(x, 0.8)
    if name == 'purr':
        d = 1.6
        t = tt(d)
        am = (0.5 + 0.5 * np.sin(2 * np.pi * 25 * t)) ** 2
        x = bp(noise(len(t), 12), 60, 500) * am + 0.4 * np.sin(2 * np.pi * 50 * t) * am
        return norm(x * env(len(t), 0.15, 0.4), 0.6)
    if name == 'vacuum':
        d = 6.3
        t = tt(d)
        f = 150 + 6 * np.sin(2 * np.pi * 0.7 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = 0.5 * (2 * ((ph / (2 * np.pi)) % 1.0) - 1) + 0.3 * np.sin(2 * ph)
        x = bp(x, 100, 2500) + 0.7 * bp(noise(len(t), 13), 400, 3500)
        return norm(x * env(len(t), 0.4, 0.5), 0.7)
    if name == 'vroom':
        d = 1.1
        t = tt(d)
        f = 150 + 120 * np.sin(np.pi * np.clip(t / 0.8, 0, 1))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = 0.6 * (2 * ((ph / (2 * np.pi)) % 1.0) - 1) + 0.9 * bp(noise(len(t), 14), 300, 4000)
        x = bp(x, 80, 5000) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.5
        return norm(x, 0.95)
    if name == 'boss_sting':
        out = np.zeros(n_(1.8))
        for f in (55.0, 82.41, 110.0, 130.81, 164.81):
            x = sweep(f, f, 1.5, 'saw') * np.exp(-np.arange(n_(1.5)) / SR / 0.7)
            place(out, x * 0.35, 0)
        place(out, sfx3.S_('bass_hit').astype(np.float64) * 0.9, 0)
        cym = bp(noise(n_(1.6), 15), 4000, 12000) * np.exp(-np.arange(n_(1.6)) / SR / 0.5) * 0.25
        place(out, cym, 0)
        return norm(bp(out, 35, 9000), 0.9)
    if name == 'swat':
        d = 0.2
        t = tt(d)
        x = bp(noise(len(t), 16), 900, 5000) * np.sin(np.pi * np.clip(t / 0.15, 0, 1)) ** 2
        tap = bp(noise(n_(0.03), 17), 1500, 5000) * np.exp(-np.arange(n_(0.03)) / SR / 0.006)
        place(x, tap * 1.5, 0.14)
        return norm(x, 0.8)
    if name == 'tap':
        m = n_(0.06)
        return norm(bp(noise(m, 18), 1200, 5000) * np.exp(-np.arange(m) / SR / 0.01), 0.6)
    if name == 'scrape':
        d = 1.6
        t = tt(d)
        jit = (np.sin(2 * np.pi * 31 * t) > 0.3).astype(float) * 0.7 + 0.3
        x = bp(noise(len(t), 19), 1500, 3800) * jit
        return norm(x * env(len(t), 0.1, 0.2), 0.35)
    if name == 'creak':
        d = 0.7
        t = tt(d)
        f = 85 + 25 * np.sin(2 * np.pi * 3 * t) + 10 * np.cumsum(noise(len(t), 20)) / SR * 30
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = bp(2 * ((ph / (2 * np.pi)) % 1.0) - 1, 180, 2200)
        return norm(x * env(len(t), 0.05, 0.15), 0.6)
    if name == 'sparks':
        d = 1.0
        x = clicks(d, 60, 2000, 9000, 0.004, 21)
        x *= np.exp(-tt(d) / 0.5)
        return norm(x, 0.7)
    if name == 'paw_steps':
        out = np.zeros(n_(0.8))
        for k in range(5):
            m = n_(0.05)
            place(out, bp(noise(m, 22 + k), 150, 900) * np.exp(-np.arange(m) / SR / 0.012), k * 0.15)
        return norm(out, 0.5)
    if name in ('rustle', 'wiggle'):
        d = 0.8 if name == 'rustle' else 0.5
        t = tt(d)
        am = 0.5 + 0.5 * np.sin(2 * np.pi * (6 if name == 'rustle' else 11) * t)
        return norm(bp(noise(len(t), 23), 900, 6000) * am * env(len(t), 0.05, 0.15), 0.5)
    if name == 'thump':
        d = 0.18
        t = tt(d)
        x = np.sin(2 * np.pi * (45 + 40 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.06)
        x += 0.3 * bp(noise(len(t), 24), 100, 500) * np.exp(-t / 0.03)
        return norm(x, 0.85)
    if name == 'scramble':
        return norm(clicks(0.6, 26, 1800, 6500, 0.006, 25), 0.7)
    if name == 'claw':
        out = np.zeros(n_(0.4))
        for k in range(3):
            m = n_(0.08)
            place(out, bp(noise(m, 26 + k), 2500, 7500) * np.sin(np.pi * np.linspace(0, 1, m)), k * 0.1)
        return norm(out, 0.7)
    if name == 'pour':
        x = clicks(0.9, 90, 1500, 7000, 0.004, 27, (0.3, 1.0))
        return norm(x * env(n_(0.9), 0.05, 0.2), 0.6)
    if name == 'crunch':
        out = np.zeros(n_(0.3))
        for k in range(3):
            m = n_(0.05)
            place(out, bp(noise(m, 28 + k), 700, 4000) * np.exp(-np.arange(m) / SR / 0.015), k * 0.08)
        return norm(out, 0.8)
    if name == 'pounce':
        return sfx3.S_('swish')
    if name == 'splat':
        d = 0.5
        t = tt(d)
        x = bp(noise(len(t), 30), 150, 1600) * np.exp(-t / 0.09)
        x += 0.8 * np.sin(2 * np.pi * (60 + 50 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.1)
        x += 0.5 * bp(noise(len(t), 31), 500, 2200) * np.exp(-np.clip(t - 0.04, 0, None) / 0.05) * (t > 0.04)
        return norm(x, 0.95)
    if name == 'slide_down':
        d = 0.85
        x = sweep(950, 480, d, 'sine', vib=0.06, vf=17) * 0.6
        x += 0.25 * bp(noise(n_(d), 32), 800, 3000)
        return norm(x * env(n_(d), 0.03, 0.2), 0.6)
    if name == 'dizzy':
        out = np.zeros(n_(1.1))
        for k in range(6):
            f = 2600 if k % 2 == 0 else 3200
            place(out, sweep(f, f * 1.25, 0.08, 'sine') * 0.6, k * 0.17)
        return norm(out, 0.5)
    if name == 'sneak':
        out = np.zeros(n_(1.3))
        for k, f in enumerate((196.0, 233.1, 196.0, 174.6, 196.0)):
            m = n_(0.18)
            tm = np.arange(m) / SR
            pl = (np.sin(2 * np.pi * f * tm) + 0.4 * np.sin(4 * np.pi * f * tm)) * np.exp(-tm / 0.05)
            place(out, pl, k * 0.24)
        return norm(out, 0.6)
    if name == 'chatter':
        out = np.zeros(n_(0.8))
        for k in range(6):
            place(out, meow_synth(0.07, 1300, 1500, 1250, 0.9, 0.7) * 0.8, k * 0.11)
        return norm(out, 0.7)
    if name == 'whimper':
        return norm(meow_synth(0.7, 1300, 1500, 700, 0.9, 0.6, vib=0.06), 0.6)
    if name == 'tornado':
        d = 1.3
        t = tt(d)
        x = bp(noise(len(t), 33), 300, 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t))
        return norm(x * env(len(t), 0.1, 0.3), 0.8)
    if name == 'bell_jingle':
        out = np.zeros(n_(0.6))
        for k, f in enumerate((3520, 4186, 3729, 4434)):
            place(out, bell(f, 0.4, decay=0.08) * 0.5, k * 0.05)
        return norm(out, 0.5)
    if name == 'typing':
        return norm(clicks(0.9, 14, 1500, 6000, 0.006, 34), 0.6)
    if name == 'clang':
        out = bell(420, 0.8, partials=((1, 1.0), (2.4, 0.6), (3.9, 0.4), (5.3, 0.3)), decay=0.25)
        place(out, bp(noise(n_(0.03), 35), 1000, 6000) * 0.6, 0)
        return norm(out, 0.8)
    if name == 'crinkle':
        return norm(clicks(0.5, 80, 3000, 9500, 0.003, 36), 0.5)
    if name == 'lap':
        out = np.zeros(n_(0.8))
        for k in range(5):
            place(out, sweep(500, 900, 0.05, 'sine') * 0.6, k * 0.14)
        return norm(out, 0.5)
    if name == 'shutter':
        out = np.zeros(n_(0.25))
        for k in range(2):
            m = n_(0.02)
            place(out, bp(noise(m, 37 + k), 1500, 8000) * np.exp(-np.arange(m) / SR / 0.004), k * 0.06)
        return norm(out, 0.7)
    if name == 'gulp':
        return norm(sweep(300, 120, 0.15, 'sine') * 1.0, 0.6)
    if name == 'door_open':
        out = np.zeros(n_(0.7))
        place(out, S('creak').astype(np.float64) * 0.7, 0.0)
        m = n_(0.04)
        place(out, bp(noise(m, 38), 800, 4000) * np.exp(-np.arange(m) / SR / 0.01), 0.0)
        return norm(out, 0.6)
    if name == 'door_close':
        out = np.zeros(n_(0.4))
        place(out, sfx3.S_('thud').astype(np.float64) * 0.8, 0)
        m = n_(0.04)
        place(out, bp(noise(m, 39), 1000, 5000) * np.exp(-np.arange(m) / SR / 0.008), 0.01)
        return norm(out, 0.7)
    if name == 'whistle_up':
        return norm(sweep(500, 1800, 0.35, 'whistle'), 0.5)
    if name == 'flop':
        d = 0.25
        t = tt(d)
        x = bp(noise(len(t), 41), 300, 2200) * np.exp(-t / 0.035)
        x += 0.7 * np.sin(2 * np.pi * (70 + 60 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.05)
        return norm(x, 0.85)
    if name == 'blub':
        out = np.zeros(n_(0.5))
        for k, (f0, f1) in enumerate(((320, 900), (380, 1100), (300, 800))):
            m = n_(0.09)
            tm = np.arange(m) / SR
            f = f0 + (f1 - f0) * tm / 0.09
            place(out, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm / 0.04), k * 0.13)
        return norm(out, 0.7)
    if name == 'ow':
        return norm(meow_synth(0.35, 380, 520, 300, 0.6, 0.2, growl=0.2, seed=9), 0.7)
    return sfx3.S_(name)
