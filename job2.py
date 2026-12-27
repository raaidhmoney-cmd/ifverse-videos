import os,sys,subprocess
from job import F,frame,ROOT
CHANGED=list(range(69,345))+list(range(406,876))+list(range(1117,1179))   # only the shots that were fixed
N=30; CH=[CHANGED[i*len(CHANGED)//N:(i+1)*len(CHANGED)//N] for i in range(N)]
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
        return                      # push this part before going on
    print('ALL DONE')
if __name__=='__main__': run(int(sys.argv[1]),os.path.abspath(sys.argv[2]))
