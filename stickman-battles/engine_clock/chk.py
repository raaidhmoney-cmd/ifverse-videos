import os,sys,numpy as np,cv2
os.environ['KIT']='1'
import fi
NF=fi.NF; cols=8; ims=[]; page=0; off=[]
for f in range(0,NF,10):
    o=f/60; a=cv2.resize(fi.draw(o)[:,:,:3],(270,480),interpolation=cv2.INTER_AREA).copy()
    cv2.putText(a,f'{o:.2f}',(8,470),0,.6,(0,0,0),1); cv2.rectangle(a,(0,0),(269,479),(150,150,150),1); ims.append(a)
    if len(ims)==32 or f+10>=NF:
        while len(ims)%cols: ims.append(np.full_like(ims[0],255))
        cv2.imwrite(f'sheet{page}.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)])); page+=1; ims=[]
print(NF,page)
