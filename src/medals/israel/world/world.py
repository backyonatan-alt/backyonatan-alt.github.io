"""World base rates: of athletes who won a Worlds medal in the cycle before an Olympics,
how many won an Olympic medal at those Games? By sport and by Worlds signal.
Sports: judo (14 weights, Games 2012-2024), men's floor, men's keirin, windsurf (both genders,
from ../../data, the earlier medals work). Run: python3 world.py  -> world.json + printout.
Cycle = Worlds held after the previous Games and before these Games."""
import csv, json, os, re, unicodedata
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__))
ALIAS = {'sumiya dorjsuren': 'dorjsurengiin sumiyaa', 'lee el korsiz': 'lee korzits', 'natalia kuzyutina': 'natalia kuziutina',
         'mikhail iakovlev': 'mikhail yakovlev', 'picon charline': 'charline picon'}
def norm(n):
    n = n.replace('ł', 'l').replace('Ł', 'L').replace('ø', 'o')
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    n = re.sub(r"[^a-z\- ]", ' ', n); n = re.sub(r'\s+', ' ', n).strip()
    n = ALIAS.get(n.replace('-', ' '), n)
    return n
def toks(n):
    n = norm(n); a = set(t for t in n.replace('-', ' ').split() if len(t) >= 2); b = set(t.replace('-', '') for t in n.split())
    return a | b
def same(x, y):
    tx, ty = toks(x), toks(y); return len(tx & ty) >= 2 or norm(x) == norm(y)

# (sport, games) -> list of worlds years in that cycle
CYC = {'judo': {2012: [2009, 2010, 2011], 2016: [2013, 2014, 2015], 2020: [2017, 2018, 2019, 2021], 2024: [2022, 2023, 2024]},
       'floor': {2012: [2009, 2010, 2011], 2016: [2013, 2014, 2015], 2020: [2017, 2018, 2019], 2024: [2021, 2022, 2023]},
       'keirin': {2012: [2009, 2010, 2011, 2012], 2016: [2013, 2014, 2015, 2016], 2020: [2017, 2018, 2019, 2020], 2024: [2021, 2022, 2023]},
       'windsurf': {2012: [2009, 2010, 2011, 2012], 2016: [2013, 2014, 2015], 2020: [2017, 2018, 2019, 2020], 2024: [2023, 2024]}}
W = defaultdict(list)   # (sport, gender, year) -> [(name, color)]
O = defaultdict(list)   # (sport, gender, games) -> [(name, color)]
COL = ['G', 'S', 'B', 'B']
for line in open(f'{H}/judo_raw.txt'):
    if line.startswith('#') or not line.strip(): continue
    y, ev, g, wt, *names = line.strip().split('|')
    for i, cell in enumerate(names):
        for nm in cell.split(' / '):
            nm = re.sub(r'\s*\(.*?\)', '', nm).strip()
            if nm and nm != '-': (W if ev == 'W' else O)[('judo', g, int(y))].append((nm, COL[i]))
for line in open(f'{H}/other_raw.txt'):
    if line.startswith('#') or not line.strip(): continue
    sp, y, ev, g, *names = line.strip().split('|')
    for i, nm in enumerate(names): (W if ev == 'W' else O)[(sp, g, int(y))].append((nm, COL[min(i, 2)]))
D = os.path.join(H, '..', '..', 'data')
for g in 'MW':
    for r in csv.DictReader(open(f'{D}/worlds_windsurf_{g}.csv')):
        if r['rank'] and int(r['rank']) <= 3: W[('windsurf', 'F' if g == 'W' else 'M', int(r['year']))].append((r['name'], 'GSB'[int(r['rank']) - 1]))
for r in csv.DictReader(open(f'{D}/olympics.csv')):
    if r['cls'] == 'windsurf' and r['rank'] and int(r['rank']) <= 3:
        O[('windsurf', 'F' if r['gender'] == 'W' else 'M', 2020 if r['year'] == '2021' else int(r['year']))].append((r['name'], 'GSB'[int(r['rank']) - 1]))
PREV = {2012: 2008, 2016: 2012, 2020: 2016, 2024: 2020}

rows = []
for sp, cyc in CYC.items():
    for games, yrs in cyc.items():
        for g in 'MF':
            ath = []  # merged athletes in this cycle
            for y in yrs:
                for nm, c in W.get((sp, g, y), []):
                    a = next((a for a in ath if same(a['name'], nm)), None)
                    if not a: a = dict(name=nm, meds=[]); ath.append(a)
                    a['meds'].append((y, c))
            om = O.get((sp, g, games), [])
            prev = O.get((sp, g, PREV[games]))
            for a in ath:
                hit = next((c for nm, c in om if same(nm, a['name'])), None)
                cols = [c for _, c in a['meds']]
                rows.append(dict(sport=sp, g=g, games=games, name=a['name'], n=len(cols), best='G' if 'G' in cols else ('S' if 'S' in cols else 'B'),
                                 last=max(y for y, _ in a['meds']) == max(yrs), om=hit or '-',
                                 prevmed=None if prev is None else any(same(nm, a['name']) for nm, _ in prev)))
def r(sub):
    m = sum(x['om'] != '-' for x in sub); gd = sum(x['om'] == 'G' for x in sub); return dict(n=len(sub), m=m, g=gd)
def bk(x): return 'gold' if x['best'] == 'G' else ('multi' if x['n'] >= 2 else 'single')
out = {}
for sp in ['all', 'judo', 'floor', 'keirin', 'windsurf']:
    sub = [x for x in rows if sp == 'all' or x['sport'] == sp]
    out[sp] = dict(all=r(sub), **{k: r([x for x in sub if bk(x) == k]) for k in ['gold', 'multi', 'single']},
                   silver1=r([x for x in sub if bk(x) == 'single' and x['best'] == 'S']), bronze1=r([x for x in sub if bk(x) == 'single' and x['best'] == 'B']),
                   prev_yes=r([x for x in sub if x['prevmed'] is True]), prev_no=r([x for x in sub if x['prevmed'] is False]),
                   single_prev=r([x for x in sub if bk(x) == 'single' and x['prevmed'] is True]))
    print(f"\n{sp}:")
    for k, v in out[sp].items(): print(f"  {k:<12} {v['m']:>3}/{v['n']:<4} {v['m']/v['n'] if v['n'] else 0:>5.0%}  gold {v['g']}")
json.dump(dict(rates=out, rows=rows), open(f'{H}/world.json', 'w'), ensure_ascii=False, indent=0)
# sanity: Olympic medalists in these sports with no Worlds medal in cycle
miss = defaultdict(int); tot = defaultdict(int)
for (sp, g, games), lst in O.items():
    if games not in CYC[sp]: continue
    for nm, c in lst:
        tot[sp] += 1; miss[sp] += not any(x['sport'] == sp and x['g'] == g and x['games'] == games and same(x['name'], nm) for x in rows)
print('\nOlympic medalists with no Worlds medal in cycle:', {k: f'{miss[k]}/{tot[k]}' for k in tot})

# ---- Early-cycle view: what we know at the same point of the LA cycle (end of 2026).
# LA cycle so far: judo 2025-26 (2 Worlds), floor 2025-26 (2), windsurf 2025-26 (2), keirin Oct 2024, 2025, 2026 (3).
EARLY = {'judo': 2, 'floor': 2, 'windsurf': 2, 'keirin': 3}
erows = []
for sp, cyc in CYC.items():
    for games, yrs in cyc.items():
        yrs = yrs[:EARLY[sp]]
        for g in 'MF':
            ath = []
            for y in yrs:
                for nm, c in W.get((sp, g, y), []):
                    a = next((a for a in ath if same(a['name'], nm)), None)
                    if not a: a = dict(name=nm, meds=[]); ath.append(a)
                    a['meds'].append((y, c))
            om = O.get((sp, g, games), []); prev = O.get((sp, g, PREV[games]))
            for a in ath:
                cols = [c for _, c in a['meds']]
                erows.append(dict(sport=sp, g=g, games=games, name=a['name'], n=len(cols), best='G' if 'G' in cols else ('S' if 'S' in cols else 'B'),
                                  om=next((c for nm, c in om if same(nm, a['name'])), '-'),
                                  prevmed=None if prev is None else any(same(nm, a['name']) for nm, _ in prev)))
early = {}
for sp in ['all', 'judo', 'floor', 'keirin', 'windsurf']:
    sub = [x for x in erows if sp == 'all' or x['sport'] == sp]
    early[sp] = dict(all=r(sub), **{k: r([x for x in sub if bk(x) == k]) for k in ['gold', 'multi', 'single']},
                     silver1=r([x for x in sub if bk(x) == 'single' and x['best'] == 'S']), bronze1=r([x for x in sub if bk(x) == 'single' and x['best'] == 'B']),
                     prev_yes=r([x for x in sub if x['prevmed'] is True]), single_prev=r([x for x in sub if bk(x) == 'single' and x['prevmed'] is True]))
    print(f"\nEARLY {sp}:")
    for k, v in early[sp].items(): print(f"  {k:<12} {v['m']:>3}/{v['n']:<4} {v['m']/v['n'] if v['n'] else 0:>5.0%}  gold {v['g']}")
json.dump(dict(rates=out, early=early, rows=rows, erows=erows), open(f'{H}/world.json', 'w'), ensure_ascii=False, indent=0)
