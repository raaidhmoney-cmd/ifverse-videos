"""Sounds for IF I WERE A SUPERHERO (all synthesised here), on top of the Ghost / Billionaire / Baby / Ep 1 libraries."""
import functools
import sys

import numpy as np

sys.path.insert(0, '/home/claude/stick')
sys.path.insert(0, '/home/claude/stick/ghost')
import gw_sfx  # noqa: E402
from sfx3 import bp, env, noise, norm, tt  # noqa: E402


@functools.lru_cache(maxsize=None)
def S(name):
    if name == 'hiss':
        # an angry cat: a breathy hiss that swells, with a little spit at the start
        d = 0.9
        t = tt(d)
        x = bp(noise(len(t), 801), 2500, 9000) * (0.4 + 0.6 * np.clip(t / 0.25, 0, 1))
        x += 0.5 * bp(noise(len(t), 802), 800, 2500) * np.exp(-t / 0.05)
        return norm(x * env(len(t), 0.01, 0.25), 0.6)
    return gw_sfx.S(name)
