"""Small map of the land bridge between Africa, Asia and Europe, for the "why here" part of the page.
python3 -I locator.py <countries-50m.json>  -> locator.json: land outlines (Natural Earth 50m, from src/cousins/map.json) clipped to the region,
plus today's country borders (Natural Earth 50m via the world-atlas@2 npm package, countries-50m.json; Yonatan asked for them on 10 Dec),
projected to a 1000-wide box, as SVG path data. The route line is drawn on the page from a few hand-typed points: it shows direction, not a traced road."""
import json, os, math, sys
D = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(D, '..', 'cousins', 'map.json')))
LO0, LO1, LA0, LA1 = 22.0, 48.0, 24.0, 43.0
K = math.cos(math.radians(33.5)); W = 1000; S = W / ((LO1 - LO0) * K); H = round((LA1 - LA0) * S)
px = lambda lo: (lo - LO0) * K * S; py = lambda la: (LA1 - la) * S
paths = []
for r in m['land']:
    x = y = 0; pts = []
    for i in range(0, len(r), 2):
        x += r[i]; y += r[i + 1]; pts.append((x / m['p'], y / m['p']))
    if not any(LO0 - 6 < lo < LO1 + 6 and LA0 - 6 < la < LA1 + 6 for lo, la in pts): continue
    d = ''.join(('M' if i == 0 else 'L') + f'{px(lo):.1f} {py(la):.1f}' for i, (lo, la) in enumerate(pts)) + 'Z'
    paths.append(d)
# borders: topojson arcs shared by two countries (the line inside Cyprus is left out)
t = json.load(open(sys.argv[1])); sc, tr = t['transform']['scale'], t['transform']['translate']
arcs = []
for a in t['arcs']:
    x = y = 0; p = []
    for dx, dy in a: x += dx; y += dy; p.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    arcs.append(p)
use = {}
def walk(o, name):
    if isinstance(o, int): use.setdefault(o if o >= 0 else ~o, set()).add(name)
    else:
        for q in o: walk(q, name)
for g in t['objects']['countries']['geometries']: walk(g.get('arcs', []), g['properties']['name'])
bord = []
for k, names in use.items():
    if len(names) < 2 or names == {'Cyprus', 'N. Cyprus'}: continue
    p = arcs[k]
    if not any(LO0 - 1 < lo < LO1 + 1 and LA0 - 1 < la < LA1 + 1 for lo, la in p): continue
    bord.append(''.join(('M' if i == 0 else 'L') + f'{px(lo):.1f} {py(la):.1f}' for i, (lo, la) in enumerate(p)))
json.dump(dict(w=W, h=H, box=[LO0, LO1, LA0, LA1], k=K, s=S, land=paths, borders=bord), open(os.path.join(D, 'locator.json'), 'w'), separators=(',', ':'))
print('paths', len(paths), 'size', W, H, os.path.getsize(os.path.join(D, 'locator.json')) // 1024, 'KB')
