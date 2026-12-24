"""FUNK ESTRANHO: loud from the first frame, a breath before the work (7.2 s), a hole at the empty mirror, drop on the year (13.6 s)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.signal import butter, sosfilt
s = Snd(DUR)
def laugh(a, z, g=.12): s.noise(a, z, g*.5, 300, 2600, .1, .2); [s.noise(x, x + .11, g*1.7, 500, 1900, .02, .07) for x in np.arange(a, z - .12, .18)]
def wind(a, z, g): s.noise(a, z, g, 180, 900, .05, .5); s.noise(a, z, g*.6, 900, 4200, .08, .6); s.tone(a, z - a, 260, 520, g*.22, dec=.8)
for K_, T_ in ((KI, 1.35), (K2, 1.8)): s.evs([('door', K_, 1.1), ('impact', K_, 1.), ('clank', K_, .5)]); wind(K_, K_ + T_, .42)
s.evs([('impact', b(3.4), .9), ('thud', b(3.4), 1.), ('thud', b(4.4), .6), ('whoosh', b(5) - .1, .4), ('ding', b(6), .5), ('riser', b(8.7) - .8, .5), ('impact', b(8.7), 1.), ('ding', b(8.7) + .03, .5)]); laugh(b(11), b(14), .15)
s.evs([('whoosh', b(14.2), .4), ('clank', b(14.8), .4), ('clank', b(15.35), .9), ('thud', b(15.35), 1.1), ('no', b(15.5), .3)]); s.heart(b(16.6), .8); s.heart(b(17.4), .7); s.ev('riser', b(18) - .7, .5)
[s.ev('impact', b(18 + 2*i), .8 if i else 1.1) for i in range(5)]; [s.noise(b(18.2 + i), b(18.2 + i) + .2, .10, 600, 2200, .05, .12) for i in (0, 1)]; [s.ev('pop', b(20.2) + .15*i, .4) for i in range(5)]; [s.ev('step', b(22) + .16*i, .6) for i in range(5)]; [s.ev('clank', b(24.3 + .5*i), .35) for i in range(4)]; s.noise(b(26.2), b(27.8), .06, 200, 900, .4, .4)
[s.heart(b(x), 1.) for x in (28.6, 29.9, 31.2, 32.4)]; s.evs([('no', b(28.5), .35), ('step', b(31.2), .8), ('step', b(31.8), .8), ('clank', b(32.6), .5), ('ding', b(32.9), .5), ('riser', b(34) - .9, .9)])
for i in range(6): s.evs([('impact', b(34 + i), 1.05), ('thud', b(34 + i), .9), ('clank', b(34 + i), .45 if i % 2 == 0 else .1), ('whoosh', b(34 + i) - .08, .5)])
s.evs([('whoosh', b(40), .5), ('thud', b(40.8), 1.1), ('ding', b(40.8), .6), ('impact', b(42.5), .7)]); [s.ev('whoosh', K2 + .1 + .1*i, .6) for i in range(3)]; s.evs([('thud', b(46.6), 1.), ('impact', b(46.6), .7), ('step', b(47.6), .8), ('clank', b(48.9), .7), ('thud', b(49.1), .9)])
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/f049*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.008*SR); g_ = lambda n: .388 + .4*n
for k0, k1, src, g in ((0, 14, g_(21), 1.), (14, 18, g_(65), 1.7), (18, 28, g_(100), 1.), (28, 34, g_(67), 1.8), (34, 50, g_(180), 1.08)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 50: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .21/np.sqrt((Pm**2).mean()); X = Pm + np.stack([s.S[:N]]*2, 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.03*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/S.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[int(i*SR/2):int((i + 1)*SR/2)]**2).mean())), 2) for i in range(40)])
