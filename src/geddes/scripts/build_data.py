# Builds map_data.json for the live map: base map from OSM, the survey blocks, the gardens, and per-building distances.
#   python3 scripts/build_data.py <dir with blocks.csv, gardens.csv> <out.json>
# Needs work/osm.pkl (load.py), work/faces.pkl (faces2.py) and work/owner.pkl (assign.py).
import pickle,math,json,csv,sys,os,collections
from shapely.geometry import LineString,Polygon,Point,box as sbox,MultiPolygon
from shapely.ops import unary_union,polygonize,linemerge
DATA=sys.argv[1];OUT=sys.argv[2]
nodes,ways,rels=pickle.load(open('work/osm.pkl','rb'))
F=pickle.load(open('work/faces.pkl','rb'));owner=pickle.load(open('work/owner.pkl','rb'))
LAT0,LON0=32.085,34.778
M=lambda lat,lon:((lon-LON0)*math.cos(math.radians(LAT0))*111320.0,(lat-LAT0)*110574.0)
X0,X1,Y0,Y1=-1110,700,-1440,1500
B=sbox(X0,Y0,X1,Y1)
r1=lambda v:round(v*2)/2
def ring(pts): return [c for p in pts for c in (r1(p[0]),r1(p[1]))]
def polys(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type=='Polygon' and not p.is_empty and p.area>3: out.append(ring(list(p.exterior.coords)[:-1]))
    return out
# ---- gardens: survey name -> OSM way ids (shape) or a pin
GARD={'כיכר היל':['30127380'],'ברנדר':['30127397'],'סמטת עמוס':['179418255'],'גימפל/הנביאים':['30773602'],'קרמסקי/מיכה':['35172420'],
'הלן':['30615734'],'וינר':['30773215'],'גימפל':['30169869'],'גריזים פ. פקיעין':['30773357'],'מרקוביץ פרדריק':['1086138844'],'קהילת קנדה/טורונטו':['30781052'],
"שד' עמנואל הרומי":['149268483'],'מלץ':['30781000'],'אמסטרדם':['545734631'],'נצר':['30779303'],'טאו':['34589559'],'גורן גולדשטיין':['35159886'],
'דבורה ברון':['30773406'],'גוטליב/פורסט היל':['30742281'],'דבורה אופמן':['35160270'],'וכסלבאום ערן':['35159932'],'פרוג':['87529590','87531219'],
"פינצ'וק":['35160039'],'כיכר מסריק':['24893732'],'רות':['35169732'],'האם/לטריס':['35148309'],'קרוון אברהם':['31539405'],'צמח נחום/חיסין':['31539397']}
PINS={'השופטים':(32.07685505145178,34.782840779068664)}   # no shape in OSM; coordinate from Yonatan
# Jean Jaures "garden" is the street itself: planned as a boulevard with a green core, today a tree-lined street (survey, booklet B p. 287).
# Drawn as a band along the OSM street, as wide as the survey's 1,395 m2 over the street's length.
STREET_GARDENS={"שד' ז'ן ז'ורס":("ז'אן ז'ורס",1395)}
SHOW={'גימפל/הנביאים':'גימפל (הנביאים)','קרמסקי/מיכה':'קרמסקי','גריזים פ. פקיעין':'פקיעין','מרקוביץ פרדריק':'מרקוביץ','קהילת קנדה/טורונטו':'טורונטו',"שד' עמנואל הרומי":'עמנואל הרומי',
'גוטליב/פורסט היל':'פורסט היל','וכסלבאום ערן':'ערן','האם/לטריס':'גן האם (לטריס)','קרוון אברהם':'קרוון','צמח נחום/חיסין':'צמח (חיסין)',"שד' ז'ן ז'ורס":"ז'ן ז'ורס",'פרוג':'פרוג / הוד'}
PLAN_PCT={'B 4':3.6,'C 5':7.6,'D 5':10.5,'G 6-7':4,'G 8':4.6,'J 1':5,'J 2':5,'B 6-7':19.8,'C 1-3':7,'C 4':13.1,'D 1-3':11.8,'D 4':7.1,
'E 1-3':25.2,'E 4':8.1,'E 5':19,'E 6-7':16.6,'E 8':10.7,'F 8':22.7,'K 1':7.1}   # planned garden as % of the block area; the ideal block garden is 11%
NOTES=collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(DATA,'block_notes.csv'),encoding='utf-8')): NOTES[r['block']].append([r['year'],r['text']])
used=set(i for v in GARD.values() for i in v)
G=list(csv.DictReader(open(os.path.join(DATA,'gardens.csv'),encoding='utf-8')))
BL=list(csv.DictReader(open(os.path.join(DATA,'blocks.csv'),encoding='utf-8')))
def wpoly(i):
    return Polygon([nodes[n] for n in ways[i]['nd'] if n in nodes]).buffer(0)
gardens=[];ggeom=[]
for g in G:
    nm=g['garden']
    if nm in GARD:
        geo=unary_union([wpoly(i) for i in GARD[nm]]);c=geo.representative_point() if len(GARD[nm])==1 else wpoly(GARD[nm][-1]).representative_point()
        gardens.append({'n':SHOW.get(nm,nm),'b':g['block'],'y':g['year_text'],'yr':int(g['year']) if g['year'] else None,'a':round(geo.area/10)*10,'p':polys(geo),'c':[r1(c.x),r1(c.y)]})
        ggeom.append(geo)
    elif nm in STREET_GARDENS:
        sn,area=STREET_GARDENS[nm]
        ln=unary_union([LineString([nodes[n] for n in w['nd'] if n in nodes]) for w in ways.values() if w['t'].get('name')==sn and 'highway' in w['t']])
        geo=ln.buffer(area/ln.length/2,cap_style=2);c=geo.representative_point()
        gardens.append({'n':SHOW.get(nm,nm),'b':g['block'],'y':g['year_text'],'yr':int(g['year']) if g['year'] else None,'a':area,'p':[],'c':[r1(c.x),r1(c.y)],'line':[ring(list(q.coords)) for q in (ln.geoms if hasattr(ln,'geoms') else [ln])]})
        ggeom.append(geo)
    elif nm in PINS:
        x,y=M(*PINS[nm]);gardens.append({'n':SHOW.get(nm,nm),'b':g['block'],'y':g['year_text'],'yr':int(g['year']) if g['year'] else None,'a':None,'p':[],'c':[r1(x),r1(y)]})
        ggeom.append(Point(x,y).buffer(12))
    else: raise SystemExit('garden not placed: '+nm)
assert len(gardens)==30
# ---- base layers
coast=[];sand=[];water=[];parks=[];pnames=[];bld=[];roads={0:[],1:[],2:[]};named=collections.defaultdict(list)
for i,w in ways.items():
    t=w['t'];pts=[nodes[n] for n in w['nd'] if n in nodes]
    if len(pts)<2: continue
    if t.get('natural')=='coastline': coast.append(LineString(pts));continue
    if not any(X0-80<p[0]<X1+80 and Y0-80<p[1]<Y1+80 for p in pts): continue
    closed=w['nd'][0]==w['nd'][-1] and len(pts)>3
    if closed and t.get('natural')=='beach': sand.append(Polygon(pts))
    elif closed and (t.get('natural')=='water' or t.get('leisure')=='swimming_pool'): water.append(Polygon(pts))
    elif closed and i in used: pass
    elif closed and (t.get('leisure') in('park','garden','playground') or t.get('landuse') in('grass','village_green','forest')): parks.append(Polygon(pts));pnames.append(t.get('name') if t.get('leisure') in('park','garden') else None if t.get('leisure')!='playground' else 'מגרש משחקים')
    elif closed and 'building' in t: bld.append(Polygon(pts))
    elif 'highway' in t:
        h=t['highway']
        c=2 if h in('primary','secondary','tertiary','primary_link','secondary_link','tertiary_link','construction') else 1 if h in('residential','living_street','unclassified') else 0 if h=='pedestrian' or (h in('footway','path') and t.get('name')) else None
        if c is None: continue
        ln=LineString(pts);roads[c].append(ln)
        if t.get('name') and c>0: named[(t['name'],c)].append(ln)
faces=list(polygonize(unary_union(coast+[B.exterior])))
land=unary_union([f.intersection(B) for f in faces if f.intersection(B).area>0 and f.intersection(B).centroid.x>-760])
def coast_x(y0,y1):
    g=land.intersection(sbox(X0,y0,X1,y1));return g.bounds[0]
BIG=6000
sea=sbox(X0-BIG,Y0-BIG,X1,Y1+BIG).difference(land).difference(sbox(coast_x(Y1-6,Y1),Y1,X1,Y1+BIG)).difference(sbox(coast_x(Y0,Y0+6),Y0-BIG,X1,Y0))
clip=lambda g:g.buffer(0).intersection(B)
def lines(L,tol):
    out=[]
    for l in L:
        g=l.intersection(B)
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type=='LineString' and q.length>4: out.append(ring(list(q.simplify(tol).coords)))
    return out
# ---- blocks
by=collections.defaultdict(list)
for i,c in owner.items(): by[c].append(F[i])
info={b['block']:b for b in BL}
garea=collections.defaultdict(float);gnames=collections.defaultdict(list)
for g,geo in zip(gardens,ggeom):
    gnames[g['b']].append(g['n'])
    if g['a']: garea[g['b']]+=g['a']
allnamed=[(nm,unary_union(L)) for (nm,c),L in named.items()]
blocks=[];bgeom=[]
ORDER=sorted(by,key=lambda c:('ABCDEFGHIJKL'.index(c[0]),c))
for code in ORDER:
    geo=unary_union(by[code]).buffer(6).buffer(-6)   # close the hairline gaps between merged faces
    bd=geo.boundary.buffer(16)
    ns=sorted(((u.intersection(bd).length,nm) for nm,u in allnamed if u.intersects(bd)),reverse=True)
    per=geo.length;streets=[]
    for l,nm in ns:
        k=nm.replace("ג׳","ג'")
        if l>max(60,per*0.07) and k not in streets: streets.append(k)
    streets=streets[:4]
    row=info.get(code)
    north=code[0] in 'ABCDEFG'
    c=geo.representative_point()
    blocks.append({'c':code,'p':polys(geo.simplify(1.2)),'ctr':[r1(c.x),r1(c.y)],'area':round(geo.area/1000),'st':streets,'north':north,
      'g':gnames.get(code,[]),'ga':round(garea[code]) if garea.get(code) else None,'fp':row['path'] if row else '','pub':row['public_building'] if row else '','intable':bool(row)})
    bgeom.append(geo)
miss=[c for c in info if c not in by];print('table blocks not drawn:',miss)
# ---- buildings: block and distance to the nearest garden
gu=unary_union(ggeom)
plan=unary_union(bgeom)
bout=[];dist_in=[];bd=collections.defaultdict(list)
gpairs=list(zip(ggeom,[g['n'] for g in gardens]))
for p in bld:
    if not p.is_valid: p=p.buffer(0)
    if p.is_empty or p.area<12: continue
    c=p.representative_point()
    if not B.contains(c): continue
    bi=next((k for k,g in enumerate(bgeom) if g.contains(c)),-1)
    d=round(gu.distance(c)) if bi>=0 else -1
    if bi>=0:
        blocks[bi]['nb']=blocks[bi].get('nb',0)+1;dist_in.append((d,blocks[bi]['north']))
        bd[bi].append((d,min(gpairs,key=lambda q:q[0].distance(c))[1]))
    q=p.simplify(0.7)
    bout.append([bi,d]+ring(list(q.exterior.coords)[:-1]))
import statistics as _st
for k,b in enumerate(blocks):
    b.setdefault('nb',0);L=bd.get(k,[])
    if L:
        b['med']=round(_st.median([d for d,_ in L])/5)*5;b['n150']=sum(1 for d,_ in L if d<=150)
        b['near']=collections.Counter(n for _,n in L).most_common(1)[0][0]
    b['plan']=PLAN_PCT.get(b['c']);b['notes']=NOTES.get(b['c'],[])
    gs=[(g,geo) for g,geo in zip(gardens,ggeom) if g['b']==b['c'] and g['a']]
    if gs:
        g,geo=max(gs,key=lambda q:q[0]['a']);b['off']=round(geo.centroid.distance(bgeom[k].centroid));b['gpct']=round(100*sum(q[0]['a'] for q in gs)/bgeom[k].area,1)
    og=[]
    for q,nm in zip(parks,pnames):
        q=q.buffer(0)
        if q.area>=250 and bgeom[k].contains(q.representative_point()): og.append((round(q.area/10)*10,nm))
    og.sort(reverse=True)
    b['og']=[[a,n] for a,n in og[:3]];b['oga']=sum(a for a,_ in og)
# ---- street labels
labels=[]
for (nm,c),L in named.items():
    u=unary_union(L);m=linemerge(u) if u.geom_type=='MultiLineString' else u
    for l in (m.geoms if hasattr(m,'geoms') else [m]):
        if l.geom_type!='LineString' or l.length<(110 if c==2 else 90): continue
        n=max(1,int(l.length//420))
        for k in range(n):
            f=(k+.5)/n;p=l.interpolate(f,normalized=True);a=l.interpolate(max(0,f-.04),normalized=True);b=l.interpolate(min(1,f+.04),normalized=True)
            if not B.buffer(-30).contains(p): continue
            labels.append([nm.replace('שדרות ','שד׳ '),c,r1(p.x),r1(p.y),round(math.degrees(math.atan2(b.y-a.y,b.x-a.x)))])
# ---- the named grid: north-south main roads (Geddes: business streets) and east-west secondary streets (sea to the city)
NS=[('הירקון','הירקון'),('בן יהודה','בן יהודה'),('דיזנגוף','דיזנגוף'),('אבן גבירול','אבן גבירול')]
EW=[('בוגרשוב','בוגרשוב'),('פרישמן','פרישמן'),('י. ל. גורדון','גורדון'),('שדרות דוד בן גוריון','שד׳ בן גוריון'),('ארלוזורוב','ארלוזורוב'),("ז'בוטינסקי","ז'בוטינסקי"),('שדרות נורדאו','שד׳ נורדאו')]
zone=plan.buffer(45)
def street(nm,ns):
    # one centre line per street: OSM draws boulevards and wide streets as two parallel ways, which rendered as a thicker line.
    # Walk along the street's axis (north-south or east-west), and at each step take the middle of every piece crossed.
    L=[l for (n,c),ls in named.items() if n==nm for l in ls]
    g=unary_union(L).intersection(zone);segs=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type=='LineString':
            cs=list(q.coords);segs+=list(zip(cs,cs[1:]))
    ax=1 if ns else 0;ot=1-ax
    lo=min(min(a[ax],b[ax]) for a,b in segs);hi=max(max(a[ax],b[ax]) for a,b in segs)
    import statistics as _s
    pts=[];t=lo;prev=None
    while t<=hi:
        xs=[a[ot]+(b[ot]-a[ot])*(t-a[ax])/(b[ax]-a[ax]) for a,b in segs if a[ax]!=b[ax] and min(a[ax],b[ax])<=t<=max(a[ax],b[ax])]
        if xs:
            # follow the roadway we are already on: where the two carriageways drift apart, averaging them made the line jump
            ref=_s.median(xs) if prev is None else prev
            near=[x for x in xs if abs(x-ref)<22] or [min(xs,key=lambda x:abs(x-ref))]
            v=sum(near)/len(near);prev=v
            pts.append((v,t) if ns else (t,v))
        t+=15
    out=[];cur=[]
    for p in pts:
        if cur and abs(p[ax]-cur[-1][ax])>230: out.append(cur);cur=[]
        cur.append(p)
    if cur: out.append(cur)
    def smooth(c,step=15,k=4):
        # resample along the line and average each point with its neighbours (about 60 m each way), ends kept in place:
        # removes the small sideways steps left where one carriageway hands over to the other
        ln=LineString(c);n=max(2,int(ln.length//step));P=[ln.interpolate(i/n,normalized=True) for i in range(n+1)];P=[(q.x,q.y) for q in P]
        r=[]
        for i in range(len(P)):
            w=min(k,i,len(P)-1-i);W=P[i-w:i+w+1];r.append((sum(q[0] for q in W)/len(W),sum(q[1] for q in W)/len(W)))
        return r
    return [ring(list(LineString(smooth(c)).simplify(1.2).coords)) for c in out if len(c)>2]
grid={'ns':[[show,street(nm,True)] for nm,show in NS],'ew':[[show,street(nm,False)] for nm,show in EW]}
# ---- stats
tb=[b for b in blocks if b['intable']]
st={'n':len(tb),'g':sum(1 for b in tb if b['g']),'gardens':len(gardens),'pub':sum(1 for b in tb if b['pub']),'both':sum(1 for b in tb if b['pub'] and b['g']),
 'none':sum(1 for b in tb if not b['g'] and not b['pub']),
 'north':[sum(1 for b in tb if b['north']),sum(1 for b in tb if b['north'] and b['g'])],'south':[sum(1 for b in tb if not b['north']),sum(1 for b in tb if not b['north'] and b['g'])],
 'bld':len(dist_in)}
def share(lim,sel):
    s=[d for d,n in dist_in if sel(n)];return [sum(1 for d in s if d<=lim),len(s)]
import statistics
st['d150']=share(150,lambda n:True);st['d150n']=share(150,lambda n:n);st['d150s']=share(150,lambda n:not n)
st['med']=[statistics.median([d for d,n in dist_in]),statistics.median([d for d,n in dist_in if n]),statistics.median([d for d,n in dist_in if not n])]
st['bld_g']=sum(b['nb'] for b in tb if b['g']);st['bld_ng']=sum(b['nb'] for b in tb if not b['g'])
print(st)
out={'box':[X0,Y0,X1,Y1],'sea':polys(sea),'sand':[r for p in sand for r in polys(clip(p))],'water':[r for p in water for r in polys(clip(p).intersection(land))],
 'parks':[r for p in parks for r in polys(clip(p.simplify(0.6)))],'r2':lines(roads[2],0.8),'r1':lines(roads[1],0.8),'r0':lines(roads[0],0.8),
 'bld':bout,'blocks':blocks,'gardens':gardens,'labels':labels,'stats':st,'grid':grid,'plan':polys(plan.buffer(20).buffer(-20).simplify(3))}
json.dump(out,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize(OUT)//1024,'KB',len(bout),'buildings',len(blocks),'blocks',len(labels),'labels')
