# Price test: do apartments cost more per m2 in a block that kept its Geddes garden?
#   python3 src/geddes/scripts/prices/model.py            (reads src/geddes/data/deals.csv)
# OLS of log(price per m2), standard errors clustered by block, p-values from t with (blocks - 1) df.
import csv, math, os, re, collections, statistics as st
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(HERE, '..', '..', 'data', 'deals.csv'), encoding='utf-8')))
BL = {r['block']: r for r in csv.DictReader(open(os.path.join(HERE, '..', '..', 'data', 'blocks.csv'), encoding='utf-8'))}
def btype(b):
    r = BL.get(b)
    if r is None: return 'n'                       # C 4: on the survey map, not in its table
    return 'g' if r['garden'].strip() else 'p' if r['public_building'].strip() else 'n'
MAINS = ['דיזנגוף', 'בן יהודה', 'גבירול', 'הירקון', 'ארלוזורוב', "ג'ורג"]
ORD = [('עשרים', 20), ('עשרה', 11), ('עשירית', 10), ('תשיעית', 9), ('שמינית', 8), ('שביעית', 7), ('שישית', 6), ('ששית', 6), ('חמישית', 5),
       ('רביעית', 4), ('שלישית', 3), ('שניה', 2), ('שנייה', 2), ('ראשונה', 1), ('קרקע', 0), ('עמודים', 0), ('מרתף', -1)]
D = []
for r in R:
    area = float(r['area']); yr = int(r['date'][:4])
    if not (20 <= area <= 250) or yr < 2003: continue
    x, y = float(r['x']), float(r['y']); s = r['floor']; f = None
    m = re.search(r'קומה\s*‎?(-?\d+)', s)
    if m: f = int(m.group(1))
    else:
        for w, v in ORD:
            if w in s: f = v; break
    by = int(r['build_year']) if r['build_year'].strip().isdigit() else 0
    D.append(dict(b=r['block'], t=btype(r['block']), yr=yr, area=area, pps=float(r['price']) / area, d=float(r['dist_garden']), y=y,
                  sea=(x - (-1048 + 0.322 * (y + 300))) * 0.952, f=f, roof=1 if 'גג' in s else 0, by=by,
                  main=1 if any(w in r['street'] for w in MAINS) else 0, parcel=r['parcel']))
def ymed(rows):
    o = collections.defaultdict(list)
    for r in rows: o[r['yr']].append(r['pps'])
    return {k: st.median(v) for k, v in o.items()}
YM = ymed(D); D = [r for r in D if 0.4 < r['pps'] / YM[r['yr']] < 2.5]
YM = ymed(D)
for r in D: r['rel'] = r['pps'] / YM[r['yr']]

def ols(rows, cols):
    names = [c[0] for c in cols]; X = np.array([[c[1](r) for c in cols] for r in rows], float); y = np.log([r['pps'] for r in rows])
    inv = np.linalg.inv(X.T @ X); beta = inv @ X.T @ y; e = y - X @ beta
    cl = collections.defaultdict(lambda: np.zeros(len(cols)))
    for xi, ei, r in zip(X, e, rows): cl[r['b']] += xi * ei
    G = len(cl); n, k = X.shape; meat = sum(np.outer(s, s) for s in cl.values())
    V = inv @ meat @ inv * G / (G - 1) * (n - 1) / (n - k); se = np.sqrt(np.diag(V))
    out = {}
    for nm, b, s in zip(names, beta, se):
        if nm.startswith('_'): continue
        t = b / s; p = 2 * stats.t.sf(abs(t), G - 1); q = stats.t.ppf(0.975, G - 1)
        out[nm] = (b, s, p, b - q * s, b + q * s)
    return n, G, out
yrs = sorted({r['yr'] for r in D})[1:]
def yd(ys): return [('_c', lambda r: 1)] + [('_y%d' % y, (lambda r, y=y: 1 if r['yr'] == y else 0)) for y in ys]
ctrl = [('lnArea', lambda r: math.log(r['area'])), ('ground', lambda r: 1 if r['f'] is not None and r['f'] <= 0 else 0), ('fl3_4', lambda r: 1 if r['f'] in (3, 4) else 0),
        ('fl5plus', lambda r: 1 if r['f'] is not None and r['f'] >= 5 else 0), ('_flUnk', lambda r: 1 if r['f'] is None else 0), ('roof', lambda r: r['roof']),
        ('new2000', lambda r: 1 if r['by'] >= 2000 else 0), ('_byUnk', lambda r: 0 if r['by'] else 1), ('sea100', lambda r: r['sea'] / 100),
        ('north100', lambda r: r['y'] / 100), ('main', lambda r: r['main'])]
gB = ('gardenBlock', lambda r: 1 if r['t'] == 'g' else 0)
dB = [('d0_50', lambda r: 1 if r['d'] < 50 else 0), ('d50_100', lambda r: 1 if 50 <= r['d'] < 100 else 0), ('d100_150', lambda r: 1 if 100 <= r['d'] < 150 else 0)]
tB = [('pubNoGarden', lambda r: 1 if r['t'] == 'p' else 0), ('nothing', lambda r: 1 if r['t'] == 'n' else 0)]
rows_ = sorted({r['b'][0] for r in D})[1:]
rowFE = [('_row' + L, (lambda r, L=L: 1 if r['b'][0] == L else 0)) for L in rows_]
rec = [r for r in D if r['yr'] >= 2015]; ry = [y for y in yrs if y > 2015]
def show(title, res, keys):
    n, G, o = res
    for k in keys:
        b, s, p, lo, hi = o[k]
        print('%-34s %-12s %+6.1f%%  SE %.1f  p=%.4f  95%% CI %+.1f%% to %+.1f%%   n=%d' % (title, k, 100 * (math.exp(b) - 1), 100 * s, p, 100 * (math.exp(lo) - 1), 100 * (math.exp(hi) - 1), n))
print(len(D), 'deals,', len({r['parcel'] for r in D}), 'parcels,', len({r['b'] for r in D}), 'blocks')
print({t: (sum(1 for r in D if r['t'] == t), len({r['b'] for r in D if r['t'] == t})) for t in 'gpn'})
show('year only', ols(D, yd(yrs) + [gB]), ['gardenBlock'])
show('full controls', ols(D, yd(yrs) + ctrl + [gB]), ['gardenBlock', 'sea100', 'main', 'new2000'])
show('full controls', ols(D, yd(yrs) + ctrl + tB), ['pubNoGarden', 'nothing'])
show('full controls', ols(D, yd(yrs) + ctrl + dB), ['d0_50', 'd50_100', 'd100_150'])
show('2015 on', ols(rec, yd(ry) + ctrl + [gB]), ['gardenBlock'])
show('2015 on', ols(rec, yd(ry) + ctrl + dB), ['d0_50'])
show('row fixed effects', ols(D, yd(yrs) + ctrl + rowFE + [gB]), ['gardenBlock'])
show('inner streets', ols([r for r in D if not r['main']], yd(yrs) + [c for c in ctrl if c[0] != 'main'] + [gB]), ['gardenBlock'])
show('built before 2000', ols([r for r in D if r['by'] < 2000], yd(yrs) + [c for c in ctrl if c[0] != 'new2000'] + [gB]), ['gardenBlock'])
show('without C 4', ols([r for r in D if r['b'] != 'C 4'], yd(yrs) + ctrl + [gB]), ['gardenBlock'])
# finer distance bands (reference: 150 m and more), and the numbers the page uses
import json
def band(a, b): return ('d%d_%d' % (a, b), lambda r, a=a, b=b: 1 if a <= r['d'] < b else 0)
fine = [band(0, 25), band(25, 50), band(50, 75), band(75, 100), band(100, 150)]
show('fine bands', ols(D, yd(yrs) + ctrl + fine), [c[0] for c in fine])
def pack(res, keys):
    n, G, o = res
    return [dict(k=k, pct=round(100 * (math.exp(o[k][0]) - 1), 1), lo=round(100 * (math.exp(o[k][3]) - 1), 1), hi=round(100 * (math.exp(o[k][4]) - 1), 1), p=round(o[k][2], 4)) for k in keys]
recent = [r for r in D if r['yr'] >= 2022]
out = dict(deals=len(D), parcels=len({r['parcel'] for r in D}), years=[min(r['yr'] for r in D), max(r['yr'] for r in D)],
           bands=pack(ols(D, yd(yrs) + ctrl + dB), ['d0_50', 'd50_100', 'd100_150']),
           n_bands=[sum(1 for r in D if a <= r['d'] < b) for a, b in ((0, 50), (50, 100), (100, 150), (150, 1e9))],
           block=pack(ols(D, yd(yrs) + ctrl + [gB]), ['gardenBlock'])[0], types=pack(ols(D, yd(yrs) + ctrl + tB), ['pubNoGarden', 'nothing']),
           typical=dict(area=st.median(r['area'] for r in recent), price=st.median(r['pps'] * r['area'] for r in recent), years=[2022, 2024]))
json.dump(out, open(os.path.join(HERE, '..', '..', 'prices.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
# block-level check: one number per block (median relative price), garden vs not, no model
bm = collections.defaultdict(list)
for r in D: bm[(r['b'], r['t'])].append(r['rel'])
g = [st.median(v) for (b, t), v in bm.items() if t == 'g']; o = [st.median(v) for (b, t), v in bm.items() if t != 'g']
print('block medians: garden %.3f (n=%d), other %.3f (n=%d), Mann-Whitney p=%.3f, t-test p=%.3f' % (st.mean(g), len(g), st.mean(o), len(o), stats.mannwhitneyu(g, o).pvalue, stats.ttest_ind(g, o, equal_var=False).pvalue))
# permutation test: shuffle which 27 blocks are "garden" blocks, full controls
rng = np.random.default_rng(1); blocks = sorted({r['b'] for r in D}); ng = len({r['b'] for r in D if r['t'] == 'g'})
X = np.array([[c[1](r) for c in yd(yrs) + ctrl] for r in D], float); yv = np.log([r['pps'] for r in D]); bi = np.array([blocks.index(r['b']) for r in D])
def coef(mask):
    Z = np.column_stack([X, mask[bi]]); return np.linalg.lstsq(Z, yv, rcond=None)[0][-1]
real = coef(np.array([1.0 if btype(b) == 'g' else 0.0 for b in blocks]))
sims = []
for _ in range(2000):
    m = np.zeros(len(blocks)); m[rng.choice(len(blocks), ng, replace=False)] = 1; sims.append(coef(m))
print('permutation test: real %.4f, share of 2000 shuffles at least as large (two-sided): %.4f' % (real, np.mean(np.abs(sims) >= abs(real))))
