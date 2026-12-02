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

# Summary over all events and stations: total forecast vs total measured, and average miss, per days ahead.
rows = list(csv.DictReader(open(os.path.join(H, 'data', 'ims_event_rain.csv'))))
meas = sum(float(r['rain_mm']) for r in rows)
print('\n== all %d cases together. Measured total: %d mm' % (len(rows), meas))
out = {}
for m in M:
    tot = []; miss = []
    for L in range(1, 8):
        s = 0; e = 0; ok = True
        for r in rows:
            h = json.load(open('%s/%s_%s_2025-10.json' % (D, CITY[r['station']], m)))['hourly']
            v = [x for t, x in zip(h['time'], h.get('precipitation_previous_day%d' % L) or []) if r['start'] <= t[:10] <= r['end']]
            if not v or any(x is None for x in v): ok = False; break
            s += sum(v); e += abs(sum(v) - float(r['rain_mm']))
        tot.append(round(s) if ok else None); miss.append(round(e / len(rows), 1) if ok else None)
    out[m] = dict(total=tot, avg_miss=miss)
    print('  %-22s total by days ahead 1..7: %s' % (m, ' '.join('%4s' % ('-' if x is None else x) for x in tot)))
    print('  %-22s avg miss per case, mm:    %s' % ('', ' '.join('%4s' % ('-' if x is None else x) for x in miss)))
json.dump(dict(measured_total=meas, cases=len(rows), models=out), open(os.path.join(H, 'events_summary.json'), 'w'), indent=1)
