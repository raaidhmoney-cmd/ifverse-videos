"""Sounds for IF I WERE A GHOST (all synthesised here), on top of the Billionaire / Baby / Old Man / Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/boy')
sys.path.insert(0, '/home/claude/stick/old')
sys.path.insert(0, '/home/claude/stick/baby')
sys.path.insert(0, '/home/claude/stick/billionaire')
import bill_sfx  # noqa: E402
from sfx3 import SR, bell, bp, env, n_, noise, norm, place, tt  # noqa: E402


def _saw(f):
    ph = np.cumsum(f) / SR
    return 2 * (ph % 1.0) - 1


def _shift(x, k):
    """Pitch a sound up (k > 1) or down by resampling."""
    n = int(len(x) / k)
    return np.interp(np.arange(n) * k, np.arange(len(x)), x)


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'wah_wah':
        # the sad trombone: four notes down, the last one long and wobbly
        out = np.zeros(n_(2.0))
        notes = [(233.1, 0.0, 0.3), (220.0, 0.32, 0.3), (207.7, 0.64, 0.3), (196.0, 0.96, 0.95)]
        for k, (f0, at, d) in enumerate(notes):
            t = tt(d)
            vib = 1 + (0.03 * np.sin(2 * np.pi * 6 * t) * np.clip((t - 0.15) / 0.3, 0, 1) if k == 3 else 0)
            x = _saw(f0 * vib * np.ones(len(t)))
            x = 0.7 * bp(x, 180, 1600) + 0.3 * bp(x, 900, 2400)
            place(out, x * env(len(t), 0.03, 0.12 if k < 3 else 0.35), at)
        return norm(out, 0.6)
    if name == 'yawn':
        d = 1.2
        t = tt(d)
        f = 250 - 110 * (t / d) ** 0.8 + 12 * np.sin(2 * np.pi * 4 * t)
        x = _saw(f)
        v = 0.6 * bp(x, 600, 1100) + 0.4 * bp(x, 1100, 1700) + 0.25 * bp(noise(len(t), 701), 500, 3000)
        return norm(v * env(len(t), 0.18, 0.35), 0.5)
    if name == 'crunch':
        out = np.zeros(n_(0.4))
        for k in range(4):
            m = n_(0.06)
            place(out, bp(noise(m, 702 + k), 1400, 7000) * np.exp(-np.arange(m) / SR / 0.018) * (1 - 0.15 * k),
                  k * 0.055)
        return norm(out, 0.7)
    if name == 'gulp':
        out = np.zeros(n_(0.5))
        for k, (f0, f1, at, g) in enumerate(((330, 110, 0.0, 1.0), (260, 90, 0.16, 0.6))):
            t = tt(0.16)
            f = f0 + (f1 - f0) * (t / 0.16)
            x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)
            place(out, x * g, at)
        return norm(out, 0.75)
    if name == 'whistle_ref':
        d = 0.65
        t = tt(d)
        trill = 0.55 + 0.45 * np.sin(2 * np.pi * 28 * t)
        x = np.sin(2 * np.pi * 2750 * t + 0.4 * np.sin(2 * np.pi * 28 * t)) * trill
        x += 0.15 * bp(noise(len(t), 705), 2000, 5000)
        return norm(x * env(len(t), 0.01, 0.08), 0.45)
    if name == 'school_bell':
        out = np.zeros(n_(2.2))
        place(out, bell(523.3, 1.7, decay=0.7), 0.0)
        place(out, bell(415.3, 1.6, decay=0.7) * 0.9, 0.5)
        return norm(out, 0.7)
    if name == 'ghost_scream':
        base = np.asarray(bill_sfx.S('scream'), np.float64)
        out = np.zeros(int(len(base) / 0.8) + n_(0.3))
        for k, (pk, at, g) in enumerate(((1.0, 0.0, 1.0), (1.25, 0.04, 0.7), (0.85, 0.07, 0.8), (1.45, 0.1, 0.5))):
            x = _shift(base, pk)
            place(out, x * g, at)
        t = tt(len(out) / SR)
        out = out * (1 + 0.25 * np.sin(2 * np.pi * 7 * t))
        return norm(out, 0.8)
    return bill_sfx.S(name)


if __name__ == '__main__':
    import wave
    names = sys.argv[1:] or ['wah_wah', 'yawn', 'crunch', 'gulp', 'whistle_ref', 'school_bell', 'ghost_scream', 'ghost',
                             'bonk', 'laugh_girls', 'shutter', 'zip_in', 'jaw_drop', 'whistle_down', 'buzzer']
    out = np.zeros(1)
    for nm in names:
        x = np.asarray(S(nm), np.float64)
        out = np.concatenate([out, x, np.zeros(n_(0.3))])
        print(nm, round(len(x) / SR, 2), 's', round(float(np.abs(x).max()), 2))
    with wave.open('/tmp/gw_sfx_test.wav', 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
