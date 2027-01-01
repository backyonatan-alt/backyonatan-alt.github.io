import pickle,numpy as np,json
V,nm=pickle.load(open('v.pkl','rb'));KY,KX=110574,94401.6
Q=np.array(json.load(open('route189.json')))*[KY,KX]
h=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{int(t%60):02d}'
T=27000
for (l,n),p in V.items():
  if l!=9813: continue
  p=np.array(p);w=p[(p[:,0]>T-1500)&(p[:,0]<T+1500)]
  if not len(w) or not any(abs(w[:,0]-T)<300): continue
  print('\n',n,'first ever',h(p[0,0]),'last',h(p[-1,0]))
  for r in w:
    if abs(r[0]-T)<(1500 if str(n) in('9281201','53115503','50879404') else 100):
      d=np.hypot(*(Q-r[1:3]).T);j=int(d.argmin());print('  ',h(r[0]),'km %.2f'%(j*.04),'off',round(d.min()), round(r[1]/KY,4),round(r[2]/KX,4))
