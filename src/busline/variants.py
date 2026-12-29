# Share of a line direction's trips that run on the variant we counted (lines.json), from the Ministry of Transport timetable.
# python3 -I variants.py <israel-public-transportation.zip> <Tuesday, YYYYMMDD>   writes variants.json: only the directions under 80%, in percent.
import zipfile,csv,io,json,collections,sys,os
H=os.path.dirname(os.path.abspath(__file__)); z=zipfile.ZipFile(sys.argv[1]); D=sys.argv[2]
R=lambda f:csv.DictReader(io.TextIOWrapper(z.open(f),'utf-8-sig'))
cal={c['service_id'] for c in R('calendar.txt') if c['tuesday']=='1' and c['start_date']<=D<=c['end_date']}
n=collections.Counter(t['route_id'] for t in R('trips.txt') if t['service_id'] in cal)
V=collections.defaultdict(dict)
for r in R('routes.txt'):
    p=r['route_desc'].split('-')
    if len(p)>2 and n[r['route_id']]: V[p[0],p[1]][p[2]]=n[r['route_id']]
o={}
for x in json.load(open(H+'/lines.json')):
    v=V.get((x[6],x[7]),{})
    if x[8] in v and v[x[8]]/sum(v.values())<.8: o[x[2]]=round(100*v[x[8]]/sum(v.values()))
json.dump(o,open(H+'/variants.json','w'),separators=(',',':')); print(len(o),'directions under 80%')
