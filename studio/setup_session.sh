#!/bin/bash
# Fresh session setup. Fresh sessions start the clone on a detached HEAD, where "git pull" and "git push" fail, so first
# put it on main and pull. Then copy the studio code to /home/claude/stick (it uses that absolute path), make the
# qa/ and out/ folders that git does not keep (without qa/ the test sheets are silently not written), install packages.
set -e
REPO=/home/claude/ifverse-videos
git -C "$REPO" switch main 2>/dev/null || git -C "$REPO" checkout -B main origin/main
git -C "$REPO" pull --ff-only || echo "WARNING: git pull failed; continuing with the files already here"
mkdir -p /home/claude/stick
cp -r "$REPO/studio/." /home/claude/stick/
for d in /home/claude/stick/*/; do
  if ls "$d"*.py >/dev/null 2>&1; then mkdir -p "$d/qa" "$d/out"; fi
done
pip install --break-system-packages -q "skia-python==144.1" "imageio-ffmpeg==0.6.0" numpy scipy "kokoro-onnx==0.6.1" onnxruntime onnx espeakng-loader 2>&1 | tail -2
python3 -c "import skia, imageio_ffmpeg, kokoro_onnx, numpy; print('studio setup ok: skia', skia.__version__)"
