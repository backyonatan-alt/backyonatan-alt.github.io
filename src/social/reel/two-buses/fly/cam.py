import json,numpy as np,math
KY,KX=110574,94401.6;FPS=30
Q=np.array(json.load(open('route189.json')))*[KY,KX]
def sm(sig):
  k=int(3*sig/40);w=np.exp(-.5*(np.arange(-k,k+1)*40/sig)**2);w/=w.sum()
  E=np.r_[np.repeat(Q[:1],k,0),Q,np.repeat(Q[-1:],k,0)];return np.c_[np.convolve(E[:,0],w,'valid'),np.convolve(E[:,1],w,'valid')]
A,B=sm(120),sm(650)
# time (s), km along the route, picture width (m)
K=[(0,4.98,820),(1.2,5.10,820),(3.8,12.36,820),(5.2,12.58,820),(7.8,19.98,820),(9.2,20.14,820),(10.7,20.16,800)]
F=[]
for f in range(int(10.7*FPS)+1):
  t=f/FPS
  for (a,ka,wa),(b,kb,wb) in zip(K,K[1:]):
    if t<=b+1e-9: break
  u=(t-a)/(b-a);far=kb-ka>1
  e=u*u*u*(u*(6*u-15)+10) if far else u
  km=ka+(kb-ka)*e;w=wa+(wb-wa)*u;h=0
  if far: h=math.sin(math.pi*min(1,max(0,u)))**1.5;w=w*(2800/820)**h
  i=min(km/.04,len(Q)-1.001);j=int(i);g=lambda P:P[j]+(P[j+1]-P[j])*(i-j)
  c=g(A)*(1-h)+g(B)*h
  F.append([round(c[0]/KY,6),round(c[1]/KX,6),round(w,1),round(km,3)])
v=[math.hypot((a[0]-b[0])*KY,(a[1]-b[1])*KX)/b[2] for a,b in zip(F,F[1:])]
print(len(F),'max step as share of width',round(max(v),3))
json.dump(dict(fps=30,clock='2026-12-15 07:30:00, frozen',frame=['lat','lon','width_m','km_along_route'],frames=F),open('/mnt/project-files/social/x-facts/fly-189/camera-189.json','w'))
