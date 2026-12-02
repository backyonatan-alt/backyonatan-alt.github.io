# Writes data.json for the page from the raw forecast files and the IMS tables in data/.
# Run: python3 src/forecast/prep.py <raw_dir>   (raw files come from fetch.py and are not in the repo)
import json, sys, csv, os, collections
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
M = ['ecmwf_aifs025_single', 'ecmwf_ifs025', 'gfs_seamless', 'icon_seamless']
KEY = {'ecmwf_aifs025_single': 'ai', 'ecmwf_ifs025': 'ifs', 'gfs_seamless': 'gfs', 'icon_seamless': 'icon'}
MAXLEAD = {'ai': 7, 'ifs': 7, 'gfs': 4, 'icon': 4}   # GFS and ICON beyond 4 days are not usable, see README
CITY = {'Tel Aviv Coast': 'tel_aviv', 'Jerusalem Center': 'jerusalem', 'Jerusalem': 'jerusalem', 'Beer Sheva': 'beer_sheva'}
raw = {}
def hourly(c, m):
    if (c, m) not in raw: raw[(c, m)] = json.load(open('%s/%s_%s_2025-10.json' % (D, c, m)))['hourly']
    return raw[(c, m)]
cases = []
for r in csv.DictReader(open(os.path.join(H, 'data', 'ims_event_rain.csv'))):
    c = CITY[r['station']]; f = {}
    for m in M:
        h = hourly(c, m); row = []
        for L in range(1, MAXLEAD[KEY[m]] + 1):
            v = [x for t, x in zip(h['time'], h['precipitation_previous_day%d' % L]) if r['start'] <= t[:10] <= r['end']]
            assert v and all(x is not None for x in v), (c, m, L, r['event'])
            row.append(round(sum(v), 1))
        f[KEY[m]] = row
    cases.append(dict(city=c, event=r['event'], measured=float(r['rain_mm']), f=f))
meas = sum(c['measured'] for c in cases)
summ = {}
for k in KEY.values():
    n = MAXLEAD[k]
    summ[k] = dict(total=[round(sum(c['f'][k][L] for c in cases)) for L in range(n)],
                   miss=[round(sum(abs(c['f'][k][L] - c['measured']) for c in cases) / len(cases), 1) for L in range(n)])
obs = collections.defaultdict(float)
for r in csv.DictReader(open(os.path.join(H, 'data', 'ims_monthly_rain.csv'))): obs[r['station']] += float(r['rain_mm'])
season = {}
for st, c in [('Tel Aviv Coast', 'tel_aviv'), ('Jerusalem Center', 'jerusalem'), ('Beer Sheva', 'beer_sheva')]:
    row = dict(measured=round(obs[st]))
    for m in M:
        h = hourly(c, m)
        row[KEY[m]] = round(sum(x for t, x in zip(h['time'], h['precipitation_previous_day1']) if '2025-10' <= t[:7] <= '2026-04' and x is not None))
    season[c] = row
out = dict(cases=cases, measured_total=round(meas), n=len(cases), avg_storm=round(meas / len(cases)), summary=summ, season=season)
json.dump(out, open(os.path.join(H, 'data.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('cases', len(cases), 'measured', round(meas)); print(json.dumps(summ)); print(json.dumps(season))
