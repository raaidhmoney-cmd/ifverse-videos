"""Make an episode's narration the deeper "Snowman voice" (Voice B: am_liam -2 semitones), keeping every word's timing.
python deep_voice.py VOICE.wav [semitones=-2]   (keeps the original once as VOICE_liam.wav and always shifts from it)"""
import os, shutil, subprocess, sys, wave
import numpy as np
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

def read(p):
    with wave.open(p) as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    return sr, ch, sw, n, raw

def main(path, semis=-2.0):
    src = path.replace('.wav', '_liam.wav')
    if not os.path.exists(src):
        shutil.copy2(path, src)
    sr, ch, sw, n, _ = read(src)
    r = 2 ** (semis / 12.0)
    tmp = path + '.tmp.wav'
    subprocess.run([FF, '-v', 'error', '-y', '-i', src, '-af',
                    'asetrate=%d,aresample=%d,atempo=%.6f' % (round(sr * r), sr, 1 / r),
                    '-ac', str(ch), '-ar', str(sr), '-c:a', 'pcm_s16le', tmp], check=True)
    sr2, ch2, sw2, n2, raw = read(tmp)
    a = np.frombuffer(raw, dtype=np.int16).reshape(-1, ch2)
    if n2 < n:
        a = np.vstack([a, np.zeros((n - n2, ch2), np.int16)])
    a = a[:n]
    with wave.open(path, 'wb') as w:
        w.setnchannels(ch2); w.setsampwidth(2); w.setframerate(sr2); w.writeframes(a.tobytes())
    os.remove(tmp)
    print('%s: %d Hz, %.3f s -> %.3f s (shift %+.1f st, %d samples padded/trimmed)' % (
        os.path.basename(path), sr, n / sr, len(a) / sr2, semis, n - n2))

if __name__ == '__main__':
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else -2.0)
