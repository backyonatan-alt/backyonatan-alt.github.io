"""Write draft.html (local preview) from proto.html + data.json."""
import os
H = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(H, 'proto.html'), encoding='utf-8').read()
data = open(os.path.join(H, 'data.json'), encoding='utf-8').read()
open(os.path.join(H, 'draft.html'), 'w', encoding='utf-8').write(page.replace('__DATA__', data))
print('draft.html written')
