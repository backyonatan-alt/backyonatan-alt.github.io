"""Builds the "find your name" files from CBS table 1 (all eight sheets).

Every name with at least 20 people in a group by the CBS total column (1949-2024) is in.
CBS hides a year with fewer than five as '..', so for names with hidden years:
- the peak year is the highest visible year (a hidden year is always under 5), or none if
  nothing is visible or the top count is tied;
- the average age is given as bounds: the hidden people (CBS total minus the visible years,
  1 to 4 in each hidden year) are put first in the earliest, then in the latest hidden years.
  When both bounds round to the same age it is one number.

Output, split by first letter so a search loads only one small file:
  names/index.json  {'g': sheet titles, 'from': 1949, 'top': 400 biggest names for the suggestions}
  names/<codepoint of first letter>.json  {name: [[group, total, age_lo, age_hi, peak_year, peak_n,
      rank_2024, n_2024, 'yearly counts, comma separated, empty = hidden']]}
Also writes names.json in its older form (names with 20+ in the visible years only), which the
jumps story reads (src/jumps, src/nehorai/jumps). The page no longer uses it.
python3 src/nehorai/names.py
"""
import json, os, shutil
import openpyxl
HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, 'names')
wb = openpyxl.load_workbook(os.path.join(HERE, 'data', 'cbs_391_2025_t1.xlsx'), read_only=True)
num = lambda v: 0 if v in (None, '..', '') else int(str(v).replace(',', ''))
raw = lambda v: -1 if v == '..' else num(v)
END = 2026.5   # ages as of the end of 2026, everyone born mid-year


def age_bounds(years, R, tot):
    vis = [(y, c) for y, c in zip(years, R) if c > 0]
    hid = [y for y, c in zip(years, R) if c < 0]
    V = sum(c for _, c in vis)
    H = min(max(tot - V, len(hid)), 4 * len(hid))   # each hidden year holds 1 to 4
    def mean(order):
        extra = H - len(hid); m = {y: 1 for y in hid}
        for y in order:
            add = min(3, extra); m[y] += add; extra -= add
        n = V + sum(m.values()) if hid else V
        s = sum(y * c for y, c in vis) + sum(y * c for y, c in m.items())
        return s / n if n else None
    if not vis and not hid: return None, None
    a = mean(hid)            # hidden people as early as possible: oldest
    b = mean(hid[::-1])      # as late as possible: youngest
    return round(END - b), round(END - a)


G, OUT, BIG, OLD = [], {}, {}, {}
for gi, ws in enumerate(wb.worksheets):
    G.append(ws.title)
    years, P, R, TOT = None, {}, {}, {}
    for r in ws.iter_rows(values_only=True):
        if r[0] == 'prati1': years = [int(y) for y in r[2:] if y is not None]
        elif years and r[0]:
            n0 = str(r[0]).strip().strip("'")
            P[n0] = [num(v) for v in r[2:2 + len(years)]]; R[n0] = [raw(v) for v in r[2:2 + len(years)]]; TOT[n0] = num(r[1])
    last = len(years) - 1
    order = sorted(P, key=lambda n: -P[n][last]); rk = {}; k = 0; prev = None
    for j, n in enumerate(order):
        if P[n][last] != prev: k = j + 1; prev = P[n][last]
        rk[n] = k if P[n][last] else 0
    for n, v in P.items():
        t = sum(v)
        if t >= 20:
            mb = sum(y * c for y, c in zip(years, v)) / t; pk = max(range(len(v)), key=lambda i: v[i])
            OLD.setdefault(n, []).append([gi, TOT[n] or t, round(2027 - (mb + .5)), years[pk], v[pk], rk[n], v[last], R[n]])
        tot = TOT[n] or sum(v)
        if tot < 20: continue
        lo, hi = age_bounds(years, R[n], tot)
        mx = max(v); top = [i for i, c in enumerate(v) if c == mx]
        py, pn = (years[top[0]], mx) if mx and len(top) == 1 else (None, None)
        ser = ','.join('' if c < 0 else str(c) for c in R[n])
        OUT.setdefault(n, []).append([gi, tot, lo, hi, py, pn, rk[n], v[last], ser])
        BIG[n] = BIG.get(n, 0) + tot

shutil.rmtree(OUTD, ignore_errors=True); os.makedirs(OUTD)
shards = {}
for n, rows in OUT.items(): shards.setdefault(ord(n[0]), {})[n] = rows
dump = lambda o, f: json.dump(o, open(os.path.join(OUTD, f), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for cp, d in shards.items(): dump(d, f'{cp}.json')
json.dump({'g': G, 'from': years[0], 'n': OLD}, open(os.path.join(HERE, 'names.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
dump({'g': G, 'from': years[0], 'top': sorted(BIG, key=lambda n: -BIG[n])[:400]}, 'index.json')
sz = sorted((os.path.getsize(os.path.join(OUTD, f)), f) for f in os.listdir(OUTD))
print(len(OUT), 'names in', len(shards), 'files, biggest', sz[-1][0] // 1024, 'KB', sz[-1][1], 'total', sum(s for s, _ in sz) // 1024, 'KB')
for t in ['צבר', 'נהוראי', 'נועה', 'דוד', 'פועה']: print(t, [r[:8] for r in OUT.get(t, [])])
