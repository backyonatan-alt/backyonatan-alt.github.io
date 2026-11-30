import pickle,json
from shapely.geometry import Point
F=pickle.load(open('work/faces.pkl','rb'));import os;P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blocks_points.json'),encoding='utf-8'))
owner={}
for code,pts in P.items():
    for x,y in pts:
        hit=[i for i,f in enumerate(F) if f.contains(Point(x,y))]
        if not hit: print('NO FACE',code,(x,y));continue
        if hit[0] in owner and owner[hit[0]]!=code: print('CLASH',code,owner[hit[0]],hit[0])
        owner[hit[0]]=code
big=[(c,i,round(F[i].area/1000)) for i,c in owner.items() if F[i].area>90000]
print('big',big)
print('--- unassigned faces >6 dunam in envelope')
for i,f in enumerate(F):
    c=f.centroid
    if i not in owner and f.area>6000 and -1000<c.x<520 and -1400<c.y<1400: print(i,round(f.area/1000),(round(c.x),round(c.y)))
pickle.dump(owner,open('work/owner.pkl','wb'));print(len(set(owner.values())),'codes')
