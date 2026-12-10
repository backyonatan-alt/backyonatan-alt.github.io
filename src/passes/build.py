# Builds the passes article in two languages from one template (page.html + strings.json + tour.json + tour_he.json + data.json).
# python3 src/passes/build.py        -> draft.html (Hebrew) and draft-en.html (English): local previews next to assets/, no analytics
# python3 src/passes/build.py preview <dir> -> the same two pages plus the map files in one folder, to look at off the site
# python3 src/passes/build.py site   -> passes/index.html (Hebrew, the original), passes/en/index.html and passes/dem.png, tex.jpg. Needs Yonatan's go.
# The step texts live in tour.json (English) and tour_he.json (Hebrew); everything else is in strings.json.
import os, sys, json, re, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from i18n import fill, head
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'; PREVIEW = len(sys.argv) > 2 and sys.argv[1] == 'preview'
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
STR = json.loads(rd('strings.json')); HE = json.loads(rd('tour_he.json'))
U = 'https://yonatanback.com/passes/'
for lang in ('he', 'en'):
    S = STR[lang]; tour = json.loads(rd('tour.json'))['passes']
    if lang == 'he':
        for p in tour:
            h = HE[p['id']]; assert len(h['steps']) == len(p['steps']), p['id']
            p['name'], p['why'], p['site'] = h['name'], h['why'], h['site']
            for s, t in zip(p['steps'], h['steps']): s[:4] = t[:4]
    for p in tour: assert sum(s[7] for s in p['steps']) == 5, p['id']
    html = rd('page.html')
    for tag, v in (('/*TOUR*/null', json.dumps(tour, ensure_ascii=False, separators=(',', ':'))), ('/*DATA*/null', rd('data.json')), ('/*LOC*/null', rd('locator.json'))):
        assert html.count(tag) == 1, tag; html = html.replace(tag, v)
    html = html.replace('{{home}}', '/he/' if lang == 'he' else '/')
    if SITE:
        html = html.replace('{{assets}}', '/passes/')
        alt = ('en/', 'en', 'English') if lang == 'he' else ('../', 'he', 'עברית')
        meta = head(S['title'], S['desc'], U if lang == 'he' else U + 'en/', U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'), 'he_IL' if lang == 'he' else 'en_US', '#0b0d12')
        anchor = '<title>{{title}}</title>\n'; assert anchor in html; html = html.replace(anchor, anchor + meta, 1)
        out = os.path.join(ROOT, 'passes', 'index.html' if lang == 'he' else 'en/index.html')
    elif PREVIEW:        # a self-contained folder to look at off the site: index.html (Hebrew), en.html, dem.png, tex.jpg
        html = html.replace('{{assets}}', '').replace('href="/he/"', 'href="https://yonatanback.com/he/"').replace('href="/"', 'href="https://yonatanback.com/"')
        html = html.replace('<title>{{title}}</title>\n', '<title>{{title}}</title>\n<meta name="claude:search" content="Draft of a two-language data story with a 3D relief map of Israel. The reader picks one of eight historic passes, steps through moments when forts rose or fell there, and drags to turn the map. Dark map stage on top, light article below.">\n')
        alt = ('en.html', 'en', 'English') if lang == 'he' else ('index.html', 'he', 'עברית')
        out = os.path.join(sys.argv[2], 'index.html' if lang == 'he' else 'en.html')
    else:
        html = html.replace('{{assets}}', 'assets/')
        alt = ('draft-en.html', 'en', 'English') if lang == 'he' else ('draft.html', 'he', 'עברית')
        out = os.path.join(D, 'draft.html' if lang == 'he' else 'draft-en.html')
    html = fill(html, S, lang, 'rtl' if lang == 'he' else 'ltr', *alt)
    assert '—' not in html and 'prefers-color-scheme' not in html
    if lang == 'he':
        q = re.search(r'[א-ת]["\'][א-ת]', html); assert not q, html[q.start() - 30:q.end() + 30]
    if SITE: assert 'G-ZHETPL7EV5' in html and 'og:image' in html and 'All stories' in html
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    print('wrote', os.path.relpath(out, ROOT), len(html) // 1024, 'KB')
if SITE or PREVIEW:
    for f in ('dem.png', 'tex.jpg'): shutil.copy(os.path.join(D, 'assets', f), os.path.join(ROOT, 'passes', f) if SITE else os.path.join(sys.argv[2], f))
