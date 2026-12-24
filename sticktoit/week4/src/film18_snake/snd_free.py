"""FUNK UNIVERSO: loud from frame 1, a gulp of silence, drop when the four wake up inside (4), a hole at the teeth (56-60), the biggest drop when the mouth opens (60)."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
s = Snd(DUR)
def roar(x, d, g=.3): s.noise(x, x + d, g, 60, 700, .05, .4); s.noise(x, x + d, g*.6, 2500, 8000, .05, .3); s.tone(x, d, 70, 44, g*.8, 'saw', dec=.7)
def strain(x, d, g=.18): s.tone(x, d, 64, 96, g, 'saw', dec=.5)
def steps(a, z, d, g): [s.ev('step', x, g) for x in np.arange(a, z, d)]
HK = Snd(DUR); s_ = s; s = HK                                # the chase, on its own clock
steps(0, b(3.2), .115, .45); [s.evs([('whoosh', max(0, b(x - .42)), .7), ('impact', b(x), 1.2), ('clank', b(x), .8), ('thud', b(x + .06), 1.)]) for x in (.62, 1.62, 2.62)]; [s.tone(b(x + .22), .16, 260, 90, .4, 'sine', dec=.7) for x in (.62, 1.62, 2.62)]
strain(b(3.35), .5, .22); s.evs([('thud', b(3.3), .8), ('impact', b(4.62), 1.4), ('clank', b(4.62), .9), ('thud', b(4.66), 1.2)]); s.tone(b(4.76), .16, 240, 70, .5, 'sine', dec=.8)
s = s_; s.ev('impact', b(4), 1.)
steps(b(4.4), b(12), .15, .28); [s.ev('step', b(x), .6) for x in np.arange(4.5, 12.5, .5)]
s.evs([('whoosh', b(11.4), .8), ('impact', b(12.4), 1.), ('thud', b(12.8), .8)]); roar(b(12.2), .7, .16); s.evs([('thud', b(13.6), .7)])
steps(b(14.5), b(21), .20, .28); s.noise(b(21.2), b(26.4), .34, 200, 3800, .35, .9); s.evs([('whoosh', b(21.2), .9), ('impact', b(22.1), 1.), ('impact', b(23.1), .8)])
steps(b(26.5), b(32), .22, .3); [s.evs([('thud', b(32.3 + .48*i), .8), ('clank', b(32.4 + .48*i), .35), ('whoosh', b(32.2 + .48*i), .4)]) for i in range(8)]; roar(b(32.2), 1.5, .14); s.ev('impact', b(36), .9); [(s.tone(b(x), .12, 300, 620, .5, 'sine', dec=.5), s.ev('pop', b(x), .8), s.ev('thud', b(x + .62), .9)) for x in (37.5, 39., 40.5)]; s.noise(b(16.4), b(20), .16, 600, 5000, .4, .6); [s.ev('pop', b(16.8 + .28*i), .4) for i in range(11)]; steps(b(36.6), b(42.6), .22, .3)
def oink(x, g=.4): s.tone(x, .13, 520, 300, g, 'saw', dec=.5); s.tone(x + .15, .16, 460, 240, g, 'saw', dec=.5)
oink(b(42.7)); [s.evs([('thud', b(x), .9), ('pop', b(x), .6)]) for x in (43.3, 44.8, 46.2, 46.9)]; s.evs([('thud', b(46.2), 1.3), ('impact', b(46.2), .9)]); s.noise(b(46.2), b(46.7), .3, 200, 1400, .01, .3); oink(b(48.2), .3); s.noise(b(49.2), b(53), .22, 3000, 9000, .8, .8); [s.ev('beep', b(x), .16) for x in (47.8, 48.6, 49.4, 50.2)]; oink(b(49.7), .55); oink(b(50.4), .4); [s.ev('pop', b(49.4 + .25*i), .4) for i in range(12)]; s.tone(b(51.0), .5, 700, 980, .3, 'saw', dec=.6); s.evs([('impact', b(51.8), 1.), ('thud', b(52.0), .8), ('pop', b(52.5), .8)]); s.ev('beep', b(53.1), .2); steps(b(50), b(55), .22, .22)
[s.ev('thud', b(55 + .26*i), .5) for i in range(9)]; [s.heart(b(x), 1.2) for x in (56, 57, 58, 59)]; [strain(b(x), .38, .26) for x in (56, 57, 58, 59)]; s.ev('riser', b(60) - 1.5, 1.)
s.evs([('impact', b(60), 1.4), ('thud', b(60), 1.), ('impact', b(61), .9), ('impact', b(61.6), 1.), ('whoosh', b(62), .7), ('thud', b(62.8), 1.), ('ding', b(63), .7)]); roar(b(60), 1.0, .26); s.evs([('clank', b(63.6), .7), ('thud', b(63.6), .9)]); steps(b(66), b(74), .22, .3); [s.ev('thud', b(64.5 + .26*i), .5) for i in range(8)]; s.evs([('whoosh', b(67.2), 1.), ('impact', b(67.3), 1.2)]); s.tone(b(67.3), b(2.1), 900, 90, .42, 'sine', dec=1.6); s.evs([('impact', b(69.45), 1.3), ('thud', b(69.5), 1.1)]); s.noise(b(69.4), b(71.5), .28, 1500, 8000, .02, .8); [s.ev('pop', b(70 + .3*i), .5) for i in range(8)]
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/81938778*')[0], "-af", "atempo=0.98379", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = np.zeros((N, 2)); xf = int(.008*SR); g_ = lambda n: BT*n
OFN = int(BT*SR); SS = HK.S[:N].copy(); SS[OFN:] += s.S[:N - OFN]
for k0, k1, src, g in ((0, 57, g_(64), 1.), (57, 61, g_(124), 1.3), (61, 75, g_(128), 1.05)):
    i0, m = int(b(k0)*SR), int(b(k1 - k0)*SR) + xf; m = min(m, N - i0); y = q[int(src*SR):int(src*SR) + m].astype(float).copy()*g
    if k0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if k1 < 75: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    Pm[i0:i0 + m] += y
Pm *= .205/np.sqrt((Pm**2).mean()); X = Pm + np.stack([SS]*2, 1)*.40; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/Nf.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(33)])
