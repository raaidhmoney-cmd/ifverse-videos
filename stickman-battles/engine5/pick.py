import glob,subprocess,numpy as np,json,os
from scipy.signal import butter,sosfiltfilt
SR=22050; T=json.load(open('/home/claude/studio/usb4/r4.json'))['T']; TOT=len(T)/60; VT=lambda t:next(i for i,v in enumerate(T) if v>=t-1e-9)/60
EV=[(.12,1.2),(.52,1),(1.0,1),(2.46,1.3),(3.06,1.5),(4.02,1.5),(5.34,2),(5.98,1),(8.30,1),(8.55,1),(9.10,1),(9.50,1),(9.90,1),(10.25,1.8),(11.62,1),(11.94,1),(12.30,1.3),(14.55,1.5),(14.80,3)]; H=256
for f in sorted(glob.glob('/mnt/user-data/uploads/*.mp3')):
    if os.path.basename(f)[:8] not in('61687a2d','743d6f36','6bc77f88','348bfe86','64f528ac','f806bcfe'): continue
    m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    k=sosfiltfilt(butter(3,140,fs=SR,output='sos'),m); n=len(m)//H-4
    e=np.sqrt(np.array([(k[i*H:i*H+1024]**2).mean() for i in range(n)])); on=np.maximum(0,np.diff(e,prepend=e[0])); on/=np.percentile(on,99); on=np.minimum(on,1.5)
    full=np.sqrt(np.array([(m[i*H:i*H+1024]**2).mean() for i in range(n)])); cs=np.r_[0,np.cumsum(full)]; w=np.maximum.reduce([np.roll(on,s) for s in range(-3,4)])
    a=on-on.mean(); ac=np.correlate(a,a,'full')[len(a):]; r=SR/H; lo,hi=int(r*60/190)-1,int(r*60/70); bpm=60*r/(lo+1+np.argmax(ac[lo:hi]))
    L=int(TOT*r); best=[]
    for o in range(0,n-L-2): sc=sum(q*w[o+int(VT(t)*r)] for t,q in EV)/sum(q for _,q in EV); g=(cs[o+L]-cs[o])/L; best.append((sc*(g/np.percentile(full,80))**.7,o/r,sc,g))
    best.sort(reverse=True); print(os.path.basename(f)[9:],'dur',round(len(m)/SR),'bpm',round(bpm,1),'best',[round(float(v),3) for v in best[0]],'start rms',round(float(full[int(best[0][1]*r):int(best[0][1]*r)+40].mean()),2),'beats/s',round((np.diff(np.where(on>.5)[0])>8).sum()/(len(m)/SR),2))
print(TOT)
