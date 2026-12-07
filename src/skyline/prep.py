"""data/towers.csv -> data.json for the page. Gush Dan cities only (Ramat HaSharon left out).
Hebrew names: OSM name:he where it is the tower's own name, else HE below (Hebrew spelling of the tower's name)."""
import csv, json
CITY={'Tel Aviv':'tlv','Ramat Gan':'rg','Givatayim':'giv','Bnei Brak':'bb','Petah Tikva':'pt','Bat Yam':'by','Holon':'hol'}
HE={'Azrieli Sarona Tower':'מגדל עזריאלי שרונה','Moshe Aviv Tower':'מגדל משה אביב','Midtown Office':'מידטאון משרדים',
'Dan Center Tower':'מגדל דן סנטר','Wholesale Market Tower 1':'מגדל השוק הסיטונאי 1','Wholesale Market Tower 2':'מגדל השוק הסיטונאי 2',
'Wholesale Market Tower 3':'מגדל השוק הסיטונאי 3','Wholesale Market Tower 4':'מגדל השוק הסיטונאי 4','Kirya Tower':'מגדל הקריה',
'Da Vinci North Tower':"מגדל דה וינצ'י צפוני",'Da Vinci South Tower':"מגדל דה וינצ'י דרומי",'East End Tower 2':'איסט אנד 2',
'Delek Motors Tower':'מגדל דלק מוטורס','Menora Mivtahim Tower':'מגדל מנורה מבטחים','TOU Tower 1':'מגדל TOU 1','TOU Tower 2':'מגדל TOU 2',
'Azorim Hof Bat Yam':'אזורים חוף בת ים','Marganit Tower':'מגדל מרגנית','First International Bank Tower':'מגדל הבינלאומי',
'Ayalon Tower':'מגדל איילון','Aviv Rothschild Tower':'מגדל אביב רוטשילד','Tzameret Tower 1':'מגדלי צמרת 1','Tzameret Tower 2':'מגדלי צמרת 2',
'Tzameret Tower 3':'מגדלי צמרת 3','Duo Tel Aviv Tower 1':'דואו תל אביב 1','Duo Tel Aviv Tower 2':'דואו תל אביב 2',
'H Infinity Tower 1':'מגדל H אינפיניטי','Semel North':'סמל צפון',"Ma'ariv Tower":'מגדל מעריב','Masterpiece Bavli Tower 1':'מאסטרפיס בבלי 1',
'Masterpiece Bavli Tower 2':'מאסטרפיס בבלי 2','Global Towers 2':'גלובל טאוורס 2','Lexus Tower':'מגדל לקסוס','She':'מגדל SHE',
'Sarona Hotel':'מלון שרונה','Avraham Tower':'מגדל אברהם','Kikar HaMedina Tower 1':'מגדלי כיכר המדינה 1','Kikar HaMedina Tower 2':'מגדלי כיכר המדינה 2',
'Kikar HaMedina Tower 3':'מגדלי כיכר המדינה 3','Vie Tower':'מגדל VIE','Rova Ayalon Tower 1':'רובע איילון 1','Rova Ayalon Tower 2':'רובע איילון 2',
'Rova Ayalon Tower 3':'רובע איילון 3','Benchmark Tower':"מגדל בנצ'מרק",'YBox Gat Rimon Tower 1':'YBox גת רימון','YBox Begin':'YBox בגין',
'Landmark Tower 1':'לנדמרק 1','Landmark Tower 2':'לנדמרק 2','Beyond 2':'ביונד מגורים','Tel Aviv Tower 1':'מגדלי תל אביב 1',
'East&TLV':'','Totzeret HaAretz 1':'מגדל תוצרת הארץ 1','Gibor Sport House':'בית גיבור ספורט','The Park Tower':'מגדל הפארק'}
out=[]
for r in csv.DictReader(open('data/towers.csv')):
    if r['city'] not in CITY: continue
    he=HE.get(r['name']) or (r['osm_name_he'] if r['match']!='hf' else '')
    assert he, r['name']
    out.append(dict(en=r['name'].replace('Wholesale Market','Sitonai Market'),he=he,c=CITY[r['city']],h=float(r['height_m']) if r['height_m'] else None,
        f=int(r['floors']) if r['floors'] else None,y=int(r['year'][:4]) if r['year'] else None,u=0 if r['status']=='completed' else 1,
        x=round((float(r['lon'])-34.7)*1e4) if r['lat'] else None,yy=round((float(r['lat'])-32)*1e4) if r['lat'] else None,
        use=r['use']))
out.sort(key=lambda t:(t['u'],t['y'] or 9999,-(t['h'] or 0)))
json.dump(out,open('data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),'towers')
