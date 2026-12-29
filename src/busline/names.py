# Stops and city names per line direction, Hebrew and English, from the Ministry of Transport timetable (GTFS).
# python3 names.py <folder with routes, trips, stops, translations .txt> <sel.csv: stop_times rows of one trip per line> <trip2line.json>
# Writes stops.json {line_ref: [[hebrew, english, metres from the start], ...]} and cities.json {line_ref: [[from he, from en], [to he, to en], [[town he, en, stops], ...]]}.
# English is the timetable's own translation, lightly cleaned. Missing ones are printed.
import csv,json,sys,re,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G,SEL,T2L=sys.argv[1:4]
rd=lambda f:csv.DictReader(open(f,encoding='utf-8-sig'))
EN={r['trans_id'].strip():r['translation'].strip() for r in rd(G+'/translations.txt') if r['lang']=='EN'}
ST={r['stop_id']:(r['stop_name'].strip(),re.sub(r'.*עיר:\s*(.*?)\s*רציף:.*',r'\1',r['stop_desc'])) for r in rd(G+'/stops.txt')}
T=json.load(open(T2L)); by=collections.defaultdict(list)
for r in csv.reader(open(SEL)):
    if r[0] in T: by[T[r[0]]].append((int(r[4]),r[3],float(r[7] or 0)))
miss=collections.Counter()
N=lambda h:re.sub(r"['\"׳״`.]+",'',h).replace('  ',' ').strip()      # quotes and dots differ between the two files
NEN={N(h):e for h,e in EN.items() if e and not re.search('[\u0590-\u05ff]',e)}
HALF={}                                                              # "street/street": learn each half from the names that are translated
for h,e in list(NEN.items()):
    a,b=h.split('/'),e.split('/')
    if len(a)==len(b)>1:
        for x,y in zip(a,b): HALF.setdefault(x.strip(),collections.Counter())[y.strip()]+=1
CITY={'Tel Aviv Yafo':'Tel Aviv','Hertsliya':'Herzliya','Betar Ilit':'Beitar Illit',"Modi'in Ilit":'Modiin Illit',"Modi'in-Makabim-Re'ut":'Modiin','Bet Shemesh':'Beit Shemesh',"Bet She'an":"Beit She'an",'Bet El':'Beit El','Bet Horon':'Beit Horon','Bet Dagan':'Beit Dagan',"Be'er Sheva":'Beersheba',"Be'er Yaacov":"Be'er Ya'akov","Givata'yim":'Givatayim',"Giv'at Shmu'el":'Givat Shmuel',"Giv'at Ze'ev":"Givat Ze'ev",'Rishon LeTsiyon':'Rishon LeZion','Nes Tsiyona':'Ness Ziona','Mevaseret Tsiyon':'Mevaseret Zion','Kiriyat Gat':'Kiryat Gat','Gane Tikva':'Ganei Tikva','Yehud Monoson':'Yehud','Um al Fahm':'Umm al-Fahm',"Ari'el":'Ariel','Kalansawa':'Qalansawe','Kafr Kasem':'Kafr Qasim','Kafr Kara':'Kafr Qara','Maghar.':'Maghar',"Shag'oor":'Shaghur',"Shefar'am":"Shfar'am","Rosh Ha'ayin":'Rosh HaAyin',"Yokne'am Ilit":"Yokneam Illit",'Kadima Tsoran':'Kadima Zoran','Pardes Hana Karkur':'Pardes Hanna-Karkur',"Binyamina Giv'at Ada":"Binyamina-Givat Ada",'Tirat Carmel':'Tirat Carmel',"Ma'alot Tarshiha":"Ma'alot-Tarshiha"}
def en(h):
    n=N(h); e=EN.get(h) if EN.get(h) and not re.search('[\u0590-\u05ff]',EN[h]) else NEN.get(n)
    if not e:
        p=[NEN.get(x.strip()) or (HALF[x.strip()].most_common(1)[0][0] if x.strip() in HALF else None) for x in n.split('/')]
        if all(p): e='/'.join(p)
    if not e: miss[h]+=1; return h
    return CITY.get(e,e)
S,C={},{}
for l,v in by.items():
    v.sort(); S[l]=[[ST[s][0],en(ST[s][0]),round(d)] for _,s,d in v]
    C[l]=[[ST[v[i][1]][1],en(ST[v[i][1]][1])] for i in (0,-1)]
    n=collections.Counter(ST[x][1] for _,x,_ in v); C[l].append([[c,en(c),k] for c,k in n.items() if c])     # every town it stops in, with the number of stops
json.dump(S,open('stops.json','w'),ensure_ascii=False,separators=(',',':')); json.dump(C,open('cities.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),'lines, no English for',len(miss),miss.most_common(12))
