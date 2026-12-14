"""Lay the fish voice-over out on the edit timeline: gag gaps, rapid-fire block, twist and end card."""
import json
import wave

import numpy as np

VO = '/home/claude/stick/fish/vo/'
COLD = 1.7
RAPID_AFTER = 117          # rapid fire sits after "Catch of the day!"
RAPID = 1.0 + 4 * 3.0
TAIL_AFTER = 144           # rule #20 twist after "Would be a fish again."
TAIL = 3.6
END = 2.0
INSERT = {7: 0.7, 13: 0.9, 26: 0.2, 29: 0.6, 30: 0.2, 34: 0.3, 37: 1.0, 44: 0.3, 49: 0.4, 53: 0.8, 57: 0.4,
          61: 0.2, 64: 1.2, 94: 1.0, 98: 0.4, 105: 0.5, 106: 1.5, 111: 0.4, 117: 2.6, 135: 0.3}   # v2 word numbers


def main():
    import difflib
    words = json.load(open(VO + 'voice_words.json'))['words']
    old = [w['w'] for w in json.load(open(VO + 'v082/voice_words.json'))['words']]
    m = {}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=old, b=[w['w'] for w in words], autojunk=False).get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
    if 90 in m and 88 not in m:
        m.pop(65, None)
        m.pop(66, None)
        m[88], m[89] = m[90] - 2, m[90] - 1
    global RAPID_AFTER, TAIL_AFTER
    insert = {m[k]: v for k, v in INSERT.items()}
    RAPID_AFTER, TAIL_AFTER = m[RAPID_AFTER], m[TAIL_AFTER]
    w = wave.open(VO + 'voice.wav')
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    gaps = dict(insert)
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
