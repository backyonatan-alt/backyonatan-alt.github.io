# match Ministry bus lane segments (start, end, length) to each line direction's shape, then to the distance the bus reports
import json,gzip,glob,numpy as np,sys,collections
from pyproj import Transformer
from multiprocessing import Pool
T=Transformer.from_crs(4326,2039,always_xy=True)
S=json.load(open('/tmp/w/bl/shapes.json'));A=json.load(open('/tmp/w/bl/mot.json'))['result']['records']
def when(s):
    s=(s or '').strip()
    if not s: return 0
    if '/' in s: p=s.split('/'); return int(p[-1])*100+int(p[-2])
    if '_Q' in s: y,q=s.split('_Q'); return int(y)*100+int(q)*3
    try: return int(s[:4])*100+1
    except: return 0
h=lambda x:float(x or 0)
SEG=[]
for a in A:
    if not a['STATUS'].startswith('קיים') or a['PTLTYPE'].startswith(('העדפה','שות')): continue
    BR=a['OTHERBUSES']=='לא' and a['SERVLINES']!='כן'   # Metronit only
    if when(a['STARTDATE'])>202611: continue
    # hours a weekday between 6 and 22
    H=np.zeros(24,bool)
    for f,t in((a['FRHR_WK_F'],a['TOHR_WK_F']),(a['FRHR_WK_2_'],a['TOHR_WK_2_'])):
        f,t=h(f),h(t)
        if t>f: H[int(f):int(np.ceil(t))]=True
        elif f>t: H[int(f):]=True;H[:int(np.ceil(t))]=True
    if not a['FRHR_WK'] and not H.any(): H[:]=True
    SEG.append((a['LON_START'],a['LAT_START'],a['LON_END'],a['LAT_END'],a['LENGT'],H[6:22].sum(),a['PTLTYPE'],when(a['STARTDATE']),a['_id'],BR))
MET={x[2] for x in json.load(open('/home/user/backyonatan-alt.github.io/src/busline/lines.json')) if x[4]=='סופרבוס' and x[2] in(11685,11689,11693,11695,32346,32348,29919,34095)}
SX=np.array([s[:5] for s in SEG],float)
def shape(r):
    X=np.array([T.transform(x,y) for y,x in S[str(r)]]);dl=np.hypot(*np.diff(X,axis=0).T);k=np.r_[True,dl>0];X=X[k];c=np.r_[0,np.cumsum(np.hypot(*np.diff(X,axis=0).T))]
    s=np.arange(0,c[-1],10.);return s,np.interp(s,c,X[:,0]),np.interp(s,c,X[:,1])
def runs(d,tol):
    k=np.flatnonzero(d<tol)
    if not len(k): return []
    g=np.split(k,np.flatnonzero(np.diff(k)>5)+1);return [x[np.argmin(d[x])] for x in g]
def match(s,x,y,tol=25):
    out=[]
    bb=(SX[:,0]>x.min()-50)&(SX[:,0]<x.max()+50)&(SX[:,1]>y.min()-50)&(SX[:,1]<y.max()+50)
    for i in np.flatnonzero(bb):
        a,b,c,e,L=SX[i]; P=runs(np.hypot(x-a,y-b),tol)
        if not P: continue
        Q=runs(np.hypot(x-c,y-e),tol)
        for p in P:
            z=[q for q in Q if q>p and abs((s[q]-s[p])-L)<max(40,.15*L)]
            if z: q=min(z,key=lambda q:abs((s[q]-s[p])-L)); out.append((s[p],s[q],i))
    return out
def one(r):
    s,x,y=shape(r); m=[z for z in match(s,x,y) if r in MET or not SEG[z[2]][9]]
    D=[];XY=[]
    for f in sorted(glob.glob(f'/tmp/w/final/{r}_*.gz'))[:4]:
        for row in json.load(gzip.open(f)):
            if row[4] and row[5]: D.append(row[4]);XY.append((row[6],row[5]))
    D=np.array(D,float)
    if len(D)<200: return r,None
    k=np.linspace(0,len(D)-1,min(2500,len(D))).astype(int);D=D[k];q=np.array(T.transform(*np.array(XY)[k].T))
    mx=np.percentile(D,99.5);sc=s[-1]/mx if abs(s[-1]/mx-1)<.03 else 1
    d2=np.hypot(x[None]-q[0][:,None],y[None]-q[1][:,None]);d2=np.where(abs(s[None]-D[:,None]*sc)>900,1e9,d2)
    j=d2.argmin(1);off=d2[np.arange(len(j)),j];ok=off<60;fit=ok.mean()
    if fit<.85: return r,dict(fit=float(fit),L=float(s[-1]),mx=float(mx))
    b=np.linspace(0,mx,41);cd=[];cs=[]
    for u,v in zip(b,b[1:]):
        w=ok&(D>=u)&(D<v)
        if w.sum()>=5: cd.append(np.median(D[w]));cs.append(np.median(s[j[w]]))
    cs=np.maximum.accumulate(cs)+np.arange(len(cs))*.01
    f=lambda t:float(np.interp(t,cs,cd,left=cd[0]+(t-cs[0]),right=cd[-1]+(t-cs[-1])))
    return r,dict(fit=float(fit),L=float(s[-1]),mx=float(mx),MAP=(list(map(float,cd)),list(map(float,cs))),lanes=[(f(p),f(q),int(SEG[i][5]),SEG[i][7],SEG[i][8],SEG[i][6]) for p,q,i in m])
if __name__=='__main__':
    refs=[int(r) for r in S]
    with Pool() as p: O=dict(p.imap_unordered(one,refs,chunksize=8))
    json.dump(O,open('/tmp/w/bl/lanes.json','w'))
    G={r:o for r,o in O.items() if o and 'lanes' in o};print(len(SEG),sum(SX[:,4])/1000,'km segs',len(O),'fit',len(G),'bad',[(r,round(o['fit'],2)) for r,o in O.items() if o and 'lanes' not in o][:15],sum(o is None for o in O.values()))
    used={l[4] for o in G.values() for l in o['lanes']};print('segments touched by at least one line',len(used),round(sum(s[4] for s in SEG if s[8] in used)/1000))
    un=[(round(s[4]),s[8]) for s in SEG if s[8] not in used];un.sort(reverse=True);print(un[:12])
