#!/bin/bash
# Fresh session setup: the studio code uses the absolute path /home/claude/stick, so copy it there, then install packages.
set -e
REPO=/home/claude/ifverse-videos
mkdir -p /home/claude/stick
cp -r "$REPO/studio/." /home/claude/stick/
pip install --break-system-packages -q "skia-python==144.1" "imageio-ffmpeg==0.6.0" numpy scipy "kokoro-onnx==0.6.1" onnxruntime onnx espeakng-loader 2>&1 | tail -2
python3 -c "import skia, imageio_ffmpeg, kokoro_onnx, numpy; print('studio setup ok: skia', skia.__version__)"
