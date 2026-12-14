"""Render the episode: audio mix + 2 parallel video workers + final encodes.  python build.py [audio|video|final|all]"""
import os
import subprocess
import sys
import time

import imageio_ffmpeg

sys.path.insert(0, '/home/claude/stick')
import ep  # noqa: E402
import ep2  # noqa: E402,F401
import edit  # noqa: E402
import render  # noqa: E402
import sfx3  # noqa: E402

FF = imageio_ffmpeg.get_ffmpeg_exe()
OUT = '/home/claude/stick/out'
DELIVER = '/home/claude/stick/deliver'


def events():
    ev = list(ep.EVENTS)
    for tc in render.WHIPS:
        ev.append((tc - 0.14, 'whip', -2))
    for t0, t1, num in render.BANNERS:
        ev.append((t0 + 0.02, 'slam', -6))
    for tc in render.FLASH_CUTS:
        ev.append((tc - 0.1, 'whoosh_up', -8))
    return sorted(ev)


def audio():
    total = edit.audio(OUT + '/mix.wav')
    print('audio ok %.2f s' % total)


def video(n=2):
    t0 = time.time()
    procs = [subprocess.Popen([sys.executable, '/home/claude/stick/edit.py', 'video', str(k), str(n),
                               OUT + '/seg_%d.mp4' % k]) for k in range(n)]
    for p in procs:
        p.wait()
    with open(OUT + '/segs.txt', 'w') as f:
        for k in range(n):
            f.write("file '%s/seg_%d.mp4'\n" % (OUT, k))
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', OUT + '/segs.txt', '-c', 'copy',
                    OUT + '/video.mp4'], check=True)
    print('video ok %.0f s' % (time.time() - t0))


def final():
    os.makedirs(DELIVER, exist_ok=True)
    full = DELIVER + '/If I Were a Girl.mp4'
    small = DELIVER + '/If I Were a Girl - 720p.mp4'
    # two-pass loudness: measure, then normalise to -14 LUFS
    r = subprocess.run([FF, '-hide_banner', '-i', OUT + '/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                        '-f', 'null', '-'], capture_output=True, text=True)
    import json as _j
    js = _j.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    ln = ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:'
          'offset=%s:linear=true' % (js['input_i'], js['input_tp'], js['input_lra'], js['input_thresh'],
                                     js['target_offset']))
    common = ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', ln,
              '-movflags', '+faststart', '-use_editlist', '0', '-brand', 'mp42']
    subprocess.run([FF, '-v', 'error', '-y', '-i', OUT + '/video.mp4', '-i', OUT + '/mix.wav', '-map', '0:v',
                    '-map', '1:a', '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.1', '-pix_fmt', 'yuv420p',
                    '-preset', 'medium', '-crf', '18', '-g', '60', '-bf', '0'] + common + [full], check=True)
    subprocess.run([FF, '-v', 'error', '-y', '-i', full, '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264',
                    '-profile:v', 'main', '-level', '4.0', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '23',
                    '-g', '60', '-bf', '0', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-use_editlist',
                    '0', '-brand', 'mp42', small], check=True)
    print('final ok')


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    os.makedirs(OUT, exist_ok=True)
    if what in ('audio', 'all'):
        audio()
    if what in ('video', 'all'):
        video()
    if what in ('final', 'all'):
        final()
