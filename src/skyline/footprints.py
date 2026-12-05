# python3 footprints.py -> footprints.json: {tower name: {"o": outline, "p": [[min_h, h, outline], ...]}} in metres,
# from data/footprints_osm_*.txt (building outline) and data/parts_osm_*.txt (OSM 3D parts, where mapped).
# Outlines that are clearly not the tower itself (a small roof part, a wide podium) are left out; the page draws a plain box for those.
import csv, json, math, os
D = os.path.dirname(os.path.abspath(__file__))
pts = lambda v: [list(map(int, p.split(','))) for p in v.split()]
FP, PT = {}, {}
for l in open(os.path.join(D, 'data/footprints_osm_2026-12-05.txt'), encoding='utf-8'):
    if l[0] != '#' and '=' in l: k, v = l.strip().split('='); FP['w' + k] = pts(v)
for l in open(os.path.join(D, 'data/parts_osm_2026-12-05.txt'), encoding='utf-8'):
    if l[0] != '#' and '=' in l:
        k, v = l.strip().split('='); i, a, b = k.split('|'); PT.setdefault('w' + i, []).append([int(a), int(b), pts(v)])
out, skip = {}, []
for r in csv.DictReader(open(os.path.join(D, 'data/towers.csv'), encoding='utf-8')):
    o, p = FP.get(r['osm']), PT.get(r['osm'])
    if not o: continue
    rad = max(math.hypot(*q) for q in o); e = {}
    if 11 <= rad <= 52: e['o'] = o
    if p: e['p'] = p
    if e: out[r['name']] = e
    else: skip.append((r['name'], round(rad)))
json.dump(out, open(os.path.join(D, 'footprints.json'), 'w'), separators=(',', ':'))
print(len(out), 'towers,', sum('p' in e for e in out.values()), 'with 3D parts; left out:', skip)
