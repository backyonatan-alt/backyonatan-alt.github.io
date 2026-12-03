# Builds flyers/index.html (English) and flyers/he/index.html (Hebrew) from page.html + strings.json + map.json + data.json + cost.json.
# Run: python3 src/flyers/build.py
# Data pipeline: schedules from https://github.com/sportsdataverse/sportsdataverse-data/releases/tag/espn_nba_schedules
#   python3 travel.py nba_schedule_2025.csv  -> per-team routes and stats (writes *_travel.json)
#   pool.py pools four seasons and fits the logistic model; data.json/cost.json were written from those outputs.
# All text is in strings.json (en and he). Team and city names stay in English on both pages.
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..'))
from i18n import fill, head
os.chdir(H)
STR = json.load(open('strings.json', encoding='utf8'))
src = open('page.html', encoding='utf8').read()
src = src.replace('{{MAP}}', open('map.json').read()).replace('{{DATA}}', open('data.json').read()).replace('{{COST}}', open('cost.json').read())
U = "https://yonatanback.com/flyers/"
LANG = {
  'en': dict(dir='ltr', url=U, out='../../flyers/index.html', img=U + 'preview.png', locale='en_US', back='../', alt=('he/', 'he', 'עברית'),
             T="Frequent Flyers", D="An NBA team flies 45,000 miles a season. Watch all 30 teams do it on one animated map, then see what the miles actually cost. Four seasons, 4,920 road games."),
  'he': dict(dir='rtl', url=U + 'he/', out='../../flyers/he/index.html', img=U + 'he/preview.png', locale='he_IL', back='../../he/', alt=('../', 'en', 'English'),
             T="נוסעים מתמידים", D="קבוצת NBA טסה 45,000 מייל בעונה. צפו בכל 30 הקבוצות עושות את זה על מפה מונפשת אחת, ואז תראו כמה המיילים באמת עולים. ארבע עונות, 4,920 משחקי חוץ."),
}
for lang, L in LANG.items():
    page = fill(src, STR[lang], lang, L['dir'], *L['alt'])
    top = f'''<!doctype html>
<html lang="{lang}" dir="{L['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{L['T']}</title>
''' + head(L['T'], L['D'], L['url'], U + 'he/', U, L['img'], L['locale'], '#0b1526') + '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    body = page[page.index('<link rel="stylesheet"'):]
    j = body.index('</style>') + 8
    site = top + body[:j] + '\n</head>\n<body>\n' + body[j:].lstrip() + '\n</body>\n</html>\n'
    a = 'href="#top">&larr; All stories'
    assert site.count(a) == 2
    site = site.replace(a, 'href="%s">&larr; All stories' % L['back'])
    assert '—' not in site
    os.makedirs(os.path.dirname(L['out']), exist_ok=True)
    open(L['out'], 'w', encoding='utf8').write(site)
    print('wrote', os.path.normpath(L['out']), len(site))
