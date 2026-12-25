import sys; ts=[float(v) for v in sys.argv[1].split(',')]; sys.argv=['x','n']
exec(open('render4.py').read().split("if __name__=='__main__':")[0])
import cv2; o=[]
for t in ts: s=skia.Surface(W,H); frame(s,VT(t)); o.append(cv2.resize(s.toarray()[...,:3],(648,1152),interpolation=3)[150:950])
cv2.imwrite('/tmp/ref/o.jpg',np.hstack(o),[1,90])
