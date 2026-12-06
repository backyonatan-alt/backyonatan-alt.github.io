# Daily rain (mm) from NOAA GHCN-Daily: s3://noaa-ghcn-pds/csv/by_station/<id>.csv, PRCP, rows with a quality flag dropped.
#   ISE00105694 Bet Dagan (Israel Meteorological Service station next to Tel Aviv, 1962 on)
#   UKE00107650 Heathrow (Met Office, 1960 on)
#   IS000002011 Tel Aviv Reading (1939-1999), for the long Tel Aviv record
# Output: data/daily_<id>.csv  date,mm
import csv, os, urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for s in ['ISE00105694', 'UKE00107650', 'IS000002011']:
    raw = urllib.request.urlopen(f'https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/{s}.csv', timeout=120).read().decode()
    rows = []
    for p in csv.reader(raw.splitlines()):
        if len(p) > 5 and p[2] == 'PRCP' and not p[5]:
            rows.append((f'{p[1][:4]}-{p[1][4:6]}-{p[1][6:]}', int(p[3]) / 10))
    with open(f'data/daily_{s}.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['date', 'mm']); w.writerows(sorted(rows))
    print(s, len(rows), rows[0][0] if rows else '', max(rows)[0] if rows else '')
