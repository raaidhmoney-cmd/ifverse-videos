import sys,os; os.environ['SS']='1'; a=int(sys.argv[1]); sys.argv=['x','n']; exec(open('render7.py').read().split("if __name__=='__main__':")[0]); import cv2
s=skia.Surface(W,H)
for f in range(a*8,N,16): frame(s,f); im=cv2.resize(s.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(270,480),interpolation=3)[:384]; cv2.putText(im,f'{f/60:.2f}',(4,14),0,.42,(0,0,255),1); cv2.imwrite(f'/tmp/fr/p{f:05d}.jpg',im,[1,92])
