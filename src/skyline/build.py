# Builds the skyline article in two languages from one template (page.html + strings.json + the data files).
# python3 src/skyline/build.py        -> draft.html (Hebrew) and draft-en.html (English): local previews, no analytics
# python3 src/skyline/build.py site   -> skyline/index.html (Hebrew, the original) and skyline/en/index.html (English). Needs Yonatan's go.
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from i18n import fill, head
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
STR = json.loads(rd('strings.json'))
U = 'https://yonatanback.com/skyline/'
for lang in ('he', 'en'):
    S = STR[lang]
    html = rd('page.html')
    for tag, f in (('/*DATA*/null', 'data.json'), ('/*MAP*/null', 'map.json'), ('/*BASE*/null', 'basemap.json'), ('/*FP*/null', 'footprints.json'), ('/*ST*/null', 'streets.json')):
        assert html.count(tag) == 1, tag; html = html.replace(tag, rd(f))
    if SITE:
        html = html.replace('{{home}}', '/he/' if lang == 'he' else '/')
        alt = ('en/', 'en', 'English') if lang == 'he' else ('../', 'he', 'עברית')
        html = re.sub(r'<!--DRAFT-->.*?<!--/DRAFT-->\n', '', html)
        meta = head(S['title'], S['desc'], U if lang == 'he' else U + 'en/', U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'), 'he_IL' if lang == 'he' else 'en_US', '#eef1f4')
        anchor = '<title>{{title}}</title>\n'; assert anchor in html; html = html.replace(anchor, anchor + meta, 1)
        out = os.path.join(ROOT, 'skyline', 'index.html' if lang == 'he' else 'en/index.html')
    else:
        html = html.replace('{{home}}', '/he/' if lang == 'he' else '/')
        alt = ('draft-en.html', 'en', 'English') if lang == 'he' else ('draft.html', 'he', 'עברית')
        out = os.path.join(D, 'draft.html' if lang == 'he' else 'draft-en.html')
    html = fill(html, S, lang, 'rtl' if lang == 'he' else 'ltr', *alt)
    assert '—' not in html and 'prefers-color-scheme' not in html
    if SITE: assert 'G-ZHETPL7EV5' in html and 'og:image' in html and 'All stories' in html
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', os.path.relpath(out, ROOT), len(html) // 1024, 'KB')
