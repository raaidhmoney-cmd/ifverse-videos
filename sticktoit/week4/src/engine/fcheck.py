# every frame of a film: black, blown out, frozen, one-frame flashes
import sys,subprocess,numpy as np
f=sys.argv[1]; wide='16x9' in f; w,h=(160,90) if wide else (90,160)
p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,h,w).astype(np.float32); n=len(a)
m=a.mean((1,2)); s=a.std((1,2)); d=np.r_[0,np.abs(a[1:]-a[:-1]).mean((1,2))]
def runs(ix):
    o=[]; 
    for i in ix:
        if o and i-o[-1][1]<=1:o[-1][1]=i
        else:o.append([i,i])
    return ' '.join(f'{x}-{y}({x/30:.1f}s)' for x,y in o)
print(f,n); print(' dark:',runs(np.where((m<14))[0])); print(' empty:',runs(np.where(s<12)[0])); print(' white:',runs(np.where(m>225)[0]))
print(' frozen:',runs(np.where(d[1:]<.25)[0]+1))
flash=[i for i in range(1,n-1) if d[i]>18 and d[i+1]>18 and np.abs(a[i+1]-a[i-1]).mean()<.6*min(d[i],d[i+1])]
print(' one-frame:',flash)
# calm stretches: little change for over 1.2 s
c=np.convolve(d,np.ones(30)/30,'same'); print(' calm:',runs(np.where(c<1.6)[0]))
