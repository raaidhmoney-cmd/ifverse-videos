# Original synthesized music bed + sound effects for the Traffic Light episode (nothing downloaded)
import numpy as np, soundfile as sf, subprocess
SR = 48000; DUR = 49.6; N = int(SR * DUR)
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
# ---- music: 100 bpm, I-V-vi-IV in C, plucks + soft bass; golden/sunset section turns to warm piano-like pads
B = 60 / 100
chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]
t = 0.0; bar = 0
while t < DUR - .5:
    ch = chords[bar % 4]; golden = t > 23.0
    for b in range(4):
        tt = t + b * B
        if tt > DUR - .3: break
        if not golden or tt > 44.6:
            for k, f in enumerate(ch): put(mus, pluck(f * (2 if b % 2 else 1), .5), tt + k * .045, .16)
        else:
            put(mus, sum(tone(f, B * 1.05, 'sine', .08, .5) for f in ch), tt, .07)
        put(mus, tone(ch[0] / 2, B * .9, 'sine', .01, .3), tt, .22)
    t += 4 * B; bar += 1
# panic section: music drops out under chaos (16.6-23.0), comes back gentle
m = np.ones(N); i0, i1 = int(16.55 * SR), int(23.0 * SR); m[i0:i1] = .25; mus *= m
# ---- sound effects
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
# timeline
blip(880, .35, .45); blip(1320, .62, .35); blip(1760, .88, .3); whoosh(.0, .6, .35)
boing(3.25, .45)
blip(523, 4.45, .45); blip(659, 4.8, .45); blip(784, 5.2, .45)
whoosh(5.95, .9, .35)
for k in range(3): put(fx, lp(noise(1.6), .03) * env(int(1.6 * SR), .3, .6), 6.4 + k * .2, .12)
music_box(8.8, .2); horn(9.4, 659, 784, .25, .15)
screech(12.45, .55, .35); boing(13.75, .3); screech(13.8, .35, .3); horn(14.1, 349, 440, .35, .25)
horn(15.67, 196, 247, .9, .55); whoosh(14.8, .4, .3)
for k in range(28): blip([880, 660, 990, 520][k % 4], 16.6 + k * .1, .22, .08)
for k in range(4): screech(19.5 + k * .09, .5, .2)
put(fx, -fx[int(20.95 * SR):int(21.1 * SR)] * 0, 21.0)  # (silence beat)
coo(21.3, .35); coo(22.2, .3)
tick(25.6); tick(26.6); tick(27.6)
for k, at in enumerate([28.55, 29.25, 29.8]): blip(1200, at, .35, .1)
swell(30.85, 2.2, .22); whoosh(32.95, .6, .4); chime(33.3, .35); swell(33.4, 1.8, .2)
for k in range(12): tick(34.6 + k * .25, .18)
put(fx, lp(noise(.8), .02) * np.linspace(0, 1, int(.8 * SR)), 36.0, .25)
for k in range(5): horn(39.5 + k * .22, 523 + 40 * k, 659 + 40 * k, .18, .12)
chime(43.4, .35); swell(44.8, 1.8, .22)
blip(1568, 47.95, .4); chime(48.4, .25)
mix = mus * .55 + fx
voice, vsr = sf.read('voice.wav'); voice = voice if voice.ndim == 1 else voice.mean(1)
if vsr != SR: voice = np.interp(np.arange(int(len(voice) * SR / vsr)) / SR, np.arange(len(voice)) / vsr, voice)
v = np.zeros(N); v[:min(N, len(voice))] = voice[:N]
# duck music+fx under the voice
envv = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); duck = 1 - .45 * np.clip(envv / (envv.max() * .25), 0, 1)
bed = mix * duck
sf.write('bed.wav', bed.astype(np.float32), SR); sf.write('mix_raw.wav', (v + bed).astype(np.float32), SR)
print('ok', np.abs(v + bed).max())
