"""Lay the fish voice-over out on the edit timeline: gag gaps, rapid-fire block, twist and end card."""
import json
import wave

import numpy as np

VO = '/home/claude/stick/fish/vo/'
COLD = 1.7
RAPID_AFTER = 117          # rapid fire sits after "Catch of the day!"
RAPID = 1.0 + 12 * 2.7
TAIL_AFTER = 144           # rule #20 twist after "Would be a fish again."
TAIL = 4.6
END = 2.3
INSERT = {7: 0.9, 13: 1.2, 26: 0.4, 29: 0.8, 30: 0.3, 34: 0.5, 37: 1.2, 44: 0.5, 49: 0.6, 53: 1.0, 57: 0.6,
          61: 0.4, 64: 1.6, 72: 0.8, 77: 0.8, 83: 0.4, 87: 1.1, 94: 1.2, 98: 0.6, 105: 0.6, 106: 1.6, 111: 0.6,
          117: 2.8, 126: 0.3, 135: 0.3, 139: 0.3}


def main():
    words = json.load(open(VO + 'voice_words.json'))['words']
    w = wave.open(VO + 'voice.wav')
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    gaps = dict(INSERT)
    gaps[RAPID_AFTER] = gaps.get(RAPID_AFTER, 0) + RAPID
    gaps[TAIL_AFTER] = gaps.get(TAIL_AFTER, 0) + TAIL
    cuts = []
    for i, g in sorted(gaps.items()):
        e, s2 = words[i]['e'], words[i + 1]['s']
        cuts.append((min(e + 0.1, (e + s2) / 2), g, i))
    out = [np.zeros(int(COLD * sr))]
    pos = 0
    shift = COLD
    shifts = []
    meta = dict(cold=COLD)
    for t, g, i in cuts:
        k = int(t * sr)
        out.append(a[pos:k])
        if i == RAPID_AFTER:
            meta['rapid0'] = t + shift + (g - RAPID)
            meta['rapid1'] = meta['rapid0'] + RAPID
        if i == TAIL_AFTER:
            meta['tail0'] = t + shift
        out.append(np.zeros(int(g * sr)))
        shifts.append((t, shift))
        shift += g
        pos = k
    out.append(a[pos:])
    out.append(np.zeros(int(END * sr)))
    y = np.concatenate(out)
    final = []
    for k, x in enumerate(words):
        sh = COLD
        for t, g, i in cuts:
            if x['s'] >= t:
                sh += g
        final.append(dict(w=x['w'], s=round(x['s'] + sh, 3), e=round(x['e'] + sh, 3)))
    meta['ask0'] = final[TAIL_AFTER + 1]['s']
    meta['end0'] = final[-1]['e'] + 0.35
    meta['total'] = round(len(y) / sr, 3)
    json.dump(final, open(VO + 'words_final.json', 'w'), indent=0)
    json.dump(meta, open(VO + 'meta.json', 'w'), indent=1)
    o = wave.open(VO + 'voice_final.wav', 'wb')
    o.setnchannels(1)
    o.setsampwidth(2)
    o.setframerate(sr)
    o.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    o.close()
    print(meta)


if __name__ == '__main__':
    main()
