#!/bin/bash
# finish.sh in.mp4 out.mp4 WxH  : grade + bloom + vignette + captions + final mix
IN=$1; OUT=$2; S=${3:-1440x2560}; W=${S%x*}; H=${S#*x}
ffmpeg -v error -y -i "$IN" -i mix.wav -filter_complex "\
[0:v]scale=$W:$H:flags=lanczos,eq=saturation=1.12:contrast=1.05,format=gbrp,split[a][b];\
[b]scale=iw/4:ih/4,curves=all='0/0 0.75/0 1/0.9',gblur=sigma=10,scale=$W:$H,format=gbrp[bl];\
[a][bl]blend=all_mode=screen:all_opacity=0.55,vignette=angle=PI/5:mode=forward,\
ass=caps.ass:fontsdir=/home/claude/kazreel/web/fonts:original_size=1440x2560,format=yuv420p[v]" \
-map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 17 -profile:v high -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
