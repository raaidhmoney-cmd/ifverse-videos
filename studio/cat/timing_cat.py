"""Final cat timeline: cold open, VO block A with gag pauses, rapid fire gap, VO block B, twist + end card."""
import json, wave
import numpy as np

SR = 48000
COLD = 1.4
INSERT = {7: 0.3, 15: 1.4, 29: 0.8, 33: 1.3, 40: 0.7, 47: 0.7, 58: 1.4, 65: 2.0, 75: 1.1, 84: 0.7, 89: 0.5, 98: 1.0}
CUT_A = 42.62            # end of block A in the raw voice (after "cucumber.")
RAPID = 1.0 + 12 * 2.7   # title card + 12 quick rules
TAIL = 4.4               # rule 20 twist + end card
FIX = {25: (8.30, 8.42), 49: (18.62, 18.92), 50: (19.47, 19.75), 51: (19.80, 20.30), 52: (20.35, 20.50),
       53: (20.55, 21.00), 54: (21.05, 21.38), 58: (23.39, 23.93), 93: (40.84, 40.98), 94: (41.0, 41.14),
       112: (47.85, 48.02), 113: (48.03, 48.12), 114: (48.13, 48.24)}


def build():
    ws = json.load(open('/home/claude/stick/cat/vo/words_dtw.json'))
    for i, (s, e) in FIX.items():
        ws[i]['s'], ws[i]['e'] = s, e
    for i in range(1, len(ws)):
        ws[i]['s'] = max(ws[i]['s'], ws[i - 1]['s'] + 0.03)
        ws[i - 1]['e'] = min(ws[i - 1]['e'], max(ws[i]['s'], ws[i - 1]['s'] + 0.05))
    w = wave.open('/home/claude/stick/cat/vo/voice.wav')
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = 480
    n = len(x) // hop
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    cuts = []
    for i, dur in sorted(INSERT.items()):
        a, b = ws[i]['e'], ws[i + 1]['s']
        ia, ib = int(a * 100), max(int(a * 100) + 1, int(b * 100))
        k = ia + int(np.argmin(e[ia:ib]))
        cuts.append((k * 0.01, dur))
    pieces = [np.zeros(int(COLD * SR), np.float32)]
    last = 0
    for tcut, dur in cuts:
        s = int(tcut * SR)
        pieces += [x[last:s], np.zeros(int(dur * SR), np.float32)]
        last = s
    ca = int(CUT_A * SR)
    pieces.append(x[last:ca])
    a_len = COLD + CUT_A + sum(d for _, d in cuts)
    pieces.append(np.zeros(int(RAPID * SR), np.float32))
    pieces.append(x[ca:])
    pieces.append(np.zeros(int(TAIL * SR), np.float32))
    y = np.concatenate(pieces)

    def shift(t):
        if t < CUT_A:
            return COLD + t + sum(d for tc, d in cuts if tc <= t)
        return a_len + RAPID + (t - CUT_A)
    out = [dict(w=wd['w'], s=round(shift(wd['s']), 3), e=round(shift(wd['e']), 3)) for wd in ws]
    meta = dict(total=len(y) / SR, rapid0=a_len, rapid1=a_len + RAPID, tail0=len(y) / SR - TAIL, cold=COLD,
                cuts=[(round(shift(tc - 1e-4) + 1e-4, 3), d) for tc, d in cuts])
    json.dump(out, open('/home/claude/stick/cat/vo/words_final.json', 'w'), indent=0)
    json.dump(meta, open('/home/claude/stick/cat/vo/meta.json', 'w'), indent=1)
    with wave.open('/home/claude/stick/cat/vo/voice_final.wav', 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    return out, meta


if __name__ == '__main__':
    out, meta = build()
    print(json.dumps({k: v for k, v in meta.items() if k != 'cuts'}))
    for i, w in enumerate(out):
        print('%d:%s[%.2f-%.2f]' % (i, w['w'], w['s'], w['e']), end='  ' if (i + 1) % 7 else '\n')
    print()
