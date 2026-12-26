# Builds the LA 2028 forecast article in two languages from one template.
#   page.html     layout and charts, {{key}} tokens, /*STR*/ and /*DATA*/
#   strings.json  every text in Hebrew and English (read in the page as L_)
#   data.json     made by prep.py from src/medals/israel
# python3 src/la2028/build.py        -> draft.html (Hebrew) and draft-en.html (English), local previews, no analytics
# python3 src/la2028/build.py site   -> la2028/index.html (Hebrew) and la2028/en/index.html. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '..'); from i18n import head
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('data.json', encoding='utf8').read(); json.loads(data)
assert tpl.count('/*DATA*/') == 1; tpl = tpl.replace('/*DATA*/', data, 1)
U = 'https://yonatanback.com/la2028/'
DESC = {
 'en': 'What the World Championships say about Israel at the LA 2028 Olympics: odds for every Israeli world medalist since Paris, from 461 athletes worldwide who were at the same point.',
 'he': 'מה אליפויות העולם אומרות על ישראל באולימפיאדת לוס אנג׳לס: הסיכוי של כל ישראלי שזכה במדליה בעולם מאז פריז, מתוך 461 ספורטאים מכל העולם שהיו באותה נקודה.',
}
def render(lang):
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s, lang=lang)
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
                    'he_IL' if lang == 'he' else 'en_US', '#ffffff')
        anchor = f'<title>{s["title"]}</title>\n'; assert anchor in page; page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto">{s["draft"]}</span>\n'; assert a in page; page = page.replace(a, '')
    return page
OUT = {'he': '../../la2028/index.html', 'en': '../../la2028/en/index.html'} if SITE else {'he': 'draft.html', 'en': 'draft-en.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    p = render(lang); open(path, 'w', encoding='utf8').write(p); print('wrote', path, len(p))
