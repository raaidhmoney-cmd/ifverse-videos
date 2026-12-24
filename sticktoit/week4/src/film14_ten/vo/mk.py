import subprocess, os, glob, json
L = [('k1','kid','Are you me?'),('y1','you','What? Who are you?'),('k2','kid',"I'm you. I'm ten."),('k3','kid','Did we learn to fly?'),('y2','you:sad','No. We failed the test. Twice.'),('k4','kid','What happened the third time?'),('y3','you:sad','There was no third time.'),
('k5','kid','I fell off our bike today. Eleven times.'),('y4','you','And?'),('k6','kid','I got up twelve.'),('k7','kid',"It's okay. I'll wait."),('k8','kid','Now?'),('y5','you','Not yet.'),('k9','kid:excited','Now?'),('y6','you','Not yet.'),('y7','you:sad','We failed. Again.'),('k10','kid','How many is that?'),('y8','you:sad','Three.'),('k11','kid','Then get up four.'),
('t1','tower','Flight ten. You are cleared for takeoff.'),('k12','kid:whisper','Now?'),('y9','you','Now.'),('k13','kid:excited',"We're flying!"),('y10','you','You waited.'),('k14','kid:happy','You came back for me.')]
D='/home/claude/neon2/ten/vo/'
for n,t,s in L:
    open('/tmp/l.txt','w').write(f'[{t}] {s}\n'); r=subprocess.run(['python3','vo.py','make','/tmp/l.txt','--out',D+n,'--format','wav','--voices','you=am_michael,kid=af_sky+3,tower=am_echo','--speed','1.0'],capture_output=True,text=True)
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',D+n+'.wav'],capture_output=True,text=True).stdout.strip(); w=json.load(open(D+n+'_words.json'))['words'] if os.path.exists(D+n+'_words.json') else []
    print(n,d,[(q['w'],round(q['s'],2),round(q['e'],2)) for q in w], r.stderr[-200:] if not d else '')
