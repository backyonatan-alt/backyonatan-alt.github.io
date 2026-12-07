# Builds dogfight/index.html (English) and dogfight/he/index.html (Hebrew) from one source.
# Run: python3 src/dogfight/build.py
# page.html and app.js hold {{key}} placeholders, strings.json holds the text for en and he.
# In app.js the text is escaped for single-quoted JS strings. Any text change goes into both languages.
import os, json, html
class H:
    escape = staticmethod(lambda s: html.escape(s, quote=False).replace('"', "&quot;"))
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(D, f), encoding='utf8').read()
STR = json.loads(rd('strings.json'))
SITE = 'https://yonatanback.com/dogfight/'
LANG = {
  'en': dict(dir='ltr', url=SITE, out='dogfight/index.html', img=SITE + 'preview.png', locale='en_US',
             back='../', alt_href='he/', alt_lang='he', alt_label='עברית',
             T='Dogfight Ground School',
             DESC="A beginner's ground school for anyone who has tried a flight simulator: why the jet you are chasing keeps getting away, corner speed, and six classic maneuvers in 3D."),
  'he': dict(dir='rtl', url=SITE + 'he/', out='dogfight/he/index.html', img=SITE + 'he/preview.png', locale='he_IL',
             back='../../he/', alt_href='../', alt_lang='en', alt_label='English',
             T='קרב אוויר למתחילים',
             DESC='קורס קרקע לכל מי שניסה סימולטור טיסה: למה המטוס שאתה רודף אחריו בורח, מהירות קורנר, ושישה תמרונים קלאסיים בתלת-ממד.'),
}
FONTS_EN = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,700;1,800&family=Barlow:wght@400;600&family=IBM+Plex+Mono:wght@500;600&display=swap">'
FONTS_HE = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@700;800&family=Heebo:wght@400;600;700&family=IBM+Plex+Mono:wght@500;600&display=swap">'
# Hebrew only: fonts, mirrored layout. Charts, sliders and the 3D stay left to right.
RTL_CSS = '''
/* Hebrew: mirrored layout. SVG charts and sliders keep left-to-right geometry. */
:root{--display:"Rubik",Arial,sans-serif;--body:"Heebo",Arial,sans-serif;--mono:"IBM Plex Mono","Heebo",ui-monospace,monospace}
h1,h2,h3{font-style:normal;line-height:1.05;letter-spacing:0}
em{font-style:normal;font-weight:700}
.eyebrow,.back,.hero nav a,.cap,.tag,.read span,.flag,.ctl button,.seg button,.lab,.brief .meta,th,.end a{letter-spacing:0}
ul,ol{padding-left:0;padding-right:22px}
.steps,.drills{padding-right:0}
.hero-stage::after{background:linear-gradient(270deg,var(--scrim) 0%,var(--scrim) 22%,transparent 58%)}
.hero .cap{right:auto;left:16px;text-align:left}
.read{left:auto;right:12px}
.flag{right:auto;left:12px}
.brief{border-left:1px solid var(--line);border-right:6px solid var(--accent)}
.verdict{border-left:0;border-right:4px solid var(--muted);padding:6px 12px 6px 0}
th,td{text-align:right}
svg{direction:ltr}
input[type=range]{direction:ltr}
.ctl span{direction:ltr;unicode-bidi:isolate}
'''

def js(v):
    return v.replace('\\', '\\\\').replace("'", "\\'")

def fill(doc, S, esc):
    for k, v in S.items():
        doc = doc.replace('{{' + k + '}}', esc(v))
    return doc

def build(lang):
    L, S = LANG[lang], STR[lang]
    app = fill(rd('app.js'), S, js)
    page = fill(rd('page.html'), S, lambda v: v)
    for k in ('back', 'alt_href', 'alt_lang', 'alt_label'):
        page = page.replace('{{' + k + '}}', L[k])
    page = page.replace('{{APP}}', app)
    assert '{{' not in page and '—' not in page, [l for l in page.split('\n') if '{{' in l][:3]
    if lang == 'he':
        assert page.count(FONTS_EN) == 1
        page = page.replace(FONTS_EN, FONTS_HE).replace('</style>', RTL_CSS + '</style>', 1)
    T, DESC, U = L['T'], L['DESC'], L['url']
    head = f'''<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang == 'he' else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(T)}</title>
<meta name="description" content="{H.escape(DESC)}">
<link rel="canonical" href="{U}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="he" href="{SITE}he/">
<meta property="og:type" content="article">
<meta property="og:url" content="{U}">
<meta property="og:title" content="{H.escape(T)}">
<meta property="og:description" content="{H.escape(DESC)}">
<meta property="og:image" content="{L['img']}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{H.escape(T)}">
<meta name="twitter:description" content="{H.escape(DESC)}">
<meta name="twitter:image" content="{L['img']}">
<meta name="theme-color" content="#174f9e">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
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
    body = page[page.index('<link rel="stylesheet"'):]
    j = body.index('</style>') + 8
    site = head + body[:j] + '\n</head>\n<body>\n' + body[j:].lstrip() + '\n</body>\n</html>\n'
    assert 'prefers-color-scheme' not in site
    out = os.path.join(D, '../..', L['out'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8').write(site)
    print('wrote', L['out'], len(site))

for lang in ('en', 'he'):
    build(lang)
