# measurable checks only; everything else in the checklist still needs eyes (or is UNVERIFIED)
import sys,re,subprocess,imageio_ffmpeg
F=imageio_ffmpeg.get_ffmpeg_exe()
for v in sys.argv[1:]:
    r=subprocess.run([F,'-hide_banner','-i',v,'-vf','blackdetect=d=0.05:pix_th=0.10,freezedetect=n=0.001:d=0.5','-af','silencedetect=n=-50dB:d=0.7,ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    g=lambda p:(re.findall(p,r) or ['?'])[-1]
    print(v,'|',g(r'Duration: 00:00:([\d.]+)'),'s |',g(r'Video: .*?, (\d{3,4}x\d{3,4})'),g(r'([\d.]+) fps'),'fps | black',r.count('black_start'),'| freeze',r.count('freeze_start'),'| silence',r.count('silence_start'),'| LUFS',g(r'I:\s+(-?[\d.]+) LUFS'),'| peak',g(r'Peak:\s+(-?[\d.]+) dBFS'))
