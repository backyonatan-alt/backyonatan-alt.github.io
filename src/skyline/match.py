import csv, re, difflib, sys
G={'Tel Aviv','Ramat Gan','Givatayim','Bnei Brak','Petah Tikva','Bat Yam','Holon','Ramat HaSharon'}
W=[r for r in csv.DictReader(open('data/wiki_israel_2026-12-04.csv')) if r['city'] in G]
O=list(csv.DictReader(open('data/osm_towers_2026-12-05.psv'),delimiter='|'))
def norm(s): return re.sub(r'[^a-z0-9 ]','',s.lower().replace('tower','').replace('towers','').replace('  ',' ')).strip()
for w in W:
    best=max(O,key=lambda o:difflib.SequenceMatcher(None,norm(w['name']),norm(o['name_en'])).ratio())
    sc=difflib.SequenceMatcher(None,norm(w['name']),norm(best['name_en'])).ratio()
    print(f"{sc:.2f}|{w['section']}|{w['name']}|{w['city']}|{w['height_m']}|{w['year']}|| {best['osm_ids'].split(',')[0]}|{best['name_en']}|{best['name_he']}|{best['height']}")
