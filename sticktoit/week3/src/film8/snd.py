"""FUNK UNIVERSO cut on the beat: 7.505 -> drop 15.01 ; quiet 45.03 ; the big drop 90.04. Plus a sound on every hit."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
D = 60.; s = Snd(D)
s.noise(0, b(-10), .10, 60, 300); s.noise(0, b(-10), .05, 900, 5000); s.evs([('thud', .02, 1.), ('thud', b(-13), 1.), ('impact', b(-13), .5), ('thud', b(-11.4), 1.), ('impact', b(-11.4), .6), ('whoosh', b(-10) - .4, .6), ('riser', b(-10) - .1, .5), ('whoosh', b(-10), .8), ('whoosh', b(-9), .7)])
s.evs([('whoosh', b(-7.3), .5), ('thud', b(-7.2) + .3, 1.), ('pop', b(-5.6), .4), ('pop', b(-3.6), .5), ('door', b(-2.4), .6), ('whoosh', b(-1.5), .5)]); [s.ev('step', x, .5) for x in np.arange(b(-3.4), b(-2.2), .2)]
for i, k in enumerate(KD): s.evs([('door', b(k) - .02, 1.), ('impact', b(k), .75 + .05*i), ('thud', b(k), 1.)]); i and s.ev('whoosh', b(OPEN[i]), .4)
for i in range(1, 6): t0 = b(KS[i]) + (.35 if i < 3 else .1); [s.ev('thud', t0 + .2 + .05*j, .55) for j in range(0, N_[i] - N_[i - 1], 1 if i < 3 else 2)]; s.noise(b(KP[i]), b(KD[i]) - .1, .06 + .012*i, 120, 900, .05, .05); [s.ev('step', x, .45) for x in np.arange(b(KP[i]), b(KD[i]) - .15, .24)]
s.evs([('whoosh', b(27), .7), ('clank', b(29), .5), ('clank', b(31), .6), ('whoosh', b(33) - .1, .7)]); s.noise(b(27), b(33.2), .06, 60, 400); s.noise(b(33.2), b(57.5), .05, 50, 260, .1, .1)
for x in REF: s.evs([('thud', x, 1.), ('clank', x, .7), ('impact', x, .4)])
s.ev('door', b(39.4), .7); [s.heart(b(k), .85) for k in range(41, 53, 2)]; s.evs([('impact', LBLT, .8), ('clank', b(48.4), .5), ('clank', b(49.2), .6), ('thud', b(50.6), .8), ('riser', b(50.4), .7), ('whoosh', b(52.2), .7)]); [s.ev('step', b(50.4) + .16*j, .7) for j in range(6)]
s.evs([('impact', D2, 1.), ('thud', D2, 1.), ('thud', b(55), .8), ('thud', b(56), 1.), ('riser', b(55.2), .6), ('impact', UPT, 1.), ('whoosh', UPT + .05, .8), ('ding', UPT + .3, .35), ('whoosh', T7, .8)]); s.horn(T7 + .25, .8, .20)
for i, x in enumerate(RUNB): s.evs([('whoosh', x - .22, .5), ('thud', x, 1.), ('impact', x, .45), ('coin' if i == 2 else 'ding', x + .1, .35)])
[s.ev('step', x, .28) for x in np.arange(T8, T9, .234)]; s.evs([('whoosh', T9, .4), ('tick', b(87.8), .6), ('tick', b(88.3), .6), ('pop', OP, .8), ('impact', OP, .7), ('ding', OP + .1, .45), ('pop', b(90.9), .6)])
[s.ev('step', T10 + .16*j, .6) for j in range(3)]; s.evs([('clank', PULL, 1.), ('impact', PULL, .9), ('whoosh', T11, .8), ('whoosh', b(98), .4), ('whoosh', T12, .6)]); s.horn(T12 + .1, .55, .26); s.horn(T12 + .8, 1.1, .26); s.noise(T10, T13, .035, 60, 500)
s.evs([('whoosh', T13 + .1, .5), ('thud', CAT, .8), ('pop', CAT, .4), ('tick', b(108.3), .4), ('tick', b(108.9), .4), ('impact', OPN, 1.), ('thud', OPN, 1.), ('ding', OPN + .1, .45), ('whoosh', OPN, .6)])
f = glob.glob('/home/claude/neon/phonk/a7f71*')[0]; q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(D*SR); P = np.zeros((N, 2)); xf = int(.012*SR)
for t0, t1, src, g in ((0, b(40), 15.01 - D1, 1.), (b(40), b(54), 45.03, 1.7), (b(54), D, 90.04, 1.)):
    i0, n = int(t0*SR), int((min(t1, D) - t0)*SR) + (xf if t1 < D else 0); n = min(n, N - i0); y = q[int(src*SR):int(src*SR) + n].astype(float).copy()*g
    if t0 > 0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if t1 < D: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    P[i0:i0 + n] += y
env = np.interp(np.arange(N)/SR, [0, b(-1), b(0), D], [1.35, 1.35, 1., 1.]); P *= env[:, None]; P *= .19/np.sqrt((P**2).mean())
X = P + np.stack([s.S, s.S], 1)*.60; X = np.tanh(X*1.1)/np.tanh(1.1); n = int(.04*SR); X[-n:] *= np.linspace(1, 0, n)[:, None]; wavfile.write('/home/claude/neon2/out3/8.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 2)*SR]**2).mean())), 2) for i in range(0, 60, 2)])
