"""FUNK DE BELEZA slowed: loud from frame 1, far away when he is alone, drop at 20 (the first day), a hole on three fingers (36-40), the big drop when he is up (40)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.signal import butter, sosfilt
s = Snd(DUR); r = np.random.default_rng(5)
def breath(x, g=.16): s.noise(x, x + .28, g, 500, 2100, .05, .2)
def strain(x, d, g=.18): s.tone(x, d, 64, 96, g, 'saw', dec=.5)
def steps(x, n=3, g=.55, d=.16): [s.ev('step', x + d*i, g) for i in range(n)]
def laugh(a, z, g=.12): s.noise(a, z, g*.5, 300, 2600, .1, .2); [s.noise(x, x + .11, g*1.7, 500, 1900, .02, .07) for x in np.arange(a, z - .12, .18)]
for g in GO + [F0]: g > 0 and steps(g - .42, 3, .5, .14); s.evs([('thud', max(0, g + .28*BT), .9), ('thud', g + .64*BT, 1.), ('whoosh', g + .8*BT, .45), ('step', g + 1.06*BT, .6)]); strain(max(0, g + .3*BT), .35, .13)
s.ev('impact', 0, .8); s.ev('whoosh', b(8.6), .4); laugh(b(9.35), b(10.3), .10); steps(b(9.8), 4, .45, .15)
s.noise(b(10.6), b(20), .055, 900, 6500, .6, .1); s.heart(b(11.3), .7); s.heart(b(12.1), .7); s.ev('impact', b(10.2), .5)
def leapS(T0, top, g=1., n=5): h_ = T0 + 1.73*BT; [s.ev('step', x, .5*g) for x in np.arange(T0, T0 + 1.1*BT, .15) if x > 0]; s.evs([('whoosh', T0 + 1.3*BT, .5*g), ('clank', h_, .20*g), ('thud', h_, .6*g), ('thud', h_ + .62*BT, 1.*g), ('impact', h_ + .62*BT, .5*g)]); breath(h_ + .7*BT, .15*g)
[leapS(T0, 0) for T0, _ in TR]; [s.heart(b(x), .8) for x in (17, 17.8, 18.6, 19.3)]; breath(b(17.4), .2); s.ev('riser', b(20) - 1.5, .9)
a = 0.
for (kd, i), L in zip([('j', 0), ('j', 1), ('pull', 0), ('j', 2), ('j', 3), ('stone', 0), ('j', 4), ('j', 5), ('pull', 1), ('j', 6), ('j', 7)], [1.5, 1.5, 2., 1.5, 1.5, 2., 1., 1., 2., 1., 1.]):
    x = D0 + a*BT; s.evs([('impact', x, 1.1 if a == 0 else .55), ('whoosh', x - .05, .4)])
    if kd == 'j': h_ = x + (L - .5)*BT; s.evs([('thud', h_, .9), ('clank', h_, .22), ('pop', h_ + .02, .5)]); breath(h_ + .1, .12)
    else: [(s.ev('thud', x + BT*(q + (0 if kd == 'pull' else .5)), .7), strain(x + BT*q, .3, .15), breath(x + BT*(q + .5), .13)) for q in (0, 1)]
    a += L
h_ = b(36) + 1.48*BT; steps(b(36), 5, .7, .15); s.evs([('whoosh', h_ - .25, .7), ('thud', h_, 1.1), ('impact', h_, .8)]); s.evs([('whoosh', b(38.35), .5), ('tick', b(38.45), .6), ('tick', b(38.6), .5), ('tick', b(38.8), .4)]); [s.heart(b(x), 1.2) for x in (37.9, 38.6, 39.2)]; strain(b(39.3), .45, .28); s.ev('riser', D1 - 1.1, 1.)
s.evs([('impact', D1, 1.3), ('thud', D1, 1.), ('ding', D1 + .03, .5)]); steps(b(42.0), 6, .4, .19); s.evs([('thud', b(44.95), .9), ('whoosh', b(44.5), .4)]); s.evs([('whoosh', b(45.4), .5), ('impact', b(45.72), 1.), ('thud', b(45.72), 1.)]); steps(b(46.2), 8, .5, .19); s.ev('impact', b(48.8), .5)
[s.evs([('thud', b(50 + .5*i), .65), ('step', b(50 + .5*i) + .02, .5)]) for i in range(8)]; s.evs([('impact', b(54), 1.1), ('thud', b(54), .8), ('ding', b(54) + .03, .45)]); T0 = b(56.4) - .55*BT; leapS(T0, 0, .8); s.ev('ding', T0 + 1.73*BT, .4)
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/81938778*')[0], "-af", "aresample=48000,asetrate=39085,aresample=48000", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.008*SR); A0, A1 = 18.143, 90.640
for k0, k1, src, g in ((0, 10.2, 0., 1.), (10.2, 20, 10.2*BT, 1.), (20, 36, 32*BT, 1.), (36, 40, 60*BT, 1.2), (40, 60, 64*BT, 1.06)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g; m = len(y)
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 60: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .205/np.sqrt((Pm**2).mean()); tt = np.arange(N)/SR; low = sosfilt(butter(2, 520/(SR/2), 'low', output='sos'), Pm, axis=0)
k = np.interp(tt, [b(x) for x in (0, 10.1, 10.3, 16, 19.9, 20, 36, 60)], [0, 0, .75, .55, 0, 0, 0, 0])[:, None]; Pm = Pm*(1 - k) + low*k
X = Pm + np.stack([s.S[:N]]*2, 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/Lf.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(34)])
