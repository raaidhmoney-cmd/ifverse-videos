"""Re-render of the 2005 Santa shot (global frames 610..770). usage: python job3.py K OUTDIR   (K = 0 or 1)"""
import os,sys,subprocess
from job import frame
import imageio_ffmpeg
FR=list(range(610,771)); HALF=(FR[:81],FR[81:])
def run(k,outdir):
    fr=HALF[k]
    for n in range(0,len(fr),10):
        part=f'santa_{k}_{n//10:02d}'; mp=f'{outdir}/{part}.mp4'
        if os.path.exists(mp): continue
        d=f'{outdir}/{part}'; os.makedirs(d,exist_ok=True)
        for j,g in enumerate(fr[n:n+10]):
            p=f'{d}/{j:03d}.jpg'
            if not os.path.exists(p): frame(g,p+'.tmp.jpg'); os.rename(p+'.tmp.jpg',p); print('frame',g,flush=True)
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-framerate','30','-i',f'{d}/%03d.jpg','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',mp+'.part.mp4'],check=True)
        os.rename(mp+'.part.mp4',mp); print('PART',mp,flush=True); return
    print('ALL DONE')
if __name__=='__main__': run(int(sys.argv[1]),os.path.abspath(sys.argv[2]))
