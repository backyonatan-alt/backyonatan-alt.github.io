# Builds the forecast article from page.html + data.json.
# python3 src/forecast/build.py        -> src/forecast/draft.html (local preview, draft label, no analytics)
# python3 src/forecast/build.py site   -> forecast/index.html (analytics, share tags). Needs Yonatan's go first.
import os, sys, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
page = open('page.html', encoding='utf8').read()
data = open('data.json', encoding='utf8').read(); json.loads(data)
assert page.count('/*DATA*/') == 1
page = page.replace('/*DATA*/', data, 1)
for tag, f in (('/*GRID*/', 'grid.json'), ('/*MAP*/', '../settlements/map.json')):
    t = open(f, encoding='utf8').read(); json.loads(t); assert page.count(tag) == 1; page = page.replace(tag, t, 1)
if len(sys.argv) < 2 or sys.argv[1] != 'site':
    open('draft.html', 'w', encoding='utf8').write(page); print('wrote draft.html', len(page)); sys.exit()
T = "מי ידע שיירד גשם?"
D = "ארבעה מודלים של מזג אוויר מול הגשם שירד בישראל בחורף 2025-26. אחד מהם הוא AI. מי ידע על הסערה שבוע מראש, ולמה כולם מפספסים את ירושלים."
U = "https://yonatanback.com/forecast/"
meta = f'''<meta name="description" content="{D}">
<link rel="canonical" href="{U}">
<meta property="og:type" content="article">
<meta property="og:url" content="{U}">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{D}">
<meta property="og:image" content="{U}preview.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="he_IL">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{T}">
<meta name="twitter:description" content="{D}">
<meta name="twitter:image" content="{U}preview.png">
<meta name="theme-color" content="#f6f3ec">
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
'''
anchor = f'<title>{T}</title>\n'
assert anchor in page
page = page.replace(anchor, anchor + meta, 1)
page = page.replace('<span class="proto">טיוטה</span>\n', '')
page = page.replace('<a class="back" href="/">→ All stories</a>', '<a class="back" href="../">&larr; All stories</a>')
assert 'href="../">&larr; All stories' in page and 'class="proto">' not in page
os.makedirs('../../forecast', exist_ok=True)
open('../../forecast/index.html', 'w', encoding='utf8').write(page); print('wrote forecast/index.html', len(page))
