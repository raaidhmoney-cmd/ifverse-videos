import json,re,statistics as st,urllib.request,datetime
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
A=json.load(open('a2.json')); chs=sorted({v['ch'] for v in A})
now=datetime.datetime(2026,12,24,10,0,tzinfo=datetime.timezone.utc)
def feed(c):
    try:
        x=urllib.request.urlopen(f'https://www.youtube.com/feeds/videos.xml?channel_id={c}',timeout=20).read().decode()
        out=[]
        for e in x.split('<entry>')[1:]:
            vid=re.search(r'<yt:videoId>(.*?)</yt:videoId>',e).group(1); v=int(re.search(r'views="(\d+)"',e).group(1)); p=re.search(r'<published>(.*?)</published>',e).group(1)
            out.append((vid,v,max((now-datetime.datetime.fromisoformat(p)).total_seconds()/86400,.5)))
        return c,out
    except Exception: return c,None
with ThreadPoolExecutor(12) as ex: B=dict(ex.map(feed,chs))
json.dump(B,open('feeds.json','w'))
print('channels',len(chs),'ok',sum(1 for v in B.values() if v))
for v in A:
    L=[x for x in (B.get(v['ch']) or []) if x[0]!=v['id']]
    v['base']=st.median([x[1]/x[2] for x in L]) if len(L)>=5 else None
    v['mult']=v['vpd']/v['base'] if v['base'] and v['base']>=50 else None
M=[v for v in A if v['mult']]; json.dump(M,open('mult.json','w'))
g=defaultdict(list)
for v in M: g[v['fmt']].append(v['mult'])
print('n',len(M)); print('fmt n medMult p75 share>=3x')
for f,L in sorted(g.items(),key=lambda kv:-st.median(kv[1])):
    L=sorted(L); print(f,len(L),round(st.median(L),2),round(L[int(len(L)*.75)],2),round(sum(x>=3 for x in L)/len(L),2))
for a,b in [(0,20),(20,35),(35,50),(50,62),(62,181)]:
    L=[v['mult'] for v in M if a<v['dur']<=b]; print('dur',a,b,len(L),round(st.median(L),2) if L else '-')
print('--top outliers by multiple')
for v in sorted(M,key=lambda v:-v['mult'])[:35]: print(round(v['mult'],1),int(v['base']),v['views'],v['dur'],v['fmt'],'|',v['cht'][:18],'|',v['title'][:75],'|',v['id'])
