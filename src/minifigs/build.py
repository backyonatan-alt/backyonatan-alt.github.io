# Builds the minifigure bin article in two languages from one template.
#   page.html     layout and charts, {{key}} tokens; the page reads all text as L_
#   strings.json  every text in Hebrew and English
#   data.json     made by prep.py from data/inventory.csv and data/prices.csv
#   photos        /minifigs/img/t (grid), /l (big), /sw (finished swaps); made from the HEIC originals by make_images.py
# python3 src/minifigs/build.py        -> draft.html (Hebrew) and draft-en.html, local previews
# python3 src/minifigs/build.py site   -> minifigs/index.html (Hebrew, the original) and minifigs/en/index.html. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '..'); from i18n import head
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('data.json', encoding='utf8').read(); json.loads(data)
assert tpl.count('/*DATA*/') == 1; tpl = tpl.replace('/*DATA*/', data, 1)
U = 'https://yonatanback.com/minifigs/'
DESC = {
 'en': 'Every LEGO minifigure in one bin, photographed one by one. Fewer than half were built from parts that belong together, most had lost their hair, and one bald Count Dooku is worth as much as ten ordinary figures or more.',
 'he': 'כל דמויות הלגו בארגז אחד, מצולמות אחת אחת. פחות מחצי היו בנויות מחלקים ששייכים זה לזה, לרובן נעלם השיער, ורוזן דוקו קירח אחד שווה כמו עשר דמויות רגילות ויותר.',
}
def render(lang):
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s)
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English')
    if SITE: s.update(home='../../' if lang == 'en' else '../he/', other_href='../' if lang == 'en' else 'en/', imgp='../img/' if lang == 'en' else 'img/')
    else: s.update(home='/' if lang == 'en' else '/he/', other_href='draft.html' if lang == 'en' else 'draft-en.html', imgp='../../minifigs/img/')
    page = tpl
    assert page.count('/*STR*/') == 1; page = page.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    missing = set(re.findall(r'\{\{(\w+)\}\}', page)) - set(k for k, v in s.items() if isinstance(v, str)); assert not missing, missing
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)], page)
    if SITE:
        url = U if lang == 'he' else U + 'en/'
        meta = head(s['title'], DESC[lang], url, U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'),
                    'he_IL' if lang == 'he' else 'en_US', '#f7f5f0')
        anchor = f'<title>{s["title"]}</title>\n'; assert anchor in page; page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto">{s["draft"]}</span>\n'; assert a in page; page = page.replace(a, '')
    return page
OUT = {'he': '../../minifigs/index.html', 'en': '../../minifigs/en/index.html'} if SITE else {'he': 'draft.html', 'en': 'draft-en.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    p = render(lang); open(path, 'w', encoding='utf8').write(p); print('wrote', path, len(p))
