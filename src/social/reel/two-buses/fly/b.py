import pickle,numpy as np,json,math
V,nm=pickle.load(open('v.pkl','rb'))
def look(l,t0,th=250):
  o=[]
  for (a,n),p in V.items():
    if a!=l: continue
    p=np.array(p);t=p[:,0];i=np.searchsorted(t,t0)
    if i==0 or i>=len(t): continue
    g=t[i]-t[i-1]
    if g>300: continue
    f=(t0-t[i-1])/max(1,g);y=p[i-1,1]+(p[i,1]-p[i-1,1])*f;x=p[i-1,2]+(p[i,2]-p[i-1,2])*f
    j=np.searchsorted(t,t0-300);k=min(np.searchsorted(t,t0+300),len(t)-1);mv=math.hypot(p[k,1]-p[j,1],p[k,2]-p[j,2])
    o.append([y/110574,x/94401.6,n,round(g),round(mv),round(min(t0-t[i-1],t[i]-t0))])
  o.sort(reverse=True)
  print('\nline',nm[l],l,f'{t0//3600}:{t0%3600//60:02d}:{t0%60:02d}',len(o),'buses')
  for q,r in zip(o,o[1:]+[None]):
    d='' if r is None else round(math.hypot((q[0]-r[0])*110574,(q[1]-r[1])*94401.6))
    print('  %.4f %.4f %s gap %ss moved10min %s nearest report %ss | to next south %s m'%(*q,d))
H=lambda a,b,c=0:a*3600+b*60+c
look(9813,H(7,31));look(9813,H(7,28));look(9813,H(7,34));look(2963,H(9,7));look(2369,H(17,53));look(2369,H(17,55));look(2379,H(15,44))
# where line 189 runs: first and last places of the day per bus
