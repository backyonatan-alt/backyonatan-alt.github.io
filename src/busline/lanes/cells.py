# per 500 m cell of every line direction: travel time spread, pairs in and out, share of the cell in a bus lane
import json,gzip,glob,sys,collections,datetime as DT,numpy as np,statistics as st
from multiprocessing import Pool
sys.path.insert(0,'/tmp/w');import lanes as LN
O=json.load(open('/tmp/w/bl/lanes.json'));IX={r['ref']:r for r in json.load(open('/home/user/backyonatan-alt.github.io/busline/data/index.json'))['rows']}
ST=json.load(open('/home/user/backyonatan-alt.github.io/src/busline/stops.json'))
W=500.
def cov(I,a,b):
    x=np.zeros(int(round((b-a)/10)),bool);c=a+10*np.arange(len(x))+5
    for p,q in I: x|=(c>=p)&(c<=q)
    return float(x.mean())
def one(r):
    o=O.get(str(r))
    if not o or 'lanes' not in o or r not in IX: return None
    km=IX[r]['km']*1000;E=np.arange(.03*km,.97*km,W);n=len(E)-1
    if n<3: return None
    full=[(l[0],l[1]) for l in o['lanes'] if l[2]>=14];anyl=[(l[0],l[1]) for l in o['lanes']]
    days=[]
    for f in sorted(glob.glob(f'/tmp/w/final/{r}_*.gz')):
        R=collections.defaultdict(list)
        for i,v,s,t,d,*_ in json.load(gzip.open(f)):
            if d is not None: R[i].append((DT.datetime.fromisoformat(t).timestamp(),d,v))
        m0=DT.datetime.fromisoformat(f[-18:-8]+'T00:00:00+02:00').timestamp();T=[]
        for q in R.values():
            q.sort();a=[]
            for p in q:
                if not a or p[1]>a[-1][1]: a.append(p)
            if len(a)<8: continue
            t=np.array([p[0] for p in a])-m0;d=np.array([p[1] for p in a],float)
            c=np.interp(E,d,t,left=np.nan,right=np.nan)
            j=np.clip(np.searchsorted(d,E),1,len(d)-1);bad=(t[j]-t[j-1]>200)|(d[j]-d[j-1]>2500);c[bad]=np.nan   # no guessing over a hole
            T.append(c)
        if T: days.append(np.array(T))
    if len(days)<3: return None
    s,x,y=LN.shape(r);cd,cs=map(np.array,o['MAP']);g=lambda d:np.interp(d,cd,cs)
    out=[]
    sd=np.array([z[2] for z in ST[str(r)]],float)*(km/(ST[str(r)][-1][2] or km))
    tt=[np.diff(T,axis=1) for T in days];hr=[T[:,:-1]//3600 for T in days]
    for k in range(n):
        a=np.concatenate([t[:,k] for t in tt]);h=np.concatenate([u[:,k] for u in hr]);ok=np.isfinite(a)&(h>=6)&(h<22);a=a[ok];h=h[ok]
        if len(a)<60: continue
        S=[];P=[];M=[];Q=[]
        for H in range(6,22):
            z=a[h==H]
            if len(z)>=8: p1,p5,p9=np.percentile(z,[10,50,90]);S.append((p9-p1)*len(z));Q.append((p9-p5)*len(z));M.append(p5*len(z));P.append(len(z))
        if sum(P)<50: continue
        pi=po=m=0;hv=[]
        for T in days:
            z=T[np.isfinite(T[:,k])&np.isfinite(T[:,k+1])];z=z[(z[:,k]>=6*3600)&(z[:,k]<22*3600)];z=z[np.argsort(z[:,k])]
            if len(z)<5: continue
            a0=np.diff(z[:,k]);a1=np.diff(np.sort(z[:,k+1]));w=np.diff(z[:,k+1]);u=a0>5
            pi+=(a0[u]<=120).sum();po+=(a1[u]<=120).sum();m+=u.sum();hv+=list(((w-a0)[u&(a0<2400)])**2)
        xa,xb=np.interp(g(E[k]+W/2),s,x),np.interp(g(E[k]+W/2),s,y);e0=np.array([np.interp(g(E[k]),s,x),np.interp(g(E[k]),s,y)]);e1=np.array([np.interp(g(E[k+1]),s,x),np.interp(g(E[k+1]),s,y)])
        out.append(dict(ref=r,g=IX[r]['g'],num=IX[r]['num'],city=IX[r]['ca'][1],gap=IX[r]['gap'],pos=(E[k]+W/2)/km,n=sum(P),med=sum(M)/sum(P),spr=sum(S)/sum(P),late=sum(Q)/sum(P),pin=pi/max(1,m),pout=po/max(1,m),m=int(m),hv=float(np.mean(hv)) if hv else None,
          full=cov(full,E[k],E[k+1]),lane=cov(anyl,E[k],E[k+1]),stops=int(((sd>=E[k])&(sd<E[k+1])).sum()),x=float(xa),y=float(xb),dx=float(e1[0]-e0[0]),dy=float(e1[1]-e0[1])))
    L=dict(ref=r,g=IX[r]['g'],num=IX[r]['num'],city=IX[r]['ca'][1],gap=IX[r]['gap'],km=km/1000,avg=IX[r]['avg'],full=cov(full,.05*km,.95*km),lane=cov(anyl,.05*km,.95*km),days=IX[r]['days'],stops=len(sd))
    return L,out
if __name__=='__main__':
    refs=sorted(IX)
    with Pool() as p: Z=[z for z in p.imap_unordered(one,refs,chunksize=6) if z]
    json.dump([z[0] for z in Z],open('/tmp/w/bl/lines.json','w'));json.dump([c for z in Z for c in z[1]],open('/tmp/w/bl/cells.json','w'));print(len(Z),sum(len(z[1]) for z in Z))
