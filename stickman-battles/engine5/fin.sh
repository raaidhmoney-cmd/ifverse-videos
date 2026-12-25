ls seg/????.mp4 | sed "s/^/file '/;s/$/'/" > l.txt; [ -s v3.mp4 ] || ffmpeg -y -loglevel error -f concat -i l.txt -c copy v3.mp4
L=$(ffmpeg -i $1 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(-13-($L))")
ffmpeg -y -loglevel error -i v3.mp4 -i $1 -map 0:v -map 1:a -af "volume=${G}dB,alimiter=limit=.89:level=false" -c:v copy -c:a aac -b:a 320k -ar 48000 -shortest -movflags +faststart "$2"
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration -of csv "$2"; ls -la "$2"; ffmpeg -i "$2" -af ebur128 -f null - 2>&1 | grep -E "I:" | tail -1
