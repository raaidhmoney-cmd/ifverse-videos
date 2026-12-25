import subprocess,numpy as np,sys
from scipy.signal import butter,sosfiltfilt
SR=22050; f=sys.argv[1]
m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); H=110
k=sosfiltfilt(butter(3,150,fs=SR,output='sos'),m); n=len(m)//H-8; e=np.sqrt(np.array([(k[i*H:i*H+220]**2).mean() for i in range(n)])); on=np.maximum(0,np.diff(e,prepend=e[0])); on=np.minimum(on/np.percentile(on,99),1.5); r=SR/H
full=np.sqrt(np.array([(m[i*H:i*H+1024]**2).mean() for i in range(n)])); w=np.maximum.reduce([np.roll(on,s) for s in range(-4,5)]); best=[]
for bpm in np.arange(float(sys.argv[2]),float(sys.argv[3]),.05):
    p=60/bpm
    for ph in np.arange(0,p,.01): idx=((np.arange(20,len(m)/SR-10,p)+ph)*r).astype(int); best.append((w[idx[idx<n]].mean(),bpm,ph))
best.sort(reverse=True); print(best[:2]); s,bpm,ph=best[0]; p=60/bpm; t0=(20+ph)%p; N=int((n/r-t0)/p)
print('t0',t0,'P',p); b=lambda i:t0+i*p
print('beat',[f'{i}:{w[int(b(i)*r)]:.1f}/{full[int(b(i)*r):int((b(i)+p)*r)].mean():.1f}' for i in range(N)])
