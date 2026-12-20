# Makes data.json for the LA 2028 article from the medals working files.
#   ../medals/israel/la_cards.json   one card per Israeli with a world medal since Paris (la_cards.py)
#   ../medals/israel/world/world.json world base rates, early in the cycle (world.py)
#   ../medals/israel/olympics_isr.csv Israel's Olympic medals in these sports
import os, json, csv
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '../medals/israel/'
cards = json.load(open(M + 'la_cards.json', encoding='utf8'))
early = json.load(open(M + 'world/world.json', encoding='utf8'))['early']['all']
# Olympic medals with no Israeli world medal in the cycle before (analyze.py, report.txt)
MISS = {('1992', 'judoM71'), ('2004', 'judoM100'), ('2016', 'judoMp100'), ('2021', 'judoMix'), ('2024', 'windsurfM')}
TEAM = {'judoMix': ('Israel judo team', 'נבחרת הג׳ודו'), 'rgGroup': ('Israel rhythmic group', 'נבחרת ההתעמלות האומנותית')}
HE = {'Yael Arad': 'יעל ארד', 'Oren Smadja': 'אורן סמדג׳ה', 'Gal Fridman': 'גל פרידמן', 'Michael Kolganov': 'מיכאל קולגנוב',
      'Arik Zeevi': 'אריק זאבי', 'Shahar Tzuberi': 'שחר צוברי', 'Yarden Gerbi': 'ירדן ג׳רבי', 'Or Sasson': 'אור ששון',
      'Artem Dolgopyat': 'ארטיום דולגופיאט', 'Linoy Ashram': 'לינוי אשרם', 'Israel team': 'נבחרת הג׳ודו', 'Tom Reuveny': 'תום ראובני',
      'Inbar Lanir': 'ענבר לניר', 'Peter Paltchik': 'פיטר פלצ׳יק', 'Raz Hershko': 'רז הרשקו', 'Sharon Kantor': 'שרון קנטור',
      'Rhythmic group': 'נבחרת ההתעמלות האומנותית'}
isr = []
for r in csv.DictReader(open(M + 'olympics_isr.csv', encoding='utf8')):
    en, he = TEAM[r['slot']] if r['slot'] in TEAM else (r['athlete'], HE[r['athlete']])
    isr.append(dict(y=int(r['games']), en=en, he=he, m=r['medal'], w=(r['games'], r['slot']) not in MISS))
miss = [x for x in isr if not x['w']]
assert len(isr) == 19 and len(miss) == 5, (len(isr), [x['en'] for x in miss])
sig = {k: early[k] for k in ['gold', 'multi', 'single']}
json.dump(dict(cards=cards['cards'], nowhere=cards['nowhere'], sig=sig, isr=isr), open('data.json', 'w', encoding='utf8'), ensure_ascii=False)
print('cards', len(cards['cards']), 'isr', len(isr), sig)
