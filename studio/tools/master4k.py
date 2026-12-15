"""Make an episode's upload files from a native 4K render (owner, 15 Dec 2026: "upload in 4K, very high quality").

    python3 /home/claude/stick/tools/master4k.py EPISODE_DIR BUILD_MODULE KEY [DEST_DIR] [all|render|youtube|ig]

EPISODE_DIR   e.g. /home/claude/stick/santa
BUILD_MODULE  the episode's build script without .py, e.g. build_santa. It must define OUT, audio(), video(tag, scale)
              and loudnorm(), like phone/build_phone.py.
KEY           the plan.json key, e.g. santa
DEST_DIR      where the upload files go (default: the repo root /home/claude/ifverse-videos)
step          all (default) | render | youtube | ig  (each step alone fits in a 10-minute command)

Writes KEY_2160.mp4 for YouTube (2160x3840 HEVC, kept under 95 MB because GitHub refuses files over 100 MB and the
posting task downloads it from raw.githubusercontent.com) and KEY_1080.mp4 for Instagram, Facebook and TikTok
(1080x1920 H.264 High, downscaled from the same 4K render, so the edges are cleaner than a 1080 render). Both are
30 fps with the same -14 LUFS AAC audio, moov atom first and no edit list (Instagram's Reels spec).
out/mix.wav and out/video_2160.mp4 are reused when they exist and are complete; delete them to redo.
The whole thing takes about 16 minutes for a 58 s episode on 2 cores (render 5, HEVC 9, 1080 2), so run it in the
background and wait for the line MASTER4K DONE.
"""
import importlib
import json
import os
import re
import subprocess
import sys
import time

import imageio_ffmpeg

FF = '/usr/local/bin/ffmpeg' if os.path.exists('/usr/local/bin/ffmpeg') else imageio_ffmpeg.get_ffmpeg_exe()
MAX_BYTES = 95_000_000
REPO = '/home/claude/ifverse-videos'


def duration(path):
    out = subprocess.run([FF, '-hide_banner', '-i', path], capture_output=True, text=True).stderr
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', out)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0


def has_encoder(name):
    out = subprocess.run([FF, '-hide_banner', '-encoders'], capture_output=True, text=True).stdout
    return (' %s ' % name) in out


def audio_args(ln):
    return ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-af', ln, '-movflags', '+faststart', '-use_editlist', '0',
            '-brand', 'mp42']


def run(cmd):
    t0 = time.time()
    subprocess.run(cmd, check=True)
    return time.time() - t0


def encode_youtube(src, wav, ln, dst, dur):
    """2160x3840 for YouTube: HEVC CRF 18 (x264 CRF 16 if this ffmpeg has no x265), peak rate capped to fit 95 MB.
    No B-frames: with B-frames and no edit list the picture would start 2 frames after the sound."""
    budget_kbps = int((MAX_BYTES * 8 / max(dur, 1.0) - 400_000) / 1000)
    maxrate = min(20000, int(budget_kbps * 0.92))
    hevc = has_encoder('libx265')
    for attempt in range(4):
        if hevc:
            v = ['-c:v', 'libx265', '-preset', 'medium', '-crf', '18', '-tag:v', 'hvc1', '-x265-params',
                 'log-level=error:bframes=0:open-gop=0:keyint=60:min-keyint=30:vbv-maxrate=%d:vbv-bufsize=%d'
                 % (maxrate, 2 * maxrate)]
        else:
            v = ['-c:v', 'libx264', '-profile:v', 'high', '-level', '5.1', '-preset', 'medium', '-crf', '16',
                 '-maxrate', '%dk' % maxrate, '-bufsize', '%dk' % (2 * maxrate), '-g', '60', '-bf', '0']
        secs = run([FF, '-v', 'error', '-y', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a'] + v +
                   ['-pix_fmt', 'yuv420p', '-r', '30', '-shortest'] + audio_args(ln) + [dst])
        size = os.path.getsize(dst)
        print('youtube %s: %.1f MB (peak cap %d kbit/s) in %.0f s' % ('hevc' if hevc else 'h264', size / 1e6, maxrate,
                                                                    secs), flush=True)
        if size <= MAX_BYTES:
            return
        maxrate = int(maxrate * 0.85)
    raise SystemExit('YouTube master is still over 95 MB: ' + dst)


def encode_ig(src, wav, ln, dst):
    """1080x1920 for Instagram/Facebook/TikTok: H.264 High CRF 16, under Instagram's 25 Mbit/s cap."""
    for crf in ('16', '18', '20'):
        secs = run([FF, '-v', 'error', '-y', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.2',
                    '-preset', 'medium', '-crf', crf, '-maxrate', '20M', '-bufsize', '40M', '-pix_fmt', 'yuv420p',
                    '-g', '60', '-bf', '0', '-r', '30', '-shortest'] + audio_args(ln) + [dst])
        size = os.path.getsize(dst)
        print('instagram/facebook 1080: %.1f MB (crf %s) in %.0f s' % (size / 1e6, crf, secs), flush=True)
        if size <= MAX_BYTES:
            return
    raise SystemExit('1080 file is still over 95 MB: ' + dst)


def describe(path):
    out = subprocess.run([FF, '-hide_banner', '-i', path], capture_output=True, text=True).stderr
    v = re.search(r'Video: (\w+).*?, (\d+)x(\d+)', out)
    a = re.search(r'Audio: (\w+)', out)
    return {'file': os.path.basename(path), 'MB': round(os.path.getsize(path) / 1e6, 1),
            'seconds': round(duration(path), 2), 'video': v.group(1) if v else None,
            'size': '%sx%s' % (v.group(2), v.group(3)) if v else None, 'audio': a.group(1) if a else None}


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    ep_dir, mod, key = sys.argv[1], sys.argv[2], sys.argv[3]
    dest = sys.argv[4] if len(sys.argv) > 4 and not sys.argv[4] in ('all', 'render', 'youtube', 'ig') else REPO
    step = sys.argv[-1] if sys.argv[-1] in ('all', 'render', 'youtube', 'ig') else 'all'
    sys.path.insert(0, ep_dir)
    os.chdir(ep_dir)
    B = importlib.import_module(mod)
    os.makedirs(B.OUT, exist_ok=True)
    wav = B.OUT + '/mix.wav'
    v4k = B.OUT + '/video_2160.mp4'
    if not os.path.exists(wav):
        B.audio()
    want = duration(wav)
    if step in ('all', 'render'):
        if not os.path.exists(v4k) or duration(v4k) < want - 0.5:
            t0 = time.time()
            B.video('2160', 2.0)          # native 2160x3840 render in two workers
            print('render 4K: %.0f s' % (time.time() - t0), flush=True)
        else:
            print('render 4K: reusing', v4k, flush=True)
    if step in ('all', 'youtube', 'ig'):
        if not os.path.exists(v4k) or duration(v4k) < want - 0.5:
            raise SystemExit('no complete out/video_2160.mp4 yet: run the render step first')
        ln = B.loudnorm()
        dur = duration(v4k)
        if dur > 60.0:
            print('WARNING: %.2f s is over 60 s; Shorts must stay under 60 s' % dur, flush=True)
        os.makedirs(dest, exist_ok=True)
        if step in ('all', 'youtube'):
            encode_youtube(v4k, wav, ln, '%s/%s_2160.mp4' % (dest, key), dur)
        if step in ('all', 'ig'):
            encode_ig(v4k, wav, ln, '%s/%s_1080.mp4' % (dest, key))
        for name in ('%s_2160.mp4' % key, '%s_1080.mp4' % key):
            p = '%s/%s' % (dest, name)
            if os.path.exists(p):
                print(json.dumps(describe(p)), flush=True)
    print('MASTER4K DONE', step, flush=True)


if __name__ == '__main__':
    main()
