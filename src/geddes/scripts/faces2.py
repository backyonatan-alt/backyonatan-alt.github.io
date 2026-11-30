# Cuts the plan area into candidate blocks along a chosen list of boundary streets, and draws a labelled check image of a window.
import pickle,sys,json,os
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union,polygonize
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
nodes,ways,rels=pickle.load(open('work/osm.pkl','rb'))
MAIN={'primary','secondary','tertiary','primary_link','secondary_link','tertiary_link','construction'}
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blocks_cfg.json'),encoding='utf-8'))
EXTRA=set(CFG['extra']);DROP=set(CFG.get('drop',[]));IDS=set(CFG.get('ids',[]))
lines=[];allr=[];byname={};CLIP=CFG.get('clip',{})
for i,w in ways.items():
    t=w['t'];h=t.get('highway')
    if not h or h in('steps','cycleway','bus_guideway','proposed','elevator','corridor'): continue
    pts=[nodes[n] for n in w['nd'] if n in nodes]
    if len(pts)<2: continue
    nm=t.get('name')
    use=(h in MAIN and nm not in DROP) or nm in EXTRA or i in IDS
    if use:
        g=LineString(pts)
        if nm in CLIP:
            x0c,x1c,y0c,y1c=CLIP[nm];g=g.intersection(Polygon([(x0c,y0c),(x1c,y0c),(x1c,y1c),(x0c,y1c)]))
            if g.is_empty: use=False
        if use and nm in EXTRA: byname.setdefault(nm,[]).append(g)
        elif use: lines.append(g)
    if nm and h in('residential','living_street','pedestrian','unclassified','tertiary','secondary','footway','path','service'): allr.append((nm,pts,use,i))
from shapely.ops import linemerge
def extend(l,d=35):
    c=list(l.coords)
    if len(c)<2: return l
    def ext(p,q):
        import math
        L=math.dist(p,q) or 1;return (p[0]+(p[0]-q[0])/L*d,p[1]+(p[1]-q[1])/L*d)
    return LineString([ext(c[0],c[1])]+c+[ext(c[-1],c[-2])])
for nm,gs in byname.items():
    parts=[]
    for g in gs:
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type=='LineString' and q.length>1: parts.append(q)
    m=linemerge(parts) if len(parts)>1 else (parts[0] if parts else LineString())
    for l in (m.geoms if hasattr(m,'geoms') else [m]):
        if l.geom_type=='LineString': lines.append(extend(l,CFG.get('ext',{}).get(nm,35)))
for c in CFG.get('custom',[]): lines.append(LineString(c))
box=Polygon([(-1100,-1420),(760,-1420),(760,1500),(-1100,1500)])
u=unary_union(lines+[box.exterior])
F=[p for p in polygonize(u) if p.area>1500 and box.contains(p.representative_point())]
F.sort(key=lambda p:(-round(p.centroid.y/120),p.centroid.x))
pickle.dump(F,open('work/faces.pkl','wb'))
if len(sys.argv)>4:
    x0,x1,y0,y1=map(float,sys.argv[1:5]);out=sys.argv[5]
    fig,ax=plt.subplots(figsize=(13,13*(y1-y0)/(x1-x0)))
    for w in ways.values():
        t=w['t']
        if w['nd'][0]==w['nd'][-1] and t.get('leisure') in('park','garden','playground'):
            pts=[nodes[n] for n in w['nd'] if n in nodes]
            if len(pts)>2: ax.fill(*zip(*pts),color='#8fd39a',zorder=2)
    for i,p in enumerate(F):
        ax.fill(*p.exterior.xy,color='#f1f2f4',ec='#d22',lw=1.4,zorder=1)
        c=p.representative_point()
        if x0<c.x<x1 and y0<c.y<y1: ax.text(c.x,c.y,str(i),fontsize=13,ha='center',color='#000',weight='bold',zorder=6)
    seen=set()
    for nm,pts,use,i in allr:
        if not use: ax.plot(*zip(*pts),color='#9ab',lw=.6,zorder=3)
        m=pts[len(pts)//2]
        key=(nm,round(m[0]/90),round(m[1]/90))
        if x0<m[0]<x1 and y0<m[1]<y1 and key not in seen:
            seen.add(key);ax.text(m[0],m[1],nm[::-1],fontsize=8,color='#c00' if use else '#246',zorder=7)
    ax.set_aspect('equal');ax.set_xlim(x0,x1);ax.set_ylim(y0,y1);ax.axis('off')
    fig.savefig(out,dpi=float(sys.argv[6]) if len(sys.argv)>6 else 100,bbox_inches='tight')
print(len(F))
