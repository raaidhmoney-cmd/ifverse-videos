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
    if name == 'switch_click':   # a light switch: sharp plastic click
        t = tt(0.12)
        x = bp(noise(len(t), 970), 1500, 8000) * np.exp(-t / 0.006) + 0.5 * np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.01)
        return norm(x, 0.7)
    if name == 'shiver':         # chattering teeth
        t = tt(1.0)
        gate = ((t % 0.07) < 0.02).astype(float)
        return norm(bp(noise(len(t), 971), 2000, 7000) * gate * env(len(t), 0.02, 0.2), 0.4)
    if name == 'jingle':         # sleigh bells
        t = tt(1.2)
        x = np.zeros(len(t))
        for k in range(8):
            m = t >= k * 0.13
            x[m] += bp(noise(int(m.sum()), 972 + k), 5000, 11000) * np.exp(-(t[m] - k * 0.13) / 0.05)
        return norm(x, 0.35)
    if name == 'trickle':        # a small puddle forming
        t = tt(1.0)
        return norm(bp(noise(len(t), 980), 1500, 6000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * env(len(t), 0.05, 0.2), 0.3)
    if name == 'whine':          # a puppy's high whine
        t = tt(0.9)
        f = 900 + 250 * np.sin(2 * np.pi * 1.6 * t)
        return norm(np.sin(2 * np.pi * np.cumsum(f) / 48000) * env(len(t), 0.05, 0.3), 0.35)
    if name == 'cash':           # paper money swish + a soft register ding
        t = tt(0.6)
        x = bp(noise(len(t), 985), 2000, 8000) * np.exp(-t / 0.08)
        b = bell(2093, 0.5)
        n = max(len(x), len(b) + len(t) // 3)
        y = np.pad(x, (0, n - len(x)))
        y[len(t) // 3:len(t) // 3 + len(b)] += 0.5 * b
        return norm(y, 0.45)
    if name == 'shh':
        t = tt(0.8)
        return norm(bp(noise(len(t), 986), 2500, 9000) * env(len(t), 0.08, 0.3), 0.3)
    if name == 'crowd':          # a noisy classroom
        t = tt(1.6)
        x = bp(noise(len(t), 990), 300, 3000) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t + np.sin(2 * np.pi * 0.7 * t)))
        return norm(x * env(len(t), 0.1, 0.4), 0.3)
    if name == 'stampede':       # many running feet
        t = tt(1.4)
        x = np.zeros(len(t))
        rs = np.random.RandomState(991)
        for k in range(28):
            t0 = rs.rand() * 1.3
            m = t >= t0
            x[m] += bp(noise(int(m.sum()), 992 + k), 100, 1200) * np.exp(-(t[m] - t0) / 0.03)
        return norm(x, 0.55)
    if name == 'charge':         # power-up rise
        x = sweep(150, 1200, 1.2)
        return norm(x * env(len(x), 0.05, 0.05), 0.35)
    if name == 'cricket':
        t = tt(1.5)
        gate = (((t % 0.5) < 0.18) & ((t % 0.06) < 0.03)).astype(float)
        return norm(np.sin(2 * np.pi * 4500 * t) * gate, 0.25)
    return phone_sfx.S(name)
