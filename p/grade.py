"""grade one rendered frame to PNG (no captions).  grade.py SHOT exr_prefix out.png"""
import sys,numpy as np,cv2
from world import *; import sky as K
def post(im):
    H,W=im.shape[:2]; YY,XX=np.mgrid[0:H,0:W].astype(np.float32); y,x=(YY-H*.46)/H,(XX-W/2)/W; im=im*(1-.34*np.clip((x*x*1.1+y*y*1.2)-.12,0,1))[...,None]
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(im-.78,0).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9*W/1080),(W,H)); return (np.clip(im+g*.35,0,1)*255+.5).astype(np.uint8)
def shot(S,pre,out):
    if S.startswith('hook'):
        import joinhq as J
        hz=None if S=='hook2' else ((255,206,176),30,260,.55); im,z,ID=ink(pre,J.birds(J.SK[S],S,int(pre[-3:])/30),hz,rk=.25 if S=='hook2' else .62)
    else: im=ink(pre,K.get(S),K.haze(S),rk=.25 if K.haze(S) is None else .5)[0]
    cv2.imwrite(out,post(im)[...,::-1])
if __name__=='__main__': shot(*sys.argv[1:4])
