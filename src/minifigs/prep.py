# Makes data.json for the minifigure bin page from data/inventory.csv and data/prices.csv.
# inventory.csv: one row per photo of the first scan (6 Dec 2026), copied from the "Minifigure Inventory" sheet.
#   cond0/bald0 = as photographed, cond1/bald1 = after the swaps (8 Dec). R ready as is, M mixed parts,
#   L loose parts, S special (mini-doll, skeleton, R2-D2), D duplicate photo. bald = no hair, hat or helmet.
# batch 1 = first scan (6 Dec), batch 2 = ten new finds photographed 10 Dec (source notes PDF, 10 Dec version).
import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows = [r for r in csv.DictReader(open('data/inventory.csv', encoding='utf8')) if r['cond0'] != 'D']
figs = [[int(r['photo']), r['theme'], r['cond0'], r['bald0'] == '1', r['cond1'], r['bald1'] == '1', r['conf'], int(r['batch'])] for r in rows]
prices = [dict(key=r['key'], photos=[int(p) for p in r['photos'].split()], low=int(r['low']), high=int(r['high']), checked=r['checked'])
          for r in csv.DictReader(open('data/prices.csv', encoding='utf8'))]
# swaps shown on the page: donor photos (first scan) and the photo of the finished figure (Switches made, 6 Dec 22:35)
swaps = [dict(key='jack', from_=[6766, 6751], to='sw4'), dict(key='lantern', from_=[6803, 6740], to='sw7'),
         dict(key='monster', from_=[6737, 6794], to='sw5'), dict(key='soldier', from_=[6708, 6727], to='sw3'),
         dict(key='octan', from_=[6810, 6755], to='sw2'), dict(key='pilot', from_=[6724, 6811], to='sw0')]
for s in swaps: s['from'] = s.pop('from_')
b2img = os.path.exists('../../minifigs/img/t/7060.jpg')
json.dump(dict(b2img=b2img, figs=figs, prices=prices, swaps=swaps), open('data.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
n = [f for f in figs if f[2] in 'RM']
print('second batch photos:', b2img)
print(len(figs), 'photos;', len(n), 'assembled;', sum(f[2] == 'R' for f in n), 'ready;', sum(f[3] for f in figs if f[2] in 'RMS'), 'bald')
