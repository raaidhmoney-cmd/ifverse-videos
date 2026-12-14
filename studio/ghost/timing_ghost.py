"""Lay the voice-over out on the edit timeline: a short lead-in, beats after the gags, the freeze, the replay,
and the end card (IF I WERE A GHOST)."""
import json
import wave

import numpy as np

VO = '/home/claude/stick/ghost/vo/'
LEAD = 0.2
FREEZE_AFTER, FREEZE = 18, 0.8         # freeze right after "WORST photo." (the MISSING poster)
REPLAY_AFTER, REPLAY = 63, 1.6         # slow-mo replay: Dad walks right through me
LOOP_AFTER, LOOP = None, 0.0
END_AFTER = 114                        # end card from "Comment"
END = 1.0
INSERT = {25: 0.15, 28: 0.2, 36: 0.15, 48: 0.15, 78: 0.2, 90: 0.2, 106: 0.15, 114: 0.3}


def main():
    words = json.load(open(VO + 'free1_words.json'))['words']
    w = wave.open(VO + 'free1.wav')
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    gaps = dict(INSERT)
    gaps[FREEZE_AFTER] = gaps.get(FREEZE_AFTER, 0) + FREEZE
    if REPLAY_AFTER is not None:
        gaps[REPLAY_AFTER] = gaps.get(REPLAY_AFTER, 0) + REPLAY
    cuts = []
    for i, g in sorted(gaps.items()):
        e, s2 = words[i]['e'], words[i + 1]['s']
        cuts.append((min(e + 0.1, (e + s2) / 2), g, i))
    out = [np.zeros(int(LEAD * sr))]
    pos = 0
    shift = LEAD
    meta = dict(lead=LEAD)
    for t, g, i in cuts:
        k = int(t * sr)
        out.append(a[pos:k])
        if i == FREEZE_AFTER:
            meta['freeze0'] = t + shift + (g - FREEZE)
            meta['freeze1'] = meta['freeze0'] + FREEZE
        if i == REPLAY_AFTER:
            meta['replay0'] = t + shift + (g - REPLAY)
            meta['replay1'] = meta['replay0'] + REPLAY
        if i == LOOP_AFTER:
            meta['loop0'] = t + shift + (g - LOOP)
            meta['loop1'] = meta['loop0'] + LOOP
        out.append(np.zeros(int(g * sr)))
        shift += g
        pos = k
    out.append(a[pos:])
    out.append(np.zeros(int(END * sr)))
    y = np.concatenate(out)
    final = []
    for x in words:
        sh = LEAD
        for t, g, i in cuts:
            if x['s'] >= t:
                sh += g
        final.append(dict(w=x['w'], s=round(x['s'] + sh, 3), e=round(x['e'] + sh, 3)))
    meta['end0'] = final[END_AFTER + 1]['s'] - 0.15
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
