"""Write local drafts: draft.html (old English proto) and draft2.html (Hebrew, page2.html + engine.js)."""
import os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: open(os.path.join(H, n), encoding='utf-8').read()
data = rd('data.json')
open(os.path.join(H, 'draft.html'), 'w', encoding='utf-8').write(rd('proto.html').replace('__DATA__', data))
open(os.path.join(H, 'draft2.html'), 'w', encoding='utf-8').write(rd('page2.html').replace('__ENGINE__', rd('engine.js')).replace('__DATA__', data))
print('draft.html, draft2.html written')
