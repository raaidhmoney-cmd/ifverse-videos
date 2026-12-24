"""FUNK UNIVERSO: loud from frame 1 (its loudest part), its own hole while he lifts (40-48), the drop when the rock breaks loose (48)."""
import sys; sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
import glob
s = Snd(DUR)
for j in range(4): s.evs([('impact', b(j) + .0, 1.5), ('thud', b(j) + .02, 1.4), ('clank', b(j) + .03, .5), ('whoosh', max(0, b(j) - .30), .9)])
[s.ev('step', b(x), .35) for x in np.arange(.5, 6, .75)]
s.ev('whoosh', b(6), 1.); [s.ev('step', x, .6) for x in np.arange(b(6.1), b(12), .165)]; s.noise(b(6), b(12.2), .16, 700, 5200, .1, .1); s.noise(b(6), b(10), .14, 60, 260, .1, .8); [s.ev('thud', b(x), .55) for x in np.arange(6.4, 12, .6)]
s.horn(b(6.6), .16, .16); s.horn(b(7.0), .3, .16); s.noise(b(12.0), b(12.5), .30, 1500, 7000, .02, .2); s.evs([('clank', b(13.05), 1.2), ('whoosh', b(13.1), 1.3), ('impact', b(13.1), .8)]); s.tone(b(13.2), b(1.2), 900, 160, .30, dec=1.)
for a, w_, r_ in AT: s.evs([('whoosh', b(a) - .06, 1.2), ('impact', b(w_), 1.1), ('clank', b(w_), .7), ('whoosh', b(w_ + .1), 1.), ('impact', b(r_), 1.6), ('thud', b(r_) + .03, 1.4)]); s.noise(b(w_), b(w_ + .7), .22, 900, 5000, .01, .25); s.tone(b(a - .5), .22, 90, 150, .3, 'saw', dec=2.)
s.evs([('pop', b(28.6), .5), ('click', b(28.4), .9)]); [s.ev('ding', b(22.4 + 2*j), .28) for j in range(4)]; s.noise(b(24.4), b(26.4), .16, 2200, 9000, .25, .3); s.noise(b(28.2), b(30.2), .13, 300, 1100, .4, .2); [s.tone(b(x), .09, 2300, 3100, .10, dec=6) for x in (29.3, 29.5, 29.8)]
s.tone(b(30.8), .5, 60, 84, .24, 'saw', dec=.6); s.evs([('impact', b(31.9), 1.2), ('thud', b(31.9), 1.2)]); s.tone(b(32.7), .6, 60, 98, .28, 'saw', dec=.5); [s.evs([('thud', b(x), .7), ('clank', b(x), .22)]) for x in range(34, 46)]; [s.heart(b(x), 1.1) for x in (40, 42, 44, 45, 46, 47)]; s.tone(b(46), b(1.9), 55, 120, .28, 'saw', dec=.15); s.ev('riser', b(48) - 1.5, 1.2)
s.evs([('impact', b(48), 1.5), ('whoosh', b(48), 1.4), ('whoosh', b(48.7), 1.), ('impact', b(49), 1.8), ('clank', b(49), 1.2), ('clank', b(49.25), .7)]); s.noise(b(49), b(51), .40, 700, 6500, .004, .7); [s.ev('thud', b(50 + .23*j), .5) for j in range(8)]; [s.heart(b(x), .9) for x in (51, 52, 53, 54)]; s.evs([('pop', b(52.3), .9), ('ding', b(52.4), .6)])
[s.ev('step', b(x), .6) for x in np.arange(54.8, 60.8, .575)]; [s.ev('step', x, .8) for x in np.arange(b(60.9), DUR - .1, .17)]; s.ev('whoosh', b(60.8), 1.)
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/a7f71fd9*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2); N = s.N; Pm = np.zeros((N, 2)); xf = int(.008*SR); g_ = lambda n: .04 + BT*n
for k0, k1, src, g in ((0, 40, g_(192), 1.), (40, 48, g_(152), 1.25), (48, END, g_(160), 1.05)):
    i0 = int(b(k0)*SR); m = min(int(b(k1 - k0)*SR) + xf, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g; m = len(y)
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < END: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .205/np.sqrt((Pm**2).mean()); X = Pm + np.stack([s.S]*2, 1)*.38; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/Q.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(int(DUR))])
