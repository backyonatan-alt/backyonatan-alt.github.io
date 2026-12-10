"""Small map of the land bridge between Africa, Asia and Europe, for the "why here" part of the page.
python3 -I locator.py  -> locator.json: land outlines (Natural Earth 50m, from src/cousins/map.json) clipped to the region,
projected to a 1000-wide box, as SVG path data. The route line is drawn on the page from a few hand-typed points: it shows direction, not a traced road."""
import json, os, math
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
json.dump(dict(w=W, h=H, box=[LO0, LO1, LA0, LA1], k=K, s=S, land=paths), open(os.path.join(D, 'locator.json'), 'w'), separators=(',', ':'))
print('paths', len(paths), 'size', W, H, os.path.getsize(os.path.join(D, 'locator.json')) // 1024, 'KB')
