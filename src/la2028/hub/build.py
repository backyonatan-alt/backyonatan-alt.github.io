# Builds the LA 2028 hub prototype (judo) in two languages from one template.
#   hub_data.py -> hub.json, strings.json, page.html
# python3 src/la2028/hub/build.py  -> draft.html (Hebrew) and draft-en.html (English). Not on the site.
import os, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tpl = open('page.html', encoding='utf8').read()
STR = json.load(open('strings.json', encoding='utf8'))
data = open('hub.json', encoding='utf8').read(); json.loads(data)
tpl = tpl.replace('/*DATA*/', data, 1)
for lang, path in {'he': 'draft.html', 'en': 'draft-en.html'}.items():
    s = dict(STR[lang]); other = 'he' if lang == 'en' else 'en'
    js = dict(s, lang=lang)
    s.update(lang=lang, dir='rtl' if lang == 'he' else 'ltr', other=other, other_label='עברית' if other == 'he' else 'English',
             home='/' if lang == 'en' else '/he/', other_href='draft.html' if lang == 'en' else 'draft-en.html')
    page = tpl.replace('/*STR*/', json.dumps(js, ensure_ascii=False), 1)
    page = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)] if isinstance(s[m.group(1)], str) else '', page)
    open(path, 'w', encoding='utf8').write(page); print('wrote', path, len(page))
