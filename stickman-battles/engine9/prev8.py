import sys,os; os.environ['SS']='1'; sys.argv=['x','n']; exec(open('render8.py').read().split("if __name__=='__main__':")[0]); import cv2
s=skia.Surface(W,H); I=[]
for f in range(0,N,12): frame(s,f); im=cv2.resize(s.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(200,356),interpolation=3)[:300]; cv2.putText(im,f'{tau(f/60):.2f}',(4,12),0,.38,(0,0,255),1); I.append(im)
while len(I)%14: I.append(I[0]*0)
for k in range(0,len(I),70): cv2.imwrite(f'/tmp/ref/v{k//70}.jpg',np.vstack([np.hstack(I[i:i+14]) for i in range(k,min(len(I),k+70),14)]),[1,90])
