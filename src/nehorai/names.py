"""Builds names.json for the "find your name" box from CBS table 1 (all eight sheets).

Per name and group: people born 1949-2024 who carry it today (the CBS total column), average age at the end of 2026
(born mid-year), peak year and count, rank and count in 2024, and the count for every birth year
(-1 where CBS shows '..', under 5) for the yearly chart. '..' (under 5) counts as zero. Names with fewer than 20 people in a group are left out.
python3 src/nehorai/names.py -> names.json
"""
import json, os
import openpyxl
HERE = os.path.dirname(os.path.abspath(__file__))
wb = openpyxl.load_workbook(os.path.join(HERE, 'data', 'cbs_391_2025_t1.xlsx'), read_only=True)
num = lambda v: 0 if v in (None, '..', '') else int(str(v).replace(',', ''))
raw = lambda v: -1 if v == '..' else num(v)   # -1 = under 5, hidden by CBS
G, OUT = [], {}
for gi, ws in enumerate(wb.worksheets):
    G.append(ws.title)
    years, P, TOT, R = None, {}, {}, {}
    for r in ws.iter_rows(values_only=True):
        if r[0] == 'prati1': years = [int(y) for y in r[2:] if y is not None]
        elif years and r[0]: n0 = str(r[0]).strip().strip("'"); P[n0] = [num(v) for v in r[2:2 + len(years)]]; R[n0] = [raw(v) for v in r[2:2 + len(years)]]; TOT[n0] = num(r[1])
    last = len(years) - 1
    order = sorted(P, key=lambda n: -P[n][last]); rk = {}; k = 0; prev = None
    for j, n in enumerate(order):
        if P[n][last] != prev: k = j + 1; prev = P[n][last]
        rk[n] = k if P[n][last] else 0
    for n, v in P.items():
        t = sum(v)
        if t < 20: continue
        mb = sum(y * c for y, c in zip(years, v)) / t
        pk = max(range(len(v)), key=lambda i: v[i])
        OUT.setdefault(n, []).append([gi, TOT[n] or t, round(2027 - (mb + .5)), years[pk], v[pk], rk[n], v[last], R[n]])
json.dump({'g': G, 'from': years[0], 'n': OUT}, open(os.path.join(HERE, 'names.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(OUT), 'names', os.path.getsize(os.path.join(HERE, 'names.json')) // 1024, 'KB', G)
print(OUT.get('נהוראי'), OUT.get('נועה'), OUT.get('יונתן'))
