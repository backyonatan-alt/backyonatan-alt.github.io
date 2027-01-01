import pickle,numpy as np,math
V,nm=pickle.load(open('v.pkl','rb'));h=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}'
def cross(l,la,lo,t0,t1,R=250):
  o=[]
  for (a,n),p in V.items():
    if a!=l: continue
    p=np.array(p);c=(la*110574,lo*94401.6)
    # densify
    best=None;hit=[]
    for u,v in zip(p,p[1:]):
      if v[0]-u[0]>300 or not t0<u[0]<t1: continue
      for f in np.linspace(0,1,8):
        d=math.hypot(u[1]+(v[1]-u[1])*f-c[0],u[2]+(v[2]-u[2])*f-c[1])
        if d<R: hit.append((u[0]+(v[0]-u[0])*f,d))
    g=[]
    for x in hit:
      if g and x[0]-g[-1][-1][0]<1200: g[-1].append(x)
      else: g.append([x])
    for q in g: o.append((min(q,key=lambda z:z[1])[0],n,q[-1][0]))
  return sorted(o)
def tab(l,pts,t0,t1):
  C=[cross(l,la,lo,t0,t1) for la,lo in pts];print(nm[l],l)
  for nme,c in zip('ABCDEF',C):
    print(nme,len(c),' '.join(f'{h(t)}/{n[-4:-2]}' for t,n,e in c))
tab(9813,[(32.0076,34.7977),(32.0148,34.7914),(32.0420,34.7730),(32.0643,34.7852),(32.0902,34.7828),(32.1060,34.8207)],5.5*3600,9.2*3600)
tab(2963,[(32.0074,34.7498),(32.0321,34.7513),(32.0548,34.7683),(32.0777,34.7797),(32.0943,34.7935)],8*3600,10*3600)
