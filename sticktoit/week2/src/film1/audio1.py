"""own score (music box, piano, pad) + phonk only for the run; two mixes: with music, and without (his own YouTube music)"""
import sys, subprocess, numpy as np; sys.path.insert(0, '/home/claude/neon'); import stk
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; D = 60.; N = int(D*SR); rng = np.random.default_rng(3)
def nt(n): names = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); return 440*2**((names[n[0]] + 12*(int(n[-1]) + 1) + ('#' in n) - 69)/12)
def add(L, s, t, g=1.): i = int(t*SR); e = min(N, i + len(s)); L[i:e] += s[:e - i]*g if i < N else 0
T_ = lambda d: np.arange(int(d*SR))/SR
def box_(f, d=2.2): t = T_(d); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2) + .35*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*7) + .16*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))*np.minimum(1, t*900)
def pno(f, d=4.): t = T_(d); return sum(a*np.sin(2*np.pi*f*k*t*(1 + .0004*k*k))*np.exp(-t*(1.1 + .55*k)) for k, a in ((1, 1), (2, .45), (3, .22), (4, .10), (5, .05)))*np.minimum(1, t*300)
def pad(fs, d, cut=1400):
    t = T_(d); s = sum(np.sin(2*np.pi*f*t + p) + .5*np.sin(2*np.pi*f*1.004*t) + .5*np.sin(2*np.pi*f*.996*t) + .25*np.sin(4*np.pi*f*t) for p, f in enumerate(fs)); a = min(1.2, d*.35); env = np.minimum(1, t/a)*np.minimum(1, (d - t)/a); return s*env/len(fs)
def lp(x, f): return sosfilt(butter(2, f/(SR/2), output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f/(SR/2), 'high', output='sos'), x)
ir = rng.normal(0, 1, int(2.4*SR))*np.exp(-T_(2.4)*2.4); ir = lp(hp(ir, 200), 5200); ir /= np.sqrt((ir**2).sum())
def rev(x, w=.35): return x + w*fftconvolve(x, ir)[:N]
M = np.zeros(N); S = np.zeros(N)                             # music, sound
CH = dict(C=['C3', 'G3', 'E4'], G=['G2', 'D4', 'B3'], Am=['A2', 'E4', 'C4'], F=['F2', 'C4', 'A3'], Em=['E2', 'B3', 'G3'], Dm=['D3', 'A3', 'F4'])
def ch(c, t, d, g): add(M, pad([nt(x) for x in CH[c]], d), t, g)
def ask(t, g, lo=False): add(M, box_(nt('G5' if not lo else 'E5')), t, g); add(M, box_(nt('C6' if not lo else 'G5')), t + .15, g*1.1)
def no(t, g=.34): add(M, pno(nt('A2')), t, g); add(M, pno(nt('E3')), t + .02, g*.5)
ch('Am', 0, 3.2, .15); ch('C', 2.7, 2.2, .16); ch('G', 4.6, 2.2, .16); ch('F', 6.3, 2.2, .15)
for n, t, g in (('A4', .0, .20), ('E5', .45, .20), ('C5', .95, .26), ('B4', 1.6, .2), ('E5', 2.8, .28), ('G5', 3.15, .28), ('C6', 3.5, .28), ('B5', 3.95, .28), ('G5', 4.3, .26), ('D5', 4.7, .26), ('G5', 5.15, .32), ('C6', 5.5, .32), ('E6', 5.85, .30), ('F5', 6.6, .22), ('E5', 7.0, .22), ('C5', 7.35, .22), ('A4', 7.8, .22)): add(M, box_(nt(n), 2.6), t, g)
for k, c in enumerate(('Am', 'Em', 'F', 'Am')): ch(c, 8.0 + 2.6*k, 3.3, .11)
for t, g in ((8.45, .36), (11.62, .32), (13.08, .27), (14.35, .22)): ask(t, g)
ask(15.55, .14, True)
for t in (9.15, 12.22, 13.6, 14.8, 16.0): no(t)
ch('Am', 18.4, 3., .08)
for n, t, g in (('A3', 19.0, .20), ('C4', 20.4, .18), ('E4', 21.4, .18), ('G5', 22.75, .16), ('C6', 23.0, .16)): add(M, (box_ if n[-1] in '56' else pno)(nt(n), 3.5), t, g)
for c, t, d, g in (('F', 23.4, 2.4, .17), ('C', 25.2, 2.2, .20), ('G', 26.8, 2.2, .21), ('Am', 28.5, 2.6, .20), ('F', 30.6, 2.2, .20), ('G', 32.2, 1.5, .22)): ch(c, t, d, g)
for n, t in (('A3', 23.8), ('C4', 24.4), ('E4', 24.95), ('G4', 25.65), ('E4', 26.3), ('D4', 27.0), ('B3', 27.6), ('C4', 28.2)): add(M, pno(nt(n), 4), t, .34)
for k in range(4): add(M, pno(nt('A1'), 1.2), 31.2 + .5*k, .28 + .05*k)
ask(32.8, .36)
for c, t, d, g in (('Am', 42.4, 3., .15), ('F', 44.6, 2.6, .15)): ch(c, t, d, g)
for n, t in (('E4', 43.0), ('C4', 44.1), ('A3', 45.2)): add(M, pno(nt(n), 4), t, .24)
ask(46.9, .28)
for n, t, g in (('A3', 48.75, .28), ('E3', 49.1, .30), ('C4', 50.7, .16)): add(M, pno(nt(n), 3.5), t, g)
ask(51.45, .40); add(M, box_(nt('E6')), 51.75, .38)
for c, t, d, g in (('C', 51.35, 2.2, .21), ('G', 53.0, 1.9, .23), ('F', 54.5, 2.2, .24), ('Am', 56.2, 2.4, .20)): ch(c, t, d, g)
for n, t in (('G5', 52.15), ('C6', 52.5), ('B5', 53.1), ('D6', 53.45), ('G5', 53.8), ('E6', 54.15), ('C6', 54.55), ('A5', 54.9), ('F5', 55.25), ('G5', 55.6), ('A5', 56.3), ('E5', 56.8), ('C5', 57.4)): add(M, box_(nt(n)), t, .34)
for n, t in (('C3', 51.45), ('G2', 53.1), ('F2', 54.55)): add(M, pno(nt(n), 3.5), t, .34)
ask(58.6, .42)
M = rev(M, .40)
# ---- sound ----
def noise(t0, t1, g, lo, hi, fi=.4, fo=.4):
    n = int((t1 - t0)*SR); x = lp(hp(rng.normal(0, 1, n + 4800), lo), hi)[4800:]; t = np.arange(n)/SR; add(S, x*np.minimum(1, t/fi)*np.minimum(1, (t1 - t0 - t)/fo), t0, g)
noise(11.5, 13.0, .08, 900, 6000, .05, .05); noise(29.6, 33.55, .10, 700, 7000, 1.5, .05); noise(33.6, 37.7, .17, 600, 8000, .02, .05); noise(37.7, 38.9, .08, 200, 900, .05, .05); noise(6.5, 8.1, .10, 200, 1500, .8, .3); noise(42.7, 46.7, .05, 150, 700, .4, .6)
def ev(k, t, g=1.): add(S, stk.SFX[k](), t, g)
for k in range(17): add(S, hp(rng.normal(0, 1, int(.09*SR)), 1800)*np.hanning(int(.09*SR)), 2.82 + .1*k, .11 + .05*(k % 3 == 0))
for k in np.arange(0., 2.8, .5): ev('tick', k, .22)
for k in np.arange(8.2, 18.5, .5): ev('tick', k, .16)
for t in (8.1, 11.5, 13.0, 14.3, 15.5, 16.7): ev('door', t + .45, .7); ev('click', t + .45, .45)
def steps(a, b, dt, g): [ev('step', t, g) for t in np.arange(a, b, dt)]
steps(.5, 1.5, .33, .5)
for a_, b_ in ((8.4, 10.2), (11.5, 12.95), (13., 14.25), (14.3, 15.45), (15.6, 16.65), (16.8, 18.3)): steps(a_, b_, .44, .55)
steps(28.8, 29.5, .15, .7); steps(33.65, 35.7, .18, .9); steps(35.7, 36.3, .19, .8); steps(37.7, 40.7, .18, .6); steps(41.3, 42.7, .18, .8); steps(42.8, 45.8, .42, .7)
for k, t, g in (('whoosh', .55, .5), ('pop', 5.16, 1.), ('ding', 5.2, .4), ('whoosh', 7.25, .6), ('swoosh_up', 7.5, .4), ('clank', 21.3, .4), ('whoosh', 21.6, .6), ('swoosh_up', 23.35, .9), ('thud', 28.8, .7), ('whoosh', 31.33, .8), ('thud', 31.37, .7), ('whoosh', 31.83, .8), ('thud', 31.87, .9), ('riser', 32.1, .8), ('impact', 33.6, 1.), ('click', 36.5, .6), ('ding', 36.95, .6), ('coin', 37.8, .5), ('coin', 39.0, .6), ('impact', 41.2, .9), ('clank', 43.0, .4), ('thud', 46.15, .9), ('pop', 53.55, .6), ('ding', 55.1, .5)): ev(k, t, g)
# ---- phonk under the run ----
def track(off, d):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(off), "-t", str(d), "-i", "/home/claude/neon/phonk/72203225-EMPIRE_SLOWED_X_REVERB.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; return np.frombuffer(p, np.float32).reshape(-1, 2).copy()
P = track(79.55, 12.); t = np.arange(len(P))/SR; full = np.interp(t, [0, 8.9, 9.6, 11.9], [1, 1, 0, 0])[:, None]; low = np.stack([lp(P[:, k], 500) for k in (0, 1)], 1); lo_g = np.interp(t, [0, 8.8, 9.6, 10.6, 11.9], [0, 0, .7, .3, 0])[:, None]; P = (P*full + low*lo_g); P *= .34/np.sqrt((P[:SR*8]**2).mean())
def write(path, music):
    X = np.stack([S, S], 1)*.75
    if music:
        d = int(.011*SR); X[:, 0] += M*.95; X[:, 1] += np.concatenate([np.zeros(d), M[:-d]])*.95; i = int(33.6*SR); X[i:i + len(P)] += P[:N - i]
    X = np.tanh(X*1.15)/np.tanh(1.15); X[-int(.12*SR):] *= np.linspace(1, 0, int(.12*SR))[:, None]; wavfile.write(path, SR, (np.clip(X, -1, 1)*32000).astype(np.int16))
write('/home/claude/neon2/out/f1_music.wav', True); print('audio ok')
