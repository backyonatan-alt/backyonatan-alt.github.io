# Counts pairs per line direction and writes the page's data.
# python3 prep.py <raw dir>   (lines.json from the timetable count, stops.json and cities.json from names.py)
# Writes ../../busline/data/index.json (one row per line direction, plus the overall figures) and ../../busline/data/<0-59>.json (charts per line, by ref % 60).
# A pass = the moment a bus crosses a point on its route, from the distance the bus itself reports, interpolated between two reports.
# A pair = a pass 2 minutes or less after the previous bus of the same line and direction, another vehicle. 06:00 to 22:00.
# avg = pairs over all passes at nine points, 10% to 90% of the route. pct = the same at each of the 11 points in FR.
import json,gzip,glob,sys,os,collections,statistics as st,datetime as D,re
from multiprocessing import Pool
RAW=os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
FR=[.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95]; SHARDS=60
SHOW='2026-12-15'                # the real morning drawn on the page
MIN_DAYS,MIN_GAPS=3,12           # days needed, and buses a day at a point for a day to count
OUT='../../busline/data/'
INFO={r[2]:r for r in json.load(open('lines.json'))}; ST=json.load(open('stops.json')); CT=json.load(open('cities.json'))
def cross(q,s):
    for a,b in zip(q,q[1:]):
        if a[1]<s<=b[1]: return a[0]+(b[0]-a[0])*(s-a[1])/(b[1]-a[1]) if b[0]-a[0]<=420 and b[1]-a[1]<4000 else None
def one(l):
    days={}
    for f in sorted(glob.glob(f'{RAW}/{l}_*.gz')):
        R=collections.defaultdict(list)
        for i,v,s,t,d,*_ in json.load(gzip.open(f)):
            if d is not None: R[i].append((D.datetime.fromisoformat(t).timestamp(),d,v))
        days[f[-18:-8]]=R
    mx=[max(p[1] for p in r) for R in days.values() for r in R.values() if len(r)>10]
    if len(mx)<10: return l,'no positions'
    km=st.median(mx); c=[[0,0] for _ in FR]; byday=[]; gaps=[]; trip=[]; mor=[]; per=[]
    for d,R in days.items():
        m0=D.datetime.fromisoformat(d+'T00:00:00+02:00').timestamp(); P=[[] for _ in FR]; tr=[]; mo=[]
        for r in R.values():
            r.sort(); q=[]
            for p in r:
                if not q or p[1]>q[-1][1]: q.append(p)
                elif p[1]==0 and q[-1][1]==0: q[-1]=p      # still at the first stop: the clock starts at the last report there
            T=[cross(q,f*km) for f in FR]
            for k,t in enumerate(T):
                if t: P[k].append((t-m0,r[0][2]))
            t0,t1=cross(q,.02*km),cross(q,.98*km)       # first stop to last, without the wait at either end
            if t0 and t1: tr.append(((t0-m0)/3600,(t1-t0)/60))
            if d==SHOW:
                g=[cross(q,max(.02,min(.98,i/20))*km) for i in range(21)]
                if sum(x is not None for x in g)>=15 and any(x and 6.5*3600<=x-m0<=10.5*3600 for x in g): mo.append([None if x is None else round(x-m0) for x in g])
        x=[]
        for k,p in enumerate(P):
            p=sorted(v for v in p if 6*3600<=v[0]<22*3600); g=[b[0]-a[0] for a,b in zip(p,p[1:]) if a[1]!=b[1] or b[0]-a[0]>120]   # the same bus twice in 2 minutes is a double record, not a pair
            x.append((sum(v<=120 for v in g),len(g),g))
        b=sum(v[1] for v in x[1:10])
        # a day counts only if most of the timetable is seen, so a hole in the source can't pass for a gap
        if b/9<max(MIN_GAPS,.6*INFO[l][0]*.85): continue
        for k,v in enumerate(x): c[k][0]+=v[0]; c[k][1]+=v[1]
        byday.append(100*sum(v[0] for v in x[1:10])/b); per.append(b/9); gaps+=x[5][2]; trip+=tr; mor+=mo
    if len(byday)<MIN_DAYS or not gaps: return l,f'only {len(byday)} good days of {len(days)}'
    o=INFO[l]; s=ST[str(l)]; L=s[-1][2] or km
    near=[min(s,key=lambda q:abs(q[2]-f*L))[:2] for f in FR]
    five=[m for h,m in trip if 16.5<=h<18]; eve=[m for h,m in trip if h>=20.5]
    mor.sort(key=lambda t:next(x for x in t if x is not None))
    ok=len(five)>=15 and len(eve)>=15
    return l,dict(ref=l,num=o[3],g=f'{o[10]}-{o[6]}',dir=o[7],a=s[0][:2],b=s[-1][:2],ca=CT[str(l)][0],cb=CT[str(l)][1],
        km=round(km/1000,1),gap=round(st.median(gaps)/60,1),days=len(byday),buses=round(sum(per)),
        avg=round(100*sum(x for x,_ in c[1:10])/sum(y for _,y in c[1:10]),1),sd=round(st.stdev(byday),1),
        five=round(st.median(five)) if ok else None,eve=round(st.median(eve)) if ok else None,
        _c=c,x=dict(pct=[round(100*x/max(1,y),1) for x,y in c],stops=near,mor=mor))
if __name__=='__main__':
    refs=sorted({int(f.split('/')[-1].split('_')[0]) for f in glob.glob(RAW+'/*.gz')}&set(INFO))
    with Pool() as p: R=p.map(one,refs,chunksize=4)
    bad=[r for r in R if isinstance(r[1],str)]; R=[r[1] for r in R if not isinstance(r[1],str)]
    print(len(refs),'fetched',len(R),'kept'); print('dropped:',collections.Counter(re.sub(r'\d+','N',b[1]) for b in bad)); print([(INFO[b[0]][3],INFO[b[0]][4],b[1]) for b in bad][:40])
    R.sort(key=lambda r:-r['avg']); os.makedirs(OUT,exist_ok=True)
    F=[r for r in R if r['gap']<=10]; T=[[sum(r['_c'][k][i] for r in F) for i in (0,1)] for k in range(len(FR))]
    agg=dict(frequent=len(F),grow=[round(100*a/b,1) for a,b in T],dirs=len(R),lines=len({r['g'] for r in R}),buses=sum(r['buses'] for r in R))
    sh=collections.defaultdict(dict)
    for r in R: r.pop('_c'); sh[r['ref']%SHARDS][r['ref']]=r.pop('x')
    w=lambda f,o:open(OUT+f,'w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,separators=(',',':')))
    # towns each line stops in, busiest first: the reader picks a town, then a line
    n=collections.Counter()
    for r in R:
        for h,e,_ in CT[str(r['ref'])][2]: n[h,e]+=r['buses']/r['days']
    towns=[list(t) for t,_ in n.most_common()]; at={t[0]:i for i,t in enumerate(towns)}
    VA=json.load(open('variants.json'))      # share of the direction's trips on the variant counted, when under 80%
    for r in R:
        r['t']=[at[h] for h,_,_ in CT[str(r['ref'])][2]]
        if str(r['ref']) in VA: r['v']=VA[str(r['ref'])]
    w('index.json',dict(agg=agg,towns=towns,rows=R))
    for k in range(SHARDS): w(f'{k}.json',sh[k])
    print(agg)
