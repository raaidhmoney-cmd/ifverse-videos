"""FUNK DE BELEZA: loud, one beat of air, drop on the second charge (16), under water (22), build, the biggest drop when a hundred people pull (33)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.signal import butter, sosfilt
s = Snd(DUR)
def crowd(a, z, g, f=.25): s.noise(a, z, g, 300, 2600, f, .3); s.noise(a, z, g*.6, 700, 1500, f, .3)
def panic(a, z, g=.08): crowd(a, z, g); r = np.random.default_rng(int(a*100)); [s.tone(x, .30, f_, f_*.8, g*.55, 'saw', dec=5) for x in np.arange(a, z, .17) for f_ in (r.uniform(330, 760),)]
def splsh(t, g=1.): s.noise(t, t + .55, .30*g, 700, 6500, .01, .48); s.noise(t, t + .30, .26*g, 120, 900, .005, .26)
def slam(t, g=1.): s.evs([('impact', t, g), ('thud', t, 1.1*g), ('clank', t + .01, .8*g)]); s.tone(t, 1.1, 118, 92, .30*g, 'saw', dec=4.5); splsh(t, .5*g)
s.noise(0, b(22), .085, 500, 5200, .02, .3); s.noise(0, b(22), .10, 60, 260, .02, .3); panic(0, b(5)); [splsh(b(q), .55) for q in (0, .5, 1, 1.5, 2)]; slam(.0, .7); [s.ev('alarm', b(q), .28) for q in (0, 2, 4)]
[splsh(b(5) + .30*i, .22) for i in range(4)]; panic(b(5), b(9), .035); s.evs([('no', b(7.1), .5), ('no', b(7.9), .5), ('whoosh', b(9.1) - .1, .9), ('thud', b(9.1), .8)]); splsh(b(9.1), .8); [splsh(b(9.7) + .24*i, .24) for i in range(3)]
s.heart(b(11.1), .8); s.heart(b(12.8), .8); s.evs([('step', b(12), .9), ('ding', b(12) + .03, .35)]); s.noise(b(12), b(12) + .4, .13, 1500, 6000, .05, .3)
for i, x in enumerate(BG): slam(x, .85 + .08*i); s.ev('whoosh', x - .38, .7); splsh(x + .45, .4)
[s.noise(x, x + .11, .15, 500, 1900, .02, .07) for x in np.arange(b(14) + .25, b(15.2), .17)]; s.ev('riser', b(16) - 1.0, .6)
s.noise(b(22), b(26), .16, 50, 260, .05, .1); splsh(b(22), .9); [s.heart(b(x), 1.1) for x in (22.4, 23.3, 24.2, 25.1)]; r = np.random.default_rng(4); [s.tone(b(22) + x, .09, f_, f_*1.7, .10, dec=22) for x in np.sort(r.uniform(0, 2.2, 26)) for f_ in (r.uniform(260, 620),)]; [s.noise(b(23.3 + .5*i), b(23.3 + .5*i) + .3, .12, 400, 2200, .06, .2) for i in range(4)]; s.evs([('ding', b(25.1), .8), ('impact', b(25.1), .6)])
splsh(b(26), .9); [s.ev('clank', b(26.4) + .12*i, .35) for i in range(5)]; s.tone(b(27), .9, 60, 96, .24, 'saw', dec=.4); s.evs([('clank', b(28), .9), ('impact', b(28), .7), ('ding', b(28) + .03, .4)]); s.heart(b(29.4), 1.); s.heart(b(30), .8)
[splsh(b(30.3) + .2*i, .25) for i in range(2)]; s.evs([('clank', b(30.3) + .62, .6), ('thud', b(30.3) + .62, .6), ('clank', b(31.1) + .62, .6), ('thud', b(31.1) + .62, .6)]); [splsh(b(32) + .07*i, .3) for i in range(6)]; crowd(b(32), b(39), .10, .2); s.ev('riser', b(33) - 1.3, 1.)
for i, x in enumerate(HV): slam(x, 1.); s.tone(x, .5, 150, 120, .20, 'saw', dec=3); s.noise(x, x + .32, .22, 220, 1100, .03, .2)
s.noise(b(38.4), b(41.5), .34, 200, 6000, .05, 1.2); s.noise(b(38.4), b(40.5), .28, 40, 220, .05, .8); s.ev('impact', b(39), 1.1); crowd(b(40.6), b(45), .14, .4); s.evs([('impact', CRK, .9), ('clank', CRK, .9), ('ding', CRK + .04, .7)])
[s.ev('step', b(44.7) + .15*i, .5) for i in range(16)]; [s.ev('thud', b(45.2) + .17*i, .30) for i in range(13)]; s.evs([('thud', b(49.1), 1.), ('impact', b(49.1), .9), ('clank', b(49.1), .5)])
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/816f*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.010*SR); A = 18.143; B = 90.640
for k0, k1, src, g in ((0, 22, A, 1.), (22, 33, B - 11*BT, 2.0), (33, 50, B, 1.05)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 50: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .205/np.sqrt((Pm**2).mean()); tt = np.arange(N)/SR; low = sosfilt(butter(2, 300/(SR/2), 'low', output='sos'), Pm, axis=0)
k = np.interp(tt, [b(11), b(11.3), b(15.9), b(16), b(22), b(22.1), b(25.1), b(26.2)], [0, .75, .75, 0, 0, .92, .85, 0])[:, None]; Pm = Pm*(1 - k) + low*k
X = Pm + np.stack([s.S, s.S], 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.03*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/O.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[int(i*SR/2):int((i + 1)*SR/2)]**2).mean())), 2) for i in range(int(DUR*2))])
