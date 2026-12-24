"""EMPIRE cut to the film: loud, a hole, drop at beat 24, a hole after the fail, the walk at 49, breath only, the biggest drop on the lift (62)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.signal import butter, sosfilt
s = Snd(DUR); n = lambda o: b(nb(o))
def crowd(a, z, g, f=.25): s.noise(a, z, g, 300, 2600, f, .3); s.noise(a, z, g*.6, 700, 1500, f, .3)
def laugh(a, z, g=.10): crowd(a, z, g*.6); [s.noise(x, x + .11, g*1.7, 500, 1900, .02, .07) for x in np.arange(a, z - .12, .19)]
def slam(t, g=1.): s.evs([('impact', t, g), ('thud', t, g), ('clank', t + .01, .9*g)]); s.tone(t, .9, 210, 190, .16*g, dec=5)
steps = lambda a, z, d, g=.45: [s.ev('step', x, g) for x in np.arange(a, z, d)]
crowd(0, b(7), .08); s.tone(.05, .8, 70, 95, .20, 'saw', dec=.6); slam(b(2)); [s.ev('buzz', b(2) + .25 + .16*i, .55) for i in range(3)]; laugh(b(3), b(7), .08); steps(b(3.6), b(6), .22)
for x in (8, 10, 12, 14): s.ev('whoosh', b(x) - .30, .8); s.evs([('impact', b(x), .9), ('thud', b(x), 1.), ('clank', b(x) + .01, .9)])
[laugh(b(x) + .12, b(x) + .42, .09) for x in (8, 10, 12)]; s.noise(b(13), b(16), .07, 1200, 7000); s.evs([('door', b(15), 1.), ('thud', b(15), .8)]); steps(b(15.2), b(17.4), .27, .5)
slam(b(17.5), .9); s.heart(b(18.5), .6); s.tone(b(18.4), .7, 60, 85, .16, 'saw', dec=.8); s.evs([('thud', b(20) + .12, 1.), ('no', b(20), .25)]); s.heart(b(20.9), .8); s.heart(b(21.9), .9); s.tone(b(22.2), .4, 65, 110, .18, 'saw', dec=.5); s.evs([('ding', b(23), .6), ('clank', b(23), .35), ('riser', b(23) - 1.05, .7)])
s.ev('impact', b(24), 1.); s.ev('whoosh', b(24), .7); slam(b(25.7), .8); steps(b(26), b(28), .17, .5); s.noise(b(26), b(28), .08, 1200, 7000, .05, .05); [s.noise(b(28 + i) , b(28 + i) + .3, .10, 600, 2200, .05, .2) for i in (0, 1)]; slam(b(31.5), 1.); s.evs([('whoosh', b(32.2), .5), ('whoosh', b(32.7), .5), ('impact', b(33.3), .8)]); [s.ev('clank', b(34 + i), .3) for i in (0, 1)]; [s.noise(b(34.3 + i), b(34.3 + i) + .28, .10, 600, 2200, .05, .2) for i in (0, 1)]; s.ev('whoosh', b(36.7), .8); s.evs([('impact', b(37.2), .9), ('ding', b(37.2), .4)])
crowd(b(38), b(40.5), .07); s.ev('riser', b(40.5) - 1.0, .6); slam(b(40.5) + .16, 1.1); [s.ev('buzz', b(40.5) + .35 + .14*i, .6) for i in range(3)]; laugh(b(41.2), b(43.5), .13)
s.noise(b(43.5), b(49), .035, 1200, 7000, .4, .4); [s.heart(b(x), .75) for x in (43.8, 45, 46.2)]; steps(b(45), b(46), .26, .4); s.ev('ding', b(46.5), .35); s.evs([('thud', b(47.5), .8), ('step', b(47.5), .8), ('thud', b(48), 1.), ('step', b(48), .9), ('riser', b(49) - 1.0, .5)])
crowd(b(49), b(53), .07); laugh(b(49), b(52.4), .07); steps(b(49), b(51.4), .24, .5); s.evs([('impact', b(49), .7), ('clank', b(50.5) + .16, .8), ('thud', b(50.5) + .16, .6)]); s.ev('pop', b(53.6), .5); s.noise(b(53.6), b(53.6) + .3, .12, 900, 5000, .02, .2)
[s.heart(b(x), 1.) for x in (54, 55, 56, 57.6, 58.6, 59.5, 60.4, 61.2)]; s.tone(b(54.2), 1.0, 60, 100, .22, 'saw', dec=.4); s.evs([('whoosh', b(56.6), .8), ('thud', b(57), .9), ('clank', b(57), .5), ('thud', b(58.5), 1.1), ('impact', b(58.5), .7)]); s.tone(b(59), 1.1, 62, 120, .24, 'saw', dec=.3)
for x in (55, 57.7, 59.2, 60.6): s.noise(b(x), b(x) + .34, .16, 500, 2100, .06, .22)
s.ev('riser', b(62) - 1.5, 1.); s.evs([('impact', b(62), 1.2), ('thud', b(62), 1.2)]); s.noise(b(62), b(62) + 1.0, .2, 2500, 9000, .005, .9); [s.ev('ding', b(62) + .25 + .16*i, .4) for i in range(3)]; crowd(b(62), b(68), .17, .1); slam(b(65.5) + .22, 1.)
steps(b(67.5), b(68.5), .24, .4); steps(b(69.5), b(71.5), .26, .35); s.ev('clank', b(71.2), .4); s.evs([('ding', b(72.5), .6), ('clank', b(72.5), .4), ('impact', b(73.2), .5)])
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/72203*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.010*SR); A = 45.366; B = 79.850
for k0, k1, src, g in ((0, 16, 21.766, 1.05), (16, 24, 62.912, 2.2), (24, 40.5, A, 1.), (40.5, 49, B - 8.5*BT, 2.0), (49, 54, B, 1.05), (54, 62, B + 5*BT, 1.), (62, 74, A, 1.05)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 74: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .21/np.sqrt((Pm**2).mean()); tt = np.arange(N)/SR; low = sosfilt(butter(2, 320/(SR/2), 'low', output='sos'), Pm, axis=0); k = np.interp(tt, [b(53), b(54), b(62) - .01, b(62)], [0, 1, 1, 0])[:, None]; Pm = Pm*(1 - k) + low*k*.9
Pm *= np.interp(tt, [b(67), b(68), b(72.2), b(72.5), DUR], [1, .55, .55, 1., 1.])[:, None]
X = Pm + np.stack([s.S, s.S], 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.03*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/I.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[int(i*SR/2):int((i + 1)*SR/2)]**2).mean())), 2) for i in range(int(DUR*2))])
