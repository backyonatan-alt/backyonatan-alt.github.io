# First sanity check of the raw forecast files: rain totals per model and lead, model agreement.
# Run: python3 src/forecast/check.py <raw_dir>. Compares models to each other only, not to measured rain.
import json,sys,collections
D=sys.argv[1]
C=['tel_aviv','jerusalem','beer_sheva'];M=['ecmwf_ifs025','ecmwf_aifs025_single','gfs_seamless','icon_seamless']
def daily(c,m,w):
    h=json.load(open('%s/%s_%s_%s.json'%(D,c,m,w)))['hourly']; t=h['time']; out={}
    for L in range(8):
        k='precipitation' if L==0 else 'precipitation_previous_day%d'%L
        v=h.get(k) or [None]*len(t); d=collections.defaultdict(list)
        for a,b in zip(t,v): d[a[:10]].append(b)
        out[L]={day:(sum(x) if all(y is not None for y in x) and len(x)==24 else None) for day,x in d.items() for x in [x]}
    return out
print('keys sample:',list(json.load(open('%s/tel_aviv_ecmwf_ifs025_2025-10.json'%D))['hourly'].keys())[:3], json.load(open('%s/tel_aviv_ecmwf_ifs025_2025-10.json'%D)).get('hourly_units',{}).get('precipitation'))
W='2025-10'
for c in C:
    print('\n==',c,'winter 2025-26 (Oct-Apr)')
    dd={m:daily(c,m,W) for m in M}
    for m in M:
        d=dd[m]; tot=[sum(v for v in d[L].values() if v is not None) for L in range(8)]
        n=[sum(v is not None for v in d[L].values()) for L in range(8)]
        wet=sum(1 for v in d[0].values() if v is not None and v>=1)
        print('%-22s total mm by lead 0..7: %s | full days: %s | wet days(lead0>=1mm): %d'%(m,' '.join('%5.0f'%x for x in tot),' '.join('%3d'%x for x in n),wet))
    # agreement between models at lead 0 on wet/dry
    days=sorted(dd[M[0]][0])
    allv=[d for d in days if all(dd[m][0].get(d) is not None for m in M)]
    agree=sum(1 for d in allv if len({dd[m][0][d]>=1 for m in M})==1)
    anywet=[d for d in allv if any(dd[m][0][d]>=1 for m in M)]
    allwet=[d for d in anywet if all(dd[m][0][d]>=1 for m in M)]
    print('days all 4 have lead0: %d | all agree wet/dry: %d | wet in any model: %d | wet in all four: %d'%(len(allv),agree,len(anywet),len(allwet)))
