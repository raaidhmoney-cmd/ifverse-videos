import subprocess,os
O='/home/claude/neon2/out/';P='/home/claude/neon2/out3/'
def cut(v,a,segs,out,gain,lim=.70):
    D=sum(b-x for x,b in segs); full=len(segs)==1 and segs[0][0]==0 and segs[0][1]>=999
    tmp='/tmp/v/tmp_out.mp4'; af=f'volume={gain}dB,alimiter=limit={lim}:attack=2:level=false'
    if full: subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-map','0:v','-map','1:a','-c:v','copy','-af',af,'-c:a','aac','-b:a','224k','-shortest','-movflags','+faststart',tmp],check=True)
    else:
        f=''
        for i,(x,b) in enumerate(segs): f+=f'[0:v]trim={x}:{b},setpts=PTS-STARTPTS[v{i}];[1:a]atrim={x}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-x-.012}:d=0.012[a{i}];'
        f+=''.join(f'[v{i}][a{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=1[v][s];[s]{af},afade=t=out:st={D-.05}:d=0.05[au]'
        subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-filter_complex',f,'-map','[v]','-map','[au]','-r','60','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-t',f'{D:.3f}','-movflags','+faststart',tmp],check=True)
    os.replace(tmp,out); print(out.split('/')[-1],flush=True)
F=[(0,9999)]
for n,s in (('1 - They Left You',F),('2 - Nobody Is Coming',F),('3 - Same 100 Dollars',F),('4 - Your Mind Fights Dirty',[(.45,28)]),('5 - Put It Down',[(0,25.3)]),('6 - Stop Chasing',F),('7 - One Brick a Day',[(0,29.3)])): cut(O+n+'.mp4',O+n+'.mp4',s,O+n+'.mp4',-1.6)
for n,s in (('2 - He Built Stairs',[(0,30.6)]),('5 - The Closer He Got',[(0,17.0),(18.644,29.4)]),('6 - Dads Shoes',[(0,30.9)])): cut(P+n+'.mp4',P+n+'.mp4',s,P+n+'.mp4',-.4,.76)
cut(O+'lust_v.mp4',O+'lust_music.wav',[(1.0,27.0),(28.876,60)],O+'10 - She Only Came at 2 AM (1 minute film).mp4',-1.8)
