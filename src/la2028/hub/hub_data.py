"""Data for the LA 2028 hub prototype (judo only for now).

Reads the judo engine in ../judo (contests.csv, placings.csv, elo.py, sim.py, odds.json) and writes hub.json:
  meter    Israel's expected judo medals and chance of at least one, now and month by month since Paris
  judoka   every Israeli in the top 40 of a weight: rating history, seed line, results, fights, rivals, odds
python3 src/la2028/hub/hub_data.py
"""
import csv, json, os, sys
from collections import defaultdict
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'judo'))
from elo import Ratings, load, d
from backtest import WEIGHTS, entrants
from sim import simulate
from odds import ACTIVE_MONTHS, SIGMA

J = os.path.join(HERE, '..', 'judo')
ODDS = json.load(open(os.path.join(J, 'odds.json')))
HE = {'ASHPIZ Izhak': 'יצחק אשפיז', 'PRIMO Gefen': 'גפן פרימו', 'SHEMESH Inbal': 'ענבל שמש', 'PRIMO Kerem': 'כרם פרימו',
      'SHARIR Gili': 'גילי שריר', 'GOSHEN Maya': 'מאיה גושן', 'LANIR Inbar': 'ענבר לניר', 'HERSHKO Raz': 'רז הרשקו',
      'MISHINER Yuli Alma': 'יולי עלמה מישינר'}
EN = {k: ' '.join(k.split()[1:]) + ' ' + k.split()[0].title() for k in HE}
MONTH_SIMS = 3000


def field_at(R, w, on, N):
    act = [(R.get(p, w, on), p) for (p, ww) in R.r if ww == w and R.months_idle((p, w), on) <= ACTIVE_MONTHS]
    act.sort(reverse=True)
    best = {}
    for r, p in act:
        best.setdefault(R.nat[p], (p, r))
    return act, sorted(best.values(), key=lambda x: -x[1])[:N]


def main():
    rows = load()
    today = rows[-1]['d']
    paris = entrants(rows, '2653')
    NW = {w: len(paris[w]) for w in WEIGHTS}
    isr = {a['pid']: a for a in ODDS['israel']['athletes']}
    W = {a['pid']: a['weight'] for a in isr.values()}
    # month ends from Paris to now, plus today
    months = []
    y, m = 2024, 8
    while date(y, m, 1) <= today:
        months.append(date(y, m, 1)); m += 1
        if m == 13: y, m = y + 1, 1
    R = Ratings()
    hist = defaultdict(list)       # pid -> [[date, rating]] in their LA weight
    seed = defaultdict(list)       # weight -> [[month, 8th best rating]]
    meter = []
    mi = 0
    month_starts = [date(yy, mm, 1) for yy in range(2012, 2027) for mm in range(1, 13)]
    si = 0
    for row in rows:
        while si < len(month_starts) and row['d'] >= month_starts[si]:
            on = month_starts[si]
            for w in set(W.values()):
                act = sorted((R.get(p, w, on) for (p, ww) in R.r if ww == w and R.months_idle((p, w), on) <= ACTIVE_MONTHS), reverse=True)
                if len(act) >= 8:
                    seed[w].append([str(on)[:7], round(act[7])])
            si += 1
        while mi < len(months) and row['d'] >= months[mi]:
            meter.append(month_point(R, months[mi], NW, isr)); mi += 1
        R.fight(row)
        for pid in (row['winner_id'], row['loser_id']):
            if pid in W and row['weight'] == W[pid]:
                hist[pid].append([row['date'], round(R.r[(pid, row['weight'])])])
    last = month_point(R, today, NW, isr)
    last.update(exp=ODDS['israel']['expected_medals'], one=ODDS['israel']['at_least_one'])  # the 40,000-run figures
    meter.append(last)
    # results: placings at events, and every fight
    plc = defaultdict(list)
    for r in csv.DictReader(open(os.path.join(J, 'placings.csv'))):
        if r['person_id'] in isr:
            plc[r['person_id']].append([r['date'], r['event'], r['tier'], r['weight'], int(r['place'])])
    fights = defaultdict(list)
    for r in rows:
        for me, op, won in ((r['winner_id'], r['loser_id'], 1), (r['loser_id'], r['winner_id'], 0)):
            if me in isr:
                fights[me].append([r['date'], r['event'], r['tier'], r['weight'], r['round'],
                                   r['loser'] if won else r['winner'], r['loser_nat'] if won else r['winner_nat'], won, op])
    out = []
    for pid, a in isr.items():
        w = a['weight']
        field = ODDS['weights'][w]
        top = sorted(field, key=lambda x: -x['rating'])[:12]
        fl = fights[pid]
        h2h = {}
        for x in top:
            vs = [f for f in fl if f[8] == x['pid']]
            if vs: h2h[x['pid']] = [sum(f[7] for f in vs), len(vs) - sum(f[7] for f in vs)]
        last2 = [f for f in fl if f[0] >= '2024-09-01']
        out.append(dict(pid=pid, name=a['name'], en=EN[a['name']], he=HE[a['name']], weight=w, rating=a['rating'],
                        rank=a['rank'], no1=a['israel_no1'], medal=a['medal'], gold=a['gold'], fights_n=len(fl),
                        won_since_paris=[sum(f[7] for f in last2), len(last2)],
                        hist=hist[pid], seed=[s for s in seed[w] if s[0] >= '2016-01'],
                        placings=sorted(plc[pid], reverse=True), fights=[f[:8] for f in sorted(fl, reverse=True)[:40]],
                        rivals=[dict(name=x['name'], nat=x['nat'], rating=x['rating'], medal=x['medal'], gold=x['gold'],
                                     h2h=h2h.get(x['pid'])) for x in top]))
    out.sort(key=lambda x: -x['medal'])
    json.dump(dict(as_of=str(today), meter=meter, judoka=out), open(os.path.join(HERE, 'hub.json'), 'w'), ensure_ascii=False)
    print('as of', today, 'judoka', len(out), 'meter', [(m['m'], m['exp']) for m in meter][-6:])


def month_point(R, on, NW, isr):
    """Israel's judo medal outlook as of `on`: each weight's best active Israeli in the top 40 as the entry."""
    exp, none, per = 0.0, 1.0, {}
    for w in WEIGHTS:
        act, field = field_at(R, w, on, NW[w])
        il = [(p, r) for r, p in act[:40] if R.nat[p] == 'ISR']
        if not il: continue
        p, r = il[0]
        f2 = [x for x in field if R.nat[x[0]] != 'ISR']
        f2 = sorted(f2 + [(p, r)], key=lambda x: -x[1])[:NW[w]]
        if all(x[0] != p for x in f2): f2 = f2[:-1] + [(p, r)]
        s = simulate(f2, MONTH_SIMS, seed=7, sigma=SIGMA)[p][3]
        exp += s; none *= 1 - s; per[w] = [R.name[p], round(s, 3)]
    return dict(m=str(on)[:7] if on.day == 1 else str(on), exp=round(exp, 2), one=round(1 - none, 3), per=per)


if __name__ == '__main__':
    main()
