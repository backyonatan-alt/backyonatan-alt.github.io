# python3 options_build.py -> options.html: the three design directions, self-contained (data and map inlined).
import os
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
h = rd('options.src.html').replace('/*DATA*/null', rd('data.json')).replace('/*MAP*/null', rd('map.json'))
assert '—' not in h
open(os.path.join(D, 'options.html'), 'w', encoding='utf-8').write(h); print('wrote options.html', len(h) // 1024, 'KB')
