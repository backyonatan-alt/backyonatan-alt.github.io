# Builds windsurf/index.html (Hebrew) and windsurf/en/index.html (English) from page.html + strings.json + data.json.
# Run: python3 src/windsurf/build.py
# Data pipeline: data/*.csv are the collected results (see SCHEMA.md), prep.py merges spellings, adds Hebrew names and writes data.json.
# All text is in strings.json (he and en). The English page shows athletes by the name in the result sources (r.a).
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..'))
from i18n import fill, head
import json
os.chdir(H)
STR = json.load(open('strings.json', encoding='utf8'))
src = open('page.html', encoding='utf8').read().replace('{{DATA}}', open('data.json', encoding='utf8').read())
U = "https://yonatanback.com/windsurf/"
LANG = {
  'he': dict(dir='rtl', url=U, out='../../windsurf/index.html', img=U + 'preview.png', locale='he_IL', back='../he/', alt=('en/', 'en', 'English'),
             T="הנבחרת הכי טובה שהייתה לנו? חצי ממנה.",
             D="האם נבחרת גלישת הרוח של ישראל טובה היום יותר מאי פעם? 1,224 תוצאות מ-1992 ועד היום, מגל פרידמן ועד תמר שטיינברג. התשובה: כן לנשים, לא לגברים, והסיבה מפתיעה."),
  'en': dict(dir='ltr', url=U + 'en/', out='../../windsurf/en/index.html', img=U + 'card.png', locale='en_US', back='../../', alt=('../', 'he', 'עברית'),
             T="The Best Team Ever? Half of It.",
             D="Is Israel's windsurfing team better today than ever? 1,224 results from 1992 to today, from Gal Fridman to Tamar Steinberg. The answer: yes for the women, no for the men, and the reason is surprising."),
}
for lang, L in LANG.items():
    page = fill(src, STR[lang], lang, L['dir'], *L['alt'])
    top = f'''<!doctype html>
<html lang="{lang}" dir="{L['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{L['T']}</title>
''' + head(L['T'], L['D'], L['url'], U, U + 'en/', L['img'], L['locale'], '#0f2230') + '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    body = page[page.index('<link rel="stylesheet"'):]
    j = body.index('</style>') + 8
    site = top + body[:j] + '\n</head>\n<body>\n' + body[j:].lstrip() + '\n</body>\n</html>\n'
    a = 'href="#top">&larr; All stories'
    assert site.count(a) == 2
    site = site.replace(a, 'href="%s">&larr; All stories' % L['back'])
    assert 'prefers-color-scheme' not in site and '—' not in site
    os.makedirs(os.path.dirname(L['out']), exist_ok=True)
    open(L['out'], 'w', encoding='utf8').write(site)
    print('wrote', os.path.normpath(L['out']), len(site))
