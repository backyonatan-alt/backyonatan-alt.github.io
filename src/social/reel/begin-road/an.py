# where does bus time go on the 1.48 km stretch? ; by hour, direction, operator; other streets
import sys,json,math,collections,statistics as st,pickle
from multiprocessing import Pool
from r import D,K,M
R=pickle.load(open('lr.pkl','rb'))
B=[r for r in R if r[0]==0]
# same lines day vs night: is it a mix effect?
def h(r): return r[1]//3600
pk=collections.defaultdict(list);nt=collections.defaultdict(list)
for r in B:
  k=(r[4],r[3])
  if 15<=h(r)<19: pk[k].append(r[2])
  if h(r)>=21 : nt[k].append(r[2])
c=[k for k in pk if len(pk[k])>=3 and len(nt.get(k,[]))>=3]
print('same line+dir pairs',len(c),'median ratio',round(st.median(st.median(pk[k])/st.median(nt[k]) for k in c),2),'lines slower in peak',sum(st.median(pk[k])>st.median(nt[k]) for k in c))
# volume on stretch vs time per direction-hour
print('volume vs time (S/N)')
for d in 'SN':
  print(d,[(H,len(v),round(st.median(v),1)) for H in range(6,24) for v in [[r[2] for r in B if r[3]==d and h(r)==H]] if v])
v=[];w=[]
for d in 'SN':
  for H in range(6,24):
    x=[r[2] for r in B if r[3]==d and h(r)==H]
    if len(x)>5: v.append(len(x));w.append(st.median(x))
mx,my=st.mean(v),st.mean(w);print('corr volume-time',round(sum((a-mx)*(b-my) for a,b in zip(v,w))/math.sqrt(sum((a-mx)**2 for a in v)*sum((b-my)**2 for b in w)),2))
# where on the stretch: time by lat bin per period
def prof(lo,hi,d):
  T=collections.defaultdict(list)
  for r in B:
    if r[3]!=d or not lo<=h(r)<hi: continue
    p=r[6];acc=collections.Counter()
    for a,b in zip(p,p[1:]):
      n=max(1,int(b[0]-a[0])//2)
      for i in range(n):
        y=a[1]+(b[1]-a[1])*(i+.5)/n
        if 32.069<=y<=32.081: acc[int((y-32.069)/.0015)]+=(b[0]-a[0])/n
    for k in range(8): T[k].append(acc[k])
  return [round(st.mean(T[k])) for k in range(8)]
for d in 'SN': print('seconds per 165 m from south to north',d,'peak',prof(15,19,d),'late',prof(21,24,d))
