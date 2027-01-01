# python3 build.py        -> draft.html and draft-en.html (self-contained previews, git-ignored)
# python3 build.py site   -> ../../settlements/index.html (Hebrew) and ../../settlements/en/index.html (English)
# One source for both: page.html holds {{key}} placeholders and S.key lookups, strings.json holds the text per language,
# names_en.json holds the English locality names (python3 names_en.py makes it from the CBS files).
import os, sys, json, html as H
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(D + '/' + f, encoding='utf-8').read()
STR = json.loads(rd('strings.json'))
NAMES = json.loads(rd('names_en.json'))
SITE = 'https://yonatanback.com/settlements/'
LANG = {
  'he': dict(dir='rtl', url=SITE, out='settlements/index.html', img=SITE + 'preview.png', locale='he_IL',
             alt_href='en/', alt_lang='en', alt_label='English', back='../he/', back_text='&larr; All stories',
             T='מתי קם היישוב שלכם?',
             DESC='1,119 יישובים, 153 שנים. איפה ומתי קמו היישובים היהודיים בארץ, מ-1870 ועד היום: מפה שאפשר לנגן ולחפש בה, שמונה תקופות, ואיך ההתיישבות ירדה דרומה. נתוני הלשכה המרכזית לסטטיסטיקה.'),
  'en': dict(dir='ltr', url=SITE + 'en/', out='settlements/en/index.html', img=SITE + 'card.png', locale='en_US',
             alt_href='../', alt_lang='he', alt_label='עברית', back='../../', back_text='&larr; All stories',
             T='When Was Your Town Founded?',
             DESC="1,119 localities, 153 years. Where and when Israel's Jewish localities were founded, 1870 to today: a map you can play and search, eight periods, and how settlement moved south. Data from Israel's Central Bureau of Statistics."),
}

def page(lang, site):
    L, S = LANG[lang], STR[lang]
    html = rd('page.html').replace('/*SUGGEST*/', rd('../suggest.js')).replace('/*MAP*/null', rd('map.json')).replace('/*DATA*/null', rd('data.json'))
    html = html.replace('/*STR*/null', json.dumps(S, ensure_ascii=False)).replace('/*NAMES*/null', json.dumps(NAMES, ensure_ascii=False) if lang == 'en' else 'null')
    for k, v in S.items():
        if isinstance(v, str):
            html = html.replace('{{' + k + '}}', v)
    html = html.replace('{{lang}}', lang).replace('{{dir}}', L['dir'])
    for k in ('alt_href', 'alt_lang', 'alt_label'):
        html = html.replace('{{' + k + '}}', L[k])
    assert '{{' not in html and '/*MAP*/' not in html and '/*STR*/' not in html, [l for l in html.split('\n') if '{{' in l][:3]
    if not site:
        return html
    T, DESC, U = L['T'], L['DESC'], L['url']
    meta = f'''<meta name="description" content="{H.escape(DESC)}">
<link rel="canonical" href="{U}">
<link rel="alternate" hreflang="he" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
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
<meta name="theme-color" content="#ffffff">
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
    def swap(a, b):
        nonlocal html
        assert html.count(a) == 1, a
        html = html.replace(a, b)
    swap(f'<title>{S["title"]}</title>\n', f'<title>{H.escape(T)}</title>\n' + meta)
    swap('<a class="back" href="/">→ All stories</a>', f'<a class="back" href="{L["back"]}">{L["back_text"]}</a>')
    swap(f'<div class="draft">{S["draft"]}</div>\n', '')
    assert 'prefers-color-scheme' not in html and '—' not in html
    return html

if __name__ == '__main__':
    site = len(sys.argv) > 1
    for lang in ('he', 'en'):
        html = page(lang, site)
        if site:
            out = os.path.join(D, '../..', LANG[lang]['out'])
            os.makedirs(os.path.dirname(out), exist_ok=True)
        else:
            out = os.path.join(D, 'draft.html' if lang == 'he' else 'draft-en.html')
        open(out, 'w', encoding='utf-8').write(html)
        print('wrote', os.path.relpath(out, D), len(html) // 1024, 'KB')
