import pickle,numpy as np,math,json
V,nm=pickle.load(open('v.pkl','rb'));KY,KX=110574,94401.6
Q=np.array(json.load(open('route189.json')))*[KY,KX]
N={}
for (l,n),p in V.items():
  if l==9813: N[n]=np.array(p)
def at(n,t0):
  p=N[n];t=p[:,0];i=np.searchsorted(t,t0)
  if i==0 or i>=len(t) or t[i]-t[i-1]>250: return
  f=(t0-t[i-1])/max(1,t[i]-t[i-1]);q=p[i-1,1:]+(p[i,1:]-p[i-1,1:])*f;d=np.hypot(*(Q-q).T);j=int(d.argmin());return j*.04,round(d.min()),round(min(t0-t[i-1],t[i]-t0)),n[-6:]
for t0 in range(int(7.5*3600),int(7.62*3600),20):
  o=sorted(x for x in (at(n,t0) for n in N) if x)
  print(f'{t0//3600}:{t0%3600//60:02d}:{t0%60:02d}',' | '.join('%.2f%s'%(x[0],'' if x[1]<120 else '(off %d)'%x[1]) for x in o),' age',max(x[2] for x in o))
