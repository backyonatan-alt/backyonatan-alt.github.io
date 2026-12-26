import json,statistics as st,collections
from r import *
R1,T1=rides(range(107,114),22);R2,T2=rides(range(71,78),16)
# road centre line: median x per 70 m of all rides
b=collections.defaultdict(list)
for r in R1+R2:
  for a,c in zip(r[5],r[5][1:]):
    if abs(a[2]-c[2])>450: continue
    b[round(a[2]/70)].append(a[1])
cl=[(st.median(v),k*70) for k,v in sorted(b.items(),reverse=True) if len(v)>2]
cl=[(sum(c[0] for c in cl[max(0,i-1):i+2])/len(cl[max(0,i-1):i+2]),c[1]) for i,c in enumerate(cl)]
pick=lambda R,l,m:min((r for r in R if r[2]==l),key=lambda r:abs(r[0]-m))
n,a=pick(R1,'501',8.79),pick(R2,'501',17.8)
print(n[:5],a[:5],len(cl))
cx,cy=-7900,(G0+G1)/2;W=2600;H=3300
s=[x for x in json.load(open(D+'streets.json'))]
S=[]
for x in s:
  X,Y=x[1],x[2];P=[(X,Y)]
  for i in range(3,len(x)-1,2): X+=x[i];Y+=x[i+1];P.append((X,Y))
  if any(abs(p[0]-cx)<W and abs(p[1]-cy)<H for p in P): S.append([x[0]]+[round(v) for p in P for v in p])
BT=[]
for m,p in T2.items():
  p.sort();cur=[]
  for u in p:
    if 16*3600<=u[0]<16.35*3600 and abs(u[1]-cx)<W and abs(u[2]-cy)<H:
      if cur and (u[0]-cur[-1][0]>150 or math.hypot(u[1]-cur[-1][1],u[2]-cur[-1][2])>420): 
        if len(cur)>2: BT.append([round(v) for q in cur for v in q[1:3]])
        cur=[]
      cur.append(u)
  if len(cur)>2: BT.append([round(v) for q in cur for v in q[1:3]])
json.dump(dict(cl=cl,night=[(q[0],q[2]) for q in n[5]],day=[(q[0],q[2]) for q in a[5]],S=S,BT=BT,cx=cx,cy=cy,G0=G0,G1=G1),open('race.json','w'));print(len(S),len(BT),collections.Counter(x[0] for x in S))
