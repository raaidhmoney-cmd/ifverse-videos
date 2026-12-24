import sys,os,math,cv2,numpy as np; os.chdir('/home/claude/studio/usb2'); sys.path[:0]=['/home/claude/studio/usb2','/home/claude/studio/usb2/f3']
import scene_pre2 as P, scene_duel2 as D, chor3
GY=898.
def jj(fi,t):
    p=fi.at(t); J=P.solve(p,fi.s>0); J['k']=fi.kind; w,d=J['wN'],J['d']; at=lambda q:(w[0]+d[0]*q,w[1]+d[1]*q)
    if fi.kind in('hammer','spear','axe'): J['eF'],J['wF']=P.ik(J['sh'],at({'hammer':-62,'spear':-84,'axe':-56}[fi.kind]),P.UA,P.FA,fi.s)
    J['yaw'],J['roll']=fi.yaw,fi.roll; return J
LEN=dict(hammer=(-84,158),spear=(-120,250),axe=(-74,140),shield=(-10,20),twin=(18,175),archer=(0,30),fk=(0,246),ik=(0,246))
def draw(im,J,sc,cx,cy):
    c=(60,60,230) if J['s']>0 else (230,120,30); hip=J['hip']; yr,rr=J['yaw'],J['roll']; cr,sr=math.cos(rr),math.sin(rr)
    def T(p):
        x,y=p[0]-hip[0],p[1]-hip[1]; x,y=x*cr-y*sr,x*sr+y*cr; x*=math.cos(yr); return (int((hip[0]+x-cx)*sc+im.shape[1]/2),int((hip[1]+y-cy)*sc+im.shape[0]/2))
    L=lambda a,b,w,c=c:cv2.line(im,T(a),T(b),c,max(1,int(w*sc)),cv2.LINE_AA); dk=tuple(int(v*.6) for v in c)
    L(J['hip'],J['kF'],22,dk);L(J['kF'],J['aF'],18,dk);L(J['sh'],J['eF'],16,dk);L(J['eF'],J['wF'],14,dk);L(J['hip'],J['ch'],30);L(J['ch'],J['hd'],14);cv2.circle(im,T(J['hd']),int(46*sc),c,-1,cv2.LINE_AA);L(J['hip'],J['kN'],24);L(J['kN'],J['aN'],20);L(J['sh'],J['eN'],18);L(J['eN'],J['wN'],16)
    w,d=J['wN'],J['d']; a,b=LEN[J['k']]; at=lambda q,r=0:(w[0]+d[0]*q-d[1]*r,w[1]+d[1]*q+d[0]*r); L(at(a),at(b),9,(40,40,40)); s=J['s']
    if J['k']=='hammer': L(at(158,-62),at(158,62),56,(0,140,255))
    if J['k']=='shield': L((w[0]+s*24,w[1]-106),(w[0]+s*24,w[1]+118),16,(200,160,60)); w2=J['wF']; L(w2,(w2[0]+d[0]*108,w2[1]+d[1]*108),8,(40,40,40)); cv2.circle(im,T((w2[0]+d[0]*108,w2[1]+d[1]*108)),int(24*sc),(90,90,90),-1)
    if J['k']=='twin':
        a2=math.atan2(-d[1],d[0]*s)+.35; w2=J['wF']; dd=(s*math.cos(a2),-math.sin(a2)); L((w2[0]+dd[0]*18,w2[1]+dd[1]*18),(w2[0]+dd[0]*175,w2[1]+dd[1]*175),9,(120,120,120))
    if J['k'] in('fk','ik'): L(at(20),at(246),14,(0,140,255) if s>0 else (255,200,120))
def sheet(name,fr,out,sc=.24,cols=5,w=1400,h=720,cx=None):
    X=chor3.FIGHTS[name](); T=[]
    for t in fr:
        im=np.full((int(h*sc),int(w*sc),3),245,np.uint8); JJ_=[jj(p,t) for p in X['P']]; c=cx or np.mean([J['hip'][0] for J in JJ_]); cv2.line(im,(0,int((898-590)*sc+h*sc/2)),(im.shape[1],int((898-590)*sc+h*sc/2)),(150,150,150),1); [draw(im,J,sc,c,590) for J in JJ_[::-1]]; k=[q for q in X['hits'] if q[0]==t]; cv2.putText(im,str(t)+(' '+k[0][1] if k else ''),(5,18),0,.5,(0,0,200) if k else (0,0,0),1,cv2.LINE_AA); T.append(im)
    while len(T)%cols: T.append(T[0]*0+245)
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]))
if __name__=='__main__': sheet(sys.argv[1],range(*map(int,sys.argv[2].split(','))),f'/tmp/ref/s_{sys.argv[1]}.png',float(sys.argv[3]) if len(sys.argv)>3 else .24)
