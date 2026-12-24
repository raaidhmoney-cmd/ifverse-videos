# chk.sh video name t1 t2 t3 : zoomed strips of consecutive moments
v="$1"; shift; i=0; for a in "$@"; do i=$((i+1)); s=${a%:*}; d=${a#*:}; r=$(python3 -c "print(6/$d)"); ffmpeg -v error -y -ss $s -t $d -i "$v" -vf "fps=$r,scale=330:-1,tile=6x1" -frames:v 1 -update 1 /tmp/_s$i.jpg; done
python3 -I -c "
import cv2,numpy as np
L=[cv2.imread(f'/tmp/_s{i}.jpg') for i in range(1,$i+1)]
cv2.imwrite('/tmp/z.jpg',np.vstack([l[:, :1980] for l in L]),[1,85])"
