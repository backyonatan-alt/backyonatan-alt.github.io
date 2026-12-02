# Downloads rain forecasts for a grid of points over Israel, for three storms, 1 to 7 days ahead.
# For the playable map. Run: python3 fetch_grid.py <out_dir>
# Two models only (ECMWF IFS and AIFS): the other two are not usable beyond 4 days, see README.
import sys, os, json, time, urllib.request, urllib.parse, urllib.error

OUT = sys.argv[1] if len(sys.argv) > 1 else 'grid'
os.makedirs(OUT, exist_ok=True)
LATS = [29.5 + 0.25 * i for i in range(16)]      # 29.5 .. 33.25
LONS = [34.25 + 0.25 * i for i in range(7)]      # 34.25 .. 35.75
PTS = [(a, o) for a in LATS for o in LONS]
MODELS = ['ecmwf_ifs025', 'ecmwf_aifs025_single']
STORMS = {'byron': ('2025-12-06', '2025-12-13'), 'dec26': ('2025-12-25', '2025-12-30'), 'jan12': ('2026-01-11', '2026-01-14')}
VARS = ','.join('precipitation_previous_day%d' % d for d in range(1, 8))
BASE = 'https://previous-runs-api.open-meteo.com/v1/forecast?'
N = 16

def get(url):
    for wait in (0, 20, 60, 120):
        time.sleep(wait)
        try:
            return urllib.request.urlopen(url, timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            print('  rate limit, waiting')
    raise SystemExit('Still rate limited. Run the same command again in an hour, it continues where it stopped.')

for name, (a, b) in STORMS.items():
    for m in MODELS:
        path = os.path.join(OUT, '%s_%s.json' % (name, m))
        if not os.path.exists(path):
            rows = []
            for i in range(0, len(PTS), N):
                part = PTS[i:i + N]
                q = urllib.parse.urlencode(dict(latitude=','.join('%.2f' % p[0] for p in part), longitude=','.join('%.2f' % p[1] for p in part),
                                                start_date=a, end_date=b, hourly=VARS, models=m, timezone='GMT', cell_selection='nearest'), safe=',')
                r = json.loads(get(BASE + q)); rows += r if isinstance(r, list) else [r]
                time.sleep(1.5)
            json.dump(rows, open(path, 'w'))
        rows = json.load(open(path))
        cells = {(round(r['latitude'], 2), round(r['longitude'], 2)) for r in rows}
        full = sum(1 for r in rows if all(v is not None for v in r['hourly']['precipitation_previous_day7']))
        print('%-6s %-22s points %3d, distinct grid cells %3d, points with full 7-day-ahead data %3d' % (name, m, len(rows), len(cells), full))
