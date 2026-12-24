"""phonk from the first second to the last (ELECTROSOULS from 9.37 s: drop at 30.0) + sound on every hit"""
import sys, subprocess, numpy as np; sys.path.insert(0, '/home/claude/neon'); import stk
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; D = 60.; N = int(D*SR); rng = np.random.default_rng(3); BT = .46893; b = lambda k: 30 + k*BT; S = np.zeros(N)
def add(s, t, g=1.): i = max(0, int(t*SR)); e = min(N, i + len(s)); S[i:e] += s[:e - i]*g if i < N else 0
def ev(k, t, g=1.): add(stk.SFX[k](), t, g)
def filt(x, f, k): return sosfilt(butter(2, f/(SR/2), k, output='sos'), x)
def noise(t0, t1, g, lo, hi, fi=.3, fo=.3): n = int((t1 - t0)*SR); x = filt(filt(rng.normal(0, 1, n + 4800), lo, 'high'), hi, 'low')[4800:]; t = np.arange(n)/SR; add(x*np.minimum(1, t/fi)*np.minimum(1, (t1 - t0 - t)/fo), t0, g)
def heart(t, g): d = np.arange(int(.22*SR))/SR; h = np.sin(2*np.pi*(62 - 60*d)*d)*np.exp(-d*16); add(h, t, g); add(h, t + .19, g*.7)
for t, k, g in [(0., 'whoosh', .5), (b(-58), 'swoosh_up', .7), (b(-58) + .7, 'pop', .4), (b(-50), 'whoosh', .5), (b(-50) + .55, 'pop', .5)]: ev(k, t, g)
for t0 in (b(-46), b(-42), b(-38)): ev('whoosh', t0, .5); ev('click', t0 + .27, .8); ev('swoosh_up', t0 + .36, .6); ev('whoosh', t0 + .62, .4)
ev('thud', b(-42) + 1.11, .9); ev('clank', b(-38) + 1.38, .9); ev('thud', b(-38) + 1.40, 1.)
noise(b(-34), b(-22), .035, 900, 6000); ev('whoosh', b(-29.5), .4); ev('whoosh', b(-26), .6); [ev('step', b(-26) + .30*k, .6) for k in range(7)]
ev('whoosh', b(-22), .6); [heart(b(k), .9) for k in range(-22, -1, 2)]; ev('riser', b(-10), .5); ev('pop', b(-9.6), .9); ev('swoosh_up', b(-9.4), .6); ev('impact', b(-8), .6); noise(b(-8), 29.8, .06, 1800, 8000, .1, .1); [ev('tick', b(k), .5) for k in (-6, -5, -4, -3, -2.5, -2, -1.5, -1)]
ev('whoosh', b(-54), .4); ev('whoosh', b(-24), .5); ev('whoosh', b(3.5), .8)
ev('impact', 30., 1.); ev('whoosh', 30.02, .9); [ev('whoosh', 30.4 + .5*k, .45) for k in range(4)]; ev('riser', 31.6, .5); ev('impact', b(6), .5)
for k in (8, 11, 14, 17): ev('whoosh', b(k) - .16, .6); ev('punch' if 'punch' in stk.SFX else 'thud', b(k), 1.); ev('impact', b(k), .55); ev('coin', b(k) + .12, .45)
ev('whoosh', b(20), .7); ev('swoosh_up', b(20) + 1.7, .8); ev('riser', b(25) - 1., .4); ev('whoosh', b(25), .6); ev('impact', b(28), 1.); ev('door' if 'door' in stk.SFX else 'thud', b(28), 1.)
for k in (31, 33, 35): ev('click', b(k), .8); ev('ding', b(k) + .02, .30)
[ev('step', b(38) + .40*k, .5) for k in range(4)]; noise(b(38), b(50), .03, 900, 6000); ev('ding', b(48.4), .30); [ev('thud', b(k), .8) for k in (52, 52.5, 53.5)]; ev('whoosh', b(57), .6)
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", "9.37", "-t", "60", "-i", "/home/claude/neon/phonk/406091c0-ELECTROSOULS.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; P = np.frombuffer(p, np.float32).reshape(-1, 2)[:N].copy(); P *= .19/np.sqrt((P**2).mean()); P *= np.interp(np.arange(len(P))/SR, [0, 20.6, 21.4, 29.2, 29.6, 60], [1.15, 1.15, 2., 2., 1., 1.])[:, None]
if len(P) < N: P = np.vstack([P, np.zeros((N - len(P), 2), np.float32)])
def write(path, music): X = np.stack([S, S], 1)*.62 + (P if music else 0); X = np.tanh(X*1.1)/np.tanh(1.1); X[-int(.05*SR):] *= np.linspace(1, 0, int(.05*SR))[:, None]; wavfile.write(path, SR, (np.clip(X, -1, 1)*32000).astype(np.int16))
write('/home/claude/neon2/out/lust_music.wav', True); w = P.mean(1); print('rms per 2 s', [round(float(np.sqrt((w[i*SR:(i+2)*SR]**2).mean())), 2) for i in range(0, 60, 2)], sorted(stk.SFX))
