"""Sounds for IF I WERE AN OLD MAN (synthesised), on top of the boy/fish/cat/Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
import boy_sfx  # noqa: E402
from sfx3 import SR, bp, env, n_, noise, norm, place, tt  # noqa: E402


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'back_crack':
        out = np.zeros(n_(0.5))
        for k, (d, f) in enumerate(((0.0, 1800), (0.07, 2600), (0.16, 2100))):
            t = tt(0.03)
            place(out, bp(noise(len(t), 120 + k), 900, 6000) * np.exp(-t / 0.006) + 0.3 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.01), d)
        return norm(out, 0.95)
    if name == 'popcorn':
        out = np.zeros(n_(0.9))
        rng = np.random.default_rng(121)
        for k in range(9):
            t = tt(0.025)
            place(out, bp(noise(len(t), 122 + k), 700, 5000) * np.exp(-t / 0.008) * rng.uniform(0.4, 1), rng.uniform(0, 0.8))
        return norm(out, 0.7)
    if name == 'oof':
        d = 0.3
        t = tt(d)
        f = 170 - 60 * t / d
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f) / SR) + 0.25 * bp(noise(len(t), 130), 200, 2000)
        return norm(bp(x, 80, 2500) * env(len(t), 0.02, 0.12), 0.75)
    if name == 'creak':
        d = 0.5
        t = tt(d)
        f = 90 + 40 * np.sin(2 * np.pi * 1.5 * t)
        saw = 2 * ((np.cumsum(f) / SR) % 1.0) - 1
        return norm(bp(saw, 300, 3000) * env(len(t), 0.05, 0.15) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)), 0.5)
    if name == 'paper':
        t = tt(0.35)
        return norm(bp(noise(len(t), 131), 1500, 8000) * env(len(t), 0.01, 0.2) * (0.5 + 0.5 * np.sin(2 * np.pi * 30 * t)), 0.5)
    if name == 'facepalm':
        t = tt(0.12)
        return norm(bp(noise(len(t), 132), 200, 2500) * np.exp(-t / 0.03), 0.8)
    if name == 'tv_hum':
        t = tt(1.5)
        return norm((np.sin(2 * np.pi * 120 * t) * 0.3 + bp(noise(len(t), 133), 2000, 6000) * 0.2) * env(len(t), 0.2, 0.4), 0.3)
    if name == 'blink':
        t = tt(0.15)
        return norm(np.sin(2 * np.pi * (900 + 600 * t / 0.15) * t) * env(len(t), 0.005, 0.08), 0.5)
    if name == 'shop_bell':
        t = tt(1.0)
        x = (np.sin(2 * np.pi * 1800 * t) + 0.6 * np.sin(2 * np.pi * 2400 * t)) * np.exp(-t / 0.3)
        return norm(x, 0.5)
    if name == 'coins':
        out = np.zeros(n_(0.6))
        for k in range(4):
            t = tt(0.12)
            place(out, (np.sin(2 * np.pi * (3000 + k * 400) * t) + 0.5 * np.sin(2 * np.pi * (4700 + k * 300) * t)) * np.exp(-t / 0.04) * 0.6, k * 0.09)
        return norm(out, 0.6)
    if name == 'phone_blip':
        t = tt(0.25)
        return norm(np.sin(2 * np.pi * 700 * t) * (np.sin(2 * np.pi * 12 * t) > 0) * env(len(t), 0.01, 0.05), 0.4)
    return boy_sfx.S(name)
