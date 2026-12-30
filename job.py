"""Render one of 10 sets of the Wojtek Short.  python3 job.py K OUTDIR   (repo root = /home/claude/ott3d)"""
import os,sys,subprocess,math
ROOT=os.path.dirname(os.path.abspath(__file__)); N=353; CH=36
def main(k,out):
    os.makedirs(f'{out}/f{k}',exist_ok=True); fr=range(k*CH,min(N,(k+1)*CH))
    for j,g in enumerate(fr):
        p=f'{out}/f{k}/{j:03d}.jpg'
        if os.path.exists(p): continue
        env=dict(os.environ,G=str(g),ATH='.04')
        subprocess.run([sys.executable,'wj_all.py',p+'.tmp.jpg','24','1.0'],cwd=ROOT+'/p',env=env,check=True,stdout=subprocess.DEVNULL); os.rename(p+'.tmp.jpg',p)
        print('frame',g,flush=True)
    import imageio_ffmpeg
    mp=f'{out}/seg_{k:02d}.mp4'
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-framerate','12','-i',f'{out}/f{k}/%03d.jpg','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',mp+'.part.mp4'],check=True)
    os.rename(mp+'.part.mp4',mp); print('DONE',mp,len(fr))
if __name__=='__main__': main(int(sys.argv[1]),sys.argv[2])
