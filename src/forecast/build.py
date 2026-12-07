# Builds the forecast article in two languages from one template.
#   page.html     the template: layout, charts and map code, with {{key}} tokens and no text of its own
#   strings.json  every text in Hebrew and English ('js' holds the texts the charts use)
#   data.json, grid.json, ../settlements/map.json  the data
# python3 src/forecast/build.py        -> draft.html (Hebrew) and draft-en.html (English): local previews, no analytics
# python3 src/forecast/build.py site   -> forecast/index.html (Hebrew, the original) and forecast/en/index.html (English),
#                                         per the Languages section of CLAUDE.md. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
for tag, f in (('/*DATA*/', 'data.json'), ('/*GRID*/', 'grid.json'), ('/*MAP*/', '../settlements/map.json')):
    t = open(f, encoding='utf8').read(); json.loads(t); assert tpl.count(tag) == 1; tpl = tpl.replace(tag, t, 1)
U = 'https://yonatanback.com/forecast/'
META = {
 'en': dict(url=U + 'en/', locale='en_US', img=U + 'card.png',
            desc='Almost every weather forecast rests on the same handful of global models. Four of them, one an AI, against the rain that fell in Israel in the winter of 2025-26: who knew about the storm a week ahead, on a map you can play.'),
 'he': dict(url=U, locale='he_IL', img=U + 'preview.png',
            desc='כמעט כל תחזית מזג אוויר נשענת על אותו קומץ מודלים עולמיים. ארבעה מהם, אחד מהם AI, מול הגשם שירד בישראל בחורף 2025-26: מי ידע על הסערה שבוע מראש, במפה שאפשר לנגן.'),
}
def render(lang):
    s = dict(STR[lang]); js = s.pop('js')
    other = 'he' if lang == 'en' else 'en'
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English')
    if SITE:
        s.update(home='../../' if lang == 'en' else '../he/', other_href='../' if lang == 'en' else 'en/')
    else:
        s.update(home='/' if lang == 'en' else '/he/', other_href='draft.html' if lang == 'en' else 'draft-en.html')
    page = tpl
    assert page.count('/*STR*/') == 1; page = page.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    missing = set(re.findall(r'\{\{(\w+)\}\}', page)) - set(s)
    assert not missing, missing
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)], page)
    if SITE:
        m = META[lang]; T = s['title']
        meta = f'''<meta name="description" content="{m['desc']}">
<link rel="canonical" href="{m['url']}">
<link rel="alternate" hreflang="he" href="{U}">
<link rel="alternate" hreflang="en" href="{U}en/">
<meta property="og:type" content="article">
<meta property="og:url" content="{m['url']}">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{m['desc']}">
<meta property="og:image" content="{m['img']}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{m['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{T}">
<meta name="twitter:description" content="{m['desc']}">
<meta name="twitter:image" content="{m['img']}">
<meta name="theme-color" content="#f6f3ec">
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
<!-- More stories block (src/more/more.js, copied to /more.js) -->
<script src="/more.js" defer></script>
<!-- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png at the site root) -->
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
'''
        anchor = f'<title>{T}</title>\n'; assert anchor in page
        page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto">{s["draft"]}</span>\n'; assert a in page; page = page.replace(a, '')
    return page
OUT = {'he': '../../forecast/index.html', 'en': '../../forecast/en/index.html'} if SITE else {'en': 'draft-en.html', 'he': 'draft.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    page = render(lang); open(path, 'w', encoding='utf8').write(page); print('wrote', path, len(page))
