import pickle,math,json,numpy as np
V,nm=pickle.load(open('v.pkl','rb'));KY,KX=110574,94401.6
h=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d}'
O=lambda r:(r[0],r[2]-34.877*KX,r[1]-32.003*KY) # t,e,n metres
N=['50872804','53135503','53135803','50876004','17051404']
ps={n:[O(r) for r in p if 14.9*3600<r[0]<17.75*3600] for (l,n),p in V.items() if l==2369}
# seed path: bus C trip, then refine with all buses this afternoon
seed=[r[1:] for r in ps['17051404'] if r[0]>15.55*3600]
def res(path,step=40):
  P=np.array(path,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=np.r_[True,np.diff(d)>0];P,d=P[k],d[k]
  s=np.arange(0,d[-1],step);return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
R=res(seed)
def track(p,R,step=40,start=0,maxd=260):
  # monotone matching by DP over candidates
  R=np.asarray(R);n=len(R);INF=1e12;cost=np.full(n,INF);cost[:]=0;bk=[];pts=np.array([r[1:] for r in p])
  for i,q in enumerate(pts):
    d=np.hypot(*(R-q).T);
    if i: 
      pm=np.minimum.accumulate(cost);idx=np.where(cost==pm,np.arange(n),0);idx=np.maximum.accumulate(idx)
      bk.append(idx);cost=pm+d**2
    else: cost=d**2
  j=int(np.argmin(cost));out=[j]
  for b in reversed(bk): j=int(b[j]);out.append(j)
  out.reverse();return [(a[0],k*step,float(np.hypot(*(R[k]-a[1:])))) for a,k in zip(p,out)]
allp={k:v for k,v in ps.items()}
for (l,n),p in V.items():
  if l==2369:
    q=[O(r) for r in p];
    for a in range(6,22,2):
      z=[r for r in q if a*3600<=r[0]<(a+2)*3600]
      if len(z)>20 and z[0][2]>z[-1][2]+5000: allp[n+str(a)]=z
print('trips',len(allp),'route',len(R)*40)
for it in range(5):
  acc=[[] for _ in R]
  for p in allp.values():
    for (t,s,d),r in zip(track(p,R),p):
      if d<(230 if it<2 else 120): acc[int(s/40)].append(r[1:])
  Q=[]
  for i in range(len(R)):
    w=[x for j in range(max(0,i-1),min(len(R),i+2)) for x in acc[j]]
    Q.append(np.median(np.array(w),axis=0) if len(w)>=6 else R[i])
  R=res(Q)
print('final',len(R)*40)
tr={}
for n in N:
  t=track(ps[n],R);print(n,'median off',np.median([x[2] for x in t]),max(x[2] for x in t),h(t[0][0]),t[0][1],h(t[-1][0]),t[-1][1]);tr[n]=[(x[0],x[1]) for x in t]
stop=np.array([(34.748-34.877)*KX,(32.0267-32.003)*KY]);print('stop s',int(np.argmin(np.hypot(*(R-stop).T)))*40,'start',int(np.argmin(np.hypot(*(R-np.array([(34.8074-34.877)*KX,(32.1132-32.003)*KY])).T)))*40)
json.dump({'route':[[round(a),round(b)] for a,b in R],'tr':tr,'N':N,'others':{k:[(x[0],x[1]) for x in track(p,R)] for k,p in ps.items() if k not in N}},open('route.json','w'))
