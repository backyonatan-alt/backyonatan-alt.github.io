import json,gzip,glob,collections,datetime as D,numpy as np
from multiprocessing import Pool
IX={r['ref']:r for r in json.load(open('/home/user/backyonatan-alt.github.io/busline/data/index.json'))['rows']}
FR=[.03,1/3,2/3,.9];NS=['start','1/3','2/3','90%']
def cross(q,s):
    for a,b in zip(q,q[1:]):
        if a[1]<s<=b[1]: return a[0]+(b[0]-a[0])*(s-a[1])/(b[1]-a[1]) if b[0]-a[0]<=420 and b[1]-a[1]<4000 else None
def one(l):
    km=IX[l]['km']*1000;Q=[];err=[];step=[]
    for f in sorted(glob.glob(f'/tmp/w/final/{l}_*.gz')):
        R=collections.defaultdict(list)
        for i,v,s,t,d,*_ in json.load(gzip.open(f)):
            if d is not None: R[i].append((D.datetime.fromisoformat(t).timestamp(),d,v))
        day=f[-18:-8];m0=D.datetime.fromisoformat(day+'T00:00:00+02:00').timestamp()
        for r in R.values():
            r.sort();q=[]
            for p in r:
                if not q or p[1]>q[-1][1]: q.append(p)
                elif p[1]==0 and q[-1][1]==0: q[-1]=p
            T=[cross(q,x*km) for x in FR];Q.append((day,r[0][2],[None if t is None else t-m0 for t in T]))
            # leave one report out: how far is the time we would have guessed for a place the bus did report from?
            for a,b,c in zip(q,q[1:],q[2:]):
                if .1*km<b[1]<.9*km and c[0]-a[0]<=150: err.append(a[0]+(c[0]-a[0])*(b[1]-a[1])/(c[1]-a[1])-b[0])
                if .1*km<b[1]<.9*km: step.append(b[0]-a[0])
    nd=len({q[0] for q in Q});H=collections.Counter(int(q[2][0]//3600) for q in Q if q[2][0])
    dense={h for h,n in H.items() if n/nd>=9.5 and 6<=h<22}
    C={}
    for nm in('all','dense'):
        for k in range(4):
            by=collections.defaultdict(list)
            for d,v,T in Q:
                if T[k] is not None and 6*3600<=T[k]<22*3600: by[d].append((T[k],v,T[0] is not None and int(T[0]//3600) in dense))
            g=[]
            for p in by.values():
                p.sort();g+=[b[0]-a[0] for a,b in zip(p,p[1:]) if not(a[1]==b[1] and b[0]-a[0]<=120) and (nm=='all' or (a[2] and b[2]))]
            C[nm,k]=g
    return l,C,err,step,sorted(dense),{h:round(n/nd,1) for h,n in sorted(H.items())}
if __name__=='__main__':
    refs=[r for r in IX if IX[r]['gap']<=12]
    with Pool() as p: R=p.map(one,refs,chunksize=1)
    rng=np.random.default_rng(0)
    def show(t,S,nm):
        print('\n'+t,len(S),'directions',sorted({(IX[x[0]]['num'],IX[x[0]]['ca'][1]) for x in S})[:20])
        for k in range(4):
            v=[x[1][nm,k] for x in S];g=np.concatenate(v);b2=[];b1=[]
            for _ in range(500):
                s=np.concatenate([v[i] for i in rng.integers(0,len(v),len(v))]);b2.append((s<=120).mean());b1.append((s<=60).mean())
            print('  %-5s n=%5d median gap %.1f  2min %.1f%% (%.0f-%.0f)  1min %.1f%% (%.0f-%.0f)  30s %.1f%%'%(NS[k],len(g),np.median(g)/60,100*(g<=120).mean(),*100*np.percentile(b2,[2.5,97.5]),100*(g<=60).mean(),*100*np.percentile(b1,[2.5,97.5]),100*(g<=30).mean()))
    DN=[x for x in R if x[4]]
    show('hours with 10+ trips',DN,'dense');print({(IX[x[0]]['num'],IX[x[0]]['cb'][1],x[0]):x[4] for x in DN})
    show('all day, gap<=7',[x for x in R if IX[x[0]]['gap']<=7],'all');show('all day, gap<=8.5',[x for x in R if IX[x[0]]['gap']<=8.5],'all')
    L4=[x for x in R if x[0] in(2255,2256)]
    for x in L4: show('line 4 '+x[0].__str__()+' to '+IX[x[0]]['b'][1],[x],'all');print(x[5])
    show('line 4 both',L4,'all')
    if all(x[4] for x in L4): show('line 4 dense',L4,'dense')
    S=[x for x in R if IX[x[0]]['gap']<=8.5]
    for nm,T in(('line 4',L4),('gap<=8.5',S)):
        e=np.concatenate([x[2] for x in T]);s=np.concatenate([x[3] for x in T]);print('\n',nm,'report step median',np.median(s),'p90',np.percentile(s,90),'| leave-one-out timing error: median abs %.0fs p90 %.0fs sd %.0fs n=%d'%(np.median(abs(e)),np.percentile(abs(e),90),e.std(),len(e)))
        for k in(0,1,2,3):
            g=np.concatenate([x[1]['all',k] for x in T]);z=[abs(g+rng.choice(e,len(g))-rng.choice(e,len(g))) for _ in range(30)];print('   ',NS[k],'2min %.1f -> %.1f   1min %.1f -> %.1f with that error added again'%(100*(g<=120).mean(),100*np.mean([(q<=120).mean() for q in z]),100*(g<=60).mean(),100*np.mean([(q<=60).mean() for q in z])), 'labels flipped at 1 min: of those called <=60, %.0f%% truly far (>120)'%(100*np.mean([(g[q<=60]>120).mean() for q in z])))
