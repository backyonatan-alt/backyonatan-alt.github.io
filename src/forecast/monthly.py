# Model monthly rain totals vs the Meteorological Service monthly tables, winter 2025-26.
# Run: python3 src/forecast/monthly.py <raw_dir>
# Monthly only. It says which model is in the right ballpark, not who called a given rainy day.
import json, sys, csv, os, collections
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
PAIR = {'tel_aviv': 'Tel Aviv Coast', 'jerusalem': 'Jerusalem Center', 'beer_sheva': 'Beer Sheva'}
M = ['ecmwf_ifs025', 'ecmwf_aifs025_single', 'gfs_seamless', 'icon_seamless']
obs = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(H, 'data', 'ims_monthly_rain.csv'))):
    obs[r['station']][r['month']] = float(r['rain_mm'])
months = ['2025-10', '2025-11', '2025-12', '2026-01', '2026-02', '2026-03', '2026-04']
def mon(c, m, L):
    h = json.load(open('%s/%s_%s_2025-10.json' % (D, c, m)))['hourly']
    k = 'precipitation' if L == 0 else 'precipitation_previous_day%d' % L
    out = collections.defaultdict(float); miss = collections.Counter()
    for t, v in zip(h['time'], h[k]):
        if v is None: miss[t[:7]] += 1
        else: out[t[:7]] += v
    return out, miss
for c, st in PAIR.items():
    o = obs[st]
    print('\n== %s vs %s. Measured: %s | season %d' % (c, st, ' '.join('%4d' % o[x] for x in months), sum(o[x] for x in months)))
    for L in (1, 3):
        for m in M:
            f, miss = mon(c, m, L)
            mae = sum(abs(f[x] - o[x]) for x in months) / len(months)
            tot = sum(f[x] for x in months)
            print(' %d day ahead %-22s %s | season %4d (%+4d%%) | avg monthly miss %3.0f mm%s' % (
                L, m, ' '.join('%4d' % f[x] for x in months), tot, round(100 * (tot / sum(o.values()) - 1)), mae,
                ' | missing hours %d' % sum(miss.values()) if sum(miss.values()) else ''))
