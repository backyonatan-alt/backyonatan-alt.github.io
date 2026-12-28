# Downloads bus positions per line direction and day from Hasadna's Open Bus Stride API (no key, a volunteer service: keep it at 3 at a time).
# python3 fetch.py <raw dir> <dates, comma separated> <line_ref,line_ref,...>
# One file per line direction and day: [ride id, vehicle, scheduled start, report time, metres from the start of the route, lat, lon, speed].
# Ask by scheduled start time: asking by report time takes about 20 times longer. More than 15,000 rows in one call is refused.
import json,gzip,os,time,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
A='https://open-bus-stride-api.hasadna.org.il/siri_vehicle_locations/list?'
RAW,DATES,REFS=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(',')
def one(a):
    l,d=a; f=f'{RAW}/{l}_{d}.json.gz'
    if os.path.exists(f): return
    # winter time only (+02:00)
    k=dict(siri_routes__line_ref=l,siri_rides__scheduled_start_time_from=d+'T04:30:00+02:00',siri_rides__scheduled_start_time_to=d+'T22:00:00+02:00',limit=15000)
    for wait in (5,20,60,None):
        try:
            x=json.loads(urllib.request.urlopen(A+urllib.parse.urlencode(k),timeout=170).read())
            y=[[r['siri_ride__id'],r['siri_ride__vehicle_ref'],r['siri_ride__scheduled_start_time'],r['recorded_at_time'],r['distance_from_journey_start'],r['lat'],r['lon'],r['velocity']] for r in x]
            with gzip.open(f+'.t','wt') as h: json.dump(y,h)
            os.rename(f+'.t',f); print(l,d,len(y),flush=True); return
        except Exception as e:
            print(l,d,'ERR',str(e)[:60],flush=True)
            if wait: time.sleep(wait)
os.makedirs(RAW,exist_ok=True)
with ThreadPoolExecutor(3) as T: list(T.map(one,[(l,d) for d in DATES for l in REFS]))
