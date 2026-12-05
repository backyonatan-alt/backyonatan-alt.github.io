# python3 build.py -> draft.html (Hebrew) and draft-en.html (English), self-contained previews, not part of the site.
# The site build (skyline/ and skyline/en/ with share tags and GA) comes when the page is approved.
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from i18n import fill
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
STR = json.loads(rd('strings.json'))
ALT = {'he': ('draft-en.html', 'en', 'English'), 'en': ('draft.html', 'he', 'עברית')}
for lang in ('he', 'en'):
    html = rd('page.html').replace('/*DATA*/null', rd('data.json')).replace('/*MAP*/null', rd('map.json')).replace('/*BASE*/null', rd('basemap.json')).replace('/*FP*/null', rd('footprints.json'))
    html = fill(html, STR[lang], lang, 'rtl' if lang == 'he' else 'ltr', *ALT[lang])
    assert '—' not in html and 'prefers-color-scheme' not in html
    out = os.path.join(D, 'draft.html' if lang == 'he' else 'draft-en.html')
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', os.path.basename(out), len(html) // 1024, 'KB')
