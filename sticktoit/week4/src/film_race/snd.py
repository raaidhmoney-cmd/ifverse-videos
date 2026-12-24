"""ELECTROSOULS from 7.47 s so that its drop (39.37) lands on b0; its own silence cut to 8 beats. Plus a sound on every hit."""
import sys, glob, subprocess, numpy as np
sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
s = Snd(DUR); ST = b(-52.6)
def crowd(t0, t1, g): s.noise(t0, t1, g, 300, 2600, .15, .3); s.noise(t0, t1, g*.6, 700, 1500, .2, .3)
crowd(0, ST, .10); crowd(ST, b(-49), .04); [s.ev('step', .16*i, .5) for i in range(9)]; s.evs([('thud', ST, 1.), ('impact', ST, .8), ('no', ST + .1, .2)]); [s.evs([('whoosh', b(k) - .12, .9)]) for k in (-51.5, -51, -50.5)]; s.ev('pop', b(-51.5), .6); s.heart(b(-49.8), .9)
s.ev('whoosh', b(-49) - .1, .7); [s.ev('step', b(-49) + .2*i, .4) for i in range(9)]; s.evs([('pop', b(-46.3), .9), ('thud', b(-46.3), .6)])
s.noise(b(-45), b(-42), .06, 1200, 7000); s.noise(b(-44.6), CR, .16, 80, 420, .9, .02); s.horn(b(-43.6), .75, .30); s.evs([('whoosh', b(-43.3), .9), ('impact', CR, 1.), ('thud', CR, 1.), ('clank', CR + .03, .8)]); s.tone(CR + .1, 1.3, 2400, 2380, .10, dec=1.5)
[s.ev('beep', b(-41.4 + 1.2*i), .22) for i in range(2)]; [s.ev('step', b(-41.1) + .3*i, .4) for i in range(3)]; s.evs([('thud', b(-39.2), 1.), ('impact', b(-39.2), .6)])
for x in FALL: s.evs([('thud', x + .2, .9), ('clank', x + .22, .5)])
s.evs([('impact', ONE, .9), ('thud', ONE, 1.), ('ding', ONE + .05, .35)])
s.noise(b(-30), b(-28), .07, 1200, 7000, .05, .05); [s.evs([('whoosh', b(k) - .06, .6), ('thud', b(k), .8)]) for k in (-30, -28, -26, -24)]; [s.ev('step', b(-30) + .18*i, .5) for i in range(5)]; s.ev('thud', b(-28) + .46, .9); [s.ev('clank', b(-26) + .24*i, .3) for i in range(4)]; [s.ev('step', b(-24) + .19*i, .5) for i in range(5)]
s.evs([('tick', b(-21.8), .6), ('impact', GUN, 1.), ('thud', GUN, .8), ('whoosh', GUN + .1, .7)]); crowd(GUN, b(-16.5), .06); [s.ev('clank', b(-19) + .42*i, .25) for i in range(5)]
[s.evs([('step', b(-16) + .5*i, .55), ('clank', b(-16) + .5*i + .25, .28)]) for i in range(6)]; s.noise(b(-14), b(0), .05, 50, 180, 1.2, .4); s.horn(b(-11), .3, .2); s.horn(b(-10.2), .3, .2); s.evs([('thud', b(-8.9), 1.), ('impact', b(-8.9), .8), ('clank', b(-8.85), .6)])
[s.heart(b(k), 1.) for k in (-7.4, -6, -4.6, -3.2, -1.8, -.8)]; s.ev('ding', b(-4.2), .35); s.ev('riser', b(-2.2), .8); s.ev('click', b(-2.6), .5)
s.evs([('impact', b(0), 1.), ('thud', b(0), 1.), ('whoosh', b(1), .8)]); [s.evs([('step', b(1) + .19*i, .5)] + ([('clank', b(1) + .19*i, .28)] if i % 2 else [])) for i in range(29)]; s.ev('whoosh', b(6), .9); s.ev('whoosh', b(9), .8); s.ev('ding', b(9.6), .3)
s.evs([('thud', FL, 1.), ('impact', FL, 1.), ('clank', FL + .02, .9)]); [s.heart(b(k), .8) for k in (15.4, 16.8, 18.2)]; s.evs([('impact', STEP1, .9), ('thud', STEP1, 1.), ('ding', STEP1 + .04, .35), ('pop', GRAB_, .8), ('thud', GRAB_, .9), ('riser', b(22), .8), ('impact', LINE, 1.), ('thud', LINE, 1.)]); [s.ev('clank', LINE + .09*i, .5) for i in range(4)]; crowd(LINE + .1, DUR, .13); s.evs([('impact', b(28), .7), ('ding', b(28) + .03, .45), ('whoosh', b(30), .8)]); [s.ev('step', b(30) + .16*i, .5) for i in range(8)]
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", glob.glob('/home/claude/neon/phonk/406091*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2)
N = int(DUR*SR); P = np.zeros((N, 2)); xf = int(.012*SR); DR = 39.37
for t0, t1, src, g in ((0, b(-8), DR - 20*BT - 48*BT, 1.5), (b(-8), b(0), DR - 8*BT, 2.4), (b(0), DUR, DR, 1.)):
    i0, n = int(t0*SR), int((min(t1, DUR) - t0)*SR) + (xf if t1 < DUR else 0); n = min(n, N - i0); y = q[int(src*SR):int(src*SR) + n].astype(float).copy()*g
    if t0 > 0: y[:xf] *= np.linspace(0, 1, xf)[:, None]
    if t1 < DUR: y[-xf:] *= np.linspace(1, 0, xf)[:, None]
    P[i0:i0 + n] += y
P *= .20/np.sqrt((P**2).mean()); X = P + np.stack([s.S, s.S], 1)*.58; X = np.tanh(X*1.1)/np.tanh(1.1); n = int(.04*SR); X[-n:] *= np.linspace(1, 0, n)[:, None]; wavfile.write('/home/claude/neon2/out3/R.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(int(DUR))])
