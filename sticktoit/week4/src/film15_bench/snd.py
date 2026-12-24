"""FUNK ESTRANHO: loud and far in the hook, quiet over the phone, drop at the first rep (24), a hole under the bar (48), the drop when it is up (60)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.signal import butter, sosfilt
s = Snd(DUR); r = np.random.default_rng(5)
def laugh(a, z, g=.12): s.noise(a, z, g*.5, 300, 2600, .1, .2); [s.noise(x, x + .11, g*1.7, 500, 1900, .02, .07) for x in np.arange(a, z - .12, .18)]
def breath(x, g=.16): s.noise(x, x + .28, g, 500, 2100, .05, .2)
def strain(x, d, g=.18): s.tone(x, d, 64, 96, g, 'saw', dec=.5)
slam = lambda x, g=1.: s.evs([('impact', x, g), ('thud', x, g), ('clank', x + .01, .8*g)])
laugh(0, b(6.4), .16); laugh(b(6.8), b(9), .10); [strain(b(x), .5, .15) for x in (.2, 1.9, 3.6, 5.2)]; [s.ev('click', x, .9) for x in (.1, .55, 1.2, 1.65, 2.3)]; slam(b(7.05), .9); s.ev('impact', 0, .7)
s.noise(b(9), b(11.6), .03, 200, 900, .2, .3); [s.ev('pop', b(11.7) + x, .5) for x in np.cumsum(.34*np.exp(-np.arange(16)*.16))]; laugh(b(11.6), b(16), .06); [s.heart(b(x), .6) for x in (9.6, 11, 13, 14.6)]; s.evs([('whoosh', b(15.6), .5), ('thud', b(16.2), .5)]); [s.ev('beep', b(16.5) + .16*i, .30) for i in range(4)]
[s.ev('step', b(18) + .19*i, .6) for i in range(4)]; s.evs([('click', b(20), 1.), ('ding', b(20), .25)]); strain(b(21.7), .7, .16); s.heart(b(21.9), .8); breath(b(22.4)); s.evs([('clank', b(22.8), .4), ('riser', b(24) - 1.1, .8)])
CUTK = [(4, 6), (9, 11), (14, 16), (19, 21)]
for k in range(24):
    x = D0 + k*BT; inn = any(a <= k < z for a, z in CUTK); s.evs([('impact', x, .75 if k else 1.2), ('clank', x + .02, .16 if inn else .34 + .012*k)]); inn or breath(x + .20, .11)
[s.ev('whoosh', D0 + a*BT - .06, .5) for a, z in CUTK for a in (a, z)]; [s.ev('pop', D0 + 9.3*BT + .2*i, .35) for i in range(4)]; [s.noise(D0 + 14.2*BT + .13*i, D0 + 14.2*BT + .13*i + .1, .12, 1800, 6500, .01, .06) for i in range(4)]; s.ev('impact', D0 + 15.3*BT, .6)
slam(b(49.6), .8); [strain(b(x), .7, .2) for x in (50.2, 52.0)]; [s.heart(b(x), 1.1) for x in (50, 51, 52, 53, 54, 55)]; laugh(b(51), b(53.6), .055); breath(b(54.6), .22); s.evs([('impact', ONE, .9), ('ding', ONE + .03, .5), ('clank', ONE, .4)]); strain(ONE, 1.1, .26); breath(b(58), .2); s.ev('riser', b(60) - 1.45, 1.)
for k in range(8): x = E0 + k*BT; s.evs([('impact', x, 1.1 if k == 0 else .85), ('thud', x, .7), ('clank', x + .02, .6)]); breath(x + .20, .12)
slam(b(68.5), 1.1); s.evs([('step', b(69.6), .7), ('step', b(70.2), .8), ('riser', b(71) - .8, .5), ('impact', b(71), 1.1), ('clank', b(71), 1.), ('ding', b(71) + .03, .5)]); [s.ev('tick', b(71) + .2 + .07*i, .5) for i in range(6)]
laugh(b(74), b(79.6), .15); [s.ev('click', b(x), .9) for x in (74.3, 75.4, 76.2, 77.5)]; [strain(b(x), .5, .13) for x in (74.4, 76.4, 78.4, 80)]; [s.ev('thud', b(76.2) + .27*i, .55) for i in range(6)]; s.evs([('thud', b(80.8), .7), ('clank', b(81.2), .7), ('impact', b(81.3), .9), ('whoosh', b(81.3), .5), ('ding', b(82), .4)]); strain(b(84.7), .6, .16); s.evs([('clank', b(86.2), .6), ('impact', b(87.2), 1.), ('ding', b(87.2), .7)]); breath(b(86.4))
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/f049*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.008*SR); g_ = lambda n: .388 + .4*n
for k0, k1, src, g in ((0, 9, g_(41), .95), (9, 24, g_(160), 1.45), (24, 48, g_(175), 1.), (48, 60, g_(65), 1.7), (60, 90, g_(100), 1.06)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 90: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .205/np.sqrt((Pm**2).mean()); tt = np.arange(N)/SR; low = sosfilt(butter(2, 420/(SR/2), 'low', output='sos'), Pm, axis=0)
k = np.interp(tt, [b(x) for x in (0, 9, 9.1, 16, 23.9, 24, 48, 48.1, 56, 59.9, 60, 74, 74.2, 81, 81.3)], [.45, .45, .85, .7, 0, 0, 0, .85, .85, 0, 0, 0, .6, .6, 0])[:, None]; Pm = Pm*(1 - k) + low*k; Pm *= np.interp(tt, [b(x) for x in (0, 73.9, 74.2, 81, 81.3, 90)], [1, 1, .75, .75, 1, 1])[:, None]
X = Pm + np.stack([s.S[:N]]*2, 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/G.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(36)])
