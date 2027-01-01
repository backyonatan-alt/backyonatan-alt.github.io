"""Do Israel's World Championship medals predict its Olympic medals?

Unit = an Olympic "slot": one Games x one Olympic event where Israel won at least one
Worlds medal in the cycle before those Games. Outcome = did Israel win an Olympic medal
in that event. Using slots, not athletes, avoids the one-per-nation selection problem
(three Israeli women can medal at the iQFOiL Worlds, only one goes).
Data: worlds_isr.csv (Yonatan's medals_table_v12, Olympic events only, no open weight,
no single apparatus in rhythmic, no short course) and olympics_isr.csv.
Run: python3 analyze.py
"""
import csv, os
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__))
GAMES = [1984, 1988, 1992, 1996, 2000, 2004, 2008, 2012, 2016, 2021, 2024, 2028]
AFTER_GAMES = {66}  # 2024 track Worlds (Oct) came after Paris, counts toward 2028
RANK = {'G': 3, 'S': 2, 'B': 1}

def games_for(row):
    y = int(row['year'])
    if int(row['n']) in AFTER_GAMES: y += 1
    return next(g for g in GAMES if g >= y)

W = [r for r in csv.DictReader(open(f'{H}/worlds_isr.csv')) if r['slot'] != 'winter']
O = list(csv.DictReader(open(f'{H}/olympics_isr.csv')))
omed = {(int(r['games']), r['slot']): r for r in O}

slots = defaultdict(list)
for r in W: slots[(games_for(r), r['slot'])].append(r)

rows = []
for (g, s), rs in sorted(slots.items()):
    o = omed.get((g, s))
    gy = g
    rows.append(dict(games=g, slot=s, n=len(rs), best=max(rs, key=lambda r: RANK[r['medal']])['medal'],
                     last=max(int(r['year']) for r in rs), recent=any(int(r['year']) >= gy - 1 for r in rs),
                     who=', '.join(sorted({r['athlete'] for r in rs})),
                     om=o['medal'] if o else '-'))

past = [r for r in rows if r['games'] <= 2024]
def rate(lbl, sub):
    m = sum(r['om'] != '-' for r in sub); g = sum(r['om'] == 'G' for r in sub)
    print(f'  {lbl:<34} {m:>2}/{len(sub):<3} medal {m/len(sub):>4.0%}   gold {g}/{len(sub)}' if sub else f'  {lbl}: none')

print('All slots, by Games:')
for r in rows:
    print(f"  {r['games']} {r['slot']:<10} worlds medals {r['n']} best {r['best']}  -> OG {r['om']:<2} {r['who']}")
print('\nRates, 1984-2024 Games:')
rate('all slots', past)
rate('best Worlds medal = gold', [r for r in past if r['best'] == 'G'])
rate('best Worlds medal = silver/bronze', [r for r in past if r['best'] != 'G'])
rate('2+ Worlds medals in the cycle', [r for r in past if r['n'] >= 2])
rate('1 Worlds medal in the cycle', [r for r in past if r['n'] == 1])
rate('medal in Games year or year before', [r for r in past if r['recent']])
rate('only earlier in the cycle', [r for r in past if not r['recent']])
rate('Games 1984-2016', [r for r in past if r['games'] <= 2016])
rate('Games 2021-2024', [r for r in past if r['games'] >= 2021])
bysport = defaultdict(list)
for r in past: bysport[r['slot'].rstrip('0123456789MWp').replace('Mix','').replace('Group','').replace('AA','') or r['slot']].append(r)
print('\nBy sport:')
for k, v in sorted(bysport.items(), key=lambda kv: -len(kv[1])): rate(k, v)

print('\nOlympic medals 1992-2024 and whether a Worlds medal came first:')
have = {(r['games'], r['slot']) for r in rows}
hit = 0
for r in O:
    ok = (int(r['games']), r['slot']) in have; hit += ok
    print(f"  {r['games']} {r['medal']} {r['athlete']:<16} {'yes' if ok else 'NO Worlds medal in cycle'}")
print(f'  {hit}/{len(O)} had one')
print('\nLA 2028 slots so far (Worlds 2024 after Paris to 2026):')
for r in rows:
    if r['games'] == 2028: print(f"  {r['slot']:<10} {r['n']} medals best {r['best']}  {r['who']}")
