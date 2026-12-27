import json,pickle,numpy as np
V,nm=pickle.load(open('../fly/v.pkl','rb'));KY,KX=110574,94401.6
print([(l,nm[l]) for l in nm if str(nm[l]).split()[0] in('189',) or nm[l]=='189' or (isinstance(nm[l],(list,tuple)) and '189' in map(str,nm[l]))])
for l in nm:
  if '189' in str(nm[l]):
    v=[(n,np.array(p)) for (a,n),p in V.items() if a==l]
    k=[(str(n)[-4:],round(q[0]/KY,3) if 0 else [round(float(q[np.abs(q[:,0]-27000).argmin()][1]/KY),4),round(float(q[np.abs(q[:,0]-27000).argmin()][2]/KX),4)]) for n,q in v if np.abs(q[:,0]-27000).min()<150]
    print(l,nm[l],len(v),k)
d=json.load(open('fly-189.json'));cam=json.load(open('/mnt/project-files/social/x-facts/fly-189/camera-189.json'))['frames']
def pos(n):
  p=np.array([p for (l,m),p in V.items() if l==9813 and str(m)==n][0]);t=p[:,0];i=np.searchsorted(t,27000)
  if i>=len(t):return
  f=(27000-t[i-1])/(t[i]-t[i-1]);return p[i-1,1:3]+(p[i,1:3]-p[i-1,1:3])*f
for key,H in(('tall',1920),('feed',1350)):
  A=[];B=[]
  for fr in d[key][::20]:
    c=cam[fr['camera_frame']];s=1080/c[2]
    for b in fr['buses']:
      q=pos(b['vehicle'])
      if q is None or b['vehicle']=='50879404': continue
      A.append([(q[1]-c[1]*KX)*s,(q[0]-c[0]*KY)*s,1]);B.append([b['x'],b['y']])
  A=np.array(A);B=np.array(B)
  M,*_=np.linalg.lstsq(A,B,rcond=None);R=np.hypot(*(A@M-B).T)
  print(key,M.round(4).tolist(),'resid px median',np.median(R).round(1),'p90',np.percentile(R,90).round(1))
