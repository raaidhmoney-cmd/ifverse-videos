"""Sounds for IF I WERE A BOY: new synths on top of the fish/cat/Ep 1 libraries (all synthesised)."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/cat')
sys.path.insert(0, '/home/claude/stick/fish')
import sfx3  # noqa: E402
import sfx_fish  # noqa: E402
from sfx3 import SR, bp, env, n_, noise, norm, place, tt  # noqa: E402


def _tone(f, d, kind='sin'):
    t = tt(d)
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR
    return np.sin(ph) if kind == 'sin' else np.sign(np.sin(ph))


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'quack':
        out = np.zeros(n_(0.45))
        for k, (f0, d) in enumerate(((620, 0.16), (560, 0.2))):
            t = tt(d)
            f = f0 - 220 * t / d
            x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.6 + np.sin(4 * np.pi * np.cumsum(f) / SR)
            place(out, bp(x, 400, 3500) * env(len(t), 0.01, 0.06), k * 0.2)
        return norm(out, 0.85)
    if name == 'crickets':
        out = np.zeros(n_(1.4))
        for k in range(10):
            t = tt(0.05)
            place(out, np.sin(2 * np.pi * 4300 * t) * np.sin(np.pi * t / 0.05) ** 2 * 0.6, k * 0.07 + (0.5 if k >= 5 else 0))
        return norm(out, 0.5)
    if name == 'clock_spin':
        out = np.zeros(n_(1.6))
        for k in range(40):
            t = tt(0.012)
            place(out, bp(noise(len(t), 90 + k), 2000, 7000) * np.exp(-t / 0.004), k * 0.038)
        return norm(out, 0.6)
    if name == 'ring':
        out = np.zeros(n_(0.9))
        for k in range(2):
            t = tt(0.3)
            x = (np.sin(2 * np.pi * 1300 * t) + np.sin(2 * np.pi * 1700 * t)) * (np.sin(2 * np.pi * 24 * t) > 0)
            place(out, x * env(len(t), 0.005, 0.05) * 0.5, k * 0.45)
        return norm(out, 0.6)
    if name == 'squirt':
        d = 0.35
        t = tt(d)
        x = bp(noise(len(t), 91), 600, 3200) * np.exp(-t / 0.12) + 0.4 * np.sin(2 * np.pi * (300 - 200 * t / d) * t)
        return norm(x, 0.7)
    if name == 'rummage':
        out = np.zeros(n_(1.2))
        rng = np.random.default_rng(92)
        for k in range(14):
            t = tt(0.05)
            place(out, bp(noise(len(t), 93 + k), 300, 2500) * np.exp(-t / 0.02) * rng.uniform(0.4, 1), rng.uniform(0, 1.1))
        return norm(out, 0.6)
    if name == 'echo':
        base = sfx3.S_('whoosh').astype(np.float64) if True else None
        out = np.zeros(len(base) + n_(0.9))
        for k in range(4):
            place(out, base * (0.6 ** k), k * 0.22)
        return norm(out, 0.5)
    if name == 'knuckles':
        out = np.zeros(n_(0.4))
        for k in range(4):
            t = tt(0.02)
            place(out, bp(noise(len(t), 95 + k), 800, 5000) * np.exp(-t / 0.006), k * 0.08)
        return norm(out, 0.7)
    if name == 'hi_wave':
        return norm(_tone(880, 0.12) * env(n_(0.12), 0.005, 0.08), 0.3)
    if name == 'rooster':
        d = 1.0
        t = tt(d)
        f = 500 + 300 * np.sin(np.pi * np.clip(t / d * 1.2, 0, 1)) - 150 * t
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4 + np.sin(2 * np.pi * np.cumsum(f) / SR)
        return norm(bp(x, 300, 3000) * env(len(t), 0.05, 0.3), 0.5)
    if name == 'fly':
        d = 1.2
        t = tt(d)
        f = 210 + 30 * np.sin(2 * np.pi * 3 * t)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR))
        return norm(bp(x, 150, 2000) * env(len(t), 0.2, 0.3) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.5 * t)), 0.3)
    if name == 'laugh_girls':
        out = np.zeros(n_(1.6))
        for v, f0 in enumerate((520, 640)):
            for k in range(6):
                t = tt(0.09)
                f = f0 + 40 * np.sin(k)
                x = np.sin(2 * np.pi * np.cumsum(np.full(len(t), f)) / SR) + 0.3 * bp(noise(len(t), 97 + k), 1000, 5000)
                place(out, x * np.sin(np.pi * t / 0.09) * 0.5, 0.05 + v * 0.07 + k * 0.17)
        return norm(out, 0.6)
    if name == 'pocket':
        t = tt(0.25)
        return norm(bp(noise(len(t), 99), 200, 1800) * env(len(t), 0.02, 0.15), 0.5)
    try:
        return sfx_fish.S(name)
    except Exception:
        return sfx3.S_(name)
