"""Join the Wikipedia tower list (heights, years) with OpenStreetMap positions.
Writes data/towers.csv. Matches are by hand in MATCH (wiki name -> first OSM id);
'hf' marks a match made by height, floors and place rather than by name."""
import csv
G={'Tel Aviv','Ramat Gan','Givatayim','Bnei Brak','Petah Tikva','Bat Yam','Holon','Ramat HaSharon'}
DUP={('UC','Totzeret HaAretz 2'),('UC','EXchange Residences'),('UC','EXchange Offices')}
MATCH={
'Beyond Office Tower':'w1250693015','ToHa Tower 2':'w1551624980','Azrieli Sarona Tower':('w509799260','hf'),
'Moshe Aviv Tower':('w503369428','hf'),'Hi Tower':'w860931324','Nimrodi Tower':'w1022727142',
'EXchange Residences':'w1503813135','HaShahar Tower':'w367017464','EXchange Offices':'w1503813134',
'Midtown Office':('w488475407','hf'),'Big Fashion Glilot 1':('w1228721317','hf'),
'Azrieli Center Circular Tower':'w90723265','Dan Center Tower':('w1020207018','hf'),
'Midtown Residences':'w488475408','Hachsharat HaYishuv Tower':'w863494804','Lyfe Tower B':'w1020207014',
'Rom Tel Aviv':'w965602858','Arlozorov Young Towers 1':'w703360106','Azrieli Town Residences':'w860931325',
'Azrieli Center Triangular Tower':'w90723261','Electra Tower':'w90723266','Eden Tower':'w1097601493',
'Alon Towers 1':'w512239994','Alon Towers 2':'w512239995','Landmark Tower 1':'w501035895',
'Lighthouse Tower':'w821838660','Sapir Tower':'w699687111','Uptown Tower':'w547973643',
"HaArba'a Tower 1":'w400781725','Champion Motors Tower':'w656219149',
'Wholesale Market Tower 1':('w759386830','hf'),'Wholesale Market Tower 2':('w759386832','hf'),
'Wholesale Market Tower 3':('w1029321305','hf'),'Wholesale Market Tower 4':('w1029321306','hf'),
'Lyfe Tower A':'w1020207015','Neve Nof Tower':'w502486155','Kirya Tower':('w90843679','hf'),
'Amot Atrium Tower':'w363472882','Meier on Rothschild':'w203502495','One Tower':'w1413824344',
'Leonardo City Tower':'w90723262','W-Tower':'w90828242','Da Vinci North Tower':'w845445034',
'Da Vinci South Tower':'w845445033','Azrieli Town 1':'w860931326','Azrieli Center Square Tower':'w90723278',
'Global Towers 1':'w941847647','Arlozorov Young Towers 2':'w703360105','Park Bavli 1':'w551944647',
'Park Bavli 2':'w1032475918','Vision Tower|Tel Aviv':'w97460188','W-Prime Tower':'w456033204',
"HaArba'a Tower 2":'w400781728','Edgar 360 Tower':'w441414512','Neve Tzedek Tower':'w90837260',
'Delek Motors Tower':('w514905928','hf'),'Menora Mivtahim Tower':('w1588392714','hf'),
'BSR Tower 4':'w457311830','Yoo Tel Aviv 2':'w90723268','Pisgat Dan':'w864215138',
'Manhattan Tower':'w90837259','TOU Tower 1':'w968944681','TOU Tower 2':'w968944683',
'Tel Aviv Tower 1':'w90837256','Tel Aviv Tower 2':'w90837258','Tel Aviv Tower 3':'w307142823',
'White City Residence':'w507750447','Azorim Hof Bat Yam':('w502486938','hf'),
'Marganit Tower':('w510455843','hf'),'Vision Tower|Bat Yam':'w549397229','Time Tower':'w506502615',
'BSR Tower 3':'w402688444','First International Bank Tower':('w495737344','hf'),
'Uptown Tower 2':'w549398952','Ashdar Bat Yam':'w549399293','Ayalon Tower':('w90723271','hf'),
'Shalom Meir Tower':'w90837257','Yoo Tel Aviv 1':'w90723275','1 Rothschild Boulevard':'w91061244',
'BSR City 1':'w941847654','BSR City 2':'w944216560','BSR City 3':'w944216561','BSR City 4':'w944216562',
'Levinstein Tower':'w90843677','Tzameret Tower 1':('w90723272','hf'),'Tzameret Tower 2':('w503324642','hf'),
'Tzameret Tower 3':('w503324650','hf'),'BSR Tower 2':'w91062568','Maslawi Elite Tower':'w1562004594',
'Azrieli Spiral Tower':'w1421220023','Bavli Beresheet Tower':'w1032475917','Solelim Tower 1':'w1534839274',
'Rothschild 10':'w1551687619','Ahuzat Givatayim':'w1250693014','Landmark Tower 2':('w501035895','hf'),
'Totzeret HaAretz 1':'w596325030','H Recital Tower':'w860931335','Gibor Sport House':'w1182741435','The Park Tower':'w1250289015','East End Tower 2':('w1254526182','hf'),'Kikar HaMedina Tower 1':'w1180213994','Kikar HaMedina Tower 2':'w1180213995','Kikar HaMedina Tower 3':'w1180213996','Mazeh Tower':'w1576174331',
'Rova Ayalon Tower 1':('w1427658277','hf'),'Rova Ayalon Tower 2':('w1427658278','hf'),'Rova Ayalon Tower 3':('w1427658279','hf'),
}
O={o['osm_ids'].split(',')[0]:o for o in csv.DictReader(open('data/osm_towers_2026-12-05.psv'),delimiter='|')}
out=[];used=set()
for w in csv.DictReader(open('data/wiki_israel_2026-12-04.csv')):
    if w['city'] not in G or (w['section'],w['name']) in DUP: continue
    m=MATCH.get(w['name']+'|'+w['city']) or MATCH.get(w['name'])
    how='name'
    if isinstance(m,tuple): m,how=m
    o=O.get(m) if m else None
    if o: used.add(m)
    out.append(dict(name=w['name'],city=w['city'],status='completed' if w['section']!='UC' else 'under_construction',
        height_m=w['height_m'],floors=w['floors'],year=w['year'],use=w['use'],
        lat=o['lat'] if o else '',lon=o['lon'] if o else '',osm=m or '',match=how if o else '',
        osm_name_he=o['name_he'] if o else '',osm_height=o['height'] if o else '',src='en.wikipedia List of tallest buildings in Israel, 2026-12-04'))
ov={}
for r in csv.DictReader(open('data/overrides.csv')): ov.setdefault(r['name'],[]).append(r)
for t in out:
    for r in ov.get(t['name'],[]):
        if r['field']=='osm':
            o=O[r['value']];used.add(r['value']);t.update(osm=r['value'],lat=o['lat'],lon=o['lon'],match='override',osm_name_he=o['name_he'],osm_height=o['height'])
        else: t[r['field']]=r['value']
        t['src']+='; '+r['src']
for a in csv.DictReader(open('data/additions.csv')):
    o=O[a['osm']];used.add(a['osm'])
    out.append(dict(name=a['name'],city=a['city'],status=a['status'],height_m=a['height_m'],floors=a['floors'],year=a['year'],use=a['use'],
        lat=o['lat'],lon=o['lon'],osm=a['osm'],match='name',osm_name_he=o['name_he'],osm_height=o['height'],src=a['src']))
with open('data/towers.csv','w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=list(out[0]));wr.writeheader();wr.writerows(out)
print(len(out),'towers;',sum(1 for r in out if r['lat']),'located')
print('NOT LOCATED:',[r['name'] for r in out if not r['lat']])
extra=[o for k,o in O.items() if k not in used and o['height'] and float(o['height'])>=120]
import sys;sys.stdout.flush()
print('\nOSM 120m+ not in the Wikipedia list:')
for o in extra: print(' ',o['osm_ids'].split(',')[0],o['lat'],o['lon'],o['name_he'] or '-',o['name_en'] or '-',o['height'],o['levels'])
