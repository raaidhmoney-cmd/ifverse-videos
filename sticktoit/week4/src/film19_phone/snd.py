"""kiravale: loud from frame 1; its own hole at 28-32 while the likes are tapped, back when he flies; thin while DISCIPLINE hangs (60-64), the drop when he goes; silence when the phone switches off, full again with the sun."""
import sys; sys.argv = ['x', 'none']
from film import *
from w import Snd, SR, wavfile
import glob
s = Snd(DUR); r = np.random.default_rng(5)
def grind(a, z, g): s.noise(b(a), b(z), g, 90, 900, .06, .2); s.noise(b(a), b(z), g*.45, 2200, 6500, .05, .2)
for a, n in SW: a_ = max(0., b(a)); s.evs([('whoosh', max(0, b(a - .15)), .85), ('thud', a_ + .10, .8)]); grind(max(0, a), a + 1.1, .22)
s.noise(0, b(72), .045, 70, 420, .02, .1)
for i in range(4):
    for a, d, hd in CL[i][1]:
        if a < DEAD.get(i, 999) and not (i == 1 and a > 27): x = max(.02, b(a + hd)); s.ev('step', x + .05, .55 if i == 2 else .35); s.ev('step', x + b(d)*.8, .5 if i == 2 else .3)
s.evs([('pop', b(6.5), .9), ('ding', b(7), .6), ('click', b(9.4), .6)]); [s.ev('clank', b(j), .35) for j in (11, 13, 15, 17, 19)]; [s.ev('pop', b(j), .25) for j in (10.8, 12.8, 14.8, 16.8, 18.8, 20.8)]
[s.noise(b(x), b(x + 1.1), .10, 120, 600, .3, .3) for x in (11, 13, 15, 17, 19)]
def shred(k): grind(k, k + 2.2, .55); s.evs([('impact', b(k), 1.3), ('clank', b(k + .2), .9), ('clank', b(k + .6), .8), ('clank', b(k + 1.), .7), ('thud', b(k + .1), 1.)])
[shred(DEAD[i]) for i in DEAD]; s.tone(b(20.2), .35, 700, 1000, .22, 'saw', dec=1.); s.tone(b(24.2), .35, 620, 900, .22, 'saw', dec=1.)
[s.evs([('pop', b(j), 1.1), ('click', b(j) + .02, .8), ('pop', b(j) + .11, .9)]) or s.tone(b(j), .22, 520 + 90*q, 780 + 120*q, .30, dec=9) for q, j in enumerate((28, 29, 30, 31))]; s.ev('riser', b(32) - 1.5, .8); s.tone(b(32), b(6), 300, 640, .10, dec=.5)
[s.evs([('click', b(j), 1.1), ('tick', b(j) + .05, 1.)]) for j in (41, 43, 45)]; [s.evs([('pop', b(j), 1.4), ('impact', b(j), .5)]) for j in (46, 47, 48)]; s.tone(b(48.1), b(2.2), 1000, 120, .34, dec=.8)
[s.heart(b(j), 1.1) for j in (59, 60, 61, 62, 63)]; s.ev('clank', b(60.1), .8); s.tone(b(60.6), b(3.3), 60, 110, .20, 'saw', dec=.2); s.ev('riser', b(64) - 1.5, 1.1); s.evs([('impact', b(64), 1.3), ('whoosh', b(64), 1.)])
s.evs([('whoosh', b(69.4), 1.2), ('impact', b(69.95), 1.6), ('thud', b(69.98), 1.3), ('clank', b(70.0), .8), ('step', b(70.4), 1.), ('whoosh', b(71.2), 1.), ('impact', b(72), 1.5), ('click', b(72), 1.6)]); s.noise(b(69.95), b(70.6), .35, 3500, 11000, .004, .25); s.tone(b(72.1), .5, 900, 50, .5, dec=2.5)
s.evs([('thud', b(75), 1.1), ('click', b(75), .7), ('step', b(76.1), .8), ('step', b(76.7), .8), ('step', b(77.2), .8), ('whoosh', b(77.9), 1.3), ('impact', b(78), .9), ('impact', b(80), 1.2)]); [s.ev('step', x, .7) for x in np.arange(b(80.1), DUR - .1, b(.5))]
q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(32*BT), "-t", str(DUR), "-i", glob.glob('/home/claude/neon/phonk/81938778*')[0], "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout, np.float32).reshape(-1, 2); N = s.N; q = q[:N].astype(float)
G = [(0, 1.), (59.6, 1.), (60.2, .34), (63.7, .40), (63.98, 1.05), (71.9, 1.08), (72.05, .0), (73.2, .0), (75, .30), (77.9, .42), (78.0, 1.05), (86, 1.05)]; tt = np.arange(N)/SR; q *= np.interp(tt, [b(k) for k, _ in G], [v for _, v in G])[:, None]
q *= .205/np.sqrt((q**2).mean()); X = q + np.stack([s.S]*2, 1)*.40; X = np.tanh(X*1.1)/np.tanh(1.1); e = int(.05*SR); X[-e:] *= np.linspace(1, 0, e)[:, None]; wavfile.write('/home/claude/neon2/out3/P.wav', SR, (np.clip(X, -1, 1)*32000).astype(np.int16)); w = X.mean(1); print([round(float(np.sqrt((w[i*SR:(i + 1)*SR]**2).mean())), 2) for i in range(int(DUR))])
