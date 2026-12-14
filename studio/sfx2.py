"""Extra cartoon sound effects (numpy synthesis) + the toon2d skill's own synthesised effects and music."""
import functools
import math
import sys

import numpy as np

sys.path.insert(0, '/root/.claude/skills/synced/a95940af-8934-462a-9c20-43c52aabc0b4_064d4247-8b58-43a2-8ee9-'
                   'de35ac236e06/toon2d-shorts')
from toon2d import sfx as T  # noqa: E402
from toon2d import music as MU  # noqa: E402

SR = 48000


def _n(d):
    return int(d * SR)


def _norm(x, peak=0.9):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


def _env(n, a=0.005, r=0.08):
    e = np.ones(n)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def _noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n)


def _bp(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x))


def slide(f0, f1, d=0.6, shape='sine', vib=0.0):
    n = _n(d)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / d) * (1 + vib * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + (0.3 * np.sin(2 * ph) if shape == 'whistle' else 0)
    return _norm(x * _env(n, 0.01, 0.08), 0.8)


@functools.lru_cache(maxsize=None)
def scream():
    """Cartoon shriek: a wobbly rising whistle with breath noise (no voice)."""
    n = _n(1.3)
    t = np.arange(n) / SR
    f = 700 + 900 * (1 - np.exp(-t / 0.15)) + 90 * np.sin(2 * np.pi * 11 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    x += _bp(_noise(n, 3), 1500, 6000) * 0.25
    return _norm(x * _env(n, 0.02, 0.25), 0.85)


@functools.lru_cache(maxsize=None)
def thud():
    n = _n(0.5)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (60 + 40 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.09)
    x += _bp(_noise(n, 5), 80, 900) * np.exp(-t / 0.03) * 0.6
    return _norm(x, 0.95)


@functools.lru_cache(maxsize=None)
def crack():
    n = _n(0.45)
    t = np.arange(n) / SR
    x = np.zeros(n)
    rng = np.random.default_rng(9)
    for k in range(7):
        i = int(rng.uniform(0, 0.12) * SR)
        m = min(n - i, _n(0.08))
        x[i:i + m] += _bp(rng.standard_normal(m), 2500, 9000) * np.exp(-np.arange(m) / SR / 0.012)
    x += np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.05) * 0.3
    return _norm(x, 0.8)


@functools.lru_cache(maxsize=None)
def bonk():
    n = _n(0.35)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 820 * t) + 0.6 * np.sin(2 * np.pi * 1240 * t)) * np.exp(-t / 0.05)
    return _norm(x, 0.9)


@functools.lru_cache(maxsize=None)
def drumroll(d=1.1):
    n = _n(d)
    t = np.arange(n) / SR
    x = np.zeros(n)
    rate = 26
    for k in range(int(d * rate)):
        i = int(k / rate * SR)
        m = min(n - i, _n(0.06))
        x[i:i + m] += _bp(_noise(m, k), 300, 4000) * np.exp(-np.arange(m) / SR / 0.02) * (0.4 + 0.6 * k / (d * rate))
    return _norm(x * _env(n, 0.05, 0.05), 0.7)


@functools.lru_cache(maxsize=None)
def dun():
    """Dramatic 'dun dun DUN' low brass stabs."""
    out = np.zeros(_n(1.4))
    for k, (f, st, ln) in enumerate(((110, 0.0, 0.22), (104, 0.3, 0.22), (82, 0.6, 0.75))):
        n = _n(ln)
        t = np.arange(n) / SR
        ph = 2 * np.pi * f * t
        x = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.2 * np.sin(5 * ph)) * _env(n, 0.01, 0.12)
        i = _n(st)
        out[i:i + n] += x
    return _norm(out, 0.9)


@functools.lru_cache(maxsize=None)
def tick():
    n = _n(0.06)
    return _norm(_bp(_noise(n, 2), 2000, 8000) * np.exp(-np.arange(n) / SR / 0.008), 0.7)


@functools.lru_cache(maxsize=None)
def ghost():
    n = _n(1.6)
    t = np.arange(n) / SR
    f = 300 * 2 ** (t / 1.6 * 1.5) * (1 + 0.03 * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * 0.7 + np.sin(ph * 1.5) * 0.3
    return _norm(x * _env(n, 0.2, 0.4), 0.6)


def from_toon(name):
    x, hit = T.SOUNDS[name]()
    return _norm(np.asarray(x, np.float64), 0.85), hit


LIB = {
    'scream': lambda: (scream(), 0.0), 'thud': lambda: (thud(), 0.0), 'crack': lambda: (crack(), 0.0),
    'bonk': lambda: (bonk(), 0.0), 'drumroll': lambda: (drumroll(), 0.0), 'dun': lambda: (dun(), 0.0),
    'tick': lambda: (tick(), 0.0), 'ghost': lambda: (ghost(), 0.0),
    'slide_up': lambda: (slide(300, 1500, 0.5, 'whistle'), 0.0), 'slide_down': lambda: (slide(1500, 260, 0.6, 'whistle'), 0.0),
    'wobble': lambda: (slide(250, 330, 0.8, 'sine', vib=0.12), 0.0),
}
for _k in ('whoosh', 'swish', 'pop', 'boom', 'boing', 'ding', 'scratch', 'footstep', 'cheer', 'splash', 'horn'):
    LIB[_k] = (lambda k=_k: from_toon(k))


def mixdown(events, duration, music_mood='comedy', music_db=-21.0):
    """events: [(t, name, gain_db)]. Returns stereo float32 at 48 kHz."""
    n = int(duration * SR) + SR
    out = np.zeros((n, 2), np.float32)
    for t, name, g in events:
        x, hit = LIB[name]()
        s0 = int((t - hit) * SR)
        a, b = max(0, s0), min(n, s0 + len(x))
        if b > a:
            out[a:b] += (x[a - s0:b - s0] * 10 ** (g / 20))[:, None]
    m = MU.compose(duration + 0.5, mood=music_mood, seed=7)
    m = m[:n]
    out[:len(m)] += m * 10 ** ((music_db + 20) / 20)
    return out[:int(duration * SR)]
