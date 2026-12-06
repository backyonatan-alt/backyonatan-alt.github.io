# Builds the rain article in two languages from one template.
#   page.html     layout and charts, {{key}} tokens, no text of its own
#   strings.json  every text in Hebrew and English (the page reads the same object as L_)
#   data.json     made by prep.py
# python3 src/rain/build.py        -> draft.html (Hebrew) and draft-en.html (English), local previews, no analytics
# python3 src/rain/build.py site   -> rain/index.html (Hebrew, the original) and rain/en/index.html. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '..'); from i18n import head
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('data.json', encoding='utf8').read(); json.loads(data)
assert tpl.count('/*DATA*/') == 1; tpl = tpl.replace('/*DATA*/', data, 1)
U = 'https://yonatanback.com/rain/'
DESC = {
 'en': 'Tel Aviv gets almost as much rain as London, in a third of the hours. This week it rained ten hours or more a day for five days in a row, a first since 1973. Every hour of rain, counted.',
 'he': 'בתל אביב יורד כמעט אותו גשם כמו בלונדון, בשליש מהשעות. השבוע ירד גשם עשר שעות ויותר ביום חמישה ימים ברצף, לראשונה מאז 1973. כל שעה של גשם, ספורה.',
}
def render(lang):
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s)
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English')
    if SITE: s.update(home='../../' if lang == 'en' else '../he/', other_href='../' if lang == 'en' else 'en/')
    else: s.update(home='/' if lang == 'en' else '/he/', other_href='draft.html' if lang == 'en' else 'draft-en.html')
    page = tpl
    assert page.count('/*STR*/') == 1; page = page.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    missing = set(re.findall(r'\{\{(\w+)\}\}', page)) - set(s); assert not missing, missing
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)], page)
    if SITE:
        url = U if lang == 'he' else U + 'en/'
        meta = head(s['title'], DESC[lang], url, U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'),
                    'he_IL' if lang == 'he' else 'en_US', '#f4f6f8')
        anchor = f'<title>{s["title"]}</title>\n'; assert anchor in page; page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto">{s["draft"]}</span>\n'; assert a in page; page = page.replace(a, '')
    return page
OUT = {'he': '../../rain/index.html', 'en': '../../rain/en/index.html'} if SITE else {'he': 'draft.html', 'en': 'draft-en.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    p = render(lang); open(path, 'w', encoding='utf8').write(p); print('wrote', path, len(p))
