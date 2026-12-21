"""Sounds for I WOKE UP AS MY MOM: a few new synthesised ones, the rest from the Friend's Phone library."""
import functools
import sys

import numpy as np

sys.path[:0] = ['/home/claude/stick', '/home/claude/stick/phone', '/home/claude/stick/hero', '/home/claude/stick/ghost']
import phone_sfx  # noqa: E402
from sfx3 import bell, bp, env, noise, norm, sweep, tt  # noqa: E402


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'car_horn':       # two short honks
        t = tt(0.75)
        gate = ((t < 0.22) | ((t > 0.36) & (t < 0.62))).astype(float)
        x = np.sign(np.sin(2 * np.pi * 400 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 500 * t)) * 0.4
        return norm(bp(x, 200, 3000) * gate, 0.45)
    if name == 'sigh':           # a long relieved breath out
        t = tt(0.9)
        x = bp(noise(len(t), 951), 300, 2500) * np.sin(np.pi * t / 0.9) ** 2
        return norm(x, 0.35)
    if name == 'fridge_open':    # door seal pop + hum
        t = tt(0.8)
        x = bp(noise(len(t), 952), 800, 4000) * np.exp(-t / 0.04) + 0.3 * np.sin(2 * np.pi * 60 * t) * env(len(t), 0.1, 0.2)
        return norm(x, 0.45)
    if name == 'chime':
        a = bell(1046, 0.6)
        b = np.pad(bell(1318, 0.5), (len(a) // 8, 0))
        n = max(len(a), len(b))
        return norm(np.pad(a, (0, n - len(a))) + 0.7 * np.pad(b, (0, n - len(b))), 0.45)
    if name == 'knock':          # three knocks on a wooden door
        t = tt(0.75)
        x = np.zeros(len(t))
        for k in range(3):
            m = t >= k * 0.2
            x[m] += bp(noise(int(m.sum()), 960 + k), 150, 1500) * np.exp(-(t[m] - k * 0.2) / 0.03)
        return norm(x, 0.6)
    return phone_sfx.S(name)
