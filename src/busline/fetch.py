# Downloads bus positions per line direction and day from Hasadna's Open Bus Stride API (no key, a volunteer service: keep it at 3 at a time).
# python3 fetch.py <raw dir> <part> <parts>     e.g. fetch.py raw 0 10. Lines come from lines.json. Files already there are skipped.
# 60 trips a day or more: ten weekdays, two of each. Fewer: four weekdays, enough for "almost never".
# One file per line direction and day: [ride id, vehicle, scheduled start, report time, metres from the start of the route, lat, lon, speed].
# Ask by scheduled start time: asking by report time is much slower. More than 15,000 rows in one call is refused.
import json,gzip,os,time,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
A='https://open-bus-stride-api.hasadna.org.il/siri_vehicle_locations/list?'
TEN=['2026-11-22','2026-11-23','2026-11-24','2026-11-25','2026-11-26','2026-12-13','2026-12-14','2026-12-15','2026-12-16','2026-12-17']
FOUR=['2026-11-24','2026-11-26','2026-12-13','2026-12-15']
RAW,PART,PARTS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lines.json')))[PART::PARTS]
bad=[]
def one(a):
    l,d=a; f=f'{RAW}/{l}_{d}.json.gz'
    if os.path.exists(f): return
    # winter time only (+02:00)
    k=dict(siri_routes__line_ref=l,siri_rides__scheduled_start_time_from=d+'T04:30:00+02:00',siri_rides__scheduled_start_time_to=d+'T22:00:00+02:00',limit=15000)
    for wait in (10,60,240,None):
        try:
            x=json.loads(urllib.request.urlopen(A+urllib.parse.urlencode(k),timeout=170).read())
            y=[[r['siri_ride__id'],r['siri_ride__vehicle_ref'],r['siri_ride__scheduled_start_time'],r['recorded_at_time'],r['distance_from_journey_start'],r['lat'],r['lon'],r['velocity']] for r in x]
            with gzip.open(f+'.t','wt') as h: json.dump(y,h)
            os.rename(f+'.t',f); print(l,d,len(y),'CUT OFF' if len(y)==15000 else '',flush=True); return
        except Exception as e:
            print(l,d,'ERR',str(e)[:60],flush=True)
            if wait: time.sleep(wait)
    bad.append(a)
os.makedirs(RAW,exist_ok=True)
J=[(r[2],d) for r in L for d in (TEN if r[0]>=60 else FOUR)]; print(len(J),'to fetch',flush=True)
with ThreadPoolExecutor(3) as T: list(T.map(one,J))
print('missing after four tries:',bad)
