# Builds the Geddes page in Hebrew and English from page.html + strings.json + map_data.json + prices.json.
#   python3 src/geddes/build.py          writes src/geddes/draft.html and draft-en.html (local previews with a draft badge, not committed)
#   python3 src/geddes/build.py site     writes geddes/index.html (Hebrew) and geddes/en/index.html (English): GA tag, share tags, no badge
# map_data.json is made by the scripts in scripts/ from OSM exports that are not in the repo (see README.md).
# prices.json is made by scripts/prices/model.py from data/deals.csv.
# All page text is in strings.json. For the English page every Hebrew string in map_data.json (streets, gardens,
# buildings, block notes) is swapped for its English in names_en.json (python3 names_en.py checks none is missing).
import os, sys, json, re
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..'))
from i18n import fill, head
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
STR = json.loads(rd('strings.json'))
NAMES = json.loads(rd('names_en.json'))
MAP = json.loads(rd('map_data.json'))
def en(x):
    if isinstance(x, str):
        if re.search(r'[֐-׿]', x):
            assert x in NAMES, 'no English for ' + x
            return NAMES[x]
        return x
    if isinstance(x, list): return [en(v) for v in x]
    if isinstance(x, dict): return {k: en(v) for k, v in x.items()}
    return x
U = 'https://yonatanback.com/geddes/'
LANG = {
  'he': dict(dir='rtl', url=U, out='geddes/index.html', draft='draft.html', img=U + 'preview.png', locale='he_IL', back='../he/', alt=('en/', 'en', 'English'), badge='טיוטה. עוד לא באתר.',
             T='חיפשתי גינה ללכת אליה עם הילדה. מצאתי כמה היא שווה',
             D='ב-1925 הובטחה לכל בלוק בתל אביב גינה. 27 מתוך 64 קיבלו. מפה חיה של הבלוקים והגינות, ומה גינה שווה במחיר הדירה: 5.5% למי שגר ממש עליה, כלום למי שגר מטר אחרי.'),
  'en': dict(dir='ltr', url=U + 'en/', out='geddes/en/index.html', draft='draft-en.html', img=U + 'card.png', locale='en_US', back='../../', alt=('../', 'he', 'עברית'), badge='Draft. Not on the site yet.',
             T='I Looked for a Garden for My Daughter. I Found What It Is Worth',
             D='In 1925 every block in Tel Aviv was promised a garden. 27 of 64 got one. A live map of the blocks and gardens, and what a garden is worth in the price of an apartment: 5.5% if you live right on it, nothing a few steps away.'),
}
site = len(sys.argv) > 1 and sys.argv[1] == 'site'
for lang, L in LANG.items():
    data = MAP if lang == 'he' else en(MAP)
    page = rd('page.html').replace('/*DATA*/', 'var D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';D.prices=' + rd('prices.json') + ';')
    page = page.replace('/*NAMES*/null', json.dumps(NAMES, ensure_ascii=False) if lang == 'en' else 'null')
    page = fill(page, STR[lang], lang, L['dir'], *L['alt'])
    assert '<title>' + L['T'] + '</title>' in page
    if site:
        page = page.replace('<!--HEAD-->', head(L['T'], L['D'], L['url'], U, U + 'en/', L['img'], L['locale'])).replace('<!--DRAFT-->', '')
        a = '<a class="back" href="/">← All stories</a>'
        assert page.count(a) == 1
        page = page.replace(a, '<a class="back" href="%s">← All stories</a>' % L['back'])
        out = os.path.join(H, '..', '..', L['out'])
    else:
        page = page.replace('<!--HEAD-->', '').replace('<!--DRAFT-->', '<div class="draft">%s</div>' % L['badge'])
        out = os.path.join(H, L['draft'])
    assert 'prefers-color-scheme' not in page and '—' not in page
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    print('wrote', os.path.normpath(out))
