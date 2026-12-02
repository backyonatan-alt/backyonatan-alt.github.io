# Downloads archived rain forecasts (1 to 7 days ahead) per model from Open-Meteo's Previous Runs API.
# Run: python3 src/forecast/fetch.py <out_dir>
# Writes one raw JSON per city, model and winter, plus a coverage table on screen.
# Source: https://open-meteo.com/en/docs/previous-runs-api (CC BY 4.0). Archive starts January 2024.
import sys, os, json, time, urllib.request, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else 'raw'
os.makedirs(OUT, exist_ok=True)
CITIES = {'tel_aviv': (32.08, 34.78), 'jerusalem': (31.78, 35.22), 'beer_sheva': (31.25, 34.80)}
# Model ids as I understand them from the docs. Not yet checked against a live reply:
# the coverage table below shows which ones came back with numbers.
MODELS = ['ecmwf_ifs025', 'ecmwf_aifs025_single', 'gfs_seamless', 'icon_seamless']
WINTERS = [('2024-01-01', '2024-04-30'), ('2024-10-01', '2025-04-30'),
           ('2025-10-01', '2026-04-30'), ('2026-10-01', '2026-11-30')]
VARS = ['precipitation'] + ['precipitation_previous_day%d' % d for d in range(1, 8)]
BASE = 'https://previous-runs-api.open-meteo.com/v1/forecast?'

for city, (lat, lon) in CITIES.items():
    for model in MODELS:
        for a, b in WINTERS:
            path = os.path.join(OUT, '%s_%s_%s.json' % (city, model, a[:7]))
            if not os.path.exists(path):
                q = urllib.parse.urlencode(dict(latitude=lat, longitude=lon, start_date=a, end_date=b,
                                                hourly=','.join(VARS), models=model, timezone='GMT'))
                try:
                    body = urllib.request.urlopen(BASE + q, timeout=60).read()
                except Exception as e:
                    print('%-11s %-22s %s  FAILED %s' % (city, model, a[:7], getattr(e, 'code', e)))
                    continue
                open(path, 'wb').write(body)
                time.sleep(1)
            h = json.load(open(path)).get('hourly', {})
            cov = ' '.join('%5d' % sum(v is not None for v in h.get(k, [])) for k in VARS)
            print('%-11s %-22s %s  hours with a value, day 0..7: %s' % (city, model, a[:7], cov))
