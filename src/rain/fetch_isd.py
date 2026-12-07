# Hourly "was it raining" at Ben Gurion (LLBG) and Heathrow (EGLL), from NOAA ISD (Integrated Surface Database).
# Source: s3://noaa-global-hourly-pds/<year>/<station>.csv, 1973 to Aug 2025 (ISD stops there).
# An hour counts as wet when any report in it shows precipitation at the station:
#   the METAR present-weather group (RA, DZ, SN, GR, GS, PL, SG, UP, also as SH.. or TS..; VC.. and trend groups ignored),
#   or, for reports without METAR text (before about 2011), ISD's MW1 present-weather code 50-99 (except 98, duststorm).
# Hours are local (Asia/Jerusalem, Europe/London). Output: data/hours_<ICAO>.csv  date,obs_mask,wet_mask
#   (24-bit masks: bit h set = local hour h had a report / had rain).
# python3 src/rain/fetch_isd.py
import csv, io, os, re, sys, urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
csv.field_size_limit(10**7)
ST = {'LLBG': ('40180099999', 'Asia/Jerusalem'), 'EGLL': ('03772099999', 'Europe/London')}
Y0, Y1 = 1973, 2025
TREND = re.compile(r' (TEMPO|BECMG|NOSIG|RMK|RE[A-Z]{2,})')
WX = [re.compile(r'^[-+]?(SH|TS|FZ)?(RA|DZ|SN|GR|GS|PL|SG|UP)+$'), re.compile(r'^[-+]?(SH|TS)(RA|DZ|SN|GR|GS|PL)+')]

def wet_metar(m):
    m = TREND.split(m)[0]
    return any(p.match(t) for t in m.split() for p in WX)

def year(st, y):
    url = f'https://noaa-global-hourly-pds.s3.amazonaws.com/{y}/{ST[st][0]}.csv'
    try:
        raw = urllib.request.urlopen(url, timeout=120).read().decode('utf8', 'replace')
    except Exception as e:
        print(st, y, 'fail', e, file=sys.stderr); return []
    tz = ZoneInfo(ST[st][1]); out = []
    for r in csv.DictReader(io.StringIO(raw)):
        t = datetime.fromisoformat(r['DATE']).replace(tzinfo=timezone.utc).astimezone(tz)
        wet = False
        mw = r.get('MW1') or ''
        if mw[:2].isdigit() and 50 <= int(mw[:2]) <= 99 and int(mw[:2]) != 98: wet = True
        rem = r.get('REM') or ''
        k = rem.find('METAR')
        if k >= 0 and wet_metar(rem[k + 6:]): wet = True
        out.append((t.strftime('%Y-%m-%d'), t.hour, wet))
    return out

for st in ST:
    days = {}
    with ThreadPoolExecutor(8) as ex:
        for rows in ex.map(lambda y: year(st, y), range(Y0, Y1 + 1)):
            for d, h, w in rows:
                o = days.setdefault(d, [0, 0]); o[0] |= 1 << h
                if w: o[1] |= 1 << h
    with open(f'data/hours_{st}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['date', 'obs_mask', 'wet_mask'])
        for d in sorted(days):
            if d[:4] >= str(Y0): w.writerow([d, days[d][0], days[d][1]])
    print(st, len(days))
