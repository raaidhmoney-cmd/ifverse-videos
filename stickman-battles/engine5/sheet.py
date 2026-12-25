import sys,numpy as np,cv2; from bvh import *
ks=sys.argv[1].split(','); st=float(sys.argv[2]) if len(sys.argv)>2 else .25; rows=[]
for a in ks:
    k,*r=a.split(':'); o=load(k); n=len(o['hip']); t0=float(r[0]) if r else 0; t1=float(r[1]) if len(r)>1 else n/60; 
    f=o['face'][int(t0*60):int(t1*60)+1]; d=(np.median(o['ftL'],0)*0+0); fd=np.median(np.cross(np.array([0,1.,0]),(o['shL']-o['shR'])[int(t0*60):int(min(t1*60,t0*60+30))+1]),0); az=np.degrees(np.arctan2(-fd[2],fd[0])) if len(r)<3 else float(r[2])
    v=view(o,-az if 0 else 0) if 0 else None
    best=None
    for s in(1,-1):
        v=view(o,s*az); x=np.cross(np.array([0,1.,0]),v['shL'][int(t0*60)]-v['shR'][int(t0*60)])
        c=v['toL'][int(t0*60)]-v['ftL'][int(t0*60)]+v['toR'][int(t0*60)]-v['ftR'][int(t0*60)]
        if best is None or c[0]>best[0]: best=(c[0],v,s*az)
    v=best[1]; T=np.arange(t0,min(t1,n/60-.02),st); print(k,'len',round(n/60,1),'az',round(best[2],1),len(T)); H=150; row=[]
    for t in T:
        i=int(t*60); im=np.full((H,150,3),255,np.uint8); hp=v['hip'][i]; sc=H/42.; gy=min(v['toL'][:,1].min(),v['toR'][:,1].min())
        P=lambda q:(int(75+(v[q][i][0]-hp[0])*sc),int(H-10-(v[q][i][1]-gy)*sc))
        for c,B in(((200,150,120),['shR elR haR','thR knR ftR toR']),((40,40,40),['hip chest neck head','thL thR','shL shR']),((40,40,220),['shL elL haL','thL knL ftL toL'])):
            for b in B:
                b=b.split()
                for p,q in zip(b,b[1:]): cv2.line(im,P(p),P(q),c,3,cv2.LINE_AA)
        h=P('head'); cv2.circle(im,h,9,(40,40,40),2,cv2.LINE_AA); fx=v['face'][i]; cv2.line(im,h,(int(h[0]+fx[0]*14),int(h[1]-fx[1]*14)),(0,160,0),2); cv2.putText(im,f'{t:.2f}',(3,12),0,.38,(0,0,0),1); cv2.putText(im,f'{hp[0]:.0f}',(110,12),0,.35,(150,0,0),1); cv2.line(im,(0,H-10),(150,H-10),(180,180,180),1); row.append(im)
    while len(row)%16: row.append(np.full((H,150,3),230,np.uint8))
    im=np.vstack([np.hstack(row[i:i+16]) for i in range(0,len(row),16)]); cv2.putText(im,k,(3,30),0,.5,(0,0,255),2); rows.append(im)
cv2.imwrite('/tmp/ref/d.jpg',np.vstack(rows))
