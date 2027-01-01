import pickle,math,statistics as st,collections
from r import K,M
R=[r for r in pickle.load(open('lr.pkl','rb')) if r[0]==0]
for a,b in ((7,10),(10,15),(15,19),(21,24)):
  s=m=0;d=0
  for r in R:
    if not a<=r[1]//3600<b: continue
    for u,v in zip(r[6],r[6][1:]):
      t=v[0]-u[0];x=math.hypot((v[1]-u[1])*M,(v[2]-u[2])*K)
      if t<=0: continue
      if x/t<0.8: s+=t
      else: m+=t;d+=x
  print(a,b,'nearly standing share',round(s/(s+m),2),'speed when moving',round(d/m*3.6,1))
