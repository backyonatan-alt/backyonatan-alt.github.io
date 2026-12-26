import json,collections,bisect
D='/mnt/user-data/uploads/TLV airport/data/'
b=json.load(open(D+'bus_types.json'));P={}
for t,p in zip(b['types'],b['plates']):
  s=0
  for x in p: s+=x;P[s]=t
def rep(cs):
  T=collections.defaultdict(list);K={}
  for c in cs:
    for n,k,l,o,num,*q in json.load(open(D+f'day/{c:03d}.json')):
      if k!=0: K[n]=('rail',k,o,num); 
      elif not n.isdigit() or not P.get(int(n)) : K[n]=('unknown',o,num)
      elif P[int(n)][0].startswith('van'): K[n]=('van',o,num)
      else: K[n]=('bus',o,num)
      for j in range(0,len(q)-4,5): T[n].append((c*600+q[j]+14400,32+q[j+1]/1e5,34.8+q[j+2]/1e5))
  return T,K
if __name__=='__main__':
  T,K=rep(range(136,141));a=27*3600
  for n,p in T.items():
    p.sort();w=[r for r in p if a<=r[0]<a+300]
    if w: print(n,K[n],round(w[0][1],4),round(w[0][2],4),len(w))
  T,K=rep(range(3,28));out=[]
  B={n:sorted(r[0] for r in p) for n,p in T.items() if K[n][0]=='bus'}
  for t in range(16200,29701,30): out.append(sum(bisect.bisect_left(p,t+300)>bisect.bisect_left(p,t) for p in B.values()))
  print(out[::30],out[-1]);json.dump(out,open('glow/count.json','w'))
