import subprocess,numpy as np,glob,os
SR=11025
for f in sorted(glob.glob('/home/claude/neon/phonk/*')):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
    if len(x)<SR: continue
    hop=110; n=len(x)//hop; S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,512)[::hop][:n]*np.hanning(512),axis=1)); lo=S[:,1:8].sum(1); on=np.maximum(0,np.diff(np.log1p(S),axis=0)).sum(1); fr=SR/hop
    ac=np.correlate(on-on.mean(),on-on.mean(),'full')[len(on)-1:]; a,b=int(.36*fr),int(.72*fr); k=a+np.argmax(ac[a:b]); 
    d=.5*(ac[k-1]-ac[k+1])/(ac[k-1]-2*ac[k]+ac[k+1]); 
    # refine at 16 beats
    kk=(k+d)*16; r=range(int(kk-10),int(kk+11)); k16=max(r,key=lambda i:ac[i]) if kk+11<len(ac) else kk; per=k16/16/fr
    rms=[float(np.sqrt((x[int(i*SR):int((i+1)*SR)]**2).mean())) for i in range(int(len(x)/SR))]
    lr=[float(lo[int(i*fr):int((i+1)*fr)].mean()) for i in range(len(rms)-1)]; m=max(lr)
    print(os.path.basename(f)[:34],round(len(x)/SR,1),'beat',round(per,4),'bpm',round(60/per,1)); print('  rms*100:',' '.join(str(int(100*v)) for v in rms)); print('  low%  :',' '.join(str(int(100*v/m)) for v in lr))
