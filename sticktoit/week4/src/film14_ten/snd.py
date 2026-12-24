"""FUNK UNIVERSO (slowed) under a talk: 79.2 s builds into its hole exactly at "I'll wait"; drop at D1; hole; the big drop on "Now." """
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
from scipy.io import wavfile as _wf
from scipy.signal import butter, sosfilt, resample_poly
s = Snd(DUR); r = np.random.default_rng(2)
bp = lambda x, lo, hi: sosfilt(butter(2, hi/(SR/2), 'low', output='sos'), sosfilt(butter(2, lo/(SR/2), 'high', output='sos'), x))
def knock(t, g=1.): s.tone(t, .10, 210, 120, .75*g, dec=38); s.noise(t, t + .05, .5*g, 300, 1800, .002, .04)
[knock(x) for x in (.02, .17, .32)]; s.ev('door', .44, .7); s.tone(.46, .5, 300, 420, .05, 'saw', dec=3)
s.noise(0, 16.1, .055, 1500, 7500, .02, .2); s.noise(19.4, 20., .055, 1500, 7500, .05, .1); s.noise(21.6, b1(6.5), .055, 1500, 7500, .1, .2); s.noise(33.8, 40.6, .055, 1500, 7500, .2, .2)
[s.ev('step', x, .55) for x in (3.4, 3.7, 4.0, 4.3, 4.55)]; s.ev('whoosh', 5.5, .25); s.ev('whoosh', 7.45, .5); s.evs([('thud', 9.55, .6), ('thud', 11.06, .8)]); [s.heart(x, .55) for x in (13.75, 15.75)]; s.noise(15.0, 16.4, .30, 40, 260, .08, 1.1)
for i, x in enumerate(BF): s.evs([('clank', x + .12, .7), ('thud', x + .16, .9)]); s.noise(x - .35, x, .06, 2000, 6000, .1, .05)
s.noise(16.1, 19.4, .03, 2500, 7000, .1, .1); [s.tone(x, .12, 2600, 3300, .05, dec=14) for x in (16.3, 16.45, 18.2, 18.35)]; s.noise(20., 21.6, .10, 500, 3000, .2, .3); [s.tone(20.62 + .12*i, .5, 1900, 1880, .14, dec=9) for i in (0, 1)]
s.evs([('step', 21.75, .6), ('thud', 21.95, .4), ('riser', D1 - 1.45, .7)])
s.evs([('impact', D1, 1.), ('thud', D1, 1.), ('whoosh', b1(.6), .7), ('impact', b1(1.), .7), ('click', b1(1.2), 1.), ('whoosh', b1(2) - .1, .6)]); s.noise(b1(2), b1(4), .12, 900, 7000, .03, .05); [s.ev('tick', b1(2) + .1*i, .35) for i in range(12)]; [s.noise(b1(4) + .13*i, b1(4) + .13*i + .07, .05, 2500, 6500, .01, .04) for i in range(12)]; s.ev('whoosh', b1(7.4), .5); [s.noise(b1(11) + .19*i, b1(11) + .19*i + .10, .10, 2500, 7000, .01, .05) for i in range(7)]
s.evs([('impact', b1(13) + .09, 1.2), ('thud', b1(13) + .09, 1.2), ('no', b1(13) + .15, .4)]); [s.heart(x, .8) for x in (33.9, 35.95, 37.1)]; s.evs([('whoosh', 39.1, .5), ('riser', 39.55 - 1.0, .4)])
P0 = 39.55 + 3.6*BT; s.ev('impact', 39.55, .8); [s.noise(39.55 + 1.6*BT + .16*i, 39.55 + 1.6*BT + .16*i + .1, .10, 2500, 7000, .01, .05) for i in range(6)]; s.evs([('impact', P0 + .09, 1.), ('thud', P0 + .09, 1.), ('ding', P0 + .12, .8)])
s.noise(42.9, D2, .10, 60, 500, .5, .2); s.tone(43.0, .10, 1100, 1100, .16, dec=5); s.tone(46.22, .10, 900, 900, .13, dec=5); [s.heart(x, .9) for x in (46.0, 47.0, 47.75)]
s.noise(D2, 52.3, .40, 60, 900, .8, .9); s.noise(D2, 52.3, .22, 900, 5000, 1.2, .9); s.evs([('impact', D2, 1.2), ('thud', D2, 1.2), ('riser', LO - 1.5, .8), ('impact', LO, 1.), ('whoosh', LO, 1.)]); s.noise(52.2, 58.7, .07, 200, 1500, .6, .6); s.ev('ding', 57.5, .5); s.ev('whoosh', 58.7 - .1, .8); s.noise(58.7, DUR, .16, 100, 1200, .1, .2)
# voices
VX = np.zeros(int(DUR*SR) + SR); act_ = np.zeros_like(VX)
for n_, (t0, w_) in VO.items():
    rt, x = _wf.read(f'/home/claude/neon2/ten/vo/{n_}.wav'); x = x.astype(float); x = x.mean(1) if x.ndim > 1 else x; x /= 32768.; x = resample_poly(x, SR, rt) if rt != SR else x; x *= .15/np.sqrt((x[np.abs(x) > .02]**2).mean())
    if w_ == 2: x = np.tanh(bp(x, 450, 2900)*6.)*.26 + r.normal(0, .008, len(x))
    else: d = int(.023*SR); y = np.concatenate([x, np.zeros(int(.35*SR))]); [y.__setitem__(slice(d*k, d*k + len(x)), y[d*k:d*k + len(x)] + x*g) for k, g in ((1, .16), (2, .11), (3, .08), (5, .05), (8, .03))]; x = y
    i0 = int(t0*SR); VX[i0:i0 + len(x)] += x[:len(VX) - i0]; act_[max(0, i0 - int(.06*SR)):i0 + len(x)] = 1
VX = VX[:int(DUR*SR)]; act_ = act_[:len(VX)]; k_ = np.exp(-1/(SR*.07)); from scipy.signal import lfilter; duck = lfilter([1 - k_], [1, -k_], act_)
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/de28*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.012*SR); A = 103.866; B = 124.628
for a, z, src, g in ((0, D1, A - D1, .95), (D1, b1(13) + .06, A, 1.), (33.9, 39.55, 66., 1.3), (39.55, 47.85, B - (D2 - 39.55), 1.), (D2, DUR, B, 1.)):
    i0, m = int(a*SR), int((z - a)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if a: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if z < DUR: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
ref = np.sqrt((Pm[int(D1*SR):int((D1 + 8)*SR)]**2).mean()); Pm *= .20/ref; tt = np.arange(N)/SR; low = sosfilt(butter(2, 420/(SR/2), 'low', output='sos'), Pm, axis=0)
k = np.interp(tt, [0, 16, 22, 22.5, 33.85, 33.9, 39.3, 39.55, 42.8, 43.1, 47.8, D2 - .01, D2, 56.9, 57.3, 58.6, 58.7], [.85, .75, .25, 0, 0, .8, .4, 0, 0, .85, .85, .85, 0, 0, .7, .7, 0])[:, None]; Pm = Pm*(1 - k) + low*k
Pm *= (1 - np.interp(tt, [0, D1, D1 + .01, DUR], [.42, .42, .62, .62])*duck)[:, None]; Pm *= np.interp(tt, [0, .5, 22, D1, 52.4, 52.7, 56.9, 57.4, 58.65, 58.7], [.9, .75, .8, 1, 1, .8, .8, .75, .75, 1])[:, None]
E_ = s.S[:N]*.55*(1 - .45*duck); X = Pm + np.stack([E_, E_], 1) + VX[:N, None]*1.25; X = np.tanh(X*1.05)/np.tanh(1.05); e = int(.12*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/T.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16))
R_ = lambda x, a, z: 20*np.log10(np.sqrt((x[int(a*SR):int(z*SR)]**2).mean()) + 1e-6); print('voice over the rest, dB:', {n_: round(float(R_(VX*1.25, t0 + .1, t0 + len(ENV[n_])/60) - R_(Pm.mean(1) + E_, t0 + .1, t0 + len(ENV[n_])/60)), 1) for n_, (t0, _) in VO.items()})
