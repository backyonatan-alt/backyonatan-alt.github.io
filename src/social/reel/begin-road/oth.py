# other north-south streets & all centre: moving-in-service speed, 1 km gates by lat 32.069->32.081 crossing for buses NOT on Begin, grouped by longitude
import collections,statistics as st,math,json
from multiprocessing import Pool
from r import D,K,M,near
def load(c):
  o=[]
  for n,k,l,op,num,*q in json.load(open(D+f'day/{c:03d}.json')):
    if k!=0: continue
    for j in range(0,len(q)-4,5):
      y,x=32+q[j+1]/1e5,34.8+q[j+2]/1e5
      if 32.06<y<32.10 and 34.765<x<34.80: o.append((n,num,c*600+q[j]+14400,y,x))
  return o
P=collections.defaultdict(list)
with Pool(4) as p:
  for o in p.map(load,range(6,120)):
    for n,num,t,y,x in o: P[n].append((t,y,x,num))
S={'Ibn Gabirol':(34.7795,34.7835,32.073,32.087),'Dizengoff':(34.7715,34.7765,32.078,32.090),'Ben Yehuda':(34.767,34.7715,32.078,32.090),'Begin':(None,None,32.0705,32.081),'Namir':(None,None,32.083,32.094)}
for s,(x0,x1,lo,hi) in S.items():
  H=collections.defaultdict(list)
  for n,p in P.items():
    p.sort();on=None
    for u,v in zip(p,p[1:]):
      ok=(near((v[2]-34.877)*K,(v[1]-32.003)*M) and near((u[2]-34.877)*K,(u[1]-32.003)*M)) if x0 is None else x0<v[2]<x1 and x0<u[2]<x1
      if v[0]-u[0]>300 or u[3]!=v[3] or not ok: on=None;continue
      for g in (lo,hi):
        if (u[1]-g)*(v[1]-g)<=0 and u[1]!=v[1]:
          t=u[0]+(v[0]-u[0])*(g-u[1])/(v[1]-u[1]);dn=v[1]<u[1]
          if (g==hi)==dn: on=(t,dn)
          elif on and on[1]==dn: H[int(on[0]//3600)].append((hi-lo)*110.574/((t-on[0])/3600));on=None
  f=lambda a,b:[x for h in range(a,b) for x in H[h]]
  print(s,'N-S km/h median: 7-10',len(f(7,10)),round(st.median(f(7,10) or [0]),1),'15-19',len(f(15,19)),round(st.median(f(15,19) or [0]),1),'21-24',len(f(21,24)),round(st.median(f(21,24) or [0]),1))
