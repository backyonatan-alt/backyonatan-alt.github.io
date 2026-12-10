# Decodes data/streets_osm_2026-12-10.txt (OpenStreetMap primary, secondary and tertiary streets) into streets.json for the 2D map.
# python3 src/skyline/streets.py
import os, json
D = os.path.dirname(os.path.abspath(__file__))
out = {}
for line in open(os.path.join(D, 'data', 'streets_osm_2026-12-10.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    cls, body = line.strip().split(' ', 1)
    lines = []
    for seg in body.split(';'):
        x = y = 0; pts = []
        for i, p in enumerate(seg.split(' ')):
            a, b = map(int, p.split(','))
            x, y = (a, b) if i == 0 else (x + a, y + b)
            pts.append([x, y])
        lines.append(pts)
    out[cls] = lines
json.dump(out, open(os.path.join(D, 'streets.json'), 'w'), separators=(',', ':'))
print({k: len(v) for k, v in out.items()})
