import sys,bisect,json
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','glow'))
from count import rep
T,K=rep(range(0,144))
B={n:sorted(r[0] for r in p) for n,p in T.items() if K[n][0]=='bus'}
R={n:sorted(r[0] for r in p) for n,p in T.items() if K[n][0]=='rail'}
import collections
print(collections.Counter(v[0] for v in K.values()))
f=lambda D,t:sum(bisect.bisect_left(p,t+300)>bisect.bisect_left(p,t) for p in D.values())
out={t:f(B,t) for t in range(14400,14400+86400-299,300)}
for t in range(14400,14400+86400-299,900): print(f"{t//3600%24:02d}:{t//60%60:02d}",out[t],f(R,t),end=' | ')
m=sorted(out.items(),key=lambda x:-x[1])[:6];print('\nTOP',[(f"{t//3600}:{t//60%60:02d}",v) for t,v in m]);
for a,b in((10,14),(15,20)):print(a,b,max((v,f"{t//3600}:{t//60%60:02d}") for t,v in out.items() if a*3600<=t<b*3600),min((v,f"{t//3600}:{t//60%60:02d}") for t,v in out.items() if a*3600<=t<b*3600))
json.dump(out,open('day.json','w'))
