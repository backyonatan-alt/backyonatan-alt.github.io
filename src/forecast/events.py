# Two big storms of Dec 2025: what each model forecast for those days, N days ahead, vs the IMS event totals.
# Run: python3 src/forecast/events.py <raw_dir>
# "N days ahead" = each day's rain as forecast N days before that day. Days are UTC days.
import json, sys, csv, os
D = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
CITY = {'Tel Aviv Coast': 'tel_aviv', 'Jerusalem Center': 'jerusalem', 'Jerusalem': 'jerusalem', 'Beer Sheva': 'beer_sheva'}
M = ['ecmwf_ifs025', 'ecmwf_aifs025_single', 'gfs_seamless', 'icon_seamless']
for r in csv.DictReader(open(os.path.join(H, 'data', 'ims_event_rain.csv'))):
    print('\n== %s, %s (%s to %s): measured %s mm' % (r['station'], r['event'], r['start'], r['end'], r['rain_mm']))
    for m in M:
        h = json.load(open('%s/%s_%s_2025-10.json' % (D, CITY[r['station']], m)))['hourly']
        row = []
        for L in range(1, 8):
            v = [x for t, x in zip(h['time'], h.get('precipitation_previous_day%d' % L) or []) if r['start'] <= t[:10] <= r['end']]
            row.append('   -' if not v or any(x is None for x in v) else '%4d' % round(sum(v)))
        print('  %-22s days ahead 1..7: %s' % (m, ' '.join(row)))
