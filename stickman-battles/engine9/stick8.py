import sys; ARGV8=sys.argv; sys.argv=['x','n']
from scene8 import *
import cv2
print('TOT',TOT)
E_=[('hip','neck'),('neck','head')]+[(a+s,b+s) for s in'LR' for a,b in(('sh','el'),('el','ha'),('th','kn'),('kn','ft'),('ft','to'))]
def cell(s,z=.16,w=250,h=190):
    im=np.full((h,w,3),255,np.uint8); a,b=V.rig(s),K_.rig(s); cx=(a[0][0,0]+b[0][0,0])/2; dx=abs(a[0][0,0]-b[0][0,0]); ys=[-a[0][0,1],-b[0][0,1]]; cy=-(max(0,(min(ys)+max(ys))/2-260)); z=min(z,(w-50)/(dx+300),(h-30)/(abs(ys[0]-ys[1])+700)); f=lambda p:(int(w/2+(p[0]-cx)*z),int(h-14+(p[1]-cy)*z))
    cv2.line(im,(0,f((0,0))[1]),(w,f((0,0))[1]),(170,170,170),1)
    for i,(x,hh,t0) in enumerate(PIL):
        if t0<s<CUT+.5: q=f((x-90,-ptop(i,s))); r=f((x+90,0)); cv2.rectangle(im,q,r,(240,220,170),1)
    for (P_,g,an,r),c,ln in((a,(200,120,0),215),(b,(30,30,210),255)):
        for m,n in E_: cv2.line(im,f(P_[J[m]]),f(P_[J[n]]),c if m[-1]!='R' else tuple(v*2//3 for v in c),2,cv2.LINE_AA)
        cv2.circle(im,f(P_[J['head']]+(P_[J['head']]-P_[J['neck']])*.8),max(2,int(50*z)),c,2,cv2.LINE_AA); q=math.radians(an); cv2.line(im,f((g[0]-100*math.cos(q),g[1]-100*math.sin(q))),f((g[0]+ln*math.cos(q),g[1]+ln*math.sin(q))),(0,0,0),1,cv2.LINE_AA)
    cv2.putText(im,f'{s:.2f}',(3,11),0,.38,(0,0,0),1); return im
if __name__=='__main__':
    t0,t1,n,c=float(ARGV8[1]),float(ARGV8[2]),int(ARGV8[3]),int(ARGV8[4]); I=[cell(s) for s in np.linspace(t0,t1,n)]
    while len(I)%c: I.append(I[0]*0)
    cv2.imwrite('/tmp/ref/st.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
