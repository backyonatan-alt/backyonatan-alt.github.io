import pickle,sys,json
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union,polygonize
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
nodes,ways,rels=pickle.load(open('work/osm.pkl','rb'))
MAIN={'primary','secondary','tertiary','primary_link','secondary_link','tertiary_link','construction'}
EXTRA=set(json.load(open('work/extra.json'))) if len(sys.argv)>1 else set()
lines=[];named={}
for w in ways.values():
    t=w['t'];h=t.get('highway')
    if not h: continue
    pts=[nodes[n] for n in w['nd'] if n in nodes]
    if len(pts)<2: continue
    if h in MAIN or (t.get('name') in EXTRA and h in('residential','pedestrian','living_street','unclassified','footway','cycleway')):
        lines.append(LineString(pts)); named.setdefault(t.get('name'),[]).append(pts)
# frame: sea on the west, clip box
box=Polygon([(-1100,-1400),(620,-1400),(620,1500),(-1100,1500)])
u=unary_union(lines+[box.exterior])
F=[p for p in polygonize(u) if p.area>2500 and box.contains(p.representative_point())]
F.sort(key=lambda p:(-round(p.centroid.y/150),p.centroid.x))
pickle.dump(F,open('work/faces.pkl','wb'))
fig,ax=plt.subplots(figsize=(11,18))
for w in ways.values():
    t=w['t']
    if w['nd'][0]==w['nd'][-1] and (t.get('leisure') in('park','garden','playground')):
        pts=[nodes[n] for n in w['nd'] if n in nodes]
        if len(pts)>2: ax.fill(*zip(*pts),color='#3fae6a',zorder=3)
for i,p in enumerate(F):
    ax.fill(*p.exterior.xy,color='#eef0f3',ec='#c33',lw=.8,zorder=1)
    c=p.representative_point();ax.text(c.x,c.y,str(i),fontsize=10,ha='center',color='#111',zorder=5)
for nm,L in named.items():
    if not nm: continue
    pts=max(L,key=len);m=pts[len(pts)//2]
    ax.text(m[0],m[1],nm[::-1],fontsize=7,color='#06c',zorder=6)
ax.set_aspect('equal');ax.set_xlim(-1100,620);ax.set_ylim(-1400,1500);ax.axis('off')
fig.savefig('work/faces.png',dpi=105,bbox_inches='tight');print(len(F))
