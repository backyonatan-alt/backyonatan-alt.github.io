"""Builds data.json for the נהוראי story from the CBS first-names table.

Source: CBS media release 391/2025 (published 8 Dec 2025), table 1,
https://www.cbs.gov.il/he/mediarelease/DocLib/2025/391/11_25_391t1.xlsx
Counts are the CURRENT first names of people born in each year (1949-2024)
who are in the population register, not names given at birth. '..' means
fewer than 5 (suppressed by CBS) and is read as 0 here.
Only the sheet בנים יהודים (Jewish boys) is used.

python3 src/nehorai/prep.py            -> data.json
python3 src/nehorai/prep.py <name>     -> also data/series_<name>.csv
"""
import csv, json, os, sys
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(HERE, 'data', 'cbs_391_2025_t1.xlsx'), read_only=True)['בנים יהודים']
years, P = None, {}
num = lambda v: 0 if v in (None, '..', '') else int(str(v).replace(',', ''))
for r in ws.iter_rows(values_only=True):
    if r[0] == 'prati1':
        years = [int(y) for y in r[2:] if y is not None]
    elif years and r[0]:
        P[str(r[0]).strip()] = [num(v) for v in r[2:2 + len(years)]]
Y = {y: i for i, y in enumerate(years)}
# Total Jewish boys per year = sum over the listed names (names given to 5+ only).
TOT = [sum(v[i] for v in P.values()) for i in range(len(years))]
share = {n: [v[i] / TOT[i] for i in range(len(years))] for n, v in P.items()}
rank = {}
for i, y in enumerate(years):
    order = sorted(P, key=lambda n: -P[n][i])
    k = 0; prev = None
    for j, n in enumerate(order):
        if P[n][i] != prev: k = j + 1; prev = P[n][i]
        rank.setdefault(n, [None] * len(years))[i] = k if P[n][i] else None

NAME = 'נהוראי'
if len(sys.argv) > 1:
    nm = sys.argv[1]
    with open(os.path.join(HERE, 'data', f'series_{nm}.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['year', 'n'])
        for y in years: w.writerow([y, P[nm][Y[y]]])

# The cycle: every boys' name that reached 0.5% of all boys in a year and peaked 1985-2012.
cyc = []
for n, s in share.items():
    mx = max(s)
    if mx < 0.005: continue
    pk = years[s.index(mx)]
    if not 1985 <= pk <= 2012: continue
    pre = [y for y in years if y < pk and s[Y[y]] < 0.1 * mx]
    post = [y for y in years if y > pk and s[Y[y]] < 0.5 * mx]
    rel = {y - pk: round(s[Y[y]] / mx, 3) for y in years if -25 <= y - pk <= 25}
    cyc.append({'name': n, 'peak': pk, 'peak_share': round(mx, 4),
                'rise': (pk - max(pre)) if pre else None, 'half': (min(post) - pk) if post else None,
                'rel': [rel.get(d) for d in range(-25, 26)]})
cyc.sort(key=lambda c: c['peak'])

def med(xs):
    xs = sorted(x for x in xs if x is not None); m = len(xs) // 2
    return xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2

i10, i24 = Y[2010], Y[2024]
top10 = sorted(P, key=lambda n: -P[n][i10])[:20]
top = [{'name': n, 'r10': rank[n][i10], 'r24': rank[n][i24], 'n10': P[n][i10], 'n24': P[n][i24]} for n in top10]

# Average age today: mean birth year from the yearly counts (born mid-year), age at the end of 2026.
# Years shown as '..' count as zero, and births in 2025-2026 are not in the table yet.
def age(n):
    v = P[n]; t = sum(v); mb = sum(y * c for y, c in zip(years, v)) / t
    c = 0
    for y, k in zip(years, v):
        c += k
        if c >= t / 2: med_y = y; break
    return {'name': n, 'age': round(2027 - (mb + 0.5), 1), 'mean_birth': round(mb, 2), 'median_birth': med_y, 'total': t,
            'share_05_14': round(sum(k for y, k in zip(years, v) if 2005 <= y <= 2014) / t, 3),
            'share_30plus': round(sum(k for y, k in zip(years, v) if y <= 1996) / t, 3)}
AGES = [age(n) for n in ['נהוראי', 'דוד', 'נועם', 'לביא']]

RISE = ['אימרי', 'ארי', 'לביא', 'רפאל']
y0 = Y[1980]
out = {
    'source': 'CBS release 391/2025, table 1 (Jewish boys)',
    'years': years[y0:],
    'nehorai': {'n': P[NAME][y0:], 'rank': rank[NAME][y0:], 'share': [round(x, 5) for x in share[NAME][y0:]]},
    'total': TOT[y0:],
    'cycle': {'from': -25, 'to': 25, 'names': cyc, 'n': len(cyc),
              'rise_med': med(c['rise'] for c in cyc), 'half_med': med(c['half'] for c in cyc)},
    'top2010': top,
    'rising': [{'name': n, 'n': P[n][y0:]} for n in RISE],
    'ages': AGES,
}
json.dump(out, open(os.path.join(HERE, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
c = out['cycle']; nh = next(x for x in cyc if x['name'] == NAME)
print('names in cycle', c['n'], 'median rise', c['rise_med'], 'median half', c['half_med'], '| nehorai', nh['rise'], nh['half'])
print('nehorai 2010', P[NAME][i10], 'rank', rank[NAME][i10], 'share', round(share[NAME][i10] * 100, 2), '% | 2024', P[NAME][i24], rank[NAME][i24])
print('top20 of 2010 still top20 in 2024:', sum(1 for t in top if t['r24'] and t['r24'] <= 20))
for n in RISE: print(n, P[n][Y[2000]], P[n][i10], P[n][i24])
for g in AGES: print('age', g)
