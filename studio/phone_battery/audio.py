# Original synthesized music bed + sound effects for the Traffic Light episode (nothing downloaded)
import numpy as np, soundfile as sf, subprocess
SR = 48000; DUR = 41.0; N = int(SR * DUR)
rng = np.random.default_rng(7)
def t_(d): return np.arange(int(SR * d)) / SR
def env(n, a=.005, r=.2):
    e = np.ones(n); na = max(1, int(a * SR)); nr = min(n, int(r * SR)); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.exp(-np.linspace(0, 5, nr)); return e
def put(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i] * g
def lp(x, a):  # one-pole lowpass
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def tone(f, d, wave='sine', a=.005, r=.3):
    t = t_(d); ph = 2 * np.pi * np.cumsum(np.full(len(t), f) if np.isscalar(f) else f) / SR
    x = np.sin(ph) if wave == 'sine' else np.sign(np.sin(ph)) * .6 if wave == 'sq' else 2 * (ph / (2 * np.pi) % 1) - 1
    return x * env(len(t), a, r)
def pluck(f, d=.6):
    n = int(SR * d); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.empty(n)
    for i in range(n): out[i] = buf[i % p]; buf[i % p] = .5 * (buf[i % p] + buf[(i + 1) % p]) * .996
    return out * env(n, .002, d * .9)
def noise(d): return rng.uniform(-1, 1, int(SR * d))
mus = np.zeros(N); fx = np.zeros(N)
def blip(f, at, g=.5, d=.12): put(fx, tone(f, d, 'sine', .002, d * .8), at, g)
def whoosh(at, d=.5, g=.4): x = noise(d); x = lp(x, .08) * np.sin(np.linspace(0, np.pi, len(x))) ** 2; put(fx, x, at, g)
def screech(at, d=.6, g=.35): t = t_(d); f = 2400 - 900 * t / d; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * np.sin(2 * np.pi * 31 * t)); x = x * env(len(t), .01, .2) + lp(noise(d), .3) * .3; put(fx, x, at, g)
def horn(at, f1=311, f2=392, d=.55, g=.35): x = (tone(f1, d, 'saw', .01, .08) + tone(f2, d, 'saw', .01, .08)); put(fx, lp(x, .25), at, g)
def boing(at, g=.4): t = t_(.5); f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-6 * t); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .002, .4), at, g)
def coo(at, g=.3): t = t_(.6); f = 320 + 40 * np.sin(2 * np.pi * 5 * t); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, len(t))) ** 2; put(fx, lp(x + .2 * lp(noise(.6), .05), .2), at, g)
def chime(at, g=.3):
    for k, f in enumerate([1046, 1318, 1568, 2093]): blip(f, at + k * .07, g * .8, .6)
def swell(at, d=1.6, g=.25): put(fx, sum(tone(f, d, 'sine', d * .7, .5) for f in [261.6, 329.6, 392, 523.2]), at, g)
def tick(at, g=.25): put(fx, lp(noise(.03), .5) * env(int(.03 * SR), .001, .02), at, g)
def music_box(at, g=.22):
    mel = [784, 659, 784, 880, 784, 659, 587, 659, 784, 1046, 988, 784]
    for k, f in enumerate(mel): put(fx, tone(f, .35, 'sine', .002, .3) + .3 * tone(f * 2, .2, 'sine', .002, .15)[:int(.35 * SR)] if False else tone(f, .35, 'sine', .002, .3), at + k * .2, g)
B = 60 / 108
chords = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
t = 0.0; bar = 0
while t < 23.0:
    ch = chords[bar % 4]
    for b in range(4):
        tt = t + b * B
        if tt > 23.0: break
        for k, f in enumerate(ch): put(mus, pluck(f * (2 if b % 2 else 1), .45), tt + k * .04, .15)
        put(mus, tone(ch[0] / 2, B * .9, 'sine', .01, .3), tt, .22)
        if b % 2 == 0: put(mus, lp(noise(.05), .6) * env(int(.05 * SR), .001, .04), tt, .12)
    t += 4 * B; bar += 1
put(mus, tone(110, 3.4, 'sine', 1.2, 1.0) + tone(165, 3.4, 'sine', 1.2, 1.0) * .5, 23.0, .18)   # tension drone
for k, ch in enumerate([[261.6, 329.6, 392, 523.2], [220, 261.6, 329.6, 440], [174.6, 261.6, 349.2, 440], [196, 293.7, 392, 493.9]]):
    put(mus, sum(tone(f, 1.7, 'sine', .25, .6) for f in ch), 26.8 + k * 1.75, .09)
mel = [1046, 880, 784, 880, 1046, 1318, 1174, 1046]
for k, f in enumerate(mel): put(mus, tone(f, .5, 'sine', .002, .45), 35.9 + k * .36, .12)
def murmur(a, b, g=.05):
    x = lp(noise(b - a), .04) * (1 + .3 * np.sin(np.linspace(0, 40, int(SR * (b - a))))); put(fx, x * env(len(x), .2, .3), a, g)
for a, b in [(4.55, 7.05), (9.45, 11.65), (13.25, 15.2), (16.75, 21.45), (26.75, 28.05)]: murmur(a, b)
def bubbles(at, n=10, g=.18):
    for k in range(n): f = 500 + rng.uniform(0, 700); t = t_(.08); put(fx, np.sin(2 * np.pi * np.cumsum(f + 900 * t) / SR) * env(len(t), .002, .06), at + k * .09 + rng.uniform(0, .04), g)
def applause(at, d, g=.25):
    x = np.zeros(int(SR * d))
    for k in range(int(d * 220)): i = int(rng.uniform(0, len(x) - 900)); x[i:i + 900] += lp(noise(900 / SR), .5) * np.exp(-np.linspace(0, 8, 900)) * rng.uniform(.3, 1)
    put(fx, x * env(len(x), .15, .5), at, g)
def heartbeat(at, g=.5):
    for o in (0, .18): put(fx, tone(55, .14, 'sine', .005, .12), at + o, g)
def sweep(at, f0, f1, d, g=.3): t = t_(d); f = np.linspace(f0, f1, len(t)); put(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .01, d * .5), at, g)
WHIPS = [4.55, 7.05, 9.45, 11.65, 13.25, 15.2, 16.75, 21.45, 26.75, 35.85]
sweep(.1, 300, 1400, .35, .3); chime(.45, .2)
blip(880, 3.15, .4, .14); blip(660, 3.4, .4, .18)
sweep(7.5, 600, 140, .7, .3); whoosh(8.4, .5, .25)
for k, f in enumerate([523, 659, 784, 1046, 1318]): blip(f, 9.6 + k * .07, .25, .12)
for k in range(6): blip(1500 + 200 * (k % 3), 10.2 + k * .2, .12, .05)
sweep(11.8, 700, 200, .3, .35); blip(660, 12.2, .35, .15)
bubbles(13.3, 12)
for k in range(3): sweep(15.25 + k * .45, 500, 900, .22, .25); sweep(15.47 + k * .45, 900, 500, .22, .25)
whoosh(16.8, 1.2, .3)
blip(880, 20.6, .25, .3)
for k in range(3): heartbeat(21.6 + k * .5, .55)
blip(440, 21.9, .35, .3)
sweep(25.7, 900, 60, .55, .4); put(fx, lp(noise(.02), .6), 26.2, .5)
applause(31.3, 2.4, .3)
for k in range(3): blip([784, 988, 1175][k], 31.4 + k * .08, .2, .3)
chime(33.9, .35); applause(34.0, 1.6, .2)
blip(1568, 38.3, .4); sweep(39.0, 300, 1400, .3, .25)
for a in WHIPS: whoosh(a - .12, .3, .35)
mix = mus * .55 + fx
voice, vsr = sf.read('voice.wav'); voice = voice if voice.ndim == 1 else voice.mean(1)
if vsr != SR: voice = np.interp(np.arange(int(len(voice) * SR / vsr)) / SR, np.arange(len(voice)) / vsr, voice)
v = np.zeros(N); v[:min(N, len(voice))] = voice[:N]
i0, i1 = int(26.1 * SR), int(26.75 * SR); mix[i0:i1] *= .05   # the silence after "I died."
envv = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); duck = 1 - .45 * np.clip(envv / (envv.max() * .25), 0, 1)
bed = mix * duck
sf.write('mix_raw.wav', (v + bed).astype(np.float32), SR); print('ok')
