# python3 -I export.py <work dir> <CBS bycode2023.xlsx> <osm_waterways.json> -> data.json next to this script
# Stream segments (upstream to downstream), a 0.01 degree lookup grid for "where does a drop from here go", area shares by destination.
import sys,json,base64,numpy as np
from PIL import Image,ImageDraw
W=sys.argv[1]; HERE=__file__.rsplit('/',1)[0]
rcv=np.load(W+'/rcv.npy'); area=np.load(W+'/area.npy'); dest=np.load(W+'/dest.npy'); H,Wd=dest.shape; destf=dest.ravel()
T=4.0                                   # km2 of upstream area that makes a stream
P=dict(lon0=34.05,lat0=33.45,S=190,k=float(np.cos(np.radians(31.5)))); LAT1,LON1=29.42,36.0
lat=lambda r:34-(r+.5)/1200; lon=lambda c:34+(c+.5)/1200
rows=np.arange(H*Wd)//Wd; cols=np.arange(H*Wd)%Wd
inwin=(lat(rows)<=P['lat0'])&(lat(rows)>=LAT1)&(lon(cols)>=P['lon0'])&(lon(cols)<=LON1)
stream=(area>=T)&(rcv>=0)&inwin
idx=np.flatnonzero(stream); print('stream cells',len(idx))
don=np.zeros(H*Wd,np.int32); r=rcv[idx]; np.add.at(don,r[stream[r]],1)
starts=[int(i) for i in idx if don[i]!=1]
segof={}; segs=[]
DY=92.66
def step(p,q):
    return float(np.hypot((q//Wd-p//Wd)*DY,(q%Wd-p%Wd)*DY*np.cos(np.radians(lat(p//Wd)))))/1000
for s in starts:
    cells=[s]; km=0.0; p=s; nxt=-1
    while True:
        q=int(rcv[p])
        if q<0: break
        km+=step(p,q); cells.append(q); 
        if not stream[q]: break           # reached the sea, the Dead Sea or the map edge
        if don[q]!=1: nxt=q; break         # confluence: the next segment starts here
        p=q
    segof[s]=len(segs); segs.append(dict(cells=cells,km=km,nxt=nxt))
for g in segs: g['nxt']=segof[g['nxt']] if g['nxt']>=0 else -1
print('segments',len(segs))
# position of every stream cell: (segment, fraction along it)
cellpos={}
for si,g in enumerate(segs):
    n=len(g['cells'])-1
    for j,c in enumerate(g['cells'][:-1]): cellpos[c]=(si,j/max(n,1))
def proj(c): return ((lon(c%Wd)-P['lon0'])*P['k']*P['S'],(P['lat0']-lat(c//Wd))*P['S'])
def dp(pts,tol):
    if len(pts)<3: return pts
    keep=[0,len(pts)-1]; st=[(0,len(pts)-1)]; a=np.array(pts)
    while st:
        i,j=st.pop()
        if j<=i+1: continue
        d=a[j]-a[i]; L=np.hypot(*d) or 1e-9; v=a[i+1:j]-a[i]; dist=np.abs(v[:,0]*d[1]-v[:,1]*d[0])/L
        k=int(dist.argmax())
        if dist[k]>tol: m=i+1+k; keep.append(m); st+=[(i,m),(m,j)]
    return [pts[i] for i in sorted(keep)]
# lakes: big flat water surfaces in the elevation data (the Kinneret, the Dead Sea and its ponds as surveyed in 2000)
from scipy import ndimage as ndi
from skimage import measure
z=np.load(W+'/dem.npy'); flat=(ndi.maximum_filter(z,3)-ndi.minimum_filter(z,3))==0
flat&=~((rcv.reshape(H,Wd)<0)&np.isin(dest,(1,3)))&(z<0)
fl,n=ndi.label(flat); sz=ndi.sum(flat,fl,range(1,n+1)); lake=np.isin(fl,[k+1 for k in range(n) if sz[k]>1500]); lake=ndi.binary_closing(lake,iterations=2)
lakes=[]
for cn in measure.find_contours(np.pad(lake,1).astype(float),0.5):
    if len(cn)<60: continue
    raw=[((34+(c-1+.5)/1200-P['lon0'])*P['k']*P['S'],(P['lat0']-(34-(r-1+.5)/1200))*P['S']) for r,c in cn]; m=len(raw)//2
    pts=dp(raw[:m+1],0.1)+dp(raw[m:],0.1)[1:]   # a closed ring: simplify each half
    lakes.append([round(v*10) for p in pts for v in p]); print('lake ring',len(pts),'pts at lat %.2f lon %.2f'%(34-cn[:,0].mean()/1200,34+cn[:,1].mean()/1200))
lakef=lake.ravel()
# stream names: a computed segment takes an OpenStreetMap name when at least half of its cells lie within about 200 m of a way with that name
import re,collections
heb=lambda t:bool(t and re.search('[\u0590-\u05ff]',t))
ng=np.zeros((H,Wd),np.int32); names=['']; nid={}; near=[]
sd=ndi.distance_transform_edt(~stream.reshape(H,Wd))*DY
for w in json.load(open(sys.argv[3]))['elements']:
    t=w['tags']; nm=t.get('name:he') if heb(t.get('name:he')) else t.get('name')
    if not heb(nm) or t.get('waterway') not in ('river','stream'): continue
    nm=nm.strip().replace('\u2011','-'); k=nid.setdefault(nm,len(names)); 
    if k==len(names): names.append(nm)
    g=w['geometry']
    for p,q in zip(g,g[1:]):
        n=max(1,int(max(abs(p['lat']-q['lat']),abs(p['lon']-q['lon']))*2400))
        for f in np.linspace(0,1,n+1):
            r=int((34-(p['lat']+(q['lat']-p['lat'])*f))*1200); c=int((p['lon']+(q['lon']-p['lon'])*f-34)*1200)
            if 0<=r<H and 0<=c<Wd: ng[r,c]=k; near.append(sd[r,c])
near=np.array(near); print('OSM named streams: %d names, samples within 300 m of a computed stream %.2f, within 1 km %.2f'%(len(names)-1,(near<300).mean(),(near<1000).mean()))
OFF=[(a,b) for a in (-2,-1,0,1,2) for b in (-2,-1,0,1,2)]
def segname(cells):
    c=np.array(cells[:-1]); r,cc=c//Wd,c%Wd; cnt=collections.Counter()
    ids=np.stack([ng[np.clip(r+a,0,H-1),np.clip(cc+b,0,Wd-1)] for a,b in OFF])
    for col in ids.T:
        for k in set(col.tolist())-{0}: cnt[k]+=1
    if not cnt: return 0
    k,n=cnt.most_common(1)[0]; return k if n>=0.5*len(c) else 0
out=[]; npts=0; named=0; used={}
for g in segs:
    pts=dp([proj(c) for c in g['cells']],0.12)
    q=[(round(x*10),round(y*10)) for x,y in pts]; flat=[q[0][0],q[0][1]]
    for (x0,y0),(x1,y1) in zip(q,q[1:]): flat+=[x1-x0,y1-y0]
    npts+=len(q); k=segname(g['cells']); named+=g['km']*(k>0); k=used.setdefault(k,len(used)) if k else -1
    out.append([flat,round(float(area[g['cells'][-2]])),int(destf[g['cells'][0]]),g['nxt'],round(g['km'],2),int(lakef[g['cells'][:-1]].mean()>0.6),k])
print('points',npts); print('named: %d names used, %.0f of %.0f km of computed streams'%(len(used),named,sum(g['km'] for g in segs)))
namelist=[names[k] for k in used]
# lookup grid
G=0.01; gh=int(round((P['lat0']-LAT1)/G)); gw=int(round((LON1-P['lon0'])/G))
seg=np.full((gh,gw),65535,np.uint16); frac=np.zeros((gh,gw),np.uint8); gd=np.zeros((gh,gw),np.uint8); okm=np.zeros((gh,gw),np.uint8)
assert len(segs)<65535
for i in range(gh):
    for j in range(gw):
        la=P['lat0']-(i+.5)*G; lo=P['lon0']+(j+.5)*G; p=int((34-la)*1200)*Wd+int((lo-34)*1200); gd[i,j]=destf[p]; d=0.0
        while rcv[p]>=0 and p not in cellpos and inwin[p]:
            q=int(rcv[p]); d+=step(p,q); p=q
        if p in cellpos: seg[i,j],f=cellpos[p][0],cellpos[p][1]; frac[i,j]=round(f*255); okm[i,j]=min(255,round(d*10))
        elif rcv[p]<0 and gd[i,j] in (1,2,3) and d>0: okm[i,j]=min(255,round(d*10)); seg[i,j]=65534   # straight to the sea, no stream on the way
# area shares inside the country outline
o=json.load(open(W+'/outline.json'))
def mask(geom):
    im=Image.new('1',(Wd,H),0); dr=ImageDraw.Draw(im)
    polys=[geom['coordinates']] if geom['type']=='Polygon' else geom['coordinates']
    for p in polys:
        dr.polygon([((x-34)*1200,(34-y)*1200) for x,y in p[0]],fill=1)
    return np.array(im,bool)
mi,mp=mask(o['isr']),mask(o['pal']); land=dest.copy(); cellkm=(DY*DY*np.cos(np.radians(lat(np.arange(H))))/1e6)[:,None]*np.ones((1,Wd))
seedsea=(rcv.reshape(H,Wd)<0)&np.isin(dest,(1,3))        # open sea cells are not land
def shares(m):
    m=m&~seedsea; tot=cellkm[m].sum(); return dict(km2=round(float(tot)),**{str(k):round(float(cellkm[m&(dest==k)].sum()/tot),4) for k in range(1,8)})
stats=dict(isr=shares(mi),pal=shares(mp),both=shares(mi|mp)); print(json.dumps(stats,indent=1))
# every locality in the CBS 2023 file that has coordinates (all localities, not only the ones on the settlements map)
import openpyxl
from pyproj import Transformer
itm=Transformer.from_crs(2039,4326,always_xy=True); ws=openpyxl.load_workbook(sys.argv[2],read_only=True,data_only=True).active
it=ws.iter_rows(values_only=True); hd=[str(h).strip() if h else '' for h in next(it)]; towns=[]
for row in it:
    r=dict(zip(hd,row)); nm,co=r.get('שם יישוב'),r.get('קואורדינטות')
    if not nm or not co: continue
    t=str(int(co)); lo,la=itm.transform(int(t[:6]),int(t[6:])); nm=' '.join(str(nm).replace('-',' - ').split()).replace(' - ','-')
    towns.append((nm,round(la,4),round(lo,4)))
towns=[t for t in towns if LAT1<=t[1]<=P['lat0'] and P['lon0']<=t[2]<=LON1]   # drops the CBS "area" pseudo-records, whose coordinates are not places
# watershed lines: the edge of everything that drains to the Dead Sea, and of everything that drains to the Red Sea
divs={}
for k in (2,3):
    m=ndi.binary_opening(dest[::4,::4]==k,iterations=1); rings=[]
    for cn in measure.find_contours(np.pad(m,1).astype(float),0.5):
        if len(cn)<200: continue
        raw=[((34+((c-1)*4+2)/1200-P['lon0'])*P['k']*P['S'],(P['lat0']-(34-((r-1)*4+2)/1200))*P['S']) for r,c in cn]; h=len(raw)//2
        pts=dp(raw[:h+1],0.25)+dp(raw[h:],0.25)[1:]; rings.append([round(v*10) for q in pts for v in q])
    divs[str(k)]=rings; print('divide',k,len(rings),'rings',sum(len(r)//2 for r in rings),'pts')
towns.sort(); print('towns',len(towns),[t[0] for t in towns if 'תל אביב' in t[0] or t[0] in ('נצרת','חברון','אום אל-פחם','רהט')])
b64=lambda a:base64.b64encode(a.tobytes()).decode()
json.dump(dict(P=P,T=T,G=G,gh=gh,gw=gw,segs=out,seg=b64(seg),frac=b64(frac),gd=b64(gd),okm=b64(okm),stats=stats,towns=towns,lakes=lakes,names=namelist,divs=divs),open(HERE+'/data.json','w'),ensure_ascii=False,separators=(',',':'))
import os; print('data.json',os.path.getsize(HERE+'/data.json')//1024,'KB')
