# First pass of the fort table. One row = one pass in one era, with what the source says.
# kind: F fort, walls or garrison stated / B battle, siege or army camp only / S station, capital or toll only / X found but not counted
# Run: python3 data/forts.py  -> data/forts.csv
import csv, os
W='https://en.wikipedia.org/wiki/'
ERAS=['Bronze','Iron','Hellenistic and Roman','Byzantine','Early Islamic','Crusader','Ayyubid and Mamluk','Ottoman','British','1948']
R=[
# Wadi Ara
('Wadi Ara','Bronze','Megiddo','F','Fortified city. Egypt takes it after Thutmose III beats a Canaanite coalition here, 15th c BC','Tel_Megiddo'),
('Wadi Ara','Iron','Megiddo','F','Fortress of the kingdom of Israel with gates and a siege water system. Assyrian province capital from 732 BC','Tel_Megiddo'),
('Wadi Ara','Hellenistic and Roman','Legio','F','Camp of the Sixth Legion Ferrata, set to guard the Wadi Ara road','Lajjun'),
('Wadi Ara','Early Islamic','Lajjun','B','Battles at Lajjun in 940 and 945 (Ikhshidids). District centre','Lajjun'),
('Wadi Ara','Crusader','Legio','S','In the lordship of Caesarea, owed the service of 100 sergeants. No fort stated','Lajjun'),
('Wadi Ara','Ayyubid and Mamluk','Lajjun','F','Taken by Baybars 1263. Fortified in the 15th c, staging post on the Egypt to Damascus postal road','Lajjun'),
('Wadi Ara','Ottoman','Lajjun','S','Capital of the Sanjak of Lajjun, caravan khan. Zahir al-Umar turns cannons on it 1771-73. No fort stated','Lajjun'),
('Wadi Ara','British','Lajjun junction','F','Tegart police fort at the junction, 1940-41 (today Megiddo prison)','Lajjun'),
('Wadi Ara','1948','Lajjun','F','Held by the Arab Liberation Army, logistics base of the Iraqi army. Golani takes it 30 May','Lajjun'),
# Wadi Milek
('Wadi Milek','Bronze','Yokneam','F','Fortified city about 1900-1650 BC, three wall systems in a row','Tel_Yokneam'),
('Wadi Milek','Iron','Yokneam','F','Wall 5 m wide in the 10th c BC, later a double wall. Ends with Assyria 732 BC','Tel_Yokneam'),
('Wadi Milek','Hellenistic and Roman','Yokneam','F','Hellenistic square watchtower over the junction under the mound. Nothing Roman stated','Tel_Yokneam'),
('Wadi Milek','Crusader','Caymont','F','Walled town with a fort and corner towers, credited to Baldwin I','Tel_Yokneam'),
('Wadi Milek','Ayyubid and Mamluk','Caymont','B','Surrenders to Saladin 1187, he camps there 1191. Qalawun holds it 1283. No garrison stated','Tel_Yokneam'),
('Wadi Milek','Ottoman','Yokneam','F','Fortress of Daher al-Umar, 18th c. DISPUTED by the excavator. Jacotin maps a castle in 1799','Tel_Yokneam'),
# Yarkon gap
('Yarkon gap','Bronze','Aphek','F','City walls 2.5 to 3.5 m wide. Egyptian governor residence','Antipatris'),
('Yarkon gap','Hellenistic and Roman','Antipatris, Migdal Aphek','F','Herod builds Antipatris. Walled Migdal Aphek destroyed by Rome 67 CE. Cestius routed back to Antipatris 66 CE','Antipatris'),
('Yarkon gap','Early Islamic','Antipatris','X','750: Abbasid general kills about 80 Umayyads here. Not a fight for the pass, not counted','Antipatris'),
('Yarkon gap','Crusader','Mirabel','F','Castle of Mirabel, 1152','Majdal_Yaba'),
('Yarkon gap','Ayyubid and Mamluk','Majdal Yaba','F','Al-Adil takes the castle 1187, Saladin raids from it 1191-92. Baybars sends men to guard it 1266','Majdal_Yaba'),
('Yarkon gap','Ottoman','Binar Bashi (Ras al-Ayn)','F','Fort ordered 1573 to guard the Cairo to Damascus road: 100 horsemen, 30 foot. British take Majdal Yaba 9 Nov 1917','Antipatris'),
('Yarkon gap','1948','Majdal Yaba','F','Defended by the Iraqi army. Alexandroni takes it 12 July','Majdal_Yaba'),
# Road to Jerusalem
('Road to Jerusalem','Iron','Beth Horon','F','Solomon fortifies Upper and Lower Beth Horon. BIBLICAL source only (1 Kings 9:17)','Bethoron'),
('Road to Jerusalem','Hellenistic and Roman','Beth Horon, Emmaus','F','Bacchides walls and garrisons both. Battles of 166 BC and 66 CE on the ascent. Fifth Legion at Emmaus 68 CE','Bethoron'),
('Road to Jerusalem','Early Islamic','Emmaus','B','Main camp of the Arab army, 639','Emmaus_Nicopolis'),
('Road to Jerusalem','Crusader','Latrun','F','Castle from the 1130s, handed to the Templars','Latrun'),
('Road to Jerusalem','Ottoman','Latrun','B','Heavy fighting in the 1917 campaign. No fort stated','Latrun'),
('Road to Jerusalem','British','Latrun','F','Tegart police fort above the Tel Aviv to Jerusalem road','Latrun'),
('Road to Jerusalem','1948','Latrun','F','Arab Legion holds the fort and shuts the road. Israeli attacks of 24-25 and 31 May fail','Latrun'),
# Ladder of Tyre
('Ladder of Tyre','Bronze','Achziv','F','Port city with ramparts 4.5 m high and a ditch that made it an island','Achziv'),
('Ladder of Tyre','Iron','Achziv','F','Walled by the 10th c BC. Sennacherib takes it 701 BC','Achziv'),
('Ladder of Tyre','Hellenistic and Roman','Rosh HaNikra, Achziv','S','Seleucid border set at Rosh HaNikra. Achziv a Roman road station. No fort stated','Achziv'),
('Ladder of Tyre','Crusader','Casal Imbert, Scandelion','F','Castle at Casal Imbert (Achziv). Scandelion built 1116 north of the cape, today in Lebanon','Achziv'),
('Ladder of Tyre','British','Bassa, Rosh HaNikra','F','Tegart police fort at Bassa. Army rail tunnels cut through the cape, 1942','Tegart_fort'),
('Ladder of Tyre','1948','Rosh HaNikra, Achziv','B','Palmach blows the rail bridge, Feb 1948. Carmeli takes az-Zeeb, May 1948','Rosh_HaNikra_grottoes'),
# Carmel coast
('Carmel coast','Iron','Dor','B','City violently destroyed mid 11th c BC. No walls stated on the page','Tel_Dor'),
('Carmel coast','Hellenistic and Roman','Dor','F','Persian-built fortifications. Holds out against Antiochus III 219 BC, besieged again 138 BC','Tel_Dor'),
('Carmel coast','Crusader','Le Destroit, Chateau Pelerin, Merle','F','Templar tower over the rock-cut pass, then Chateau Pelerin 1218. Templar fort at Dor','Atlit_fortress'),
('Carmel coast','Ayyubid and Mamluk','Atlit','B','Besieged 1220 and by Baybars 1265, taken 1291 and left standing. No garrison stated','Atlit_fortress'),
('Carmel coast','Ottoman','Tantura, Atlit','F','Napoleon leaves a garrison and depot at Tantura, 1799. Atlit seat of the coast strongman about 1805-19','Tantura'),
('Carmel coast','British','Atlit','F','Tegart police fort','Tegart_fort'),
('Carmel coast','1948','Tantura','B','Alexandroni takes Tantura, 22-23 May','Tantura'),
# Beit She'an
("Beit She'an",'Bronze',"Beit She'an",'F','Egyptian garrison town for about 300 years','Beit_She%27an'),
("Beit She'an",'Iron',"Beit She'an",'F','Fortified city of the kingdom of Israel. Burned by Assyria 732 BC','Beit_She%27an'),
("Beit She'an",'Byzantine','Scythopolis','F','A wall around the whole city','Beit_She%27an'),
("Beit She'an",'Early Islamic','Baysan','B','Byzantine army beaten here, 634','Beit_She%27an'),
("Beit She'an",'Crusader','Bessan','F','Small moated fortress. Saladin destroys it 1183','Beit_She%27an'),
("Beit She'an",'Ayyubid and Mamluk','Baysan','S','Postal relay station between Damascus and Cairo','Beit_She%27an'),
("Beit She'an",'British','Beisan','F','Tegart police fort','Tegart_fort'),
("Beit She'an",'1948','Beisan','B','Taken by Jewish forces three days before the Mandate ends','Beit_She%27an'),
# Jacob's Daughters Bridge
("Jacob's Daughters Bridge",'Crusader','Chastellet','F','Templar castle at the ford, begun 1178. Saladin storms and razes it, Aug 1179','Chastellet'),
("Jacob's Daughters Bridge",'Ayyubid and Mamluk','The bridge','S','Mamluk stone bridge, 13th c. Khan beside it before 1444. No garrison stated','Daughters_of_Jacob_Bridge'),
("Jacob's Daughters Bridge",'Ottoman','The bridge','B','Toll post 1555, post horses 1577. Murat holds the bridge for Napoleon 1799. Battle of 27 Sep 1918','Daughters_of_Jacob_Bridge'),
("Jacob's Daughters Bridge",'1948','Mishmar HaYarden','B','Syrian army takes Mishmar HaYarden, west of the bridge, 10 June','Mishmar_HaYarden_(moshava)'),
]
POS={ # lat, lon from the same pages; None = page gives none yet
'Megiddo':(32.58528,35.18444,'Tel_Megiddo'),'Lajjun':(32.57472,35.17778,'Lajjun'),'Yokneam':(32.66417,35.10175,'Tel_Yokneam'),
'Antipatris':(32.105,34.930417,'Antipatris'),'Migdal Afek':(32.0808,34.9569,'Majdal_Yaba'),'Latrun':(31.83194,34.98139,'Latrun'),
'Emmaus':(31.83917,34.98944,'Emmaus_Nicopolis'),'Rosh HaNikra':(33.0931,35.1048,'Rosh_HaNikra_grottoes'),'Achziv':(33.04778,35.10222,'Achziv'),
'Dor':(32.6175,34.9175,'Tel_Dor'),'Jacob\'s Daughters Bridge':(33.01421,35.62856,'Daughters_of_Jacob_Bridge'),
'Atlit':None,"Beit She'an":None,'Beth Horon':None}
if __name__=='__main__':
    d=os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(d,'forts.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(['pass','era','site','kind','what_the_source_says','source'])
        for r in R:w.writerow(list(r[:5])+[W+r[5]])
    import collections
    c=collections.Counter(r[3] for r in R);print(len(R),'rows',dict(c))
    for p in dict.fromkeys(r[0] for r in R):
        print(p.ljust(26),''.join({k:v for k,v in [(r[1],r[3]) for r in R if r[0]==p]}.get(e,'.').replace('X','.') for e in ERAS))
