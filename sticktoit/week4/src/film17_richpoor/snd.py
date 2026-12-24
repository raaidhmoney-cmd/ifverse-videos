"""kiravale phonk, uncut from its first beat: 29.5-32 its own hole = lightning, 32 drop = he lifts his father, 60-64 hole = the finger, 64 drop = up."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
s = Snd(DUR)
def breath(x, g=.16): s.noise(x, x + .28, g, 500, 2100, .05, .2)
def strain(x, d, g=.18): s.tone(x, d, 64, 96, g, 'saw', dec=.5)
def steps(x, n=3, g=.5, d=.16): [s.ev('step', x + d*i, g) for i in range(n)]
def fall(x, g=1.): s.evs([('thud', x, 1.*g), ('impact', x, .6*g), ('clank', x + .03, .5*g)])
def thunder(x, g=1.): s.evs([('impact', x, 1.2*g)]); s.noise(x, x + 1.5, .30*g, 40, 420, .01, 1.2)
s.ev('whoosh', 0, .7); fall(b(.95)); steps(b(1.1), 4, .5, .15); s.ev('pop', b(3.0), .5); s.evs([('whoosh', b(4.35), .7), ('clank', b(5.2), .5)]); s.ev('ding', b(5.6), .5); s.noise(b(5.4), b(7.0), .10, 90, 700, .2, .2); s.ev('clank', b(4.2), .4); s.ev('pop', b(4.4), .6); steps(b(5.3), 3, .4, .16); s.evs([('whoosh', b(7.6), .5)]); fall(b(8.35), .9); s.noise(b(8.4), b(12), .10, 90, 900, .3, .4); [s.ev('tick', b(9.9) + .11*i, .35) for i in range(16)]
s.ev('whoosh', b(12), .4); [s.ev('thud', b(13.5) + .1*i, .35) for i in range(5)]; [s.noise(b(12.3) + .19*i, b(12.3) + .19*i + .10, .05, 2200, 7000, .01, .05) for i in range(14)]; s.noise(b(12), b(21), .04, 900, 6500, .2, .2); [s.ev('thud', b(x), .45) for x in (15.8, 16.3, 16.8, 17.3)]; s.evs([('pop', b(16.5), .7), ('whoosh', b(15.4), .35)]); s.evs([('ding', b(18.05), .8), ('pop', b(18.05), .6)])
s.ev('whoosh', b(21), .4); [s.ev('step', b(21 + 1.02*i), .8) for i in range(9)]; [breath(b(21.5 + 2*i), .12) for i in range(4)]; s.evs([('whoosh', b(25), .5), ('thud', b(25.7), .9)]); strain(b(25.7), .5, .14)
thunder(b(30)); s.evs([('thud', b(31.5), 1.1)]); s.noise(b(30), b(74), .06, 900, 6500, .1, 1.5); s.heart(b(30.7), 1.); s.heart(b(31.4), 1.)
[thunder(b(x), .7) for x in (33, 40, 46, 52)]; [s.ev('beep', b(32.8) + .5*i, .14) for i in range(3)]; strain(b(34.9), .6, .24); s.ev('thud', b(36), .8); [s.evs([('step', b(37 + .66*i), .8), ('thud', b(37 + .66*i), .3)]) for i in range(30)]; [breath(b(38 + 1.32*i), .11 + .008*i) for i in range(14)]; [s.ev('thud', b(x), .55) for x in (38.3, 43.1, 47.9)]
thunder(b(57.1), .9); s.ev('whoosh', b(57.4), .7); fall(b(58.7), 1.1); [s.heart(b(x), 1.2) for x in (59.6, 60.5, 61.4, 63.2)]; breath(b(60.1), .22); s.ev('ding', b(62), .6); s.ev('riser', b(64) - 1.2, 1.); strain(b(63.1), .4, .26)
s.evs([('impact', b(64), 1.3), ('thud', b(64), 1.)]); [s.evs([('step', b(64.3 + .27*i), .9), ('thud', b(64.3 + .27*i), .3)]) for i in range(23)]; steps(b(71), 6, .6, .17); s.ev('ding', b(72.6), .5)
steps(b(74.4), 6, .7, .14); s.evs([('impact', b(76.4), 1.3), ('clank', b(76.4), 1.1), ('ding', b(76.4) + .02, .5), ('thud', b(77.2), .9)]); [s.ev('tick', b(76.5) + .05*i, .5) for i in range(9)]; s.ev('pop', b(78), .6); [s.ev('step', b(82 + .62*i), .7) for i in range(8)]
[s.ev('tick', b(87.1) + .11*i, .3) for i in range(7)]; fall(b(89.65), .8); s.ev('ding', b(91), .5); [s.ev('tick', b(92.8) + .10*i, .35) for i in range(14)]
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/81938778*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); Pm = q[:N].astype(float).copy(); Pm *= .205/np.sqrt((Pm**2).mean()); X = Pm + np.stack([s.S[:N]]*2, 1)*.60; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/D.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(44)])
