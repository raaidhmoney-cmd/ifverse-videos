import cv2,sys,numpy as np
f=sys.argv[1]; cap=cv2.VideoCapture(f); n=int(cap.get(7)); prev=None; bad=[]; mv=[]
for i in range(n):
    ok,a=cap.read()
    if not ok: break
    if i%12==0:
        e=[a[:, :6],a[:,-6:],a[:6],a[-6:]]
        if any(x.max()<6 for x in e): bad.append(round(i/60,1))
    g=cv2.resize(cv2.cvtColor(a,6),(135,240),interpolation=3).astype(int)
    if prev is not None: mv.append(np.abs(g-prev).mean())
    prev=g
mv=np.array(mv); print(f,'frames',i+1,'black edges',bad[:8],'| jumps>25 at',[round((k+1)/60,2) for k in np.where(mv>25)[0]][:12],'| frozen(<.15) s',round((mv<.15).sum()/60,1),'| first3s motion',round(mv[:180].mean(),2))
