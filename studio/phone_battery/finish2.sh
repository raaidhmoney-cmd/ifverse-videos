#!/bin/bash
IN=$1; OUT=$2
ffmpeg -v error -y -i "$IN" -i mix.wav -filter_complex "\
[0:v]format=gbrp,split[a][b];[b]scale=iw/4:ih/4,curves=all='0/0 0.8/0 1/0.85',gblur=sigma=12,scale=1440:2560,format=gbrp[bl];\
[a][bl]blend=all_mode=screen:all_opacity=0.45,ass=caps.ass:fontsdir=/home/claude/kazreel/web/fonts:original_size=1440x2560,format=yuv420p[v]" \
-map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 17 -profile:v high -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest "$OUT"
