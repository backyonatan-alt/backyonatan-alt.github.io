# Makes data.json for the rain page from data/*.csv (see fetch_isd.py, decode_recent.py, fetch_daily.py).
# python3 src/rain/prep.py
import csv, json, os
from datetime import date, timedelta
os.chdir(os.path.dirname(os.path.abspath(__file__)))
pc = lambda x: bin(x).count('1')

def hours(st):
    d = {}
    for f in (f'data/hours_{st}.csv', f'data/hours_{st}_recent.csv'):
        for r in csv.DictReader(open(f)):
            o = d.setdefault(r['date'], [0, 0]); o[0] |= int(r['obs_mask']); o[1] |= int(r['wet_mask'])
    return d

def daily(s):
    return {r['date']: float(r['mm']) for r in csv.DictReader(open(f'data/daily_{s}.csv'))}

H = {st: hours(st) for st in ('LLBG', 'EGLL')}
TA = H['LLBG']; LAST = max(TA)
WEEK0, WEEK1 = '2026-11-28', LAST     # the strip at the top
out = {'last': LAST}

def dr(a, b):
    x, y = date.fromisoformat(a), date.fromisoformat(b)
    while x <= y: yield x.isoformat(); x += timedelta(1)

# 1. the week, hour by hour (wet mask, obs mask)
out['week'] = [[d, TA.get(d, [0, 0])[1], TA.get(d, [0, 0])[0]] for d in dr(WEEK0, WEEK1)]

# 2. winters (Aug-Jul): longest run of days with 10+ rain hours, most rain hours in 5 days in a row
days = sorted(TA); W = {d: pc(TA[d][1]) for d in days}
def winter(d): y = int(d[:4]); return y if int(d[5:7]) >= 8 else y - 1
wint = {}
run, run0 = 0, None
allds = list(dr(days[0], days[-1]))
for i, d in enumerate(allds):
    w = wint.setdefault(winter(d), {'streak': 0, 'streak_at': None, 'h5': 0, 'h5_at': None, 'hours': 0, 'obs': 0})
    w['hours'] += W.get(d, 0); w['obs'] += pc(TA.get(d, [0, 0])[0])
    if W.get(d, 0) >= 10:
        run = run + 1; run0 = run0 if run > 1 else d
    else:
        run = 0
    if run > w['streak']: w['streak'], w['streak_at'] = run, run0
    if i >= 4:
        s = sum(W.get(x, 0) for x in allds[i - 4:i + 1])
        if s > w['h5']: w['h5'], w['h5_at'] = s, allds[i - 4]
out['winters'] = [[y, v['streak'], v['streak_at'], v['h5'], v['h5_at'], v['hours'], round(v['obs'] / 24)] for y, v in sorted(wint.items()) if y >= 1973]
# top rain days
out['topdays'] = sorted(([d, W[d]] for d in days if W[d] >= 18), key=lambda x: (-x[1], x[0]))

# 2b. the race: the biggest five-day rain spells (most rain hours in 5 days from midnight), distinct storms
def rng(a, n):
    x = date.fromisoformat(a); return [(x + timedelta(i)).isoformat() for i in range(n)]
cand = sorted(((sum(W.get(x, 0) for x in rng(k, 5)), k) for k in days), reverse=True)
storms = []
for s, k in cand:
    if any(abs((date.fromisoformat(k) - date.fromisoformat(o)).days) < 8 for _, o in storms): continue
    storms.append((s, k))
    if len(storms) >= 7: break
out['race'] = [[k, s, [TA.get(x, [0, 0])[1] for x in rng(k, 5)], [TA.get(x, [0, 0])[0] for x in rng(k, 5)]] for s, k in storms]

# 3. barcode: the last twelve full months, both airports
B0, B1 = '2025-12-01', '2026-11-30'
out['barcode'] = {st: [H[st].get(d, [0, 0])[1] for d in dr(B0, B1)] for st in H}
out['barcode_from'] = B0
out['barcode_obs'] = {st: sum(pc(H[st].get(d, [0, 0])[0]) for d in dr(B0, B1)) for st in H}

# 4. rain hours a year, 2011-2024 (METAR text era, both airports)
def hrs(st, a, b):
    w = o = 0
    for d, v in H[st].items():
        if a <= int(d[:4]) <= b: w += pc(v[1]); o += pc(v[0])
    return w, o
out['hours'] = {st: dict(zip(('wet', 'obs'), hrs(st, 2011, 2024)), years=14) for st in H}

# 5. amounts, 1991-2020 normals from daily gauges: Bet Dagan and Heathrow
BUCK = [0.1, 5, 10, 20, 40, 1e9]
def amounts(s):
    P = daily(s); yrs = {}
    for d, v in P.items():
        y = int(d[:4])
        if 1991 <= y <= 2020: yrs.setdefault(y, []).append(v)
    full = {y: v for y, v in yrs.items() if len(v) >= 350}
    n = len(full); allv = [x for v in full.values() for x in v]
    tot = sum(allv)
    share = [round(100 * sum(x for x in allv if BUCK[i] <= x < BUCK[i + 1]) / tot, 1) for i in range(len(BUCK) - 1)]
    return dict(years=n, mm=round(tot / n), days1=round(sum(x >= 1 for x in allv) / n, 1),
                perday=round(sum(x for x in allv if x >= 1) / sum(x >= 1 for x in allv), 1), share=share,
                yearly=[[y, round(sum(v))] for y, v in sorted(full.items())])
out['amounts'] = {'TA': amounts('ISE00105694'), 'LON': amounts('UKE00107650')}
json.dump(out, open('data.json', 'w'), separators=(',', ':'))
# print the numbers the text uses
print('last', LAST)
for r in out['week']: print(r[0], pc(r[1]), '/', pc(r[2]))
ws = sorted(out['winters'], key=lambda r: -r[1])[:8]; print('streaks', ws)
print('h5', sorted(([r[0], r[3], r[4]] for r in out['winters']), key=lambda r: -r[1])[:8])
print('streak>=4', [(r[0], r[1], r[2]) for r in out['winters'] if r[1] >= 4])
print('hours', out['hours'], {k: round(v['wet'] / 14) for k, v in out['hours'].items()})
print('barcode wet', {st: sum(pc(x) for x in v) for st, v in out['barcode'].items()}, out['barcode_obs'])
for k, v in out['amounts'].items(): print(k, {a: b for a, b in v.items() if a != 'yearly'})
print('top', out['topdays'][:15])
print('race', [(r[0], r[1]) for r in out['race']])
print('obs coverage low winters', [(r[0], r[6]) for r in out['winters'] if r[6] < 330])
