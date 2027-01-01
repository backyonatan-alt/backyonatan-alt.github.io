exec(open('lr.py').read().split("if 1:")[0])
hi,lo=32.081,32.069
R=[]
for (k,n),p in P.items():
  p.sort();on=None
  for i,(u,v) in enumerate(zip(p,p[1:])):
    if v[0]-u[0]>300 or (k==0 and (u[3]!=v[3] or not near((u[2]-34.877)*K,(u[1]-32.003)*M) or not near((v[2]-34.877)*K,(v[1]-32.003)*M))): on=None;continue
    for g in (hi,lo):
      if (u[1]-g)*(v[1]-g)<=0 and u[1]!=v[1]:
        t=u[0]+(v[0]-u[0])*(g-u[1])/(v[1]-u[1]);dn=v[1]<u[1]
        if (g==hi)==dn: on=(t,dn,i)
        elif on and on[1]==dn: R.append((k,on[0],(t-on[0])/60,'S' if dn else 'N',u[3],n,p[on[2]:i+2]));on=None
import pickle;pickle.dump(R,open('lr.pkl','wb'))
def q(v,f): v=sorted(v);return round(v[int(f*(len(v)-1))],1)
print('h  LR n p10 med p90 | bus n p10 med p90 lines')
for h in range(5,25):
  a=[r[2] for r in R if r[0]==2 and r[1]//3600==h];b=[r for r in R if r[0]==0 and r[1]//3600==h];c=[r[2] for r in b]
  if a and c: print(h,len(a),q(a,.1),q(a,.5),q(a,.9),'|',len(c),q(c,.1),q(c,.5),q(c,.9),len({r[4] for r in b}))
b=[r for r in R if r[0]==0 and 17<=r[1]/3600<18];print('max bus 17h',sorted(round(r[2],1) for r in b)[-10:])
L=[ (x,y) for x,y in L];
s=0
pts=[(la,lo2) for la,lo2 in line if lo<=la<=hi]
xs=[(( o-34.877)*K,(a-32.003)*M) for a,o in [(32.069,34.7873)]+pts+[(32.081,34.7937)]]
print('road km',round(sum(math.dist(a,b) for a,b in zip(xs,xs[1:]))/1000,2))
# lines, buses 7-9 & 15-18 that touch the stretch
for a,b in ((7,9),(17,18)):
  t=[r for r in R if r[0]==0 and a<=r[1]/3600<b];u=[r for r in R if r[0]==2 and a<=r[1]/3600<b];print(a,b,'bus rides',len(t),'lines',len({r[4] for r in t}),'trains',len(u))
x=next(r for r in R if r[0]==2 and 17<=r[1]/3600<18);print([(round(p[0]-x[1]),p[1],p[2]) for p in x[6]])
