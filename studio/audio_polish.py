"""Voice polish and mix bus for IFVERSE episodes: same look, better sound.

polish_voice(src, dst)
    A voice chain for phone speakers. High-pass 80 Hz, a small low-mid cut (less boomy), a presence lift
    (words cut through), a little air, a de-esser, a gentle 3:1 compressor and a limiter. Nothing is
    stretched or shifted, so every word time in words_final.json stays valid.

mix_bus(vo, fx, music, sr, freeze=None)
    Voice + effects + music.
    - effects dip about 4 dB while a word is being spoken, so no effect covers a word; full level in the gaps
    - music sits 13 dB under the voice and dips about 6 dB more under words, then breathes back in the gaps
    - during a freeze frame the music drops out (the record-scratch moment)
"""
import os
import subprocess

import numpy as np

VOICE_CHAIN = ','.join([
    'highpass=f=80',
    'equalizer=f=250:t=q:w=1.0:g=-2.5',
    'equalizer=f=3200:t=q:w=1.2:g=2.5',
    'highshelf=f=10000:g=1.5',
    'deesser=i=0.35:m=0.5:f=0.5:s=o',
    'acompressor=threshold=0.1:ratio=3:attack=5:release=80:makeup=1.6',
    'alimiter=limit=0.89:latency=1:level=false',
])


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def polish_voice(src, dst, force=False):
    """Write the polished voice to dst (same sample rate and length as src)."""
    if not force and os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return dst
    subprocess.run([ffmpeg(), '-v', 'error', '-y', '-i', src, '-af', VOICE_CHAIN, '-c:a', 'pcm_s16le', dst],
                   check=True)
    return dst


def speech_activity(vo, sr, hop_s=0.005, attack=0.015, release=0.18):
    """0 in gaps, 1 while a word is spoken: fast attack, slower release, per sample."""
    hop = max(1, int(hop_s * sr))
    nfr = len(vo) // hop + 1
    pad = np.pad(vo, (0, nfr * hop - len(vo)))
    rms = np.sqrt(np.mean(pad.reshape(nfr, hop) ** 2, axis=1))
    loud = vo[np.abs(vo) > 0.01]
    ref = np.sqrt(np.mean(loud ** 2)) if len(loud) else 1.0
    target = np.clip(rms / (ref * 0.35), 0.0, 1.0)
    a = np.exp(-hop_s / attack)
    r = np.exp(-hop_s / release)
    out = np.empty(nfr)
    y = 0.0
    for i, x in enumerate(target):
        k = a if x > y else r
        y = k * y + (1 - k) * x
        out[i] = y
    return np.repeat(out, hop)[:len(vo)], ref


def mix_bus(vo, fx, music, sr, freeze=None, fx_db=-7.0, music_db=-13.0, fx_dip=0.37, music_dip=0.5):
    """vo, fx: mono float arrays of the same length; music: (n, 2). Returns the stereo mix (n, 2)."""
    n = len(vo)
    act, vr = speech_activity(vo, sr)
    fx = fx * (vr * 10 ** (fx_db / 20) / 0.25) * (1.0 - fx_dip * act)
    mr = np.sqrt(np.mean(music ** 2)) or 1.0
    duck = 1.0 - music_dip * act
    if freeze:
        a, b = int(freeze[0] * sr), int(freeze[1] * sr)
        duck[a:b] *= 0.15
    k = int(0.03 * sr)
    duck = np.convolve(duck, np.ones(k) / k, 'same')
    m = music[:n] * (vr * 10 ** (music_db / 20) / mr) * duck[:, None]
    out = m + (vo + fx)[:, None]
    return out / max(1.0, np.abs(out).max() / 0.98)
