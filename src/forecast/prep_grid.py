# Writes grid.json for the playable map: forecast rain per grid cell, per storm, model and days ahead,
# plus measured storm totals at IMS stations that could be placed on the map.
# Run: python3 src/forecast/prep_grid.py <grid_dir> <bycode2023.xlsx>
# Stations are placed at the locality of the same name (CBS localities file). A station with no matching
# locality is dropped, never guessed. Needs: pip install openpyxl pyproj
import json, sys, os, csv, re, collections
import openpyxl
from pyproj import Transformer
G, X = sys.argv[1], sys.argv[2]; H = os.path.dirname(os.path.abspath(__file__))
EV = {'Byron': ('byron', '2025-12-07', '2025-12-12'), 'Dec 26-29': ('dec26', '2025-12-26', '2025-12-29'), 'Jan 12-13': ('jan12', '2026-01-12', '2026-01-13')}
MOD = {'ai': 'ecmwf_aifs025_single', 'ifs': 'ecmwf_ifs025'}
norm = lambda s: re.sub(r'[^A-Z]', '', s.upper())
ws = openpyxl.load_workbook(X, read_only=True, data_only=True).active
it = ws.iter_rows(values_only=True); Hd = next(it); itm = Transformer.from_crs(2039, 4326, always_xy=True)
loc = {}
for r in it:
    d = dict(zip(Hd, r))
    if not d.get('קואורדינטות'): continue
    s = str(int(d['קואורדינטות'])); lon, lat = itm.transform(int(s[:6]), int(s[6:]))
    for k in (d.get('תעתיק'), d.get('שם יישוב באנגלית')):
        if k: loc.setdefault(norm(str(k)), (round(lat, 3), round(lon, 3), d['שם יישוב'].strip(), str(d.get('שם יישוב באנגלית') or d.get('תעתיק') or '').strip().title()))
ALIAS = {'Jerusalem': 'JERUSALEM', 'Jerusalem Center': 'JERUSALEM', 'Tel Aviv Coast': 'TEL AVIV - YAFO', 'Beer Sheva': "BE'ER SHEVA",
         'Haifa (Port)': 'HAIFA', 'Zefat Har Kenaan': 'ZEFAT', 'Afula Nir HaEmek': 'AFULA', 'Eilat': 'ELAT',
         'Rishon Lezion': 'RISHON LEZIYYON', 'Zichron Yaakov': "ZIKHRON YA'AQOV", 'Ashkelon Port': 'ASHQELON', 'Ashkelon': 'ASHQELON',
         'Karmiel': "KARMI'EL", "Ma'ale Adumim": "MA'ALE ADUMMIM", 'Qarne Shomron': 'QARNE SHOMERON', 'Kedumim': 'QEDUMIM',
         'Tzur Hadassa': 'ZUR HADASSA', 'Deir Hana': 'DEIR HANNA', 'Gan Shmuel': "GAN SHEMU'EL", 'Gan Shemuel': "GAN SHEMU'EL",
         'Beit Kama': 'BET QAMA', 'Beit Qama': 'BET QAMA', 'Bet Kama': 'BET QAMA', 'Ein Carmel': 'EN KARMEL', 'En Carmel': 'EN KARMEL',
         'Amikam': 'AMMIQAM', 'Azrikam': 'AZRIQAM', 'Shavei Zion': 'SHAVE ZIYYON', 'Elkana': 'ELQANA', 'Psagot': 'PESAGOT',
         'Yodfat': 'YODEFAT', 'Ginosar': 'GINNOSAR', "Be'er Tuvia": "BE'ER TOVIYYA", 'Nizanim': 'NIZZANIM', 'Nir Galim': 'NIR GALLIM',
         'Timorim': 'TIMMORIM', "Masu'ot Yitzhak": "MASSU'OT YIZHAQ", 'Beit Meir': "BET ME'IR", 'Neve Tzuf': 'NEVE TSUF',
         'Talmei Yaffe': 'TALME YAFE', 'Kedma': 'QEDMA', "Ma'ayan Zevi": "MA'YAN ZEVI", 'Mikve Yisrael': "MIQWE YISRA'EL",
         'Kadima': 'QADIMA-ZORAN', 'Binyamina': "BINYAMINA-GIV'AT ADA", 'Pardes Hanna': 'PARDES HANNA-KARKUR',
         'Nir David': 'NIR DAWID (TEL AMAL)', 'Kefar Hasidim': 'KEFAR HASIDIM ALEF'}
out = {}; dropped = collections.Counter()
st = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(H, 'data', 'ims_event_stations.csv'))):
    k = norm(ALIAS.get(r['station'], r['station']))
    if k in loc: st[r['event']].append([loc[k][2], loc[k][0], loc[k][1], float(r['rain_mm']), loc[k][3]])   # Hebrew name, lat, lon, mm, English name
    else: dropped[r['station']] += 1
for ev, (f, a, b) in EV.items():
    o = dict(stations=st[ev], f={})
    for key, m in MOD.items():
        rows = json.load(open('%s/%s_%s.json' % (G, f, m))); cells = {}
        for r in rows:
            c = (round(r['latitude'], 2), round(r['longitude'], 2)); h = r['hourly']
            cells[c] = [round(sum(x for t, x in zip(h['time'], h['precipitation_previous_day%d' % L]) if a <= t[:10] <= b), 1) for L in range(1, 8)]
        if 'cells' not in o: o['cells'] = sorted(cells)
        assert o['cells'] == sorted(cells)
        o['f'][key] = [[cells[c][L] for c in o['cells']] for L in range(7)]
    out[ev] = o
    print(ev, 'cells', len(o['cells']), 'stations placed', len(st[ev]))
print('stations not placed (dropped):', ', '.join(sorted(dropped)))
json.dump(out, open(os.path.join(H, 'grid.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('grid.json', os.path.getsize(os.path.join(H, 'grid.json')))
