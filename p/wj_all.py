"""Whole Wojtek Short, one frame: G=frame(12 fps)  wj_all.py OUT.jpg SAMPLES SCALE"""
import os,sys,json,math
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../wojtek/vo/dur.json')))
S=[0.]
for d in D: S.append(S[-1]+d+.22)
N=math.ceil((S[-1]+.35)*12)
m3=S[2]+1.0; m4=S[4]+1.25
# (start, script, SHOT, captions[(from,text)], AIM, push)
SH=[(0,'wj_hook_anim','',[(0,'Shells are exploding.'),(1.45,'Would you trust a bear\nto carry yours?')],'',0),
 (S[1],'wj_cub','',[(S[1],'Polish troops found him\nas an orphan cub in Iran.'),(S[2],'He drank from a bottle')],'',.55),
 (m3,'wj_more','wrestle',[(m3,'and wrestled the men.')],'',.5),
 (S[3],'wj_more','ship',[(S[3],'Then came a problem.'),(S[3]+1.25,'No pets allowed\non the ship to war.')],'',.6),
 (S[4],'wj_salute','',[(S[4],'So the army enlisted him,')],'',.5),
 (m4,'wj_salute','',[(m4,'with a rank, a number,\nand a paybook.')],'.22,-4.3,1.55,.12,-.8,1.55,41',.3),
 (S[5],'wj_hook_anim','war',[(S[5],'At Monte Cassino,'),(S[5]+1.4,'soldiers saw him\ncarrying ammunition.')],'1.7,-6.15,1.75,.22,0,1.42,43',.5),
 (S[6],'wj_salute','',[(S[6],'He was promoted\nto Corporal.')],'.55,-4.4,1.85,-.02,-.3,1.62,47',.45),
 (S[7],'wj_more','zoo',[(S[7],'His last home was\na zoo in Scotland,'),(S[7]+2.3,'where old friends\ncame to say hello.')],'',.7),
 (S[8],'wj_salute','',[(S[8],'Follow for more true stories\nthat sound fake.')],'',.4)]
def info(G):
    t=G/12.; i=max(i for i,s in enumerate(SH) if s[0]<=t+1e-6); s=SH[i]; end=SH[i+1][0] if i+1<len(SH) else N/12.
    cap=[c for f,c in s[3] if f<=t+1e-6][-1]; F=G-math.ceil(s[0]*12-1e-6)
    return s,dict(F=str(max(0,F)),SHOT=s[2],CAP=cap,AIM=s[4],DOL=str(s[5]),U=str(round((t-s[0])/(end-s[0]),4)),SCN='war' if s[1]=='wj_hook_anim' else '',BL='1' if G%37 in(20,21) else '0')
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    s,env=info(int(os.environ['G'])); os.environ.update(env)
    exec(compile(open(s[1]+'.py').read(),s[1]+'.py','exec'),{'__name__':'__main__'})
