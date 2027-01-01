# Builds the נהוראי name story in two languages from one template.
#   page.html     layout and charts, {{key}} tokens, no text of its own
#   strings.json  every text in Hebrew and English (the page reads the same object as L_)
#   data.json     made by prep.py from the CBS table in data/
# python3 src/nehorai/build.py        -> draft.html (Hebrew) and draft-en.html (English), local previews, no analytics
# python3 src/nehorai/build.py site   -> nehorai/index.html (Hebrew, the original) and nehorai/en/index.html. Needs Yonatan's go.
import os, sys, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '..'); from i18n import head
sys.path.insert(0, 'shapes'); from names_en import NAMES
SITE = len(sys.argv) > 1 and sys.argv[1] == 'site'
OPTIONS = len(sys.argv) > 1 and sys.argv[1] == 'options'   # writes opt-a/b/c.html (+ -en) to compare looks
G = 'https://fonts.googleapis.com/css2?display=swap&family='
THEMES = {  # look -> Google fonts; THEME is the one the draft and the site use
 'o': G + 'Rubik:wght@700;800&family=Heebo:wght@400;500;700',
 'a': G + 'Suez+One&family=Heebo:wght@400;500;700',
 'b': G + 'Frank+Ruhl+Libre:wght@500;900&family=Assistant:wght@400;600;800',
 'c': G + 'Secular+One&family=Assistant:wght@400;600;800',
}
THEME = 'b'
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('data.json', encoding='utf8').read(); json.loads(data)
assert tpl.count('/*DATA*/') == 1; tpl = tpl.replace('/*DATA*/', data, 1)
U = 'https://yonatanback.com/nehorai/'
DESC = {
 'en': 'In 2010, almost one in 80 Jewish boys born in Israel was named Nehorai. Today it is about one in 210. Fifty fashionable names show the same cycle: about 16 years up, half gone 10 years later.',
 'he': 'ב-2010 כמעט אחד מכל 80 בנים יהודים שנולדו בישראל נקרא נהוראי. היום בערך אחד מכל 210. חמישים שמות אופנתיים עוברים את אותו מחזור: כ-16 שנה עולים, ואחרי 10 שנים נשאר חצי.',
}
def render(lang, theme=THEME, files=None):
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s)
    s.update(names_url='../names/' if (SITE and lang == 'en') else 'names/')
    s.update(jumps_url=('../../jumps/en/' if lang == 'en' else '../jumps/') if SITE else ('https://yonatanback.com/jumps/' + ('en/' if lang == 'en' else '')))
    s.update(theme=theme, fonts=THEMES[theme].replace('&', '&amp;'))
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English')
    if SITE: s.update(home='../../' if lang == 'en' else '../he/', other_href='../' if lang == 'en' else 'en/')
    else: s.update(home='/' if lang == 'en' else '/he/', other_href=(files or ('draft.html', 'draft-en.html'))[0 if lang == 'en' else 1])
    page = tpl
    assert page.count('/*STR*/') == 1; page = page.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    assert page.count('/*NE*/') == 1; page = page.replace('/*NE*/', json.dumps(NAMES if lang == 'en' else {}, ensure_ascii=False), 1)
    missing = set(re.findall(r'\{\{(\w+)\}\}', page)) - set(s); assert not missing, missing
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)] if isinstance(s[m.group(1)], str) else m.group(0), page)
    if SITE:
        url = U if lang == 'he' else U + 'en/'
        meta = head(s['title'], DESC[lang], url, U, U + 'en/', U + ('preview.png' if lang == 'he' else 'card.png'),
                    'he_IL' if lang == 'he' else 'en_US', '#f7f5f0')
        anchor = f'<title>{s["title"]}</title>\n'; assert anchor in page; page = page.replace(anchor, anchor + meta, 1)
        a = f'<span class="proto">{s["draft"]}</span>\n'; assert a in page; page = page.replace(a, '')
    return page
if OPTIONS:
    for t in 'abc':
        f = (f'opt-{t}.html', f'opt-{t}-en.html')
        for lang, path in (('he', f[0]), ('en', f[1])):
            open(path, 'w', encoding='utf8').write(render(lang, t, f)); print('wrote', path)
    sys.exit()
import shutil
if SITE:
    shutil.rmtree('../../nehorai/names', ignore_errors=True); shutil.copytree('names', '../../nehorai/names')
OUT = {'he': '../../nehorai/index.html', 'en': '../../nehorai/en/index.html'} if SITE else {'he': 'draft.html', 'en': 'draft-en.html'}
for lang, path in OUT.items():
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    p = render(lang); open(path, 'w', encoding='utf8').write(p); print('wrote', path, len(p))
