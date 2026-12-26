import sys,json,math,collections,statistics as st
from r import line,L,near,D,K,M
from multiprocessing import Pool
def load(c):
  o=[]
  for n,k,l,op,num,*q in json.load(open(D+f'day/{c:03d}.json')):
    if k==1: continue
    for j in range(0,len(q)-4,5):
      y,x=32+q[j+1]/1e5,34.8+q[j+2]/1e5
      if 32.05<y<32.10 and 34.765<x<34.81: o.append((k,n,num,c*600+q[j]+14400,y,x))
  return o
P=collections.defaultdict(list)
with Pool(4) as p:
  for o in p.map(load,range(6,126)):
    for k,n,num,t,y,x in o: P[k,n].append((t,y,x,num))
if 1:
  s=[r for (k,n),p in P.items() if k==2 for r in p];print('LR reports',len(s))
  c=collections.defaultdict(list)
  for t,y,x,_ in s: c[round(y,3)].append(x)
  print({k:(len(v),round(st.median(v),4)) for k,v in sorted(c.items()) if k>=32.06 and k<32.09})
for hi,lo in ((32.081,32.069),(32.079,32.0695)):
  for k,nm in ((2,'LR'),(0,'bus')):
    for d in 'SN':
      H=collections.defaultdict(list)
      for (kk,n),p in P.items():
        if kk!=k: continue
        p.sort();on=None
        a,b=(hi,lo) if d=='S' else (lo,hi)
        for u,v in zip(p,p[1:]):
          if v[0]-u[0]>300 or (k==0 and (u[3]!=v[3] or not near((u[2]-34.877)*K,(u[1]-32.003)*M) or not near((v[2]-34.877)*K,(v[1]-32.003)*M))): on=None;continue
          for g in (a,b):
            if (u[1]-g)*(v[1]-g)<=0 and u[1]!=v[1]:
              t=u[0]+(v[0]-u[0])*(g-u[1])/(v[1]-u[1])
              if g==a and ((v[1]<u[1])==(d=='S')): on=t
              elif g==b and on is not None and ((v[1]<u[1])==(d=='S')): H[int(on//3600)].append((t-on)/60);on=None
      print(hi,lo,nm,d,{h:(len(v),round(st.median(v),1)) for h,v in sorted(H.items()) if len(v)>3})
