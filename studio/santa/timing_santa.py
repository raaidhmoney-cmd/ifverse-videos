"""Lay the voice-over out on the edit timeline: a short lead-in, beats after the gags, the freeze, the replay,
and the end card (I WOKE UP AS SANTA)."""
import json
import wave

import numpy as np

VO = '/home/claude/stick/santa/vo/'
LEAD = 0.2
FREEZE_AFTER, FREEZE = 27, 0.8         # freeze on 'On the naughty list.' (his face on the NAUGHTY side)
REPLAY_AFTER, REPLAY = 109, 1.6        # slow-mo replay: he shoots out of the chimney like a rocket
LOOP_AFTER, LOOP = None, 0.0
END_AFTER = 137                        # end card from 'Comment'
END = 1.0
INSERT = {17: 0.1, 48: 0.15, 59: 0.15, 66: 0.1, 87: 0.1, 97: 0.2, 119: 0.15, 131: 0.1, 137: 0.3}
MAXGAP = 0.45                          # long pauses ("...") are trimmed to this, so the pace stays near the Girl video


def main():
    words = json.load(open(VO + 'Santa v5 - cast 0.95_words.json'))['words']
    w = wave.open(VO + 'Santa v5 - cast 0.95.wav')
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    # 1. trim every silence longer than MAXGAP (found in the audio itself: Kokoro counts the pause after "..." as
    #    part of the word), cutting the silent middle, and move every word time with the cuts
    hop = int(0.01 * sr)
    nfr = len(a) // hop
    rms = np.sqrt(np.mean(a[:nfr * hop].reshape(nfr, hop) ** 2, axis=1) + 1e-12)
    silent = 20 * np.log10(rms) < -42
    trims, k = [], 0
    while k < nfr:
        if silent[k]:
            j = k
            while j < nfr and silent[j]:
                j += 1
            d = (j - k) * 0.01
            if d > MAXGAP and k > 0:
                mid = (k + j) / 2 * 0.01
                trims.append((mid - (d - MAXGAP) / 2, mid + (d - MAXGAP) / 2))
            k = j
        else:
            k += 1
    keep, pos = [], 0
    for t0, t1 in trims:
        keep.append(a[pos:int(t0 * sr)])
        pos = int(t1 * sr)
    keep.append(a[pos:])
    a = np.concatenate(keep)
    removed = sum(t1 - t0 for t0, t1 in trims)

    def tshift(x):
        out = x
        for t0, t1 in trims:
            if x >= t1:
                out -= t1 - t0
            elif x > t0:
                out -= x - t0
        return out
    words = [dict(w=x['w'], s=tshift(x['s']), e=tshift(x['e']), spk=x.get('spk', '')) for x in words]
    print('trimmed %d silences, %.2f s' % (len(trims), removed))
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
        final.append(dict(w=x['w'], s=round(x['s'] + sh, 3), e=round(x['e'] + sh, 3), spk=x['spk']))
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
