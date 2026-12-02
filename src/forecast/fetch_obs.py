# Downloads measured daily rain from NOAA GHCN-Daily for the stations nearest the three cities.
# Run: python3 fetch_obs.py <out_dir>
# It reads NOAA's own station inventory, so no station id is guessed here.
# It prints which stations it found, how far they are, and how many rain days each has per winter.
import sys, os, math, csv, io, urllib.request

OUT = sys.argv[1] if len(sys.argv) > 1 else 'obs'
os.makedirs(OUT, exist_ok=True)
CITIES = {'tel_aviv': (32.08, 34.78), 'jerusalem': (31.78, 35.22), 'beer_sheva': (31.25, 34.80)}
INV = 'https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-inventory.txt'
CSV = 'https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/%s.csv'
WINTERS = [('2024-10-01', '2025-04-30'), ('2025-10-01', '2026-04-30'), ('2026-10-01', '2026-11-30')]

def get(url, path):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={'User-Agent': 'data-stories-forecast-check'})
        open(path, 'wb').write(urllib.request.urlopen(req, timeout=180).read())
    return open(path, encoding='utf8', errors='replace').read()

def km(a, b):
    return 111.2 * math.hypot(a[0] - b[0], (a[1] - b[1]) * math.cos(math.radians(a[0])))

try:
    inv = get(INV, os.path.join(OUT, 'ghcnd-inventory.txt'))
except Exception as e:
    sys.exit('Could not download the NOAA inventory: %s' % e)

st = {}
for ln in inv.splitlines():
    p = ln.split()
    if len(p) == 6 and p[3] == 'PRCP' and 29 < float(p[1]) < 34 and 34 < float(p[2]) < 36:
        st[p[0]] = (float(p[1]), float(p[2]), int(p[4]), int(p[5]))
print('stations with rain in the area: %d, of them reporting in 2025 or later: %d'
      % (len(st), sum(v[3] >= 2025 for v in st.values())))

for city, pos in CITIES.items():
    near = sorted((km(pos, v[:2]), k) for k, v in st.items() if v[3] >= 2025)[:3]
    if not near:
        print('%-11s no station reporting since 2025' % city)
    for d, sid in near:
        try:
            body = get(CSV % sid, os.path.join(OUT, sid + '.csv'))
        except Exception as e:
            print('%-11s %s  %.0f km  FAILED %s' % (city, sid, d, getattr(e, 'code', e)))
            continue
        rows = list(csv.DictReader(io.StringIO(body)))
        name = rows[0].get('NAME', '') if rows else ''
        have = {r['DATE']: r.get('PRCP', '').strip() for r in rows}
        last = max((k for k, v in have.items() if v), default='none')
        cov = []
        for a, b in WINTERS:
            days = [v for k, v in have.items() if a <= k <= b and v]
            cov.append('%s: %3d days, %4.0f mm' % (a[:7], len(days), sum(float(x) for x in days) / 10))
        print('%-11s %s  %4.0f km  last rain value %s  %s | %s' % (city, sid, d, last, name[:28], ' | '.join(cov)))
