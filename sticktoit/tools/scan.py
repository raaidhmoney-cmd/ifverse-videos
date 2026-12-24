import sys,subprocess,numpy as np,cv2; sys.path.insert(0,'/tmp/v'); from list import L
from multiprocessing import Pool
def probe(f): return subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
def one(q):
    k,f=q; w,h,r=probe(f).split(',')[:3]; w,h=int(w),int(h); fps=eval(r); port=h>w; sw,sh=(108,192) if port else (192,108)
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={sw}:{sh}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,sh,sw,3); g=a.mean(3).astype(np.float32); n=len(a); d=np.abs(np.diff(g,axis=0)).mean((1,2)); d2=np.abs(g[2:]-g[:-2]).mean((1,2)); m=g.mean((1,2))
    pop=[round((i+1)/fps,2) for i in range(n-2) if d[i]>9 and d[i+1]>9 and d2[i]<min(d[i],d[i+1])*.35]
    fr=[];s=None
    for i,x in enumerate(list(d<.06)+[False]):
        if x and s is None: s=i
        if not x and s is not None:
            if i-s>=fps*.5: fr.append((round(s/fps,1),round((i-s)/fps,1)))
            s=None
    sec=[round(float(d[int(i*fps):int((i+1)*fps)].mean()),1) for i in range(int(n/fps))]; slow=[i for i,x in enumerate(sec) if x<.7]
    e=[int((x<2.).sum()) for x in (g[:,:,0].mean(1),g[:,:,-1].mean(1),g[:,0].mean(1),g[:,-1].mean(1))]
    dark=[i for i in range(int(n/fps)) if m[int(i*fps):int((i+1)*fps)].mean()<22]
    p=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],stdout=subprocess.PIPE).stdout,np.float32); rr=[20*np.log10(np.sqrt((p[i*8000:(i+1)*8000]**2).mean())+1e-6) for i in range(len(p)//8000)]; quiet=[i/2 for i,x in enumerate(rr) if x<-22]
    lo=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=[x.split()[1] for x in lo.split('\n') if x.strip().startswith('I:')][-1]; Pk=[x.split()[1] for x in lo.split('\n') if 'Peak:' in x][-1]
    return f"{k} {f.split('/')[-1][:38]} {w}x{h}@{fps:.0f} {n/fps:.1f}s frames {n} | pops {pop[:8]} | frozen {fr[:6]} | slow sec {slow} | hook motion {sec[:3]} | dark sec {dark} m0 {m[0]:.0f} | edge {e} | LUFS {I} pk {Pk} quiet {quiet[:12]}"
if __name__=='__main__':
    with Pool(2) as p:
        for r in p.imap(one,L): print(r,flush=True)
