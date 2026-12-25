import sys,subprocess
d,out,*rg=sys.argv[1:]; F=[x.split('@') for x in rg]; R=[tuple(map(int,x[0].split('-'))) for x in F]; NM=[(x[1] if len(x)>1 else None) for x in F]; N={'carry':1860,'carry16':1860,'getup2':1008,'line':1362}.get(d,1050)
for i,(a,b) in enumerate(R):
    if NM[i]: continue
    NM[i]=f'y{a}.mp4'; subprocess.run(['node','runhq.js',f'{d}/film.html','go',f'{d}/y{a}.mp4','30',repr(a/30),repr(b/30)],check=True)
inp=['-i',f'{d}/v.mp4']+sum([['-i',f'{d}/{NM[i]}'] for i in range(len(R))],[])+['-i',f'{d}/film.wav']; k=len(R)+1; f=f'[0:v]split={k}'+''.join(f'[o{i}]' for i in range(k))+';'; seg='';p=0;c=0
for i,(a,b) in enumerate(R):
    if a>p: f+=f'[o{i}]trim=start_frame={p}:end_frame={a},setpts=PTS-STARTPTS[s{c}];'; seg+=f'[s{c}]'; c+=1
    else: f+=f'[o{i}]nullsink;'
    f+=f'[{i+1}:v]trim=end_frame={b-a},setpts=PTS-STARTPTS[s{c}];'; seg+=f'[s{c}]'; c+=1; p=b
if p<N: f+=f'[o{k-1}]trim=start_frame={p},setpts=PTS-STARTPTS[s{c}];'; seg+=f'[s{c}]'; c+=1
else: f+=f'[o{k-1}]nullsink;'
f+=f'{seg}concat=n={c}:v=1:a=0,setpts=N/30/TB[v]'
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f,'-map','[v]','-map',f'{k}:a','-r','30','-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-af','volume=-0.6dB,alimiter=limit=0.60:attack=2:level=false','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',out],check=True); print('PATCHED',d)
