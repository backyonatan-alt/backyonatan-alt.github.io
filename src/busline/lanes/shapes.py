import csv,io,zipfile,json,collections,time
z=zipfile.ZipFile('/tmp/w/gtfs/g.zip');R=lambda f:csv.DictReader(io.TextIOWrapper(z.open(f),'utf-8-sig'))
refs={x[2] for x in json.load(open('/home/user/backyonatan-alt.github.io/src/busline/lines.json'))}
c=collections.defaultdict(collections.Counter)
for t in R('trips.txt'):
    r=int(t['route_id'])
    if r in refs and t['shape_id']: c[r][t['shape_id']]+=1
best={r:v.most_common(1)[0] for r,v in c.items()};multi=sum(len(v)>1 for v in c.values())
want=collections.defaultdict(list)
for r,(s,_) in best.items(): want[s].append(r)
S=collections.defaultdict(list)
f=io.TextIOWrapper(z.open('shapes.txt'),'utf-8-sig');next(f)
for l in f:
    a=l.rstrip().split(',')
    if a[0] in want: S[a[0]].append((int(a[3]),float(a[1]),float(a[2])))
o={r:[(y,x) for _,y,x in sorted(S[s])] for s,rs in want.items() for r in rs}
json.dump(o,open('/tmp/w/bl/shapes.json','w'));print(len(refs),len(o),multi)
