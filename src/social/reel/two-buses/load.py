import json,glob,math,collections,pickle
D='/mnt/user-data/uploads/TLV airport/data/'
b=json.load(open(D+'bus_types.json'));P={}
for t,p in zip(b['types'],b['plates']):
  s=0
  for x in p: s+=x;P[s]=t
V=collections.defaultdict(list);nm={}
for f in sorted(glob.glob(D+'day/[01]??.json')):
  c=int(f[-8:-5])
  for n,k,l,o,num,*q in json.load(open(f)):
    if k!=0 or not n.isdigit() or not P.get(int(n)) or P[int(n)][0].startswith('van'): continue
    nm[l]=(o,num)
    for j in range(0,len(q)-4,5): V[l,n].append((c*600+q[j]+14400,(32+q[j+1]/1e5)*110574,(34.8+q[j+2]/1e5)*94401.6))
for p in V.values(): p.sort()
pickle.dump((dict(V),nm),open('v.pkl','wb'))
