import cv2,numpy as np,sys
def q(im):
    x=im.astype(np.float32)/255
    L=x@np.array([.114,.587,.299],np.float32)
    # soft highlight roll-off (faces keep detail) + gentle S contrast
    x=x-(np.clip(L-.72,0,1)**1.4*.22)[...,None]
    x=x+(x*x*(3-2*x)-x)*.28
    # local clarity
    b=cv2.GaussianBlur(x,(0,0),18); x=x+(x-b)*.16
    # vibrance: lift weak colours more than strong ones
    m=x.mean(2,keepdims=True); sat=x.max(2,keepdims=True)-x.min(2,keepdims=True); x=m+(x-m)*(1+.28*(1-np.clip(sat,0,1)))
    # fine detail
    b=cv2.GaussianBlur(x,(0,0),1.1); x=x+(x-b)*.45
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)

_q0=q
def q(im):
    out=_q0(im)
    B,G,R=[im[...,i].astype(np.int16) for i in range(3)]
    m=((B-R>2)&(B>140)).astype(np.uint8)
    n,lab=cv2.connectedComponents(m,connectivity=4)
    top=np.unique(lab[:4]); sky=(np.isin(lab,top[top>0])&(m>0)).astype(np.float32)
    if sky.sum()<1: return out
    sky=cv2.GaussianBlur(sky,(0,0),.8)[...,None]
    # clear bright sky: original colours, lifted toward a light azure, strongest where darkest
    x=im.astype(np.float32); L=x@np.array([.114,.587,.299],np.float32)
    w=(np.clip((190-L)/110,0,1)*.62*np.clip((B-R)/90,0,1))[...,None]
    k=np.clip((B-R)/60,0,1)[...,None]; sky=sky*k+sky*(1-k)*np.clip((B-R)/40+.5,0,1)[...,None]
    s=x*(1-w)+np.array((250,196,112),np.float32)*w
    return np.clip(out*(1-sky)+s*sky+.5,0,255).astype(np.uint8)
