# python3 src/ships/build.py        -> src/ships/draft.html and draft-en.html (local previews, git-ignored)
# python3 src/ships/build.py site   -> ships/index.html (Hebrew) and ships/en/index.html (English)
# One source for both: page.html holds {{key}} placeholders and S.key lookups, strings.json holds the text per language,
# data.json (python3 src/ships/prep.py) holds every ship in both languages, and the 3D code comes from ship3d.html.
import os, sys, json, shutil, html as H
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(D, f), encoding='utf-8').read()
STR = json.loads(rd('strings.json'))
DATA = json.loads(rd('data.json'))
MAP = rd('map.json'); json.loads(MAP)
SHIP = rd('ship3d.html').split('/*SHIP-START*/')[1].split('/*SHIP-END*/')[0]
SITE = 'https://yonatanback.com/ships/'
LANG = {
  'he': dict(dir='rtl', url=SITE, out='ships/index.html', img=SITE + 'preview.png', locale='he_IL', ph='',
             alt_href='en/', alt_lang='en', alt_label='English', back='../he/',
             DESC='ספינות הפיראטים מעץ שעמדו בגנים הציבוריים בישראל משנת 1988: איפה עמדו, מי בנה אותן, מה עלה בגורלן, ודגם תלת־ממדי שאפשר לעלות עליו.'),
  'en': dict(dir='ltr', url=SITE + 'en/', out='ships/en/index.html', img=SITE + 'card.png', locale='en_US', ph='../',
             alt_href='../', alt_lang='he', alt_label='עברית', back='../../',
             DESC="The wooden pirate ships that stood in Israel's public parks from 1988: where they stood, who built them, what became of them, and a 3D model you can climb aboard."),
}

def data(lang):
    """One language of data.json, in the same shape for both pages (the Hebrew one is data.json minus the 'en' parts)."""
    d = json.loads(json.dumps(DATA))
    for t in d['towns']:
        e = t.pop('en')
        if lang == 'en': t['name'] = e['name']
        for s in t['ships']:
            e = s.pop('en')
            if lang == 'en': s.update(e)
    for f in d['photos'].values():
        e = f.pop('en')
        if lang == 'en': f.update(e)
    return json.dumps(d, ensure_ascii=False, indent=1)

def page(lang, site):
    L, S = LANG[lang], STR[lang]
    p = rd('page.html')
    for k, v in (('/*DATA*/', data(lang)), ('/*MAP*/', MAP), ('/*SHIP*/', SHIP),
                 ('/*STR*/null', json.dumps(S, ensure_ascii=False)), ('/*SHIPTX*/null', json.dumps(S['ship'], ensure_ascii=False))):
        assert p.count(k) == 1, k
        p = p.replace(k, v)
    for k, v in S.items():
        if isinstance(v, str):
            p = p.replace('{{' + k + '}}', v)
    for k in ('dir', 'ph', 'alt_href', 'alt_lang', 'alt_label'):
        p = p.replace('{{' + k + '}}', L[k])
    p = p.replace('{{lang}}', lang)
    assert '{{' not in p, [l for l in p.split('\n') if '{{' in l][:3]
    def swap(a, b):
        nonlocal p
        assert p.count(a) == 1, a
        p = p.replace(a, b)
    swap('<a class="back" href="/">→ All stories</a>', f'<a class="back" href="{L["back"]}">&larr; All stories</a>')
    swap('<footer><a href="/">→ All stories</a></footer>', f'<footer><a href="{L["back"]}">&larr; All stories</a></footer>')
    if site:
        T, DESC, U = H.escape(S['title']), H.escape(L['DESC']), L['url']
        meta = f'''<meta name="description" content="{DESC}">
<link rel="canonical" href="{U}">
<link rel="alternate" hreflang="he" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<meta property="og:type" content="article">
<meta property="og:url" content="{U}">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="{L['img']}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{T}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="{L['img']}">
<meta name="theme-color" content="#f1e8d4">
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
        swap(f'<title>{S["title"]}</title>\n', f'<title>{S["title"]}</title>\n' + meta)
    assert 'prefers-color-scheme' not in p and '—' not in p and 'שדה' not in p
    return p

if __name__ == '__main__':
    site = len(sys.argv) > 1
    for lang in ('he', 'en'):
        p = page(lang, site)
        if site:
            out = os.path.join(D, '../..', LANG[lang]['out'])
            os.makedirs(os.path.dirname(out), exist_ok=True)
        else:
            out = os.path.join(D, 'draft.html' if lang == 'he' else 'draft-en.html')
            p = p.replace('src="../photos/', 'src="photos/').replace("'../photos/'", "'photos/'")
        open(out, 'w', encoding='utf-8').write(p)
        print('wrote', os.path.relpath(out, D), len(p) // 1024, 'KB')
    if site:
        os.makedirs(os.path.join(D, '../../ships/photos'), exist_ok=True)
        for k in DATA['photos']:
            shutil.copy(os.path.join(D, f'photos/{k}.jpg'), os.path.join(D, f'../../ships/photos/{k}.jpg'))
