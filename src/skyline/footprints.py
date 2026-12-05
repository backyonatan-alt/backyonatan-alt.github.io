# python3 footprints.py -> footprints.json: {tower name: [[dx,dy],...]} convex outline in metres, from data/footprints_osm_*.txt.
# Outlines that are clearly not the tower itself (a small roof part, a wide podium) are left out; the page draws a plain box for those.
import csv, json, math, os
D = os.path.dirname(os.path.abspath(__file__))
FP = {}
for l in open(os.path.join(D, 'data/footprints_osm_2026-12-05.txt'), encoding='utf-8'):
    if l[0] == '#' or '=' not in l: continue
    k, v = l.strip().split('=')
    FP['w' + k] = [tuple(map(int, p.split(','))) for p in v.split()]
def hull(P):
    P = sorted(set(P))
    def half(ps):
        h = []
        for p in ps:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return half(P) + half(P[::-1])
out, skip = {}, []
for r in csv.DictReader(open(os.path.join(D, 'data/towers.csv'), encoding='utf-8')):
    p = FP.get(r['osm'])
    if not p: continue
    h = hull(p); cx = sum(q[0] for q in h)/len(h); cy = sum(q[1] for q in h)/len(h)
    h = [[round(q[0]-cx), round(q[1]-cy)] for q in h]; rad = max(math.hypot(*q) for q in h)
    if len(h) < 3 or rad < 11 or rad > 52: skip.append((r['name'], round(rad))); continue
    out[r['name']] = h
json.dump(out, open(os.path.join(D, 'footprints.json'), 'w'), separators=(',', ':'))
print(len(out), 'outlines; left out:', skip)
