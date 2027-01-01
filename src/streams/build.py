# python3 src/streams/build.py        -> src/streams/draft.html and draft-en.html (local previews with a draft badge, data inlined)
# python3 src/streams/build.py site   -> streams/index.html (Hebrew) and streams/en/index.html (English): GA tag, share tags, no badge
# One source for both: page.html holds {{key}} placeholders and L_.key lookups, strings.json holds the text per language,
# names_en.json holds the English town and stream names (python3 -I names_en.py makes it).
import os, sys, json, html as E
h = os.path.dirname(os.path.abspath(__file__))
r = lambda p: open(os.path.join(h, p), encoding='utf-8').read()
STR = json.loads(r('strings.json'))
NAMES = r('names_en.json')
SITE = 'https://yonatanback.com/streams/'
LANG = {
  'he': dict(dir='rtl', url=SITE, out='streams/index.html', img=SITE + 'preview.png', locale='he_IL', back='../he/',
             alt_href='en/', alt_lang='en', alt_label='English', draft='טיוטה. לא פורסם.',
             TITLE='לאן הולך הגשם שלכם?',
             DESC='געו בכל נקודה במפה וראו לאן המים זורמים ממנה. כמעט חצי משטח הארץ לא מתנקז לים התיכון אלא פנימה, אל ים המלח.'),
  'en': dict(dir='ltr', url=SITE + 'en/', out='streams/en/index.html', img=SITE + 'card.png', locale='en_US', back='../../',
             alt_href='../', alt_lang='he', alt_label='עברית', draft='Draft. Not published.',
             TITLE='Where Does Your Rain Go?',
             DESC='Tap anywhere in Israel and see where the water runs from there. Almost half the land does not drain to the Mediterranean, but inland, to the Dead Sea.'),
}

def page(lang, site):
    L, S = LANG[lang], STR[lang]
    p = r('page.html').replace('/*SUGGEST*/', r('../suggest.js')).replace('/*DATA*/null', r('data.json')).replace('/*MAP*/null', r('../settlements/map.json'))
    p = p.replace('/*STR*/null', json.dumps(S, ensure_ascii=False)).replace('/*NAMES*/null', NAMES if lang == 'en' else 'null')
    for k, v in S.items():
        if isinstance(v, str):
            p = p.replace('{{' + k + '}}', v)
    p = p.replace('{{lang}}', lang).replace('{{dir}}', L['dir'])
    for k in ('alt_href', 'alt_lang', 'alt_label'):
        p = p.replace('{{' + k + '}}', L[k])
    assert '{{' not in p and '/*STR*/' not in p, [l for l in p.split('\n') if '{{' in l][:3]
    if not site:
        return p.replace('<!--HEAD-->', '').replace('<!--DRAFT-->', '<span class="proto">%s</span>' % L['draft'])
    T, D = E.escape(L['TITLE']), E.escape(L['DESC'])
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
    a = '<a class="all" href="/">← All stories</a>'
    assert p.count(a) == 1
    p = p.replace(a, f'<a class="all" href="{L["back"]}">← All stories</a>')
    p = p.replace('<!--HEAD-->', head).replace('<!--DRAFT-->', '')
    assert 'prefers-color-scheme' not in p and '—' not in p
    return p

if __name__ == '__main__':
    site = len(sys.argv) > 1 and sys.argv[1] == 'site'
    for lang in ('he', 'en'):
        p = page(lang, site)
        out = os.path.join(h, '..', '..', LANG[lang]['out']) if site else os.path.join(h, 'draft.html' if lang == 'he' else 'draft-en.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(p)
        print('wrote', os.path.normpath(out), len(p) // 1024, 'KB')
