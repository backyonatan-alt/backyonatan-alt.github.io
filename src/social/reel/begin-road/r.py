import json,math,collections,statistics as st
D='/mnt/user-data/uploads/TLV airport/data/'
K=94401.6;M=110574
line=[(32.0607,34.7755),(32.0638,34.781),(32.0651,34.7833),(32.0678,34.7861),(32.0701,34.7887),(32.0727,34.7898),(32.0755,34.7916),(32.0782,34.7925),(32.0818,34.7941),(32.0853,34.7950),(32.0875,34.7954),(32.0919,34.7952),(32.095,34.7944),(32.0963,34.7936),(32.1056,34.7920),(32.11,34.7926),(32.1218,34.7945)]
L=[((lo-34.877)*K,(la-32.003)*M) for la,lo in line]
def near(x,y,d=130):
  for (x1,y1),(x2,y2) in zip(L,L[1:]):
    dx,dy=x2-x1,y2-y1;t=max(0,min(1,((x-x1)*dx+(y-y1)*dy)/(dx*dx+dy*dy)))
    if math.hypot(x-x1-t*dx,y-y1-t*dy)<d: return True
G1=(32.095-32.003)*M;G0=(32.0685-32.003)*M
def rides(cs,h):
  T=collections.defaultdict(list)
  for c in cs:
    for n,k,l,o,num,*q in json.load(open(D+f'day/{c:03d}.json')):
      if k==0:
        for j in range(0,len(q)-4,5): T[n].append((c*600+q[j]+14400,(34.8+q[j+2]/1e5-34.877)*K,(32+q[j+1]/1e5-32.003)*M,num,o))
  R=[]
  for n,p in T.items():
    p.sort();on=None
    for i,(u,v) in enumerate(zip(p,p[1:])):
      if v[0]-u[0]>240 or not near(*u[1:3]) or not near(*v[1:3]) or u[3]!=v[3]: on=None;continue
      for g,w in ((G1,'n'),(G0,'s')):
        if (u[2]-g)*(v[2]-g)<=0 and u[2]!=v[2]:
          f=(g-u[2])/(v[2]-u[2]);t=u[0]+(v[0]-u[0])*f;x=u[1]+(v[1]-u[1])*f
          if w=='s' and on and on[0]=='n' and int(on[1]//3600)==h: R.append(((t-on[1])/60,n,u[3],u[4],on[1],[(0,on[3],G1)]+[(r[0]-on[1],r[1],r[2]) for r in p[on[2]+1:i+1]]+[(t-on[1],x,G0)]))
          on=(w,t,i,x)
  return R,T
if __name__=='__main__':
  for cs,h,m in ((range(107,114),22,9.0),(range(71,78),16,17.8)):
    R,T=rides(cs,h);print(h,len(R),st.median(r[0] for r in R),sorted(round(r[0],1) for r in R))
    for r in sorted(R,key=lambda r:abs(r[0]-m))[:8]: print(round(r[0],2),r[1:4],int(r[4]//3600),int(r[4]%3600//60),'pts',len(r[5]),'max step',round(max(math.hypot(a[1]-b[1],a[2]-b[2]) for a,b in zip(r[5],r[5][1:]))), 'back',round(max([0]+[b[2]-a[2] for a,b in zip(r[5],r[5][1:])])))
  s=json.load(open(D+'streets.json'));print(len(s),collections.Counter(x[0] for x in s));
