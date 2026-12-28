import os,sys,subprocess
DUR=[2.67,2.08,4.25,4.52,2.98,5.03,4.83,2.54,3.75,1.56]; NAMES=['hook','stuck','rig','mine','tilt','whirl','canal','escape','barges','swim']
D=[d+.17 for d in DUR]; D[-1]+=.9
B=[0]; acc=0
for d in D: acc+=d; B.append(round(acc*30))
F=[(n,i,i/30,D[k]) for k,n in enumerate(NAMES) for i in range(B[k+1]-B[k])]
ROOT=os.path.dirname(os.path.abspath(__file__))
def frame(g,out,samples=32,scale=1.0):
    n,i,t,d=F[g]; env=dict(os.environ,T=f'{t:.4f}',D=f'{d:.4f}',ATH='.02')
    subprocess.run([sys.executable,'lake.py',n,out,str(samples),str(scale)],cwd=ROOT+'/p',env=env,check=True,stdout=subprocess.DEVNULL)
SEL=[g for g,f in enumerate(F) if f[0] in ('hook','whirl','canal')]
N=10; CH=[SEL[i*len(SEL)//N:(i+1)*len(SEL)//N] for i in range(N)]
def run(k,outdir):
    for c in (k,):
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
