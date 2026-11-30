# Draws the base map (Apple Maps-like look) from the merged OSM data, with the survey's gardens highlighted.
import pickle,math,json
from shapely.geometry import LineString,Polygon,box as sbox
from shapely.ops import unary_union,polygonize
nodes,ways,rels=pickle.load(open('work/osm.pkl','rb'))
X0,X1,Y0,Y1=-1080,520,-1420,1500
S=0.5
B=sbox(X0,Y0,X1,Y1)
U=lambda p:(round((p[0]-X0)*S,1),round((Y1-p[1])*S,1))
def d(pts,close=True): return 'M'+' '.join('%g,%g'%U(p) for p in pts)+('Z' if close else '')
def geom_d(g):
    out=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type=='Polygon' and not p.is_empty: out+=d(list(p.exterior.coords)[:-1])
    return out
GED={'30127380':'כיכר היל','30127397':'ברנדר','30773602':'גימפל','30773215':'וינר','1086138844':'מרקוביץ','30781052':'טורונטו','30169869':'גימפל',
'30781000':'מלץ','30779303':'נצר','35159886':'גורן גולדשטיין','30773406':'דבורה ברון','30742281':'פורסט היל','35159932':'ערן','35160039':"פינצ'וק",
'24893732':'כיכר מסריק','35169732':'רות','35148309':'לטריס','31539405':'קרוון','31539397':'צמח','35172420':'קרמסקי','30615734':'הלן','30773357':'פקיעין',
'87529590':'פרוג','87531219':'הוד','34589559':'טאו','179418255':'סמטת עמוס','545734631':'אמסטרדם','149268483':'עמנואל הרומי','35160270':'דבורה אופמן'}
coast=[];sand=[];water=[];parks=[];ged=[];bld=[];roads={0:[],1:[],2:[]};names={}
for i,w in ways.items():
    t=w['t'];pts=[nodes[n] for n in w['nd'] if n in nodes]
    if len(pts)<2: continue
    closed=w['nd'][0]==w['nd'][-1] and len(pts)>3
    if t.get('natural')=='coastline': coast.append(LineString(pts));continue
    if not any(X0-60<p[0]<X1+60 and Y0-60<p[1]<Y1+60 for p in pts): continue
    if closed and t.get('natural')=='beach': sand.append(Polygon(pts))
    elif closed and (t.get('natural')=='water' or t.get('leisure')=='swimming_pool'): water.append(Polygon(pts))
    elif closed and i in GED: ged.append((Polygon(pts),GED[i]))
    elif closed and (t.get('leisure') in('park','garden','playground') or t.get('landuse') in('grass','village_green','forest')): parks.append(Polygon(pts))
    elif closed and 'building' in t: bld.append(Polygon(pts))
    elif 'highway' in t:
        h=t['highway']
        c=2 if h in('primary','secondary','tertiary','primary_link','secondary_link','tertiary_link','construction') else 1 if h in('residential','living_street','unclassified','pedestrian') else 0 if h in('service','footway','path') and False else None
        if c is None: continue
        roads[c].append(LineString(pts))
        if c==2 and t.get('name'): names.setdefault(t['name'],[]).append(pts)
# land = box minus the part west of the coastline
faces=list(polygonize(unary_union(coast+[B.exterior])))
land=[f for f in faces if f.representative_point().x>min(g.bounds[0] for g in coast)+0 and f.intersects(B) and f.centroid.x>-900] if coast else [B]
land=unary_union([f.intersection(B) for f in faces if f.intersection(B).area>0 and f.intersection(B).centroid.x>-760])
clip=lambda g:g.buffer(0).intersection(B)
o=['<svg id="gmap" viewBox="0 0 %g %g" xmlns="http://www.w3.org/2000/svg">'%((X1-X0)*S,(Y1-Y0)*S)]
o.append('<rect width="100%%" height="100%%" fill="#a5dbf3"/><path d="%s" fill="#f7f2e6"/>'%geom_d(land))
o.append('<path d="%s" fill="#f5e6b9"/>'%''.join(geom_d(clip(p)) for p in sand))
o.append('<path d="%s" fill="#dfeccd"/>'%''.join(geom_d(clip(p)) for p in parks))
o.append('<path d="%s" fill="#a5dbf3"/>'%''.join(geom_d(clip(p).intersection(land)) for p in water))
for c,wd,col in ((1,7,'#fff'),(2,13,'#fff')):
    o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round"/>'%(''.join(d(list(g.coords),False) for l in roads[c] for g in ([l.intersection(B)] if l.intersection(B).geom_type=='LineString' else getattr(l.intersection(B),'geoms',[])) if g.geom_type=='LineString' and len(g.coords)>1),col,wd*S))
o.append('<path d="%s" fill="#e4dfd3" stroke="#d7d1c3" stroke-width=".4"/>'%''.join(geom_d(clip(p.simplify(0.8))) for p in bld if p.is_valid and B.contains(p.representative_point())))
o.append('<path d="%s" fill="#a9dc86" stroke="#8fcf68" stroke-width=".7" stroke-linejoin="round"/>'%''.join(geom_d(p) for p,_ in ged))
lab=[]
for nm,L in names.items():
    pts=max(L,key=lambda q:LineString(q).length);ln=LineString(pts)
    if ln.length<140 or nm.startswith('כיכר'): continue
    m=ln.interpolate(.5,normalized=True);a=ln.interpolate(.45,normalized=True);b=ln.interpolate(.55,normalized=True)
    if not B.buffer(-40).contains(m): continue
    ang=-math.degrees(math.atan2(b.y-a.y,b.x-a.x));ang=ang+180 if ang>90 else ang-180 if ang<-90 else ang
    x,y=U((m.x,m.y));lab.append('<text x="%g" y="%g" transform="rotate(%.0f %g %g)" class="sn">%s</text>'%(x,y+2.2,ang,x,y,nm.replace('שדרות ','שד׳ ')))
o+=lab
# gardens with no shape in OSM: pin only, at a coordinate Yonatan gave (lat, lon)
PINS={'השופטים':(32.07685505145178,34.782840779068664),"ז'ן ז'ורס":(32.083148,34.773190)}  # Jaures: middle of the street in OSM, to be confirmed
from shapely.geometry import Point
import math as _m
pinpts=[(Point((lo-34.778)*_m.cos(_m.radians(32.085))*111320.0,(la-32.085)*110574.0),nm) for nm,(la,lo) in PINS.items()]
for p,nm in ged+pinpts:
    c=p.representative_point();x,y=U((c.x,c.y))
    o.append('<g class="pin"><circle cx="%g" cy="%g" r="5.2" fill="#fff"/><circle cx="%g" cy="%g" r="4.2" fill="#34a853"/><path d="M%g,%g l-2.1,2.9 h4.2z M%g,%g v1.7" fill="#fff" stroke="#fff" stroke-width=".7"/></g><text x="%g" y="%g" class="gn">%s</text>'%(x,y,x,y,x,y-2.4,x,y+.5,x,y+12.2,nm))
o.append('</svg>')
svg='\n'.join(o);open('work/map.svg','w',encoding='utf-8').write(svg)
html='''<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700&display=swap" rel="stylesheet">
<style>body{margin:0;font-family:Heebo,Arial,sans-serif;background:#fff;color:#1c1f24}.wrap{max-width:760px;margin:0 auto;padding:14px}
svg{width:100%%;height:auto;display:block;border-radius:12px;direction:ltr}
.sn{font:500 6.4px Heebo,Arial,sans-serif;fill:#8d8778;text-anchor:middle;direction:rtl;paint-order:stroke;stroke:#fff;stroke-width:1.6px}
.gn{font:700 7.6px Heebo,Arial,sans-serif;fill:#2a8a3e;text-anchor:middle;direction:rtl;paint-order:stroke;stroke:#fff;stroke-width:2.2px}
p{font-size:14px;color:#6b7280;margin:8px 2px}</style>
<div class="wrap"><p>טיוטת מפה בלבד. עם סיכה ירוקה: גינות גדס שזוהו עד עכשיו (30 מתוך 30 גינות, %d צורות). מפה: © OpenStreetMap.</p>%s</div></html>'''%(len(ged),svg)
open('work/map.html','w',encoding='utf-8').write(html);print(len(html)//1024,'KB',len(bld),len(ged))
