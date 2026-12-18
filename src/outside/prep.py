"""Turn the raw Tel Aviv files in data/ into data.json for the page.
Coordinates become metres east/north of 34.70E, 32.00N (local flat projection)."""
import csv, json, math, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
KX = 111320 * math.cos(math.radians(32.08)) / 1e4   # metres per x unit (1e-4 deg)
KY = 110950 / 1e4

def pt(s):
    x, y = s.split(',')[:2]
    return [round(int(x) * KX), round(int(y) * KY)]

def lines(name):
    return [l.rstrip('\n') for l in open(os.path.join(D, name), encoding='utf-8') if l.strip() and not l.startswith('#')]

def area(r):
    return abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2

# neighborhoods (GIS) keyed by number
gis = {}
for l in lines('ta_neighborhoods_gis.txt'):
    num, name, ring = l.split('|')
    gis[int(num)] = {'name': name, 'ring': [pt(p) for p in ring.split()]}

# ages per yearbook row; a row can cover several GIS neighborhoods ("1-3", "10-11")
rows = list(csv.DictReader(open(os.path.join(D, 'ta_neighborhood_age_2023.csv'), encoding='utf-8')))
hoods = []
used = set()
for r in rows:
    if r['serial'] == '0':
        total = int(r['pop']); continue
    a = r['serial'].split('-')
    nums = list(range(int(a[0]), int(a[-1]) + 1))
    rings = [gis[n]['ring'] for n in nums if n in gis]
    used.update(nums)
    ar = [area(x) for x in rings]
    hoods.append({'id': r['serial'], 'name': r['name'], 'pop': int(r['pop']),
                  'age': [float(r[k]) for k in ['a0_14','a15_24','a25_34','a35_44','a45_64','a65_74','a75p']],
                  'rings': rings, 'w': [round(x/sum(ar), 3) for x in ar]})
other = [{'name': gis[n]['name'], 'ring': gis[n]['ring']} for n in gis if n not in used]

pts = {}
for l in lines('ta_schools_gans_gis.txt'):
    k, *items = l.split()
    pts[k] = items
schools = [pt(p) for p in pts['P']]
high = [pt(p) for p in pts['H']]
gans = []
for p in pts['G']:
    x, y, n, z = p.split(',')
    gans.append(pt(p) + [int(n), int(z)])

emp = []; night = []
for l in lines('ta_landuse_night_gis.txt'):
    k, *items = l.split()
    for it in items:
        v = [int(t) for t in it.split(',')]
        if k == 'E':
            x, y = v[0] * 25, v[1] * 25      # cell centre in 1e-4 deg units
            w = v[2] + v[3] + 0.5 * v[4]      # employment + commerce + half of mixed; hotels left out
            if w > 0:
                emp.append([round(x*KX), round(y*KY), round(w)])
        else:
            night.append([round(v[0]*KX), round(v[1]*KY), v[2]])

streets = []
for l in lines('ta_streets_gis.txt'):
    for path in l.split()[1:]:
        streets.append([pt(p) for p in path.split(';')])

# main streets from OpenStreetMap (primary, secondary, tertiary; same file as the skyline map), kept near the city
xs=[q[0] for h in hoods for r in h['rings'] for q in r]; ys=[q[1] for h in hoods for r in h['rings'] for q in r]
bx0,bx1,by0,by1=min(xs)-1500,max(xs)+1500,min(ys)-1500,max(ys)+1500
roads = {}
for l in lines('streets_osm_2026-12-10.txt'):
    cls, body = l.split(' ', 1)
    for seg in body.split(';'):
        x = y = 0; pts = []
        for i, q in enumerate(seg.split(' ')):
            a, b = map(int, q.split(','))
            x, y = (a, b) if i == 0 else (x + a, y + b)
            pts.append([round(x * KX), round(y * KY)])
        if any(bx0 < q[0] < bx1 and by0 < q[1] < by1 for q in pts):
            roads.setdefault(cls, []).append(pts)

# small streets, OpenStreetMap (units 1e-5 deg), kept only where they touch a city neighborhood or open area
CITY = [r for h in hoods for r in h['rings']] + [o['ring'] for o in other]
CB = [(min(p[0] for p in r), max(p[0] for p in r), min(p[1] for p in r), max(p[1] for p in r)) for r in CITY]
def in_ring(x, y, r):
    c = False; j = len(r) - 1
    for i in range(len(r)):
        xi, yi = r[i]; xj, yj = r[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def in_city(q):
    return any(b[0] <= q[0] <= b[1] and b[2] <= q[1] <= b[3] and in_ring(q[0], q[1], r) for r, b in zip(CITY, CB))

for l in lines('minor_streets_osm_2026-12-18.txt'):
    for seg in l.split(';'):
        x = y = 0; pts = []
        for i, q in enumerate(seg.split(' ')):
            a, b = map(int, q.split(','))
            x, y = (a, b) if i == 0 else (x + a, y + b)
            pts.append([round(x * KX / 10), round(y * KY / 10)])
        if any(in_city(q) for q in pts):
            roads.setdefault('r', []).append(pts)

# coastline from OpenStreetMap (data/coast_osm_2026-12-18.txt), north to south, metres like everything else
coast = []
for l in lines('coast_osm_2026-12-18.txt'):
    for q in l.split():
        x, y = q.split(','); coast.append([round(int(x) / 10 * KX), round(int(y) / 10 * KY)])

out = {'total_pop': total, 'hoods': hoods, 'other': other, 'schools': schools, 'high': high,
       'gans': gans, 'emp': emp, 'night': night, 'roads': roads, 'coast': coast,
       'facts': {'jobs_in_city': 466200, 'in_commuters': 279600, 'residents_working_in_city': 186700,
                 'out_commuters': 95300, 'year': 2025,
                 'source': 'Tel Aviv-Yafo in figures, July 2026 (CBS Labour Force Survey)'}}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(hoods), 'hoods,', len(other), 'unpopulated areas,', len(schools), 'primary,', len(high), 'secondary,',
      len(gans), 'gan sites,', len(emp), 'job cells,', len(night), 'night zones,', len(streets), 'streets')
print('gan classes', sum(g[2] for g in gans), 'with named tzaharon', sum(g[3] for g in gans))
