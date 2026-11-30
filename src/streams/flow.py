# python3 -I flow.py <work dir> [osm_waterways.json]
# With the OSM file, mapped rivers and streams are cut 10 m into the surface ("stream burning"), so that in flat
# country the water follows the mapped channel instead of noise in the elevation data. Canals and drains are not used:
# some of them carry water across watersheds.
# Priority-flood fill + D8 receivers on the 3 arc-second grid.
# Outlets: the Mediterranean, the Gulf of Eilat, the Dead Sea surface, and the grid edge.
# Writes rcv.npy (receiver cell index, -1 at outlets), area.npy (upstream km2), dest.npy (outlet label per cell).
import sys,heapq,numpy as np
from numba import njit
from scipy import ndimage as ndi
W=sys.argv[1]; z=np.load(W+'/dem.npy').astype(np.float64); H,Wd=z.shape
z[np.isnan(z)]=-5000
MED,DEAD,RED,EW,ES,EE,EN=1,2,3,4,5,6,7
rc=lambda lat,lon:(int((34-lat)*1200),int((lon-34)*1200))
lab,_=ndi.label(z<=0)
seed=np.zeros((H,Wd),np.uint8)
seed[lab==lab[rc(32.08,34.70)]]=MED
seed[lab==lab[rc(29.40,34.90)]]=RED
box=np.zeros((H,Wd),bool); r0,c0=rc(31.80,35.30); r1,c1=rc(30.90,35.65); box[r0:r1,c0:c1]=True
seed[box&(z<=-405)]=DEAD
e=np.zeros((H,Wd),np.uint8); e[:,0]=EW; e[:,-1]=EE; e[0,:]=EN; e[-1,:]=ES
seed[(seed==0)&(e>0)]=e[(seed==0)&(e>0)]
print('seeds',{k:int((seed==k).sum()) for k in range(1,8)})
if len(sys.argv)>2:
    import json
    burn=np.zeros((H,Wd),bool)
    for w in json.load(open(sys.argv[2]))['elements']:
        if w['tags'].get('waterway') not in ('river','stream') or w['tags'].get('tunnel'): continue
        g=w['geometry']
        for p,q in zip(g,g[1:]):
            n=max(1,int(max(abs(p['lat']-q['lat']),abs(p['lon']-q['lon']))*2400))
            for f in np.linspace(0,1,n+1):
                r=int((34-(p['lat']+(q['lat']-p['lat'])*f))*1200); c=int((p['lon']+(q['lon']-p['lon'])*f-34)*1200)
                if 0<=r<H and 0<=c<Wd: burn[r,c]=True
    burn&=seed==0; z[burn]-=10; print('burned cells',int(burn.sum()))
@njit(cache=True)
def run(z,seed):
    H,W=z.shape; n=H*W
    fill=z.copy(); done=np.zeros((H,W),np.uint8); par=-np.ones(n,np.int32); order=np.empty(n,np.int32); k=0
    h=[(0.0,0,0)]; h.pop(); cnt=0
    for r in range(H):
        for c in range(W):
            if seed[r,c]:
                done[r,c]=1; heapq.heappush(h,(z[r,c],cnt,r*W+c)); cnt+=1
    while len(h):
        el,_,i=heapq.heappop(h); order[k]=i; k+=1; r=i//W; c=i%W
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                rr=r+dr; cc=c+dc
                if (dr or dc) and 0<=rr<H and 0<=cc<W and not done[rr,cc]:
                    done[rr,cc]=1
                    if fill[rr,cc]<el: fill[rr,cc]=el
                    par[rr*W+cc]=i; heapq.heappush(h,(fill[rr,cc],cnt,rr*W+cc)); cnt+=1
    # receivers: steepest descent on the filled surface, else the flood parent
    dy=92.66; rcv=par.copy(); dest=np.zeros(n,np.uint8); area=np.zeros(n,np.float64)
    for r in range(H):
        dx=dy*np.cos(np.radians(34.0-(r+0.5)/1200.0))
        for c in range(W):
            if seed[r,c]: rcv[r*W+c]=-1; dest[r*W+c]=seed[r,c]; continue
            best=0.0; bi=-1
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    rr=r+dr; cc=c+dc
                    if (dr or dc) and 0<=rr<H and 0<=cc<W:
                        d=np.sqrt((dr*dy)**2+(dc*dx)**2); s=(fill[r,c]-fill[rr,cc])/d
                        if s>best: best=s; bi=rr*W+cc
            if bi>=0: rcv[r*W+c]=bi
            area[r*W+c]=dy*dx/1e6
    for j in range(n):
        i=order[j]
        if rcv[i]>=0: dest[i]=dest[rcv[i]]
    for j in range(n-1,-1,-1):
        i=order[j]
        if rcv[i]>=0: area[rcv[i]]+=area[i]
    return rcv,area,dest,fill
rcv,area,dest,fill=run(z,seed)
np.save(W+'/rcv.npy',rcv); np.save(W+'/area.npy',area.astype(np.float32)); np.save(W+'/dest.npy',dest.reshape(H,Wd)); np.save(W+'/fill.npy',(fill-z).astype(np.float32))
print('dest share of land cells',{k:round(float((dest==k).mean()),3) for k in range(1,8)})
print('max fill depth',float((fill-z).max()))
