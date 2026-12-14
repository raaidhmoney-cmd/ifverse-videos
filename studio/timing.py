"""Final timeline: DTW word timings + silences inserted after gag words -> words_final.json + voice_final.wav."""
import json, wave
import numpy as np

INSERT = {16: 1.0, 43: 0.7, 63: 0.2, 69: 1.0, 83: 0.3, 101: 0.9, 121: 0.5, 129: 0.9, 156: 0.4}
END_PAD = 2.2
SR = 48000

def build():
    ws = json.load(open('/home/claude/stick/vo/words_dtw.json'))
    w = wave.open('/home/claude/stick/voice.wav')
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 480
    n = len(x) // hop
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    # monotonic clean-up
    for i in range(1, len(ws)):
        ws[i]['s'] = max(ws[i]['s'], ws[i - 1]['s'] + 0.04)
        ws[i - 1]['e'] = min(ws[i - 1]['e'], max(ws[i]['s'], ws[i - 1]['s'] + 0.05))
    cuts = []
    for i, dur in sorted(INSERT.items()):
        a, b = ws[i]['e'], ws[i + 1]['s']
        ia, ib = int(a * 100), max(int(a * 100) + 1, int(b * 100))
        k = ia + int(np.argmin(e[ia:ib]))
        cuts.append((k * 0.01, dur))
    out = []
    pieces = []
    last = 0
    for tcut, dur in cuts:
        s = int(tcut * SR)
        pieces.append(x[last:s]); pieces.append(np.zeros(int(dur * SR), np.float32)); last = s
    pieces.append(x[last:]); pieces.append(np.zeros(int(END_PAD * SR), np.float32))
    y = np.concatenate(pieces)
    def shift(t):
        return t + sum(d for tc, d in cuts if tc <= t)
    for wd in ws:
        out.append(dict(w=wd['w'], s=round(shift(wd['s']), 3), e=round(shift(wd['e']), 3)))
    json.dump(out, open('/home/claude/stick/vo/words_final.json', 'w'), indent=0)
    with wave.open('/home/claude/stick/vo/voice_final.wav', 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    return out, len(y) / SR

if __name__ == '__main__':
    out, dur = build()
    print('total %.2f s' % dur)
    for i, w in enumerate(out):
        print('%d:%s[%.2f-%.2f]' % (i, w['w'], w['s'], w['e']), end='  ' if (i + 1) % 7 else '\n')
    print()
