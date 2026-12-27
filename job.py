import os,sys,subprocess,glob,json
# name, frames, shot length in seconds
S=[('hook',69,0),('sburn',63,2.1),('sbuild',108,3.6),('sash',105,3.5),('sagain',61,2.03),('stour',99,3.3),('sjail',105,3.5),('ssanta',161,5.36),('smoney',105,3.5),('sheli',162,5.4),('sguard',79,2.63),('sthirty',62,2.07),('stoday',124,4.13)]
F=[(n,i,i/30,d) for n,c,d in S for i in range(c)]                 # global frame list, 1303 frames
SEG=33; ROOT=os.path.dirname(os.path.abspath(__file__))
def frame(g,out,samples=32,scale=1.0):
    n,i,t,d=F[g]; env=dict(os.environ,T=str(t),D=str(d or 2.4),ATH='.02',N3='48')
    subprocess.run([sys.executable,'goat.py',n,out,str(samples),str(scale)],cwd=ROOT+'/p',env=env,check=True,stdout=subprocess.DEVNULL)
def segments(k,K=10): return [s for s in range((len(F)+SEG-1)//SEG) if s%K==k]
def segment(s,outdir):
    os.makedirs(f'{outdir}/f{s:02d}',exist_ok=True)
    fr=range(s*SEG,min(len(F),(s+1)*SEG))
    for j,g in enumerate(fr):
        p=f'{outdir}/f{s:02d}/{j:03d}.jpg'
        if not os.path.exists(p): frame(g,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p)
    import imageio_ffmpeg
    mp=f'{outdir}/seg_{s:02d}.mp4'
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-framerate','30','-i',f'{outdir}/f{s:02d}/%03d.jpg','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',mp+'.part.mp4'],check=True)
    os.rename(mp+'.part.mp4',mp); return mp
if __name__=='__main__': print(segment(int(sys.argv[1]),sys.argv[2]))
