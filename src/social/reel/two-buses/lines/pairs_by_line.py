import pickle,math,collections,statistics as st,sys
from multiprocessing import Pool
V,nm,towns=pickle.load(open('w.pkl','rb'))
L=collections.defaultdict(lambda:collections.defaultdict(list))
for n,p in V.items():
  for r in p: L[r[4]][n].append(r)
def one(l):
  B=L[l];tr=[]
  for n,p in B.items():
    i=0
    for j in range(1,len(p)+1):
      if j==len(p) or p[j][0]-p[j-1][0]>900: tr.append((n,p[i:j]));i=j
  if len(tr)<25: return
  # reference path: the trip with the most ground covered; stations every 500 m
  def plen(p): return sum(math.hypot(b[1]-a[1],b[2]-a[2]) for a,b in zip(p,p[1:]))
  C=collections.Counter()
  for n,p in tr:
    for c in {(round(r[1]/250),round(r[2]/250)) for r in p}:C[c]+=1
  cs=[c for c,k in C.items() if k>=.5*len(tr)]
  if len(cs)<6: return
  a,b=max(((u,v) for i,u in enumerate(cs) for v in cs[i:]),key=lambda q:math.dist(*q))
  # direction: which end is reached first
  f=0
  for n,p in tr:
    x=[r[0] for r in p if math.hypot(r[1]-a[0]*250,r[2]-a[1]*250)<300];y=[r[0] for r in p if math.hypot(r[1]-b[0]*250,r[2]-b[1]*250)<300]
    if x and y: f+=1 if x[0]<y[0] else -1
  if f<0:a,b=b,a
  # clean trips a->b
  T=[]
  for n,p in tr:
    ia=[i for i,r in enumerate(p) if math.hypot(r[1]-a[0]*250,r[2]-a[1]*250)<300];ib=[i for i,r in enumerate(p) if math.hypot(r[1]-b[0]*250,r[2]-b[1]*250)<300]
    if ia and ib and ib[0]>ia[-1]: T.append((n,p[ia[-1]:ib[0]+1]))
  if len(T)<25: return
  ref=sorted(T,key=lambda t:len(t[1]))[len(T)//2][1];d=[0]
  for u,v in zip(ref,ref[1:]): d.append(d[-1]+math.hypot(v[1]-u[1],v[2]-u[2]))
  pts=[]
  for k in range(0,11):
    s=d[-1]*k/10;i=next((i for i in range(1,len(d)) if d[i]>=s),len(d)-1);w=(s-d[i-1])/max(1e-6,d[i]-d[i-1])
    pts.append((ref[i-1][1]+(ref[i][1]-ref[i-1][1])*w,ref[i-1][2]+(ref[i][2]-ref[i-1][2])*w))
  res=[];meds=[];ex=None
  for k,(y,x) in enumerate(pts):
    ts=[]
    i0=k;yy,xx=y,x
    s0=d[-1]*k/10;i=next((i for i in range(1,len(d)) if d[i]>=s0),len(d)-1);j0=max(0,i-2);j1=min(len(ref)-1,i+1)
    hy,hx=ref[j1][1]-ref[j0][1],ref[j1][2]-ref[j0][2]
    for n,p in B.items():
      last=None;cur=None
      for u,v in zip(p,p[1:]):
        if v[0]-u[0]>200: continue
        dy,dx=v[1]-u[1],v[2]-u[2];q=dy*dy+dx*dx
        w=0 if q==0 else max(0,min(1,((y-u[1])*dy+(x-u[2])*dx)/q))
        e=math.hypot(u[1]+dy*w-y,u[2]+dx*w-x);t=u[0]+(v[0]-u[0])*w
        if e<200:
          c=0 if q<400 else (dy*hy+dx*hx)/math.sqrt(q*(hy*hy+hx*hx)+1)
          if cur is None or t-cur[3]>600:
            if cur and cur[2]>.3: ts.append((cur[1],n))
            cur=[e,t,c,t]
          else:
            cur[3]=t
            if e<cur[0]: cur[0],cur[1]=e,t
            cur[2]=max(cur[2],c)
      if cur and cur[2]>.3: ts.append((cur[1],n))
    ts=[q for q in ts if 6*3600<=q[0]<22*3600]
    ts.sort();g=[v[0]-u[0] for u,v in zip(ts,ts[1:]) if v[1]!=u[1]]
    if len(g)<20: res.append(None);continue
    res.append((sum(q<=120 for q in g),len(g)));meds.append(st.median(g)/60)
  ok=[r for r in res[2:10] if r]
  if len(ok)<6: return
  return dict(l=l,line=nm[l],trips=len(T),km=round(d[-1]/1000,1),med=round(st.median(meds),1),prof=[None if r is None else round(100*r[0]/r[1]) for r in res],mid=sum(r[0] for r in ok)/sum(r[1] for r in ok),cnt=[None if r is None else r[1] for r in res],raw=res,a=(round(32.003+a[0]*250/110574,3),round(34.877+a[1]*250/94401.6,3)),b=(round(32.003+b[0]*250/110574,3),round(34.877+b[1]*250/94401.6,3)))
if __name__=='__main__':
  with Pool(4) as P: R=[r for r in P.imap_unordered(one,list(L),chunksize=8) if r]
  pickle.dump(R,open('p2.pkl','wb'));R.sort(key=lambda r:-r['mid'])
  print(len(R))
  for r in R[:45]: print(r['line'],r['l'],r['trips'],r['km'],'med',r['med'],'mid%',round(100*r['mid'],1),r['prof'],r['cnt'])
  for m in (6,8,10,12,15): 
    q=[r for r in R if r['med']<=m];print(m,len(q),round(100*st.mean(r['mid'] for r in q),1),'start',round(st.mean(r['prof'][0] for r in q if r['prof'][0] is not None),1),'end',round(st.mean(r['prof'][9] for r in q if r['prof'][9] is not None),1))
