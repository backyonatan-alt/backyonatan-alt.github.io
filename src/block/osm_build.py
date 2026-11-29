# Builds the street geometry and the base map (houses, parks, all streets) from an OpenStreetMap export.
#   python3 -I src/block/osm_build.py path/to/map.osm
# Source: https://www.openstreetmap.org/api/0.6/map?bbox=34.7712,32.0712,34.7828,32.0792  (downloaded 29 Nov 2026)
# Rewrites the GEO block in core.js and writes basemap.js. Data (c) OpenStreetMap contributors, ODbL.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import math,heapq,json,re
from osm_lib import load,meters
HERE=os.path.dirname(os.path.abspath(__file__))
nodes,ways,rels=load(sys.argv[1])
S,TX,TY=2.26,148.0,840.0                       # map units per metre, and offset
FX0,FX1,FY0,FY1=30,890,20,750                  # frame in map units (the SVG viewBox)
U=lambda m:(S*m[0]+TX,S*m[1]+TY)
M={n:meters(*ll) for n,ll in nodes.items()}
DRIVE={'residential','tertiary','secondary','living_street','tertiary_link','secondary_link','construction','unclassified','primary'}
adj={}
for w in ways.values():
    if w['t'].get('highway') in DRIVE:
        nd=[n for n in w['nd'] if n in M]
        for a,b in zip(nd,nd[1:]):
            d=math.dist(M[a],M[b]); adj.setdefault(a,[]).append((b,d)); adj.setdefault(b,[]).append((a,d))
def near(x,y,names=None):
    best=None
    for w in ways.values():
        if w['t'].get('highway') not in DRIVE: continue
        if names and not any(s in (w['t'].get('name') or '') for s in names): continue
        for n in w['nd']:
            if n in M:
                d=math.dist(M[n],(x,y))
                if best is None or d<best[0]: best=(d,n)
    assert best and best[0]<6,(x,y,best)
    return best[1]
def path(a,b):
    dist={a:0};prev={};pq=[(0,a)]
    while pq:
        d,n=heapq.heappop(pq)
        if n==b: break
        if d>dist.get(n,1e18): continue
        for m,l in adj.get(n,[]):
            if d+l<dist.get(m,1e18): dist[m]=d+l;prev[m]=n;heapq.heappush(pq,(d+l,m))
    out=[b]
    while out[-1]!=a: out.append(prev[out[-1]])
    return [M[n] for n in reversed(out)]
J={'KN':(115,-307),'KZw':(69,-243),'KZe':(75,-241),'KHw':(-17,-118),'KHe':(-11,-114),'ZS':(148,-221),'ZG':(173,-215),'NG':(192,-291),
   'SH':(105,-160),'GH':(160,-150),'SN':(64,-98),'NC':(275,-277),'NC2':(293,-274),'HC':(275,-136),'HC2':(294,-132),'NVC':(275,-61),'NVC2':(294,-59),
   'fGW':(-147,-291),'fGS':(-64,-45),'fGN':(160,-406),'fGCN':(273,-475),'fGCN2':(286,-475),'fGCS':(262,124),'fGCS2':(279,132),'fGE1':(401,-261),'fGE2':(420,-116),'fGE3':(433,-37)}
ID={k:near(*v) for k,v in J.items()}
mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
KZ=mid(M[ID['KZw']],M[ID['KZe']]); KH=mid(M[ID['KHw']],M[ID['KHe']])
def shift(p,d):   # move a polyline d metres to the left of its direction (the east side for southbound King George)
    out=[]
    for i,q in enumerate(p):
        a=p[max(0,i-1)];b=p[min(len(p)-1,i+1)];l=math.dist(a,b) or 1;dx,dy=(b[0]-a[0])/l,(b[1]-a[1])/l
        out.append((q[0]+dy*d,q[1]-dx*d))
    return out
def dp(p,eps):
    if len(p)<3: return p
    a,b=p[0],p[-1];l=math.dist(a,b) or 1e-9;im,dm=0,0
    for i in range(1,len(p)-1):
        d=abs((b[0]-a[0])*(a[1]-p[i][1])-(a[0]-p[i][0])*(b[1]-a[1]))/l
        if d>dm: im,dm=i,d
    if dm<=eps: return [a,b]
    return dp(p[:im+1],eps)[:-1]+dp(p[im:],eps)
def clip(p):      # cut a polyline (map units) where it first leaves the frame, starting from an inside point
    out=[p[0]]
    for a,b in zip(p,p[1:]):
        inside=FX0<=b[0]<=FX1 and FY0<=b[1]<=FY1
        if inside: out.append(b); continue
        t=1.0
        for lo,hi,i in ((FX0,FX1,0),(FY0,FY1,1)):
            if b[i]<lo: t=min(t,(lo-a[i])/(b[i]-a[i]))
            if b[i]>hi: t=min(t,(hi-a[i])/(b[i]-a[i]))
        out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)); return out
    return out
E={}   # model edge -> polyline in metres, from a to b
def kg(a,b): return shift(path(ID[a],ID[b]),3.0)
x=kg('KN','KZw');  E['KN-KZ']=[M[ID['KN']]]+x[1:-1]+[KZ]
x=kg('KZw','KHw'); E['KZ-KH']=[KZ]+x[1:-1]+[KH]
x=kg('KHw','fGS'); E['KH-GS']=[KH]+x[1:]
x=path(ID['fGW'],ID['KZw']); E['GW-KZ']=x[:-1]+[KZ]
x=path(ID['KZe'],ID['ZS']);  E['KZ-ZS']=[KZ]+x[1:]
x=path(ID['KHe'],ID['SN']);  E['KH-SN']=[KH]+x[1:]
for a,b in [('ZS','ZG'),('NG','ZG'),('ZG','GH'),('ZS','SH'),('SN','SH'),('SH','GH'),('GH','HC'),('HC','HC2'),('KN','NG'),('NG','NC'),('NC','NC2'),
            ('SN','NVC'),('NVC','NVC2'),('NC','HC'),('HC','NVC'),('NVC2','HC2'),('HC2','NC2')]:
    E[a+'-'+b]=path(ID[a],ID[b])
GATE={'GN-KN':('KN','fGN',1),'HC2-GE2':('HC2','fGE2',0),'NC2-GE1':('NC2','fGE1',0),'NVC2-GE3':('NVC2','fGE3',0),'GCN-NC':('NC','fGCN',1),
      'NVC-GCS':('NVC','fGCS',0),'GCS2-NVC2':('NVC2','fGCS2',1),'NC2-GCN2':('NC2','fGCN2',0)}
for k,(j,f,rev) in GATE.items(): E[k]=(path(ID[j],ID[f]),rev)
NODES={};VIA={}
def put(k,poly,gate_end=None):
    a,b=k.split('-');u=[U(q) for q in dp(poly,0.6)]
    if gate_end=='b': u=clip(u)
    if gate_end=='a': u=clip(u[::-1])[::-1]
    NODES.setdefault(a,u[0]);NODES.setdefault(b,u[-1])
    if len(u)>2: VIA[k]=[[round(q[0],1),round(q[1],1)] for q in u[1:-1]]
for k,v in E.items():
    if isinstance(v,tuple):
        poly,rev=v
        if rev: put(k,poly[::-1],'a')
        else: put(k,poly,'b')
    elif k=='GW-KZ': put(k,v,'a')
    elif k=='KH-GS': put(k,v,'b')
    else: put(k,v)
order=['KN','KZ','KH','ZS','ZG','NG','SH','GH','SN','NC','NC2','HC','HC2','NVC','NVC2','GN','GW','GS','GCN','GCN2','GCS','GCS2','GE1','GE2','GE3']
geo="// GEO-BEGIN (generated by osm_build.py from OpenStreetMap, do not edit by hand)\nvar NODES = {\n  "+", ".join("%s:[%.1f,%.1f]"%(k,NODES[k][0],NODES[k][1]) for k in order)+"\n};\nvar VIA = "+json.dumps(VIA,separators=(',',':'))+";\nvar M_PER_UNIT = %.5f;\n// GEO-END\n"%(1/S)
c=open(os.path.join(HERE,'core.js'),encoding='utf-8').read()
if '// GEO-BEGIN' in c: c=c[:c.index('// GEO-BEGIN')]+geo+c[c.index('// GEO-END\n')+len('// GEO-END\n'):]
else: c=c[:c.index('var NODES = {')]+geo+c[c.index('// dir: 2 two-way'):]
open(os.path.join(HERE,'core.js'),'w',encoding='utf-8').write(c)
# ---- base map
PAD=40
def box_hit(u): return any(FX0-PAD<=q[0]<=FX1+PAD and FY0-PAD<=q[1]<=FY1+PAD for q in u)
flat=lambda u:[round(v) for q in u for v in q]
B=[];G=[];R=[]
def poly_of(w): return [U(M[n]) for n in w['nd'] if n in M]
for w in ways.values():
    t=w['t'];u=poly_of(w)
    if len(u)<2 or not box_hit(u): continue
    closed=w['nd'][0]==w['nd'][-1]
    if 'building' in t and closed: B.append(flat(dp(u[:-1],0.8)))
    elif closed and (t.get('leisure') in('park','garden','playground') or t.get('landuse') in('grass','village_green')): G.append(flat(dp(u[:-1],0.8)))
    elif t.get('highway') in DRIVE:
        cls=2 if t['highway'] in('tertiary','secondary','primary','construction','tertiary_link','secondary_link') else 1
        if t['highway']=='living_street': cls=0
        R.append([cls]+flat(dp(u,0.8)))
for r in rels:
    if r['t'].get('type')=='multipolygon' and 'building' in r['t']:
        for typ,ref,role in r['m']:
            if typ=='way' and role=='outer' and ref in ways and ways[ref]['nd'][0]==ways[ref]['nd'][-1]:
                u=poly_of(ways[ref])
                if box_hit(u): B.append(flat(dp(u[:-1],0.8)))
open(os.path.join(HERE,'basemap.js'),'w',encoding='utf-8').write("// Houses, parks and streets from OpenStreetMap (c) OpenStreetMap contributors, ODbL. Generated by osm_build.py.\n// b: buildings, g: parks, r: streets as [class, x,y, x,y ...] in map units.\nvar BASE="+json.dumps({'b':B,'g':G,'r':R},separators=(',',':'))+";\n")
print(len(B),'buildings',len(G),'parks',len(R),'streets; nodes:',{k:[round(v) for v in NODES[k]] for k in order})
print('via counts',{k:len(v) for k,v in VIA.items()})
