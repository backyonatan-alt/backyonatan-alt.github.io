"""Guessing game: names that jumped. Draft only until Yonatan says go.
page.html layout and code, strings.json shared text, game.json the eight questions, grids.json the small charts under the game.
Counts come from ../nehorai/names.json. python3 src/jumps/build.py -> draft.html (Hebrew), draft-en.html (English)
python3 src/jumps/build.py preview <dir> -> index.html with both languages for a private review link"""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = lambda f: json.load(open(f, encoding='utf8'))
S, GAME, GR, N = R('strings.json'), R('game.json'), R('grids.json'), R('../nehorai/names.json')['n']
tpl = open('page.html', encoding='utf8').read()
ser = lambda n, g: next(r[7] for r in N[n] if r[0] == g)
assert set(S['he']) == set(S['en'])
def render(lang, hrefs):
    s = dict(S[lang]); en = lang == 'en'
    game = [dict(n=q['en'] if en else q['n'], h=q['n'], g=q['g'], y=q['y'], a=q['a'], ev=q['ev'], src=q['src'], sn=q['sn'], v=ser(q['n'], q['g']), **q['en_' if en else 'he']) for q in GAME]
    grid = {k: [dict(n=r[1] if en else r[0], h=r[0], g=r[2], ev=r[3], t=r[5 if en else 4], to=r[6] if len(r) > 6 else 0, v=ser(r[0], r[2])) for r in L] for k, L in GR.items()}
    p = tpl.replace('/*STR*/null', json.dumps(s, ensure_ascii=False)).replace('/*GAME*/null', json.dumps(game, ensure_ascii=False)).replace('/*GRID*/null', json.dumps(grid, ensure_ascii=False))
    s.update(lang=lang, dir='ltr' if en else 'rtl', home='https://yonatanback.com/' + ('' if en else 'he/'), other='he' if en else 'en', other_label='עברית' if en else 'English', other_href=hrefs['he' if en else 'en'])
    p = re.sub(r'\{\{(\w+)\}\}', lambda m: s[m.group(1)], p)
    if d: p = p.replace('</title>', '</title>\n<meta name="claude:search" content="A guessing game about baby names in Israel that jumped in one year. Players see a line chart, pick one of four answers, read what happened, and get a score. White newspaper look with one red. Draft.">', 1)
    return p
d = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == 'preview' else None
F = {'he': 'index.html', 'en': 'en.html'} if d else {'he': 'draft.html', 'en': 'draft-en.html'}
H = dict(zip(('he', 'en'), sys.argv[3:5])) if len(sys.argv) > 4 else F   # preview: full links between the two languages
for l, f in F.items():
    f2 = os.path.join(d, f) if d else f
    if d: os.makedirs(d, exist_ok=True)
    open(f2, 'w', encoding='utf8').write(render(l, H)); print('wrote', f2)
