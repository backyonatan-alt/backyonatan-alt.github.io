"""Main streams for the passes 3D draft, from the streams story's computed network.
python3 -I streams.py <src/streams/data.json> <out dir>   -> streams.json: [[name, upstream km2, [lon,lat,...], English name], ...]
English names are the streams story's transliteration (streams_en.txt), not from a source."""
import sys, json
import os
d = json.load(open(sys.argv[1])); P = d['P']; out = []
EN = [l.rstrip('\n') for l in open(os.path.join(os.path.dirname(sys.argv[1]), 'streams_en.txt'), encoding='utf-8')]
assert len(EN) == len(d['names'])
for flat, area, dest, nxt, km, lake, k in d['segs']:
    if area < 60 or lake: continue
    x, y = flat[0], flat[1]; pts = [x, y]
    for i in range(2, len(flat), 2):
        x += flat[i]; y += flat[i + 1]; pts += [x, y]
    ll = []
    for i in range(0, len(pts), 2):
        ll += [round(P['lon0'] + pts[i] / 10 / (P['k'] * P['S']), 4), round(P['lat0'] - pts[i + 1] / 10 / P['S'], 4)]
    out.append([d['names'][k] if k >= 0 else '', area, ll, EN[k] if k >= 0 else ''])
json.dump(out, open(sys.argv[2] + '/streams.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), sorted({o[0] for o in out if 'ירקון' in o[0] or 'קישון' in o[0] or 'תנינים' in o[0]}))
