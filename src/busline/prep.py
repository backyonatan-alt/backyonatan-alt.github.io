# Counts pairs per line direction and writes data.json.
# python3 prep.py <raw dir> <lines.json> <stops.json>
# A pass = the moment a bus crosses a point on its route, from the distance the bus itself reports, interpolated between two reports.
# A pair = a pass 2 minutes or less after the previous bus of the same line and direction. 06:00 to 22:00. Another vehicle only.
# avg = pairs over all passes at nine points, 10% to 90% of the route. pct = the same at each of the 11 points in FR.
import json,gzip,glob,sys,collections,statistics as st,datetime as D,math
from multiprocessing import Pool
RAW,LINES,STOPS=sys.argv[1:4]
FR=[.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95]
SHOW='2026-12-15'                # the real morning drawn on the page
INFO={r[2]:r for r in json.load(open(LINES))}; ST=json.load(open(STOPS))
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
    if len(mx)<10: return
    km=st.median(mx); c=[[0,0] for _ in FR]; byday=[]; gaps=[]; trip=[]; mor=[]; per=[]
    for d,R in days.items():
        m0=D.datetime.fromisoformat(d+'T00:00:00+02:00').timestamp(); P=[[] for _ in FR]
        for r in R.values():
            r.sort(); q=[]
            for p in r:
                if not q or p[1]>q[-1][1]: q.append(p)
                elif p[1]==0 and q[-1][1]==0: q[-1]=p      # still at the first stop: the clock starts at the last report there
            T=[cross(q,f*km) for f in FR]
            for k,t in enumerate(T):
                if t: P[k].append((t-m0,r[0][2]))
            t0,t1=cross(q,.02*km),cross(q,.98*km)       # first stop to last, without the wait at either end
            if t0 and t1: trip.append(((t0-m0)/3600,(t1-t0)/60))
            if d==SHOW:
                g=[cross(q,max(.02,min(.98,i/20))*km) for i in range(21)]
                if sum(x is not None for x in g)>=15 and any(x and 6.5*3600<=x-m0<=10.5*3600 for x in g): mor.append([None if x is None else round(x-m0) for x in g])
        a=b=0
        for k,p in enumerate(P):
            p=sorted(x for x in p if 6*3600<=x[0]<22*3600); g=[y[0]-x[0] for x,y in zip(p,p[1:]) if x[1]!=y[1]]
            c[k][0]+=sum(x<=120 for x in g); c[k][1]+=len(g)
            if 0<k<10: a+=sum(x<=120 for x in g); b+=len(g)
            if k==5: gaps+=g
        if b>=70: byday.append(100*a/b); per.append(b/9)
    if not byday or not gaps: return
    o=INFO[l]; s=ST.get(str(l)) or []
    L=(s and s[-1][2]) or km
    near=[min(((abs((q[2] or 0)-f*L),q[0]) for q in s),default=(0,''))[1] for f in FR]
    five=[m for h,m in trip if 16.5<=h<18]; eve=[m for h,m in trip if h>=20.5]
    mor.sort(key=lambda t:next(x for x in t if x is not None))
    a,b=o[5].split('<->')
    return dict(ref=l,num=o[3],op=o[4],mkt=o[6],dir=o[7],a=s[0][0] if s else a,b=s[-1][0] if s else b,ca=s[0][1] if s else a.split('-')[-1],cb=s[-1][1] if s else __import__('re').sub(r'-[0-9]+[^-]*$','',b).split('-')[-1],
        km=round(km/1000,1),gap=round(st.median(gaps)/60,1),days=len(byday),buses=round(sum(per)),pct=[round(100*x/max(1,y),1) for x,y in c],
        avg=round(100*sum(x for x,_ in c[1:10])/sum(y for _,y in c[1:10]),1),byday=[round(x,1) for x in byday],
        five=round(st.median(five)) if len(five)>=15 else None,eve=round(st.median(eve)) if len(eve)>=15 else None,nfive=len(five),neve=len(eve),stops=near,mor=mor)
if __name__=='__main__':
    refs=sorted({int(f.split('/')[-1].split('_')[0]) for f in glob.glob(RAW+'/*.gz')}&set(INFO))
    with Pool(3) as p: R=[r for r in p.map(one,refs) if r]
    R.sort(key=lambda r:-r['avg']); json.dump(R,open('data.json','w'),ensure_ascii=False,separators=(',',':'))
    for r in R:
        sd=st.stdev(r['byday']) if r['days']>2 else 0
        print(r['num'],r['op'],r['ref'],'every',r['gap'],'days',r['days'],'buses',r['buses'],'avg',r['avg'],'sd',round(sd,1),'pct',r['pct'][0],r['pct'][8],'5PM',r['five'],r['nfive'],'eve',r['eve'],r['neve'],r['byday'])
