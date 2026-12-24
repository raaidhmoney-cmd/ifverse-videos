import json,subprocess,sys,os
O=sys.argv[1]; D=sys.argv[2] if len(sys.argv)>2 else 'out'; EDL=json.load(open('edl5.json')); F=[];I=[]
for i,(k,a,n) in enumerate(EDL): I+=['-i',f'{D}/{k}.mp4']; F.append(f"[{i}:v]trim=start_frame={a}:end_frame={a+n},setpts=PTS-STARTPTS[v{i}]")
T=sum(n for _,_,n in EDL); m=len(EDL); f=';'.join(F)+';'+''.join(f'[v{i}]' for i in range(m))+f"concat=n={m}:v=1:a=0,tpad=stop_mode=clone:stop_duration={8/24},fade=t=out:st={(T-1)/24}:d=0.35[v]"
L=subprocess.run("ffmpeg -hide_banner -i clip5.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}'",shell=True,capture_output=True,text=True).stdout.strip(); g=-13.5-float(L)
subprocess.run(['ffmpeg','-y','-loglevel','error',*I,'-i','clip5.wav','-filter_complex',f,'-map','[v]','-map',f'{m}:a','-af',f'volume={g}dB,alimiter=limit=.89:level=false','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',O],check=True); print(O,L,round(g,1))
