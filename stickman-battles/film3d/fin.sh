for s in A B C1 C2 D T; do echo "file v_$s.mp4"; done > l.txt
L=$(ffmpeg -hide_banner -i clip.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-13.7-($L),2))"); O="/mnt/user-data/outputs/THE LAST RIVER - test clip.mp4"
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i clip.wav -af "volume=${G}dB,alimiter=limit=.89:level=false" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv "$O"; ls -la "$O"; ffmpeg -hide_banner -i "$O" -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
rm -rf all sh; mkdir -p all sh; ffmpeg -y -loglevel error -i "$O" -vf scale=640:-1 -q:v 3 all/%03d.jpg
python3 - <<'P'
import cv2,numpy as np,glob
L=sorted(glob.glob('all/*.jpg')); print(len(L))
for k in range(0,len(L),20):
    T=[]
    for p in L[k:k+20]: im=cv2.resize(cv2.imread(p)[18:342],(480,243),interpolation=3); n=str(int(p[-7:-4])-1); cv2.putText(im,n,(6,24),0,.7,(0,0,0),4); cv2.putText(im,n,(6,24),0,.7,(255,255,255),1); T.append(im)
    while len(T)<20: T.append(T[0]*0)
    cv2.imwrite(f'sh/{k:03d}.jpg',np.vstack([np.hstack(T[i:i+4]) for i in range(0,20,4)]),[1,88])
P
