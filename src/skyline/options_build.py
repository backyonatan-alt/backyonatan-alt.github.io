# python3 options_build.py -> options.html: the three design directions, self-contained (data and map inlined).
import os
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
h = rd('options.src.html').replace('/*DATA*/null', rd('data.json')).replace('/*MAP*/null', rd('map.json'))
assert '—' not in h
open(os.path.join(D, 'options.html'), 'w', encoding='utf-8').write(h); print('wrote options.html', len(h) // 1024, 'KB')
h = rd('options3d.src.html').replace('/*DATA*/null', rd('data.json')).replace('/*MAP*/null', rd('map.json')).replace('/*BASE*/null', rd('basemap.json'))
assert '—' not in h
open(os.path.join(D, 'options3d.html'), 'w', encoding='utf-8').write(h); print('wrote options3d.html', len(h) // 1024, 'KB')
h = rd('white.src.html').replace('/*FP*/null', rd('footprints.json')).replace('/*DATA*/null', rd('data.json')).replace('/*MAP*/null', rd('map.json')).replace('/*BASE*/null', rd('basemap.json'))
assert '—' not in h
open(os.path.join(D, 'white.html'), 'w', encoding='utf-8').write(h); print('wrote white.html', len(h) // 1024, 'KB')
