"""Build I WOKE UP AS MY FRIEND'S PHONE: audio mix, video in 2 parallel workers (1080p and a native 1440p master), final encodes.
python build_phone.py [audio|preview|video1080|video1440|final|all]"""
import json
import os
import subprocess
import sys
import time

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = '/home/claude/stick/sister'
OUT = HERE + '/out'
DELIVER = '/home/claude/stick/deliver'
NAME = 'I Woke Up as My Little Sister'


def audio():
    sys.path.insert(0, HERE)
    import sister_edit as E
    print('audio %.2f s' % E.audio(OUT + '/mix.wav'))


def video(tag, scale, n=2):
    t0 = time.time()
    procs = [subprocess.Popen([sys.executable, HERE + '/sister_edit.py', 'video', str(k), str(n),
                               '%s/seg_%s_%d.mp4' % (OUT, tag, k), str(scale)]) for k in range(n)]
    for p in procs:
        p.wait()
    with open('%s/segs_%s.txt' % (OUT, tag), 'w') as f:
        for k in range(n):
            f.write("file '%s/seg_%s_%d.mp4'\n" % (OUT, tag, k))
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '%s/segs_%s.txt' % (OUT, tag), '-c',
                    'copy', '%s/video_%s.mp4' % (OUT, tag)], check=True)
    print('video %s %.0f s' % (tag, time.time() - t0))


def loudnorm():
    r = subprocess.run([FF, '-hide_banner', '-i', OUT + '/mix.wav', '-af',
                        'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex('{'):r.stderr.rindex('}') + 1])
    return ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:'
            'offset=%s:linear=true' % (js['input_i'], js['input_tp'], js['input_lra'], js['input_thresh'],
                                       js['target_offset']))


def final():
    os.makedirs(DELIVER, exist_ok=True)
    ln = loudnorm()
    aud = ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-af', ln, '-movflags', '+faststart', '-use_editlist', '0',
           '-brand', 'mp42']
    jobs = [('1440', '%s/%s - YouTube 1440p.mp4' % (DELIVER, NAME), '5.1', '16'),
            ('1080', '%s/%s - Instagram 1080p.mp4' % (DELIVER, NAME), '4.1', '17')]
    for tag, path, level, crf in jobs:
        src = '%s/video_%s.mp4' % (OUT, tag)
        if not os.path.exists(src):
            print('skip', tag)
            continue
        subprocess.run([FF, '-v', 'error', '-y', '-i', src, '-i', OUT + '/mix.wav', '-map', '0:v', '-map', '1:a',
                        '-c:v', 'libx264', '-profile:v', 'high', '-level', level, '-pix_fmt', 'yuv420p', '-preset',
                        'medium', '-crf', crf, '-g', '60', '-bf', '0', '-r', '30', '-shortest'] + aud + [path],
                       check=True)
        print('final', path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('audio', 'all'):
        audio()
    if what == 'preview':
        video('540', 0.5)
    if what in ('video1080', 'all'):
        video('1080', 1.0)
    if what in ('video1440', 'all'):
        video('1440', 4.0 / 3.0)
    if what in ('final', 'all'):
        final()
