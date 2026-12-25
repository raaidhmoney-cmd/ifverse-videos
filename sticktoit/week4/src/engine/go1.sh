cd /home/claude/neon3
node run.js $1/film.html go $1/v.mp4 30 0 35 && ffmpeg -v error -y -i $1/v.mp4 -i $1/film.wav -map 0:v -map 1:a -r 30 -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -af "volume=-0.6dB,alimiter=limit=0.60:attack=2:level=false" -c:a aac -b:a 256k -shortest -movflags +faststart "$2"; echo "DONE $1"
