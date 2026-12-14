"""Sounds for I WOKE UP AS MY FRIEND'S PHONE (all synthesised here), on top of the Superhero / Ghost / Billionaire /
Baby / Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/ghost')
sys.path.insert(0, '/home/claude/stick/hero')
import hero_sfx  # noqa: E402
from sfx3 import SR, bell, bp, env, noise, norm, sweep, tt  # noqa: E402


def _tone(f, t):
    return np.sin(2 * np.pi * f * t)


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'vibrate':        # a phone buzzing on a wooden nightstand
        d = 1.3
        t = tt(d)
        gate = ((t % 0.42) < 0.28).astype(float)
        x = 0.6 * _tone(165, t) + 0.5 * bp(noise(len(t), 901), 120, 900)
        return norm(x * gate * env(len(t), 0.005, 0.05), 0.55)
    if name == 'alarm':          # beep-beep phone alarm
        d = 1.1
        t = tt(d)
        gate = (((t % 0.26) < 0.12) & (t < 1.0)).astype(float)
        x = 0.5 * _tone(1900, t) + 0.25 * _tone(3800, t)
        return norm(x * gate, 0.42)
    if name == 'unlock_fail':    # two low "nope" buzzes
        d = 0.5
        t = tt(d)
        gate = ((t < 0.17) | ((t > 0.24) & (t < 0.42))).astype(float)
        x = _tone(196, t) + 0.6 * _tone(208, t) + 0.3 * _tone(392, t)
        return norm(x * gate * env(len(t), 0.005, 0.03), 0.6)
    if name == 'unlock_ok':      # a bright two-note chime
        a = bell(1046, 0.5)
        b = bell(1568, 0.6)
        x = np.zeros(len(b) + int(0.09 * SR))
        x[:len(a)] += a
        x[int(0.09 * SR):int(0.09 * SR) + len(b)] += b
        return norm(x, 0.5)
    if name == 'key_tap':
        d = 0.06
        t = tt(d)
        return norm(bp(noise(len(t), 902), 2000, 7000) * np.exp(-t / 0.008), 0.5)
    if name == 'flush':
        d = 1.7
        t = tt(d)
        x = bp(noise(len(t), 903), 200, 2500) * np.clip(t / 0.15, 0, 1) * np.exp(-np.clip(t - 0.7, 0, None) / 0.4)
        x += 0.35 * np.sin(2 * np.pi * (90 + 40 * np.sin(2 * np.pi * 3 * t)) * t) * np.exp(-t / 0.8)
        return norm(x, 0.55)
    if name == 'ecg':            # heart monitor: beep... beep... beep
        d = 1.7
        t = tt(d)
        x = np.zeros(len(t))
        for k in range(3):
            t0 = k * 0.55
            m = (t >= t0) & (t < t0 + 0.14)
            x[m] += _tone(1000, t[m] - t0) * np.exp(-(t[m] - t0) / 0.07)
        return norm(x, 0.45)
    if name == 'trash':          # crumple + into the bin
        d = 0.7
        t = tt(d)
        x = bp(noise(len(t), 904), 800, 5000) * (0.3 + 0.7 * np.abs(np.sin(2 * np.pi * 23 * t))) * np.exp(-t / 0.3)
        return norm(x, 0.5)
    if name == 'send':           # message sent: a quick upward swoosh
        x = sweep(500, 1500, 0.2)
        return norm(x * env(len(x), 0.005, 0.08), 0.4)
    if name == 'notif':
        return norm(bell(1320, 0.45), 0.45)
    if name == 'sizzle':         # hot phone: frying sizzle
        d = 1.4
        t = tt(d)
        x = bp(noise(len(t), 905), 3000, 9000) * (0.5 + 0.5 * (np.random.RandomState(7).rand(len(t)) > 0.7))
        return norm(x * env(len(t), 0.1, 0.3), 0.35)
    return hero_sfx.S(name)


if __name__ == '__main__':
    for n in ('vibrate', 'alarm', 'unlock_fail', 'unlock_ok', 'key_tap', 'flush', 'ecg', 'trash', 'send', 'notif',
              'sizzle', 'squish', 'wah_wah', 'scream', 'glass_crack', 'ringtone', 'buzz', 'rimshot', 'phone_blip'):
        print(n, len(S(n)))
