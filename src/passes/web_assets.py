"""Web-size files for the page, from the work folder that relief.py, roads.py, streams.py and cities.py fill.
python3 -I web_assets.py <work dir>
Writes assets/dem.png (metres + 1000 as 16 bits in red and green, 8 arc-second grid, about 250 m), assets/tex.jpg (style f texture, 2048 px wide)
and data.json (grid size, roads, the road today, streams of 120 km2 and up, cities, region names)."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from dry import dry
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
W = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(os.path.join(W, f), encoding='utf-8'))
m = J('dem.json'); a = np.fromfile(os.path.join(W, 'dem.bin'), '<u2').reshape(m['h'], m['w'])
h, w = m['h'] // 2 * 2, m['w'] // 2 * 2
b = a[:h, :w].reshape(h // 2, 2, w // 2, 2).mean((1, 3)).round().astype('<u2')
rgb = np.zeros(b.shape + (3,), np.uint8); rgb[..., 0] = b >> 8; rgb[..., 1] = b & 255      # 16 bits in the red and green of a PNG, so any host serves it
Image.fromarray(rgb).save(os.path.join(D, 'assets', 'dem.png'), optimize=True)
im = Image.open(os.path.join(W, 'tex_f.png')).convert('RGB'); im = im.resize((2048, round(2048 * im.height / im.width)), Image.LANCZOS)
im.save(os.path.join(D, 'assets', 'tex.jpg'), quality=84, optimize=True, progressive=True)
# label tweaks Yonatan asked for (10 Dec): Yokneam without Illit, Afula, Haifa, Jerusalem, Zikhron Yaakov always shown when near
FIX = {'Yokneam Illit': dict(n='Yokneam', he='יקנעם'), 'Afula': dict(pin=True), 'Haifa': dict(pin=True), 'Jerusalem': dict(pin=True), 'Zikhron Yaakov': dict(pin=True)}
ST = [s for s in J('streams.json') if s[1] >= 120]   # third value 1 = dry wadi upstream of the Yarkon springs (dry.py)
r5 = lambda l: [round(x, 4) for x in l]
out = dict(dem=dict(w=w // 2, h=h // 2, la0=m['la0'], la1=m['la1'], lo0=m['lo0'], lo1=m['lo1']),
           roads=[[r[0], r[1], r[2], r5(r[3])] for r in J('roads.json')],
           today=[dict(name=q['name'], ll=r5(q['ll']), **{'pass': q['pass']}) for q in J('roads_today.json')],
           streams=[[s[1], r5(ll)] + ([1] if d else []) for s, pcs in zip(ST, dry(ST)) for ll, d in pcs],
           cities=[dict(c, he=c['he'].replace("'", '׳'), **FIX.get(c['n'], {})) for c in J('cities.json')], places=J('sites.json')['places'])
json.dump(out, open(os.path.join(D, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for f in ('assets/dem.png', 'assets/tex.jpg', 'data.json'): print(f, os.path.getsize(os.path.join(D, f)) // 1024, 'KB')
print('grid', b.shape)
