import pickle,numpy as np,math,json
V,nm=pickle.load(open('v.pkl','rb'));KY,KX=110574,94401.6
R=[]
for (l,n),p in V.items():
  if l!=9813: continue
  for r in p:
    if 6*3600<r[0]<10*3600: R.append(r)
# reference path: bus 53136203-like single trip; use ..56 (17..), then median of all reports around it
ref=[ (r[1],r[2]) for (l,n),p in V.items() if l==9813 and n[-4:-2]=='56' for r in p if 6.8*3600<r[0]<8.05*3600]
def res(P,step=40):
  P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=np.r_[True,np.diff(d)>0];P,d=P[k],d[k];s=np.arange(0,d[-1],step);return np.c_[np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]
Q=res(ref);A=np.array([r[1:] for r in R])
for it in range(6):
  dd=np.hypot(A[:,None,0]-Q[None,:,0],A[:,None,1]-Q[None,:,1]);j=dd.argmin(1);m=dd.min(1);N=[]
  for i in range(len(Q)):
    w=A[(abs(j-i)<=1)&(m<(250 if it<3 else 130))];N.append(np.median(w,axis=0) if len(w)>=6 else Q[i])
  Q=res(N)
print('route km',len(Q)*.04,'ends',Q[0]/[KY,KX],Q[-1]/[KY,KX])
G=[r for r in R if 7.5*3600<=r[0]]
D='/mnt/user-data/uploads/TLV airport/data/';na=json.load(open(D+'names.json'))
def near(la,lo):
  x,y=(lo-34.877)*KX,(la-32.003)*KY;s=sorted((math.hypot(q[0]-x,q[1]-y),q[5]) for q in na['streets'])[:4];return [(round(a),b) for a,b in s]
ad=json.load(open(D+'addresses.json'));ci=ad['cities']
def adr(la,lo):
  x,y=(lo-34.877)*KX,(la-32.003)*KY;b=min((math.hypot(s[3]-x,s[4]-y),s[0],ci[s[2]][0]) for s in ad['streets']);return round(b[0]),b[1],b[2]
buses=[(32.1060,34.8218,'01'),(32.1059,34.8207,'02'),(32.0651,34.7850,'04'),(32.0643,34.7852,'01b'),(32.0635,34.7839,'02b'),(32.0179,34.7882,'39'),(32.0148,34.7914,'98'),(32.0148,34.7914,'58'),(32.0080,34.8077,'155'),(32.0028,34.8012,'12')]
for la,lo,n in buses:
  d=np.hypot(Q[:,0]-la*KY,Q[:,1]-lo*KX);i=d.argmin();print(n,la,lo,'route km %.2f off %d m'%(i*.04,d.min()),near(la,lo)[:3],adr(la,lo))
json.dump([[round(a/KY,5),round(b/KX,5)] for a,b in Q],open('route189.json','w'))
