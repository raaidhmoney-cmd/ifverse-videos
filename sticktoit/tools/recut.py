"""tighter cuts of this week's last three: dead seconds out, phonk from the first frame"""
import subprocess,sys
N='/home/claude/neon/out/';PH='/home/claude/neon/phonk/'
J=dict(A5=('v4_noaudio.mp4','5 - Salary Day (SFX only).mp4',[(1.25,1.9),(2.0,8.3),(9.45,9.9),(11.45,14.2),(14.7,15.7),(16.7,18.7),(19.25,23.2)],'72203225-EMPIRE_SLOWED_X_REVERB.mp3',45.4-6.95,'5 - Salary Day v2.mp4'),
 A6=('v5_noaudio.mp4','6 - Gym Day 1 (SFX only).mp4',[(0,.9),(2.0,5.5),(6.0,7.6),(8.0,9.9),(10.0,14.4),(18.0,19.2)],'f0498bfd-Alxike_-_Funk_Estranho.mp3',38.42-4.4,'6 - Gym Day 1 v2.mp4'),
 A7=('v6_noaudio.mp4','7 - Blindfolded (SFX only).mp4',[(2.0,16.0),(20.0,21.2),(22.3,25.4)],'816f267a-FUNK_DE_BELEZA_SLOWED.mp3',54.41-7.3,'7 - Blindfolded v2.mp4'))
for k in sys.argv[1:]:
    v,s,seg,tr,off,out=J[k]; D=sum(b-a for a,b in seg); f=''
    for i,(a,b) in enumerate(seg): f+=f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-.02}:d=0.02,aresample=48000[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(len(seg)))+f'concat=n={len(seg)}:v=1:a=1[v][s];[2:a]aresample=48000,dynaudnorm=f=250:g=9:m=5,volume=-7dB,afade=t=in:d=0.02,afade=t=out:st={D-.3}:d=0.3[m];[s]volume=-3dB[q];[m][q]amix=inputs=2:normalize=0,volume={dict(A5=5.5,A6=2.5,A7=2)[k]}dB,alimiter=limit=0.70:level=false[au]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',N+v,'-i',N+s,'-ss',str(off),'-t',str(D),'-i',PH+tr,'-filter_complex',f,'-map','[v]','-map','[au]','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{D:.3f}','-movflags','+faststart',N+out],check=True); print(out,round(D,2))
