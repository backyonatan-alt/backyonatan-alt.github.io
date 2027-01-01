import pickle,math,collections,numpy as np
V,nm=pickle.load(open('v.pkl','rb'))
L=collections.defaultdict(dict)
for (l,n),p in V.items(): L[l][n]=np.array(p)
T=np.arange(6*3600,23*3600,30)
def pos(p):
  t=p[:,0];i=np.searchsorted(t,T);ok=(i>0)&(i<len(t));i=np.clip(i,1,len(t)-1)
  g=t[i]-t[i-1];ok&=g<=180;f=(T-t[i-1])/np.maximum(g,1)
  y=p[i-1,1]+(p[i,1]-p[i-1,1])*f;x=p[i-1,2]+(p[i,2]-p[i-1,2])*f
  y[~ok]=np.nan;x[~ok]=np.nan
  # moving: >250 m over the 6 min around
  a=np.roll(y,6),np.roll(x,6);b=np.roll(y,-6),np.roll(x,-6);mv=np.hypot(b[0]-a[0],b[1]-a[1])>250
  y[~mv]=np.nan;x[~mv]=np.nan
  return y,x
res=[]
for l,bs in L.items():
  if len(bs)<6: continue
  P=[pos(p) for p in bs.values()];Y=np.array([q[0] for q in P]);X=np.array([q[1] for q in P]);n=len(bs)
  tot=np.sum(~np.isnan(Y),0);G=np.zeros(len(T),int);B=np.zeros(len(T),int);big=np.zeros(len(T),int)
  for k in range(len(T)):
    ix=np.where(~np.isnan(Y[:,k]))[0]
    if len(ix)<4: continue
    par={i:i for i in ix}
    def fd(i):
      while par[i]!=i:i=par[i]
      return i
    for a in range(len(ix)):
      for b in range(a):
        if math.hypot(Y[ix[a],k]-Y[ix[b],k],X[ix[a],k]-X[ix[b],k])<300: par[fd(ix[a])]=fd(ix[b])
    c=collections.Counter(fd(i) for i in ix);z=[v for v in c.values() if v>1];G[k]=len(z);B[k]=sum(z);big[k]=max(z,default=0)
  res.append((G.max(),nm[l][1],l,n,G,B,tot,big))
res.sort(key=lambda r:(-r[0],-np.sort(r[4])[-60:].sum()))
h=lambda k:f'{T[k]//3600}:{T[k]%3600//60:02d}'
print('line id buses | best minute: groups, buses in groups/on road, biggest | mean groups 7-19, share of bus-minutes in a group')
def show(r):
  k=int(np.argmax(r[4]*100+r[5]));d=(T>=7*3600)&(T<19*3600)
  print(r[1],r[2],r[3],'|',h(k),r[4][k],r[5][k],'/',r[6][k],'big',r[7][k],'|',round(r[4][d].mean(),2),round(r[5][d].sum()/max(1,r[6][d].sum()),3))
for r in res[:28]: show(r)
print('--');[show(r) for r in res if r[1] in('125','189','25')]
