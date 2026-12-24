import sys,cv2,numpy as np,math; sys.path.insert(0,'/home/claude/studio/usb2/f3'); import duel9m as U
X=U.fight(); T=[]; a,b,c=map(float,sys.argv[1].split(',')); sc=.26
for t in np.arange(a,b,c):
    im=np.full((190,330,3),245,np.uint8); Js=[U.pose(p,t) for p in X['P']]; cx=np.mean([J[0]['hip'][0] for J in Js]); cv2.line(im,(0,int((898-590)*sc+95)),(330,int((898-590)*sc+95)),(150,150,150),1)
    for (J,P,kN,kF),col in list(zip(Js,((50,60,230),(230,120,30))))[::-1]:
        f=lambda p:(lambda q:(int((q[0]-cx)*sc+165),int((q[1]-590)*sc+95)))(U.fwd(np.array([p[0],p[1],0.]),J['hip'],J['yaw'],J['roll'])); dk=tuple(int(v*.6) for v in col); L=lambda a,b,w,k=col:cv2.line(im,f(J[a]),f(J[b]),k,w,cv2.LINE_AA)
        L('hip','kF',6,dk);L('kF','aF',5,dk);L('sh','eF',5,dk);L('eF','wF',4,dk);L('hip','ch',8);cv2.circle(im,f(J['hd']),12,col,-1,cv2.LINE_AA);L('hip','kN',6);L('kN','aN',5);L('sh','eN',5);L('eN','wN',4);cv2.circle(im,f(kN),4,(0,0,0),-1)
    h=[q for q in X['hits'] if abs(q[0]-t)<c/2]; cv2.putText(im,f'{t:g} '+(h[0][1] if h else ''),(4,16),0,.5,(0,0,200) if h else (0,0,0),1); T.append(im)
while len(T)%8: T.append(T[0]*0+245)
cv2.imwrite('/tmp/ref/d.jpg',np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]))
