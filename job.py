import os,sys,subprocess
B=[0,153,280,364,485,566,707,749,861,1014,1086]; NAMES=['hook','flood','count','loss','memorial','drill','knock','alive','capsule','end']
F=[(n,i/30,(B[k+1]-B[k])/30) for k,n in enumerate(NAMES) for i in range(B[k+1]-B[k])]
ROOT='/home/claude/ott3d'
def frame(g,out,samples=32,scale=1.0):
    n,t,d=F[g]; env=dict(os.environ,T=f'{t:.4f}',D=f'{d:.4f}',ATH='.02')
    subprocess.run([sys.executable,'lengede.py',n,out,str(samples),str(scale)],cwd=ROOT+'/p',env=env,check=True,stdout=subprocess.DEVNULL)
N=30; CH=[list(range(i*len(F)//N,(i+1)*len(F)//N)) for i in range(N)]
def run(k,outdir):
    for c in (k,k+10,k+20):
        mp=f'{outdir}/part_{c:02d}.mp4'
        if os.path.exists(mp): continue
        d=f'{outdir}/p{c:02d}'; os.makedirs(d,exist_ok=True)
        for j,g in enumerate(CH[c]):
            p=f'{d}/{j:03d}.jpg'
            if not os.path.exists(p): frame(g,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p); print('frame',g,flush=True)
        import imageio_ffmpeg
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-framerate','30','-i',f'{d}/%03d.jpg','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',mp+'.part.mp4'],check=True)
        os.rename(mp+'.part.mp4',mp); print('PART',mp,flush=True)
        return
    print('ALL DONE')
if __name__=='__main__': run(int(sys.argv[1]),os.path.abspath(sys.argv[2]))
