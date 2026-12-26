# real rides, all vehicles on the stretch in the race window, extra seconds per 165 m, medians by hour
import json,pickle,statistics as st,collections
from r import D,K,M,near
lo,hi=32.069,32.081;f=lambda y:(y-lo)/(hi-lo)
R=pickle.load(open('../begin/lr.pkl','rb'))
b=next(r for r in R if r[0]==0 and r[3]=='N' and r[4]=='605' and r[5]=='65857201' and int(r[1]//60)==17*60+9)
t=next(r for r in R if r[0]==2 and r[3]=='N' and r[5]=='33' and 17<=r[1]/3600<17.2)
tr=lambda r:[(round(p[0]-r[1],1),round(f(p[1]),4)) for p in r[6]]
print(b[:6],tr(b));print(t[:6],tr(t))
P=collections.defaultdict(list)
for c in range(77,81):
  for n,k,l,op,num,*q in json.load(open(D+f'day/{c:03d}.json')):
    if k!=0: continue
    for j in range(0,len(q)-4,5):
      y,x=32+q[j+1]/1e5,34.8+q[j+2]/1e5
      if 32.064<y<32.086 and near((x-34.877)*K,(y-32.003)*M): P[n].append((c*600+q[j]+14400-b[1],f(y)))
O=[]
for n,p in P.items():
  if n==b[5]: continue
  p.sort();p=[q for q in p if -90<q[0]<560]
  if len(p)<3: continue
  seg=[p[0]]
  for u,v in zip(p,p[1:]):
    if v[0]-u[0]>130 or abs(v[1]-u[1])<.004 and 0:
      if len(seg)>2: O.append(seg)
      seg=[]
    seg.append(v)
  if len(seg)>2: O.append(seg)
O=[dict(d=1 if s[-1][1]>s[0][1] else -1,p=[(round(a,1),round(z,4)) for a,z in s]) for s in O if abs(s[-1][1]-s[0][1])>.1]
print('others',len(O),collections.Counter(o['d'] for o in O),'on stretch at 120 s',sum(1 for o in O if o['p'][0][0]<=120<=o['p'][-1][0]))
def prof(d,a,z):
  T=[]
  for r in R:
    if r[0]!=0 or r[3]!=d or not a<=r[1]//3600<z: continue
    A=[0]*8
    for u,v in zip(r[6],r[6][1:]):
      n=max(1,int(v[0]-u[0])//2)
      for i in range(n):
        g=f(u[1]+(v[1]-u[1])*(i+.5)/n)
        if 0<=g<1: A[int(g*8)]+=(v[0]-u[0])/n
    T.append(A)
  return [st.mean(c) for c in zip(*T)]
X=[(prof('S',15,19)[i]-prof('S',21,24)[i]+prof('N',15,19)[i]-prof('N',21,24)[i])/2 for i in range(8)] if 0 else None
a,b2,c,d=prof('S',15,19),prof('S',21,24),prof('N',15,19),prof('N',21,24);X=[round(r-s,1) for r,s in zip(c,d)]
print('extra',X,sum(X))
H=[(h,round(st.median(r[2] for r in R if r[0]==0 and r[1]//3600==h),2),round(st.median(r[2] for r in R if r[0]==2 and r[1]//3600==h),2)) for h in range(6,24)]
print(H)
json.dump(dict(bus=tr(b),train=tr(t),O=O,X=X,H=H),open('two.json','w'))
