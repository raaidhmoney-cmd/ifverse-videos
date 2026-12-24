"""own score (music box, piano, pad) + phonk only for the run; two mixes: with music, and without (his own YouTube music)"""
import sys, subprocess, numpy as np; sys.path.insert(0, '/home/claude/neon'); import stk
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; D = 121.; N = int(D*SR); rng = np.random.default_rng(3)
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
# 0-6 he is eight
for c, t in (('C', 0), ('G', 1.5), ('Am', 3.), ('F', 4.5)): ch(c, t - .3 if t else 0, 2.3, .16)
for n, t in (('E5', .1), ('G5', .5), ('C6', .9), ('B5', 1.5), ('G5', 1.9), ('D5', 2.3), ('E5', 3.), ('A5', 3.4), ('C6', 3.76), ('D6', 4.5), ('C6', 4.9), ('A5', 5.3), ('G5', 5.7)): add(M, box_(nt(n)), t, .30)
for n, t in (('F5', 6.3), ('E5', 6.8), ('C5', 7.35), ('A4', 7.95)): add(M, box_(nt(n), 3), t, .22)
# 8.4-28 the hall
for k, c in enumerate(('Am', 'Em', 'Am', 'F', 'Am', 'Em', 'Am')): ch(c, 8.2 + 2.85*k, 3.6, .10)
def ask(t, g, lo=False): add(M, box_(nt('G5' if not lo else 'E5')), t, g); add(M, box_(nt('C6' if not lo else 'G5')), t + .17, g*1.1)
def no(t, g=.34): add(M, pno(nt('A2')), t, g); add(M, pno(nt('E3')), t + .02, g*.5)
for t, g in ((8.95, .34), (14.4, .28), (17.2, .22), (21.1, .16)): ask(t, g)
ask(23.45, .10, True)
for t in (9.7, 15.1, 17.9, 21.65, 24.0): no(t)
add(M, box_(nt('G5'), 3), 26.6, .05)
# 28-60
ch('Am', 27.6, 4., .07)
for n, t, g in (('A3', 32.0, .16), ('C4', 34.2, .16), ('E4', 36.6, .18), ('G5', 38.7, .16), ('C6', 39.1, .18), ('B5', 40.0, .16), ('G5', 40.6, .14)): add(M, (box_ if n[-1] in '56' else pno)(nt(n), 4), t, g)
for c, t, d, g in (('F', 41.4, 3.2, .15), ('C', 44., 3., .17), ('G', 46.4, 2.6, .18), ('Am', 48.4, 3.4, .18), ('F', 51.4, 3., .16), ('G', 54., 4., .17), ('Am', 57.4, 2.6, .20)): ch(c, t, d, g)
for n, t in (('A3', 41.9), ('C4', 42.7), ('E4', 43.5), ('G4', 44.3), ('E4', 45.1), ('D4', 46.4), ('B3', 47.4), ('C4', 48.6), ('A3', 49.8)): add(M, pno(nt(n), 4), t, .30)
for k in range(9): add(M, pno(nt('A1'), 1.2), 54.6 + .6*k, .20 + .03*k)                          # a heart that starts again
ask(58.95, .34)
# 80-99
for c, t, d, g in (('Am', 86.5, 4., .12), ('F', 90., 4., .12), ('C', 93.6, 3.6, .13), ('G', 96.8, 3.4, .11)): ch(c, t, d, g)
for n, t in (('E4', 88.), ('C4', 89.6), ('A3', 91.2), ('G4', 93.4), ('E4', 95.)): add(M, pno(nt(n), 4), t, .20)
# 99-117 the answer
ask(99.75, .26)
for n, t, g in (('A3', 101.9, .26), ('E3', 102.55, .28), ('C4', 104.2, .14)): add(M, pno(nt(n), 4), t, g)
ask(105.4, .36); add(M, box_(nt('E6')), 105.75, .36)
for c, t, d, g in (('C', 105.3, 2.8, .18), ('G', 107.4, 2.6, .20), ('Am', 109.2, 2.6, .22), ('F', 111.1, 2.8, .23), ('C', 113.2, 2.6, .23), ('G', 115., 2.4, .22)): ch(c, t, d, g)
for n, t in (('E5', 107.5), ('G5', 107.9), ('C6', 108.3), ('B5', 109.2), ('G5', 109.6), ('D6', 110.), ('E6', 110.6), ('C6', 111.1), ('A5', 111.5), ('C6', 111.9), ('F5', 112.3), ('G5', 112.7), ('E5', 113.4), ('G5', 113.8), ('C6', 114.2), ('B5', 114.8), ('G5', 115.2), ('D5', 115.6), ('C5', 116.2)): add(M, box_(nt(n)), t, .32)
for n, t in (('C3', 109.2), ('A2', 110.), ('F2', 111.1), ('C3', 113.2), ('G2', 115.)): add(M, pno(nt(n), 4), t, .30)
ask(118.7, .40)
M = rev(M, .40)
# ---- sound ----
def noise(t0, t1, g, lo, hi, fi=.4, fo=.4):
    n = int((t1 - t0)*SR); x = lp(hp(rng.normal(0, 1, n + 4800), lo), hi)[4800:]; t = np.arange(n)/SR; add(S, x*np.minimum(1, t/fi)*np.minimum(1, (t1 - t0 - t)/fo), t0, g)
noise(14., 16.8, .05, 900, 6000); noise(50.8, 60., .10, 700, 7000, 4, .1); noise(60., 66.8, .16, 600, 8000, .02, .1); noise(69.2, 71.8, .07, 200, 900); noise(6., 8.3, .10, 200, 1500, 1.2, .5); noise(87.4, 99.2, .045, 150, 700, 1, 1); noise(38.65, 39.9, .14, 800, 4000, .1, .8); noise(28., 50., .012, 100, 500)
def ev(k, t, g=1.): add(S, stk.SFX[k](), t, g)
for k in range(int(2.1/.11)): add(S, hp(rng.normal(0, 1, int(.09*SR)), 1800)*np.hanning(int(.09*SR)), .02 + .11*k, .10 + .05*(k % 3 == 0))
for k in np.arange(8.6, 31., .5): ev('tick', k, .16)                                           # the clock stops when he does
for t in (8.6, 14.2, 17.0, 21.0, 23.4, 25.6, 28.2): ev('door', t + .55, .8); ev('click', t + .55, .5)
def steps(a, b, dt, g): [ev('step', t, g) for t in np.arange(a, b, dt)]
for a, b in ((9., 11.5), (14.3, 16.7), (17., 19.3), (21., 23.1), (23.5, 25.3), (25.7, 27.9), (28.3, 31.2)): steps(a, b, .52, .5)
steps(50., 52., .42, .25); steps(51., 51.8, .16, .7); steps(60.05, 63.3, .19, .9); steps(66.8, 80., .19, .55); steps(81.3, 84., .18, .8); steps(84., 87.4, .30, .5); steps(91.4, 96.5, .46, .6); steps(114.9, 116.6, .42, .6)
for k, t, g in (('pop', 3.76, .9), ('whoosh', 7.35, .5), ('swoosh_up', 7.6, .4), ('clank', 35.1, .35), ('whoosh', 35.75, .5), ('swoosh_up', 41.1, .8), ('thud', 50.9, .7), ('whoosh', 55.15, .7), ('thud', 55.2, .6), ('whoosh', 57.45, .7), ('thud', 57.5, .8), ('riser', 58.45, .8), ('impact', 60., 1.), ('ding', 65.4, .5), ('click', 64.9, .5), ('thud', 76.12, 1.), ('whoosh', 75.9, .6), ('ding', 77.0, .35), ('impact', 81.2, .9), ('clank', 88.6, .4), ('clank', 90.1, .3), ('thud', 97.25, .8), ('pop', 110.4, .5), ('ding', 112.3, .5), ('door', 115.3, .5), ('click', 115.2, .5), ('swoosh_up', 116.5, .5)): ev(k, t, g)
# ---- phonk under the run ----
def track(off, d):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(off), "-t", str(d), "-i", "/home/claude/neon/phonk/72203225-EMPIRE_SLOWED_X_REVERB.mp3", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], stdout=subprocess.PIPE).stdout; return np.frombuffer(p, np.float32).reshape(-1, 2).copy()
P = track(79.55, 30.); t = np.arange(len(P))/SR; full = np.interp(t, [0, 24., 27.6, 29.5], [1, 1, 0, 0])[:, None]; low = np.stack([lp(P[:, k], 500) for k in (0, 1)], 1); lo_g = np.interp(t, [0, 23.9, 25.5, 28.5, 29.9], [0, 0, .9, .3, 0])[:, None]; P = (P*full + low*lo_g); P *= .34/np.sqrt((P[:SR*15]**2).mean())
def write(path, music):
    X = np.stack([S, S], 1)*.75
    if music:
        d = int(.011*SR); X[:, 0] += M*.95; X[:, 1] += np.concatenate([np.zeros(d), M[:-d]])*.95; i = int(60*SR); X[i:i + len(P)] += P[:N - i]
    X = np.tanh(X*1.15)/np.tanh(1.15); X[-int(.4*SR):] *= np.linspace(1, 0, int(.4*SR))[:, None]; wavfile.write(path, SR, (np.clip(X, -1, 1)*32000).astype(np.int16))
write('/home/claude/neon2/out/film_music.wav', True); write('/home/claude/neon2/out/film_sfx.wav', False); print('audio ok')
