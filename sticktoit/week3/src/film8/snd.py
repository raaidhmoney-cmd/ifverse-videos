"""FUNK UNIVERSO cut on the beat: 7.505 -> drop 15.01 ; quiet 45.03 ; the big drop 90.04. Plus a sound on every hit."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
D = 60.; s = Snd(D)
for k in (-16, -14, -12): s.evs([('thud', b(k), 1.), ('impact', b(k), .45), ('tick', b(k), .6)])
s.heart(b(-15), .8); s.heart(b(-13), .9); s.heart(b(-11.3), 1.)
def crowd(t0, t1, g): s.noise(t0, t1, g, 300, 2600, .25, .35); s.noise(t0, t1, g*.6, 700, 1500, .4, .4)
def bell(t, n=2, g=.5): [s.tone(t + .17*i, 1.1, 1180, 1176, g*.6, dec=5.) or s.tone(t + .17*i, 1.0, 1770, 1765, g*.35, dec=6.) for i in range(n)]
bell(b(-10), 2, .6); crowd(b(-10), b(5), .085); [s.ev('thud', b(k), .7) for k in (-6.9, -5.8)]; s.evs([('impact', b(-4.6), .7), ('riser', b(-2.2), .6), ('whoosh', b(0) - .3, .8)])
for k in (0, 6, 12, 18): s.evs([('whoosh', b(k) - .28, .7), ('thud', b(k), 1.), ('impact', b(k), 1.), ('thud', b(k) + .02, .8)])
s.evs([('door', b(1.1), .8), ('thud', b(1.1) + .42, 1.), ('clank', b(1.1) + .55, .5)]); [s.evs([('pop', b(7.1) + .28 + .085*i, .35), ('click', b(7.1) + .28 + .085*i, .5)]) for i in range(14)]; s.evs([('click', b(7.1) + 1.18, 1.), ('no', b(7.1) + 1.18, .35)])
crowd(b(4.6), b(7), .06); crowd(b(10.6), b(13), .035); s.noise(b(13.1), b(16.6), .055, 1200, 7000); [s.ev('step', b(13.1) + .30*j, .5) for j in range(5)]; s.noise(b(19), b(23), .065, 1200, 7000); s.heart(b(20), .7); s.heart(b(22), .7)
for k, _ in JAB: s.evs([('thud', b(k), 1.), ('impact', b(k), .55), ('whoosh', b(k) - .16, .4)])
s.evs([('riser', b(26), .4), ('impact', b(27), 1.), ('thud', b(27), 1.), ('whoosh', b(27.2), .8), ('whoosh', b(29), .6), ('impact', SL, 1.), ('thud', SL, 1.), ('clank', SL + .03, .5)]); [s.evs([('clank', b(k), .8), ('thud', b(k), .5)]) for k in OFF]; crowd(SL, b(34), .03)
for k in (34, 38): s.evs([('thud', b(k), 1.), ('tick', b(k), .6)])
[s.heart(b(k), 1.) for k in (40, 41, 42, 43, 44.2)]; s.evs([('thud', b(41), .8), ('click', b(42.6), .9), ('ding', b(43.6), .25), ('pop', b(46.1), .7), ('thud', b(46.1), .5), ('pop', b(46.8), .7), ('thud', b(46.8), .5), ('thud', b(47.4) + .22, .7), ('ding', b(48.5), .35)]); [s.ev('step', b(50) + .13*j, .6) for j in range(4)]; s.evs([('thud', b(50), .9), ('tick', b(50), .6), ('thud', b(52), 1.), ('riser', b(51.6), .8), ('pop', b(52.5), .8), ('impact', b(52.5), .6)])
s.evs([('impact', D2, 1.), ('thud', D2, 1.)]); [s.ev('clank', D2 + .10*i, .7) for i in range(5)]; s.evs([('whoosh', b(57) - .28, .8), ('impact', b(57), 1.), ('thud', b(57), 1.)])
s.noise(b(58), b(60.5), .05, 1200, 7000, .05, .05); [s.ev('step', b(58) + .20*j, .7) for j in range(6)]; [s.ev('click', b(62) + .25*j, .5) for j in range(5)]; [s.ev('step', b(66) + .26*j, .6) for j in range(5)]; [s.evs([('thud', b(74) + .10 + .17*i, .9), ('clank', b(74) + .10 + .17*i, .35)]) for i in range(6)]
for k in (61, 65, 69, 73.2, 77): s.evs([('whoosh', b(k) - .24, .6), ('impact', b(k), .9), ('thud', b(k), 1.)])
s.evs([('impact', b(70.8), 1.), ('thud', b(70.8), 1.), ('thud', b(71.4), .9), ('tick', b(71.6), .8), ('swoosh_up', b(72), .6)])
for i in range(8): s.evs([('thud', b(78 + i), 1.), ('impact', b(78 + i), .5), ('clank', b(78 + i) + .02, .3)])
crowd(b(78), b(94), .06); s.evs([('riser', b(86.2), .8), ('whoosh', b(88) - .2, 1.), ('whoosh', b(88), .7), ('impact', b(90), 1.), ('thud', b(90), 1.), ('whoosh', b(90.2), .8), ('impact', b(90) + 1.5, 1.), ('thud', b(90) + 1.5, 1.)]); [s.ev('step', b(94) + .24*j, .6) for j in range(4)]; s.evs([('pop', b(97), .7), ('ding', b(97), .4), ('swoosh_up', b(98.6), .6)])
crowd(b(94), b(99), .045); crowd(b(99), b(112), .11); s.evs([('impact', b(99), .8), ('ding', b(99) + .05, .4), ('ding', b(102.6), .3)]); bell(b(106), 3, .6); s.evs([('thud', b(107), .8), ('thud', b(108), 1.), ('pop', b(108), .8), ('pop', b(108.5), .8), ('pop', b(109), .8), ('thud', b(-4), .7), ('thud', b(-3), .7), ('riser', b(109.8), .8), ('whoosh', b(111.6) - .25, .8), ('impact', b(111.6), 1.), ('thud', b(111.6), 1.)])
f = glob.glob('/home/claude/neon/phonk/a7f71*')[0]; q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(D*SR); P = np.zeros((N, 2)); xf = int(.012*SR)
for t0, t1, src, g in ((0, b(40), 15.01 - D1, 1.), (b(40), b(54), 45.03, 1.7), (b(54), D, 90.04, 1.)):
    i0, n = int(t0*SR), int((min(t1, D) - t0)*SR) + (xf if t1 < D else 0); n = min(n, N - i0); y = q[int(src*SR):int(src*SR) + n].astype(float).copy()*g
    if t0 > 0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if t1 < D: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    P[i0:i0 + n] += y
env = np.interp(np.arange(N)/SR, [0, b(-1), b(0), D], [1.35, 1.35, 1., 1.]); P *= env[:, None]; P *= .19/np.sqrt((P**2).mean())
X = P + np.stack([s.S, s.S], 1)*.60; X = np.tanh(X*1.1)/np.tanh(1.1); n = int(.04*SR); X[-n:] *= np.linspace(1, 0, n)[:, None]; wavfile.write('/home/claude/neon2/out3/L.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 2)*SR]**2).mean())), 2) for i in range(0, 60, 2)])
