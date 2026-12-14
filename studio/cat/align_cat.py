"""Transfer exact word timings from the offline reference reading to the ElevenLabs voice with DTW on MFCCs."""
import json, struct, subprocess, wave
import numpy as np
from scipy.signal import resample_poly
from scipy.fft import dct

def load(path):
    w = wave.open(path); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
    if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1)
    return resample_poly(x, 16000, sr)

def mel_fb(n_fft=512, sr=16000, n=40, lo=80, hi=7600):
    m = lambda f: 2595 * np.log10(1 + f / 700)
    im = lambda q: 700 * (10 ** (q / 2595) - 1)
    pts = im(np.linspace(m(lo), m(hi), n + 2))
    bins = np.floor((n_fft + 1) * pts / sr).astype(int)
    fb = np.zeros((n, n_fft // 2 + 1))
    for i in range(n):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]
        for k in range(a, b): fb[i, k] = (k - a) / max(1, b - a)
        for k in range(b, c): fb[i, k] = (c - k) / max(1, c - b)
    return fb

FB = mel_fb()

def feats(x):
    x = np.append(x[0], x[1:] - 0.97 * x[:-1])
    hop, win = 160, 400
    n = 1 + (len(x) - win) // hop
    idx = np.arange(win)[None, :] + hop * np.arange(n)[:, None]
    fr = x[idx] * np.hamming(win)
    sp = np.abs(np.fft.rfft(fr, 512)) ** 2
    lm = np.log(sp @ FB.T + 1e-8)
    mf = dct(lm, type=2, axis=1, norm='ortho')[:, :13]
    en = mf[:, :1]
    mf = mf[:, 1:]
    mf = (mf - mf.mean(0)) / (mf.std(0) + 1e-8)
    d = np.gradient(mf, axis=0) * 2.0
    en = (en - en.mean()) / (en.std() + 1e-8)
    return np.hstack([mf, d * 0.7, en * 1.5]).astype(np.float32)

A = feats(load('/home/claude/stick/cat/ref/voice.wav'))
B = feats(load('/home/claude/stick/cat/vo/voice_raw.wav'))
n, m, d = len(A), len(B), A.shape[1]
band = 700
with open('/tmp/dtw_in.bin', 'wb') as f:
    f.write(struct.pack('4i', n, m, d, band)); f.write(A.tobytes()); f.write(B.tobytes())
subprocess.run(['/home/claude/stick/dtw', '/tmp/dtw_in.bin', '/tmp/dtw_path.txt'], check=True)
path = np.loadtxt('/tmp/dtw_path.txt', dtype=int)[::-1]
print('frames', n, m, 'path', len(path))
# for each ref frame, the range of matched target frames
lo = np.full(n, 10 ** 9); hi = np.full(n, -1)
for i, j in path:
    lo[i] = min(lo[i], j); hi[i] = max(hi[i], j)
ref = json.load(open('/home/claude/stick/cat/ref/voice_timings.json'))['words']
out = []
for w in ref:
    i0 = min(n - 1, int(round(w['s'] * 100))); i1 = min(n - 1, max(i0, int(round(w['e'] * 100)) - 1))
    s = lo[i0] / 100.0; e = (hi[i1] + 1) / 100.0
    out.append(dict(w=w['w'], s=round(s, 3), e=round(max(e, s + 0.05), 3)))
json.dump(out, open('/home/claude/stick/cat/vo/words_dtw.json', 'w'), indent=0)
for i, w in enumerate(out):
    print('%d:%s[%.2f-%.2f]' % (i, w['w'], w['s'], w['e']), end='  ' if (i + 1) % 6 else '\n')
print()
