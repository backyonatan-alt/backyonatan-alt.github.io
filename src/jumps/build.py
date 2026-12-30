"""Guessing game: names that jumped. Live at /jumps/ (Hebrew) and /jumps/en/ since 30 Dec 2026.
page.html layout and code, strings.json shared text, stories.py every name, its story and question.
Counts come from ../nehorai/names.json. python3 src/jumps/build.py -> draft.html (Hebrew), draft-en.html (English)
python3 src/jumps/build.py preview <dir> -> index.html with both languages for a private review link
python3 src/jumps/build.py site -> jumps/index.html (Hebrew) and jumps/en/index.html. Needs Yonatan's go."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = lambda f: json.load(open(f, encoding='utf8'))
sys.path.insert(0, '..'); from i18n import head
from stories import N as ST
SITE = sys.argv[1:2] == ['site']
U = 'https://yonatanback.com/jumps/'
DESC = {'he': 'ב-1980 נולדו 109 סיון, ושנה אחר כך 973. נחשו מה הקפיץ שמות בישראל בשנה אחת, או קראו את הסיפור של 76 מהם.',
 'en': 'In 1980 there were 109 girls named Sivan in Israel. A year later, 973. Guess what sent 63 names up in one year, or read the stories of 76.'}
S, N = R('strings.json'), R('../nehorai/names.json')['n']
tpl = open('page.html', encoding='utf8').read()
ser = lambda n, g: next(r[7] for r in N[n] if r[0] == g)
assert set(S['he']) == set(S['en'])
def render(lang, hrefs):
    s = dict(S[lang]); en = lang == 'en'
    k = int(en)
    data = [dict(n=q['en'] if en else q['n'].replace("'", '׳'), h=q['n'].replace("'", '׳'), g=q['g'], y=q['y'], ev=q['ev'], cat=q['cat'], src=q['src'], l=q['l'][k], r=q['r'][k], q=q['q'][k], o=q['o'][k], v=ser(q['n'], q['g'])) for q in ST]
    p = tpl.replace('/*STR*/null', json.dumps(s, ensure_ascii=False)).replace('/*DATA*/null', json.dumps(data, ensure_ascii=False))
    s.update(lang=lang, dir='ltr' if en else 'rtl', home='https://yonatanback.com/' + ('' if en else 'he/'), other='he' if en else 'en', other_label='עברית' if en else 'English', other_href=hrefs['he' if en else 'en'], neh_href='https://yonatanback.com/nehorai/' + ('en/' if en else ''))
    if SITE: s.update(home='../../' if en else '../he/', neh_href='../../nehorai/en/' if en else '../nehorai/')
    p = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)], p)
    if SITE:
        a = f'<title>{s["title"]}</title>\n'; assert a in p
        p = p.replace(a, a + head(s['title'], DESC[lang], U + ('en/' if en else ''), U, U + 'en/', U + ('card.png' if en else 'preview.png'), 'en_US' if en else 'he_IL', '#ffffff'), 1)
        a = f'<span>{s["draft"]}</span>'; assert a in p; p = p.replace(a, '')
    if d: p = p.replace('</title>', '</title>\n<meta name="claude:search" content="A guessing game about baby names in Israel that jumped in one year. Players see a line chart, pick one of four answers, read what happened, and get a score. White newspaper look with one red. Draft.">', 1)
    return p
d = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == 'preview' else None
F = {'he': '../../jumps/index.html', 'en': '../../jumps/en/index.html'} if SITE else {'he': 'index.html', 'en': 'en.html'} if d else {'he': 'draft.html', 'en': 'draft-en.html'}
H = dict(zip(('he', 'en'), sys.argv[3:5])) if len(sys.argv) > 4 else {'he': '../', 'en': 'en/'} if SITE else F   # preview: full links between the two languages
for l, f in F.items():
    f2 = os.path.join(d, f) if d else f
    os.makedirs(os.path.dirname(f2) or '.', exist_ok=True)
    open(f2, 'w', encoding='utf8').write(render(l, H)); print('wrote', f2)
