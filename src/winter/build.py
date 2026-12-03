# Builds winter/index.html (Hebrew) and winter/en/index.html (English) from page.html + strings.json + data.json.
# Run: python3 src/winter/build.py
# Data pipeline: data/*.csv are the collected figures (see README.md), prep.py writes data.json.
# All text is in strings.json (he and en). page.html holds {{key}} placeholders and S_.key lookups.
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..'))
from i18n import fill, head
os.chdir(H)
page = open('page.html', encoding='utf8').read()
data = open('data.json', encoding='utf8').read()
json.loads(data)
STR = json.load(open('strings.json', encoding='utf8'))
page = page.replace('/*DATA*/', data, 1).replace('/*FONTS*/', '')
assert '/*DATA*/' not in page
U = 'https://yonatanback.com/winter/'
LANG = {
  'he': dict(dir='rtl', url=U, out='../../winter/index.html', img=U + 'preview.png', locale='he_IL', back='../he/',
             alt=('en/', 'en', 'English'), T='יום אחד מכל חמישה',
             D='כמה פעמים פעוט בגן יהיה חולה החורף, מתי זה יקרה, ומה זה אומר לשנים הבאות. גן מדומה של 16 פעוטות, נתוני משרד הבריאות ומחקרים שעקבו אחרי אלפי ילדים.'),
  'en': dict(dir='ltr', url=U + 'en/', out='../../winter/en/index.html', img=U + 'card.png', locale='en_US', back='../../',
             alt=('../', 'he', 'עברית'), T='One Day in Five',
             D="How many times a toddler in daycare will be sick this winter, when it will happen, and what it means for the years ahead. A simulated class of 16, Israel's Ministry of Health data, and studies that followed thousands of children."),
}
for lang, L in LANG.items():
    p = fill(page, STR[lang], lang, L['dir'], *L['alt'])
    anchor = '<title>%s</title>\n' % STR[lang]['title'][7:-8]
    assert anchor in p, anchor
    p = p.replace(anchor, anchor + head(L['T'], L['D'], L['url'], U, U + 'en/', L['img'], L['locale'], '#f6f3ec'), 1)
    a = '<a class="back" href="/">→ All stories</a>'
    assert p.count(a) == 1
    p = p.replace(a, '<a class="back" href="%s">&larr; All stories</a>' % L['back'])
    assert 'prefers-color-scheme' not in p and '—' not in p
    os.makedirs(os.path.dirname(L['out']), exist_ok=True)
    open(L['out'], 'w', encoding='utf8').write(p)
    print('wrote', os.path.normpath(L['out']), len(p))
