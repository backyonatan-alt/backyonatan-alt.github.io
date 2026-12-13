"""Roman roads for the passes map, from the Itiner-e extract in data/roads_part*.txt.
Source: Itiner-e static version 2024, zenodo.org/records/17122148, CC BY 4.0. Extract made 8 Dec 2026 in a browser
(EPSG:3395 to lon/lat, box 34.2-35.95 E, 31.25-33.4 N, thinned to about 600 m, units 0.001 degree, delta coded).
python3 -I roads.py <out dir>  -> roads.json: [[kind M|S, certainty c|j|h, name, [lon,lat,...]], ...]"""
import sys, json, glob, os, re
here = os.path.dirname(os.path.abspath(__file__)); out = []
for f in sorted(glob.glob(here + '/data/roads_part*.txt')):
    for r in open(f, encoding='utf-8'):
        r = r.rstrip('\n')
        if not r: continue
        t, name, nums, h = r.split('|'); hh = 0
        for v in re.split('[ ;]', nums): hh = (hh * 31 + int(v) + 100000) % 999983
        assert hh == int(h), (f, name)
        for seg in nums.split(';'):
            v = list(map(int, seg.split())); x, y = v[0], v[1]; ll = [x / 1000, y / 1000]
            for i in range(2, len(v), 2):
                x += v[i]; y += v[i + 1]; ll += [x / 1000, y / 1000]
            out.append([t[0], t[1], name, ll])
json.dump(out, open(sys.argv[1] + '/roads.json', 'w'), separators=(',', ':'))
print(len(out), 'road pieces')
