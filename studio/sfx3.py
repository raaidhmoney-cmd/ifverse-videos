"""All sound effects for the episode (synthesised here or by the toon2d skill engine) + the final mix."""
import functools
import math
import sys
import wave

import numpy as np

sys.path.insert(0, '/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-'
                   'de35ac236e06/toon2d-shorts')
from toon2d import music as MU  # noqa: E402
from toon2d import sfx as T  # noqa: E402

SR = 48000
RNG = np.random.default_rng(7)


def n_(d):
    return int(d * SR)


def tt(d):
    return np.arange(n_(d)) / SR


def norm(x, peak=0.9):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def env(n, a=0.005, r=0.05):
    e = np.ones(n)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n)


def bp(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x))


def sweep(f0, f1, d, kind='sine', vib=0.0, vf=7.0, curve='exp'):
    t = tt(d)
    u = t / d
    f = f0 * (f1 / f0) ** u if curve == 'exp' else f0 + (f1 - f0) * u
    f = f * (1 + vib * np.sin(2 * np.pi * vf * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    if kind == 'sine':
        x = np.sin(ph)
    elif kind == 'whistle':
        x = np.sin(ph) + 0.25 * np.sin(2 * ph)
    elif kind == 'saw':
        x = 2 * ((ph / (2 * np.pi)) % 1.0) - 1
    else:
        x = np.sign(np.sin(ph)) * 0.6
    return x * env(len(x), 0.008, 0.05)


def bell(f, d=0.6, partials=((1, 1.0), (2.76, 0.4), (5.4, 0.2)), decay=0.18):
    t = tt(d)
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (decay / k ** 0.3)) for k, a in partials)
    return x * env(len(t), 0.002, 0.02)


def place(dst, src, at):
    i = int(at * SR)
    m = min(len(src), len(dst) - i)
    if m > 0 and i >= 0:
        dst[i:i + m] += src[:m]


def toon(name):
    x, hit = T.SOUNDS[name]()
    x = np.asarray(x, np.float64)
    if hit:
        x = x[int(hit * SR):]
    return x


@functools.lru_cache(maxsize=None)
def S_(name):
    """Return a mono float32 sound."""
    if name in ('pop', 'boing', 'whoosh', 'swish', 'ding', 'boom', 'footstep', 'scratch', 'cheer', 'meow'):
        return norm(toon(name), 0.85)
    if name == 'snore':
        d = 1.2
        t = tt(d)
        nz = bp(noise(len(t), 1), 80, 900)
        buzz = np.sin(2 * np.pi * 70 * t) * (np.sin(2 * np.pi * 35 * t) > 0)
        e = np.sin(np.pi * np.clip(t / 0.9, 0, 1)) ** 2
        return norm((nz * 0.6 + buzz * 0.5) * e, 0.6)
    if name == 'sparkle':
        out = np.zeros(n_(0.8))
        for k, f in enumerate((1568, 2093, 2637, 3136, 3951)):
            place(out, bell(f, 0.5, decay=0.12) * 0.6, k * 0.06)
        return norm(out, 0.7)
    if name in ('poof', 'poof_big'):
        d = 0.6 if name == 'poof' else 0.9
        t = tt(d)
        x = bp(noise(len(t), 2), 200, 2500) * np.exp(-t / (0.12 if name == 'poof' else 0.2))
        x += np.sin(2 * np.pi * (90 + 60 * np.exp(-t / 0.05)) * t) * np.exp(-t / 0.15) * 0.8
        if name == 'poof_big':
            sp = np.zeros(len(t))
            place(sp, S_('sparkle').astype(np.float64) * 0.5, 0.1)
            x += sp
        return norm(x * env(len(t), 0.004, 0.1), 0.9)
    if name == 'gasp_ding':
        out = np.zeros(n_(0.6))
        place(out, bell(2349, 0.5, decay=0.15), 0)
        g = bp(noise(n_(0.25), 3), 800, 5000) * np.sin(np.pi * np.linspace(0, 1, n_(0.25))) * 0.35
        place(out, g, 0.0)
        return norm(out, 0.8)
    if name in ('scream', 'scream_short'):
        d = 1.3 if name == 'scream' else 0.6
        t = tt(d)
        f = 700 + 950 * (1 - np.exp(-t / 0.12)) + 110 * np.sin(2 * np.pi * 12 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
        x += bp(noise(len(t), 4), 1500, 6000) * 0.3
        return norm(x * env(len(t), 0.02, 0.25), 0.8)
    if name in ('whoosh_up', 'zip_in', 'slip', 'slide_in', 'swipe', 'whip'):
        d = {'whoosh_up': 0.35, 'zip_in': 0.3, 'slip': 0.25, 'slide_in': 0.35, 'swipe': 0.25, 'whip': 0.32}[name]
        t = tt(d)
        u = t / d
        x = noise(len(t), 5)
        out = np.zeros(len(t))
        lo = 300 + 3000 * u if name in ('whoosh_up', 'zip_in') else 2500 - 1800 * u
        seg = 8
        for k in range(seg):
            a, b = k * len(t) // seg, (k + 1) * len(t) // seg
            out[a:b] = bp(x[a:b], lo[a] * 0.6, lo[a] * 1.8)
        e = np.sin(np.pi * u) ** 1.5
        return norm(out * e, 0.8)
    if name in ('crash', 'crash_far'):
        out = np.zeros(n_(1.0))
        place(out, S_('thud').astype(np.float64), 0)
        for k in range(10):
            m = n_(0.06)
            b = bp(noise(m, 10 + k), 1500, 9000) * np.exp(-np.arange(m) / SR / 0.012)
            place(out, b * 0.5, 0.02 + k * 0.05 + RNG.uniform(0, 0.03))
        if name == 'crash_far':
            out = bp(out, 0, 2500) * 0.6
        return norm(out, 0.95 if name == 'crash' else 0.6)
    if name == 'debris':
        out = np.zeros(n_(0.9))
        for k in range(12):
            m = n_(0.03)
            b = bp(noise(m, 30 + k), 1000, 6000) * np.exp(-np.arange(m) / SR / 0.006)
            place(out, b, 0.05 + k * 0.065)
        return norm(out, 0.6)
    if name in ('kick', 'pat', 'fan', 'juggle'):
        cnt, gap = {'kick': (5, 0.12), 'pat': (2, 0.14), 'fan': (6, 0.09), 'juggle': (8, 0.22)}[name]
        out = np.zeros(n_(cnt * gap + 0.3))
        for k in range(cnt):
            m = n_(0.08)
            b = bp(noise(m, 50 + k), 150, 1800 if name != 'juggle' else 4000) * np.exp(-np.arange(m) / SR / 0.02)
            place(out, b, k * gap)
        return norm(out, 0.6)
    if name in ('whistle_down', 'faint_whistle'):
        d = 0.35 if name == 'whistle_down' else 0.6
        return norm(sweep(1600, 350, d, 'whistle'), 0.6)
    if name in ('thud', 'thud_soft', 'stamp'):
        d = 0.5
        t = tt(d)
        x = np.sin(2 * np.pi * (55 + 45 * np.exp(-t / 0.03)) * t) * np.exp(-t / (0.09 if name != 'stamp' else 0.05))
        x += bp(noise(len(t), 6), 80, 900) * np.exp(-t / 0.03) * 0.6
        if name == 'stamp':
            x += bp(noise(len(t), 7), 1500, 5000) * np.exp(-t / 0.01) * 0.5
        return norm(x, 0.95 if name == 'thud' else 0.7)
    if name == 'curtain':
        return norm(S_('swish').astype(np.float64) * 0.7, 0.6)
    if name == 'grow':
        out = sweep(220, 700, 0.28, 'sine', vib=0.05, vf=18)
        return norm(out, 0.8)
    if name == 'dryer':
        d = 2.6
        t = tt(d)
        x = bp(noise(len(t), 8), 400, 4000) * 0.7 + 0.3 * np.sin(2 * np.pi * 180 * t) * (1 + 0.3 * np.sin(2 * np.pi * 9 * t))
        return norm(x * env(len(t), 0.25, 0.3), 0.55)
    if name == 'breeze':
        d = 1.4
        t = tt(d)
        x = bp(noise(len(t), 9), 200, 1400) * np.sin(np.pi * t / d) ** 2
        return norm(x, 0.45)
    if name in ('steps', 'heel_steps'):
        cnt, gap = (3, 0.24) if name == 'steps' else (6, 0.28)
        out = np.zeros(n_(cnt * gap + 0.2))
        for k in range(cnt):
            if name == 'steps':
                place(out, S_('footstep').astype(np.float64) * 0.7, k * gap)
            else:
                place(out, S_('heel_click').astype(np.float64), k * gap)
        return norm(out, 0.7)
    if name == 'heel_click':
        m = n_(0.12)
        t = np.arange(m) / SR
        x = bp(noise(m, 11), 2000, 7000) * np.exp(-t / 0.006) + np.sin(2 * np.pi * 1900 * t) * np.exp(-t / 0.02) * 0.4
        return norm(x, 0.8)
    if name == 'squish':
        x = sweep(420, 180, 0.32, 'sine', vib=0.1, vf=30) + bp(noise(n_(0.32), 12), 300, 2000) * 0.4 * env(n_(0.32), 0.01, 0.1)
        return norm(x, 0.8)
    if name == 'strain':
        d = 1.3
        t = tt(d)
        x = np.sin(2 * np.pi * (150 + 30 * np.sin(2 * np.pi * 3 * t)) * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 17 * t))
        x += bp(noise(len(t), 13), 300, 1500) * 0.3
        return norm(x * env(len(t), 0.1, 0.2), 0.5)
    if name == 'cork':
        d = 0.35
        t = tt(d)
        x = bp(noise(len(t), 14), 500, 6000) * np.exp(-t / 0.008) * 1.2
        x += np.sin(2 * np.pi * (900 * np.exp(-t / 0.05) + 250) * t) * np.exp(-t / 0.08)
        return norm(x, 0.95)
    if name in ('pose', 'land_ding', 'relief_ding', 'aww', 'salute', 'outro', 'cheer_pop'):
        notes = {'pose': (1047, 1568), 'land_ding': (1568, 2093), 'relief_ding': (784, 988, 1175, 1568),
                 'aww': (523, 659, 784), 'salute': (784, 1047), 'outro': (523, 659, 784, 1047),
                 'cheer_pop': (1319, 1760)}[name]
        out = np.zeros(n_(1.2))
        chord = name == 'aww'
        for k, f in enumerate(notes):
            place(out, bell(f, 0.8, decay=0.3 if chord else 0.16) * (0.7 if chord else 1.0), 0 if chord else k * 0.09)
        if name == 'cheer_pop':
            place(out, S_('pop').astype(np.float64), 0)
            cr = bp(noise(n_(0.5), 15), 3000, 9000) * np.exp(-np.arange(n_(0.5)) / SR / 0.15) * 0.3
            place(out, cr, 0.03)
        return norm(out, 0.7)
    if name == 'wobble':
        return norm(sweep(260, 360, 0.9, 'whistle', vib=0.15, vf=6, curve='lin'), 0.55)
    if name == 'rip':
        d = 0.5
        t = tt(d)
        x = bp(noise(len(t), 16), 900, 6000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t)))
        return norm(x * env(len(t), 0.005, 0.1) * np.exp(-t / 0.3), 0.9)
    if name == 'ting':
        return norm(bell(3520, 0.7, ((1, 1.0), (1.5, 0.5), (2.4, 0.3)), 0.25), 0.7)
    if name == 'jaw_drop':
        out = np.zeros(n_(0.9))
        place(out, sweep(1300, 220, 0.55, 'whistle'), 0)
        place(out, S_('thud_soft').astype(np.float64) * 0.8, 0.55)
        return norm(out, 0.8)
    if name == 'rub':
        d = 0.9
        t = tt(d)
        x = bp(noise(len(t), 17), 1500, 6000) * (0.5 + 0.5 * np.sin(2 * np.pi * 8 * t))
        return norm(x * env(len(t), 0.05, 0.1), 0.35)
    if name in ('crouch', 'lean'):
        return norm(sweep(300, 220, 0.25, 'sine', vib=0.2, vf=25) * 0.6, 0.4)
    if name == 'spin':
        d = 1.0
        t = tt(d)
        x = bp(noise(len(t), 18), 400, 3000) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t)))
        return norm(x * env(len(t), 0.05, 0.2), 0.6)
    if name == 'buzzer':
        d = 0.65
        t = tt(d)
        x = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 147 * t)) * 0.4
        return norm(bp(x, 60, 2500) * env(len(t), 0.01, 0.06), 0.6)
    if name == 'tick':
        m = n_(0.06)
        return norm(bp(noise(m, 19), 2000, 8000) * np.exp(-np.arange(m) / SR / 0.008), 0.7)
    if name == 'crack':
        out = np.zeros(n_(0.45))
        for k in range(7):
            m = n_(0.08)
            place(out, bp(noise(m, 20 + k), 2500, 9000) * np.exp(-np.arange(m) / SR / 0.012), RNG.uniform(0, 0.12))
        return norm(out, 0.85)
    if name == 'boink':
        return norm(sweep(320, 640, 0.16, 'sine', vib=0.08, vf=40), 0.7)
    if name == 'scribble':
        d = 0.8
        t = tt(d)
        x = bp(noise(len(t), 21), 2500, 9000) * (0.3 + 0.7 * np.abs(np.sin(2 * np.pi * 9 * t)))
        return norm(x * env(len(t), 0.02, 0.1), 0.45)
    if name == 'angry':
        d = 0.6
        t = tt(d)
        x = (2 * ((95 * t) % 1.0) - 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * t))
        return norm(bp(x, 80, 1500) * env(len(t), 0.02, 0.15), 0.5)
    if name == 'bonk':
        d = 0.35
        t = tt(d)
        x = (np.sin(2 * np.pi * 820 * t) + 0.6 * np.sin(2 * np.pi * 1240 * t)) * np.exp(-t / 0.05)
        return norm(x, 0.9)
    if name == 'ghost':
        d = 1.6
        t = tt(d)
        f = 300 * 2 ** (t / d * 1.5) * (1 + 0.03 * np.sin(2 * np.pi * 6 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        return norm((np.sin(ph) * 0.7 + np.sin(ph * 1.5) * 0.3) * env(len(t), 0.2, 0.4), 0.5)
    if name == 'zip':
        out = np.zeros(n_(0.35))
        for k in range(14):
            m = n_(0.012)
            place(out, bp(noise(m, 60 + k), 2000, 8000), k * 0.022)
        return norm(out, 0.5)
    if name == 'fwump':
        d = 0.4
        t = tt(d)
        x = bp(noise(len(t), 22), 100, 900) * np.exp(-t / 0.1) + np.sin(2 * np.pi * 120 * t) * np.exp(-t / 0.08)
        return norm(x, 0.8)
    if name == 'cosmic':
        d = 1.8
        t = tt(d)
        x = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((220, 277, 330, 440)))
        x *= (0.6 + 0.4 * np.sin(2 * np.pi * 0.8 * t))
        return norm(x * env(len(t), 0.3, 0.4), 0.45)
    if name == 'eyes_open':
        out = np.zeros(n_(0.9))
        place(out, bell(880, 0.8, decay=0.4), 0)
        place(out, bell(831, 0.8, decay=0.4), 0.12)
        return norm(out, 0.6)
    if name == 'slurp':
        d = 0.7
        t = tt(d)
        x = bp(noise(len(t), 23), 300, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 22 * t))
        x += sweep(900, 200, d, 'sine') * 0.5
        return norm(x * env(len(t), 0.02, 0.1), 0.85)
    if name == 'burp':
        d = 0.45
        t = tt(d)
        x = (2 * ((85 * t * (1 + 0.1 * np.sin(2 * np.pi * 11 * t))) % 1.0) - 1)
        return norm(bp(x, 70, 900) * env(len(t), 0.02, 0.12), 0.7)
    if name == 'gasp_wake':
        out = np.zeros(n_(0.6))
        place(out, S_('whoosh_up').astype(np.float64) * 0.6, 0)
        g = bp(noise(n_(0.3), 24), 700, 5000) * np.sin(np.pi * np.linspace(0, 1, n_(0.3))) * 0.6
        place(out, g, 0.02)
        return norm(out, 0.8)
    if name == 'jump':
        return norm(sweep(250, 900, 0.3, 'sine', vib=0.06, vf=20), 0.7)
    if name == 'speed_clean':
        out = np.zeros(n_(1.6))
        for k in range(11):
            place(out, S_('swish').astype(np.float64) * 0.6, k * 0.14)
        for k in range(4):
            place(out, bell(2637, 0.3, decay=0.08) * 0.4, 0.2 + k * 0.35)
        return norm(out, 0.7)
    if name == 'skid':
        return norm(bp(sweep(1800, 900, 0.35, 'saw'), 800, 4000), 0.5)
    if name == 'collapse':
        out = np.zeros(n_(0.8))
        place(out, sweep(700, 200, 0.4, 'whistle') * 0.6, 0)
        return norm(out, 0.6)
    if name == 'flag':
        d = 0.8
        t = tt(d)
        x = bp(noise(len(t), 25), 500, 3000) * (0.3 + 0.7 * np.abs(np.sin(2 * np.pi * 6 * t)))
        return norm(x * env(len(t), 0.05, 0.2), 0.35)
    if name == 'squeak':
        d = 0.35
        t = tt(d)
        f = 1400 + 500 * np.sin(np.pi * t / d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))
        return norm(bp(x, 600, 6000) * env(len(t), 0.01, 0.08), 0.8)
    if name == 'glass_crack':
        out = np.zeros(n_(0.6))
        for k in range(9):
            m = n_(0.05)
            place(out, bp(noise(m, 80 + k), 3000, 12000) * np.exp(-np.arange(m) / SR / 0.01), k * 0.025 + RNG.uniform(0, 0.02))
        place(out, bell(4200, 0.5, decay=0.12) * 0.5, 0)
        return norm(out, 0.8)
    if name == 'scratch_rec':
        d = 0.45
        t = tt(d)
        f = 300 + 900 * np.abs(np.sin(2 * np.pi * 3.2 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = bp(noise(len(t), 90), 400, 5000) * 0.6 + np.sin(ph) * 0.3
        return norm(x * env(len(t), 0.005, 0.08), 0.85)
    if name == 'rewind':
        d = 0.7
        t = tt(d)
        x = bp(noise(len(t), 91), 1500, 8000) * (0.5 + 0.5 * np.sin(2 * np.pi * 40 * t))
        x += sweep(1800, 600, d, 'saw') * 0.25
        return norm(x * env(len(t), 0.02, 0.1), 0.6)
    if name == 'sting':
        out = np.zeros(n_(1.4))
        for k, f in enumerate((147, 220, 294)):
            place(out, sweep(f, f, 1.2, 'saw') * np.exp(-np.arange(n_(1.2)) / SR / 0.5) * 0.4, 0)
        place(out, S_('thud').astype(np.float64) * 0.7, 0)
        return norm(bp(out, 40, 4000), 0.8)
    if name == 'bass_hit':
        d = 0.8
        t = tt(d)
        x = np.sin(2 * np.pi * (48 + 60 * np.exp(-t / 0.04)) * t) * np.exp(-t / 0.25)
        return norm(x, 0.95)
    if name == 'slowmo':
        d = 0.9
        t = tt(d)
        x = bp(noise(len(t), 92), 100, 800) * np.sin(np.pi * t / d) + sweep(400, 90, d, 'sine') * 0.5
        return norm(x, 0.7)
    if name == 'slam':
        out = np.zeros(n_(0.6))
        place(out, S_('thud').astype(np.float64) * 0.7, 0)
        place(out, S_('whip').astype(np.float64) * 0.5, 0)
        place(out, S_('bass_hit').astype(np.float64) * 0.6, 0)
        return norm(out, 0.8)
    raise KeyError(name)


def load_wav(path):
    w = wave.open(path)
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2:
        x = x.reshape(-1, 2).mean(1)
    assert w.getframerate() == SR
    return x


def mix(events, voice_path, total, out_path, music_db=-13.0, sfx_db=-7.0):
    n = int(total * SR)
    v = load_wav(voice_path)[:n]
    v = np.pad(v, (0, n - len(v)))
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.01] ** 2))
    sfx = np.zeros(n)
    for t, name, g in events:
        x = S_(name).astype(np.float64)
        place(sfx, x * 10 ** (g / 20), t)
    sfx *= vr * 10 ** (sfx_db / 20) / 0.25
    m = MU.compose(total + 0.5, mood='auto', seed=11, sections=[(0.0, 'comedy'), (54.4, 'suspense'), (58.4, 'comedy')],
                   jingle_at=total - 2.0)[:n]
    if len(m) < n:
        m = np.pad(m, ((0, n - len(m)), (0, 0)))
    mr = np.sqrt(np.mean(m ** 2))
    # duck the music under the voice
    hop = 480
    ve = np.sqrt(np.convolve(v ** 2, np.ones(hop * 8) / (hop * 8), 'same'))
    duck = 1.0 - 0.45 * np.clip(ve / (vr * 0.5), 0, 1)
    duck = np.convolve(duck, np.ones(hop * 6) / (hop * 6), 'same')
    m = m * (vr * 10 ** (music_db / 20) / mr) * duck[:, None]
    # fade the music at the very end
    fo = int(0.8 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = m + (v + sfx)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.98)
    with wave.open(out_path, 'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
