pre=f'tmp_r/lake_{NM}{os.getpid()}'; os.makedirs('tmp_r',exist_ok=True); shoot(pre,SP,PC)
from grade import post
import qpass_lake as qpass
def snow2d(im,n=150,seed=3,t=0.):
    H,W=im.shape[:2]; g=random.Random(seed); lay=np.zeros((H,W),np.uint8)
    for i in range(n):
        x0=g.randrange(W); y0=g.randrange(H); rd=g.uniform(2,6.5)*W/1080; v=int(g.uniform(130,235))
        x=x0+math.sin(t*1.6+i)*7*W/1080; y=(y0+t*rd*42)%H
        cv2.circle(lay,(int(x*16),int(y*16)),int(max(1,rd)*16),v,-1,cv2.LINE_AA,4)
    a=cv2.GaussianBlur(lay,(0,0),1.3*W/1080).astype(np.float32)[...,None]/255
    return (im*(1-a)+255*a+.5).astype(np.uint8)
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update()
def scr(p): c=wv(bpy.context.scene,cam,Vector(p)); return (c.x*1080,(1-c.y)*1920)
im=ink(pre,BG,None,rk=.46)[0]; clean=qpass.q(post(im)[...,::-1].copy()); base=clean if NM in('mine','stuck') else snow2d(clean,n=0,t=T)
_x=np.arange(256,dtype=np.float32); _y=np.where(_x<150,_x*.97,145.5+(_x-150)*.80)
base=cv2.LUT(base,np.clip(_y+.5,0,255).astype(np.uint8))
cv2.imwrite(OUT,base,[cv2.IMWRITE_JPEG_QUALITY,95])
for f in(pre+'.exr',pre+'_l.exr'): os.remove(f)
