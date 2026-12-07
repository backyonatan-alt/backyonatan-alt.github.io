# python3 src/block/build.py        -> src/block/draft.html and draft-en.html (local previews with a draft badge)
# python3 src/block/build.py site   -> block/index.html (Hebrew) and block/en/index.html (English): GA tag, share tags, no badge
# One source for both: page.html holds {{key}} placeholders and S.key lookups, strings.json holds the text per language
# (S.map is the text inside the maps, read by engine.js).
import sys, os, re, json, html as E
here = os.path.dirname(os.path.abspath(__file__))
r = lambda f: open(os.path.join(here, f), encoding='utf-8').read()
STR = json.loads(r('strings.json'))
SITE = 'https://yonatanback.com/block/'
LANG = {
  'he': dict(dir='rtl', url=SITE, out='block/index.html', img=SITE + 'preview.png', locale='he_IL', back='../he/',
             alt_href='en/', alt_lang='en', alt_label='English',
             DESC='קינג ג\'ורג\' בתל אביב נהיה חד-סטרי, וחצי מרחוב שמשון הגיבור התהפך. סימולציה של בלוק תל אביבי אחד, לפני ואחרי.'),
  'en': dict(dir='ltr', url=SITE + 'en/', out='block/en/index.html', img=SITE + 'card.png', locale='en_US', back='../../',
             alt_href='../', alt_lang='he', alt_label='עברית',
             DESC='King George Street in Tel Aviv went one-way, and half of Shimshon HaGibor Street was flipped. A simulation of one Tel Aviv block, before and after.'),
}

def page(lang, site):
    L, S = LANG[lang], STR[lang]
    core = re.sub(r"if\(typeof module.*\n", "", r('core.js'))
    p = r('page.html').replace('/*CORE*/', core + r('basemap.js')).replace('/*ENGINE*/', r('engine.js'))
    p = p.replace('/*STR*/null', json.dumps(S, ensure_ascii=False))
    for k, v in S.items():
        if isinstance(v, str):
            p = p.replace('{{' + k + '}}', v)
    p = p.replace('{{lang}}', lang).replace('{{dir}}', L['dir'])
    for k in ('alt_href', 'alt_lang', 'alt_label'):
        p = p.replace('{{' + k + '}}', L[k])
    assert '{{' not in p and '/*STR*/' not in p, [l for l in p.split('\n') if '{{' in l][:3]
    if not site:
        return p.replace('<!--HEAD-->', '').replace('<!--DRAFT-->', '<div class="draft">%s</div>' % S['draft'])
    q = lambda x: E.escape(x, quote=False).replace('"', '&quot;')
    T, D = q(S['title']), q(L['DESC'])
    head = f'''<meta name="description" content="{D}">
<link rel="canonical" href="{L['url']}">
<link rel="alternate" hreflang="he" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{D}">
<meta property="og:image" content="{L['img']}">
<meta property="og:url" content="{L['url']}">
<meta property="og:type" content="article">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
<!-- More stories block (src/more/more.js, copied to /more.js) -->
<script src="/more.js" defer></script>
<!-- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png at the site root) -->
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">'''
    a = '<a class="back" href="/">→ All stories</a>'
    assert p.count(a) == 1
    p = p.replace(a, f'<a class="back" href="{L["back"]}">&larr; All stories</a>')
    p = p.replace('<!--HEAD-->', head).replace('<!--DRAFT-->', '')
    assert 'prefers-color-scheme' not in p and '—' not in p
    return p

if __name__ == '__main__':
    site = len(sys.argv) > 1 and sys.argv[1] == 'site'
    for lang in ('he', 'en'):
        p = page(lang, site)
        out = os.path.join(here, '..', '..', LANG[lang]['out']) if site else os.path.join(here, 'draft.html' if lang == 'he' else 'draft-en.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(p)
        print('wrote', os.path.normpath(out), len(p) // 1024, 'KB')
