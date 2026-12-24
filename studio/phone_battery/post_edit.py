# Editing pass: whip transitions at place changes, punch-in zooms on key words, impact shake. Frames stay uint8 through OpenCV.
import cv2, numpy as np, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]; W, H, FPS = 1440, 2560, 30
WHIPS = [4.55, 7.05, 9.45, 11.65, 13.25, 15.2, 16.75, 21.45, 26.75, 35.85]
PUNCH = [(3.13, .09), (11.79, .08), (15.34, .08), (21.56, .1), (31.54, .07), (33.97, .07), (35.99, .06)]
SHAKE = [(15.2, 16.75, 6), (21.45, 23.0, 0)]
BEATS = [21.6, 22.1, 22.6]
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', dst], stdin=subprocess.PIPE)
kern = {}
def mblur(img, n, dirx):
    if n < 3: return img
    k = kern.get((n, dirx))
    if k is None:
        k = np.zeros((n, n), np.float32); (k.__setitem__((n // 2, slice(None)), 1.0 / n) if dirx else k.__setitem__((slice(None), n // 2), 1.0 / n)); kern[(n, dirx)] = k
    small = cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA); small = cv2.filter2D(small, -1, k)
    return cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
f = 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    img = np.frombuffer(buf, np.uint8).reshape(H, W, 3); t = f / FPS
    scale, dx, dy, blur = 1.0, 0.0, 0.0, 0
    for c in WHIPS:
        d = t - c
        if -0.1 <= d < 0.1:
            a = 1 - abs(d) / 0.1; dx += (-1 if d < 0 else 1) * a * 220 * (1 if WHIPS.index(c) % 2 else -1); blur = max(blur, int(a * 60) | 1)
    for c, amt in PUNCH:
        d = t - c
        if 0 <= d < .45: scale *= 1 + amt * (1 - d / .45) ** 2 if d > .06 else 1 + amt * (d / .06)
    for a, b, _ in SHAKE:
        if a <= t < b: dx += np.sin(t * 61) * 7; dy += np.cos(t * 53) * 7
    for bt in BEATS:
        d = t - bt
        if 0 <= d < .2: scale *= 1 + .05 * (1 - d / .2)
    if scale != 1 or dx or dy:
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, scale); M[0, 2] += dx; M[1, 2] += dy
        img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if blur: img = mblur(img, blur, True)
    enc.stdin.write(np.ascontiguousarray(img).tobytes()); f += 1
enc.stdin.close(); enc.wait(); print('frames', f)
