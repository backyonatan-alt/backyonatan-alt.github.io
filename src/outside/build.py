# Builds the "who's out" story in two languages from one template.
#   page.html     layout and code, {{key}} tokens, no text of its own
#   strings.json  every text in Hebrew and English (the page reads the same object as L_)
#   engine.js     the model (who is where, every 5 minutes), pasted in at /*ENGINE*/
#   data.json     made by prep.py
# python3 src/outside/build.py        -> draft.html (Hebrew) and draft-en.html (English), local previews, no analytics
# python3 src/outside/build.py site   -> outside/index.html (Hebrew) and outside/en/index.html. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '..'); from i18n import head
SITE = len(sys.argv) > 1 and sys.argv[1] in ('site', 'preview')
PREVIEW = len(sys.argv) > 2 and sys.argv[1] == 'preview'  # build.py preview <dir>: the site pages as a reader sees them, no analytics, for a private review link
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('data.json', encoding='utf8').read(); json.loads(data)
atus = json.load(open('data/atus_hourly_2022_2024.json', encoding='utf8')); atus = {k: {'away': atus[k]['away']} for k in ('young20_34_nokids', 'parents_young_kid')}
for k, v in (('/*DATA*/', data), ('/*ENGINE*/', open('engine.js', encoding='utf8').read()), ('/*ATUS*/', json.dumps(atus, separators=(',', ':')))):
    assert tpl.count(k) == 1, k; tpl = tpl.replace(k, v, 1)
U = 'https://yonatanback.com/outside/'
DESC = {
 'en': 'A playable map of Tel Aviv: who is out of home at every hour of a weekday, Friday and Saturday, by age. Real neighborhoods and places, modelled days.',
 'he': 'מפה של תל אביב שאפשר לנגן: מי מחוץ לבית בכל שעה ביום חול, בשישי ובשבת, לפי גיל. שכונות ומקומות אמיתיים, ימים לפי מודל.',
}
def render(lang):
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s)
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English')
    if SITE: s.update(home='../../' if lang == 'en' else '../he/', other_href='../' if lang == 'en' else 'en/')
    else: s.update(home='/' if lang == 'en' else '/he/', other_href='draft.html' if lang == 'en' else 'draft-en.html')
    page = tpl
    assert page.count('/*STR*/') == 1; page = page.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    hn = json.load(open('names_en.json', encoding='utf8')) if lang == 'en' else {}
    assert page.count('/*HN*/') == 1; page = page.replace('/*HN*/', json.dumps(hn, ensure_ascii=False), 1)
    missing = set(re.findall(r'\{\{(\w+)\}\}', page)) - set(s); assert not missing, missing
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: str(s[m.group(1)]), page)
    if SITE:
        url = U if lang == 'he' else U + 'en/'
        meta = head(s['title'], DESC[lang], url, U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'),
                    'he_IL' if lang == 'he' else 'en_US', '#0d1013')
        anchor = f'<title>{s["title"]}</title>\n'; assert anchor in page; page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto" style="opacity:.6">{s["draft"]} · </span>'; assert a in page; page = page.replace(a, '')
        if PREVIEW: page = preview(page, lang)
    return page
def preview(page, lang):
    # strip analytics, inline the More stories block with the real stories list, point links at the live site
    page = re.sub(r'<!-- Google Analytics -->.*?</script>\n<script>.*?</script>\n', '', page, flags=re.S)
    st = json.load(open('../../stories.json', encoding='utf8'))
    for x in st['stories']:
        for k in ('href', 'img'):
            x[k] = {l: ('https://yonatanback.com' + v if v.startswith('/') else v) for l, v in x[k].items()}
    js = re.sub(r'^/\*.*?\*/\s*', '', open('../more/more.js', encoding='utf8').read(), flags=re.S)  # its header comment holds a </script> tag
    for a, c in (("fetch('/stories.json').then(function(r){return r.json()})", 'Promise.resolve(' + json.dumps(st, ensure_ascii=False) + ')'),
                 ("var here=location.pathname.split('/').filter(Boolean)[0]||'';", "var here='outside';"),
                 ("(HE?'/he/':'/')", "(HE?'https://yonatanback.com/he/':'https://yonatanback.com/')")):
        assert a in js, a; js = js.replace(a, c)
    assert page.count('<script src="/more.js" defer></script>') == 1 and page.count('</body>') == 1
    page = page.replace('<script src="/more.js" defer></script>', '').replace('</body>', '<script>' + js + '</script>\n</body>')
    page = page.replace('href="../../"', 'href="https://yonatanback.com/"').replace('href="../he/"', 'href="https://yonatanback.com/he/"')
    return page
OUT = {'he': sys.argv[2] + '/index.html', 'en': sys.argv[2] + '/en/index.html'} if PREVIEW else {'he': '../../outside/index.html', 'en': '../../outside/en/index.html'} if SITE else {'he': 'draft.html', 'en': 'draft-en.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    p = render(lang); open(path, 'w', encoding='utf8').write(p); print('wrote', path, len(p))
