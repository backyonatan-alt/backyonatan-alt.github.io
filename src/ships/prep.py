# Writes data.json for the ships page. Run: python3 src/ships/prep.py
# One entry per ship: the Hebrew row, then the English text (place, when, fate) on the line under it.
# Both follow ships.csv (the research table); keep the three in step and add no fact that is not in ships.csv.
# English town names come from names_en.json (python3 -I names_en.py). build.py picks one language per page.
# Last field: photo keys from PH (space separated). Yonatan cleared the rights for these photos (19 Nov 2026).
# He also chose to include the Eilat and Afula images after seeing them, although they may be AI-reworked.
# end: fire / removed / unknown. Coordinates mark the town, not the exact spot in the park.
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FB='https://www.facebook.com/groups/642840429168951/posts/7056274594492137/'
IG='אינסטגרם'
# Photo caption, credit, link and alt text, then the English caption, credit and alt on the line under it.
PH={
 'givatayim':('גבעתיים, גן רבקה, 2011','צילום: ד״ר אבישי טייכר, פיקיוויקי, CC BY 2.5','https://commons.wikimedia.org/wiki/File:PikiWiki_Israel_13983_Pirate_Ship_in_a_Givatayim_playground.JPG','ספינת פיראטים מעץ בגן רבקה בגבעתיים, שני תרנים עם סלי תצפית וכבש עלייה'),
  'givatayim#en':('Givatayim, Gan Rivka, 2011', 'Photo: Dr. Avishai Teicher, PikiWiki, CC BY 2.5', "A wooden pirate ship in Gan Rivka in Givatayim, two masts with crow's nests and a ramp up"),
 'migdal-1':('מגדל העמק','עיריית מגדל העמק, אינסטגרם','https://www.instagram.com/p/DfZZHLPMTap/','ספינת הפיראטים במגדל העמק, צילום ישן, סלי תצפית בפסים אדומים'),
  'migdal-1#en':('Migdal HaEmek', 'Migdal HaEmek Municipality, Instagram', "The pirate ship in Migdal HaEmek, an old photo, crow's nests with red stripes"),
 'migdal-2':('מגדל העמק, מהצד השני','עיריית מגדל העמק, אינסטגרם','https://www.instagram.com/p/DHdKl02sWW0/','ספינת הפיראטים במגדל העמק מזווית אחרת, אדם חולף לידה'),
  'migdal-2#en':('Migdal HaEmek, from the other side', 'Migdal HaEmek Municipality, Instagram', 'The pirate ship in Migdal HaEmek from another angle, a man walking past'),
 'dimona':('דימונה, ״קפטיין הוק״','עיריית דימונה, אינסטגרם','https://www.instagram.com/p/C9l33TotwOf/','ספינת הפיראטים בדימונה, על הגוף שלט קפטיין הוק'),
  'dimona#en':('Dimona, "Captain Hook"', 'Dimona Municipality, Instagram', 'The pirate ship in Dimona, a Captain Hook sign on the hull'),
 'kiryat-shmona':('קריית שמונה, רחוב האצ״ל','פורסם בקבוצת פייסבוק','https://www.facebook.com/groups/642840429168951/posts/7056274594492137/','ספינת הפיראטים בקריית שמונה, צילום ישן, בתי שיכון ברקע'),
  'kiryat-shmona#en':('Kiryat Shmona, HaEtzel Street', 'Posted in a Facebook group', 'The pirate ship in Kiryat Shmona, an old photo, housing blocks behind it'),
 'rekhasim':('רכסים, גן האונייה','פורסם בקבוצת פייסבוק','https://www.facebook.com/groups/524945757872717/posts/1501398343560782/','ספינת הפיראטים ברכסים בין עצי אורן'),
  'rekhasim#en':('Rekhasim, the Ship Garden', 'Posted in a Facebook group', 'The pirate ship in Rekhasim among pine trees'),
 'eilat':('אילת, מול מרכז מור','פורסם בקבוצת פייסבוק','https://www.facebook.com/groups/541959496157113/posts/2883164722036567/','ספינת הפיראטים באילת, מרחוק, מעבר למדשאה ולדקלים'),
  'eilat#en':('Eilat, opposite the Mor Center', 'Posted in a Facebook group', 'The pirate ship in Eilat, seen from afar past a lawn and palm trees'),
 'afula':('עפולה עילית','עיריית עפולה, פייסבוק','https://www.facebook.com/afula.live/posts/1473501828137685/','ספינת הפיראטים בעפולה עילית, שני תרנים ודגלים שחורים'),
  'afula#en':('Afula Illit', 'Afula Municipality, Facebook', 'The pirate ship in Afula Illit, two masts and black flags'),
 'ariel':('אריאל','צילום באדיבות מור בלו','','ספינת הפיראטים באריאל, צילום ישן: גוף עץ כהה עם קישוטים ירוקים, כבש עלייה, סולמות חבלים וילדים משחקים בחול'),
  'ariel#en':('Ariel', 'Photo courtesy of Mor Blau', 'The pirate ship in Ariel, an old photo: a dark wooden hull with green trim, a ramp, rope ladders and children playing in the sand'),
 'emanuel':('עמנואל, 2018','המועצה המקומית עמנואל','https://www.emanuel.muni.il/galleries/26/','ספינת משחקים מעץ בעמנואל, עם מגלשות ורשתות חבלים'),
  'emanuel#en':('Emanuel, 2018', 'Emanuel Local Council', 'A wooden play ship in Emanuel, with slides and rope nets'),
}
S=[
 ('קריית שמונה',33.207,35.570,'רחוב האצ״ל','עמדה כבר ביוני 1988','נשרפה','fire','kiryat-shmona'),
  ('HaEtzel Street', 'Already standing in June 1988', 'Burned'),
 ('קריית שמונה',33.207,35.570,'רחוב טרומפלדור','','נשרפה','fire',''),
  ('Trumpeldor Street', '', 'Burned'),
 ('מעלות',33.016,35.272,'פארק הספינה. השם נשאר עד היום','','פורקה, ובמקומה נבנה גן משחקים','removed',''),
  ('Park HaSfina, Hebrew for Ship Park. The name is still in use', '', 'Taken down. A playground was built in its place'),
 ('מגדל העמק',32.676,35.240,'הפארק שבכניסה לעיר, ליד מתקן הטבעות','תושבים זוכרים אותה מ־1988','נשרפה, לפי זיכרונות תושבים','fire','migdal-1 migdal-2'),
  ('The park at the entrance to town, next to the rings climbing frame', 'Residents remember it from 1988', 'Burned, as residents remember it'),
 ('גבעתיים',32.066,34.812,'גן רבקה, שנקרא אז גן הדרום','נפתחה בסוף יוני 1988','גודרה בסביבות 2014 והוחלפה בספינה חדשה באביב 2016','removed','givatayim'),
  ('Gan Rivka, then called Gan HaDarom', 'Opened at the end of June 1988', 'Fenced off around 2014. Replaced by a new ship in spring 2016'),
 ('רעות',31.890,35.020,'פארק מעלה המור, ״פארק הפיראטים״, ליד מגדל המים','לא לפני 1990','פורקה בסביבות 2006, אחרי שלא עמדה בתקן הבטיחות','removed',''),
  ('Park Ma\'ale HaMor, the "Pirate Park", near the water tower', 'Not before 1990', 'Taken down around 2006, after failing the safety standard'),
 ('רעננה',32.184,34.871,'גן עלייה, בקצה רחוב ההסתדרות','','','unknown',''),
  ('Gan Aliya, at the end of HaHistadrut Street', '', ''),
 ('רעננה',32.184,34.871,'״החורשה״','','','unknown',''),
  ('"The grove"', '', ''),
 ('ראשון לציון',31.957,34.794,'ליד החי־כיף','נקנתה עד פברואר 1989','לא ברור אם היא עוד עומדת','unknown',''),
  ('Next to the Hai-Kef zoo', 'Bought by February 1989', 'Not clear whether it still stands'),
 ('ראשון לציון',31.957,34.794,'רמת אליהו','','','unknown',''),
  ('Ramat Eliyahu', '', ''),
 ('רמלה',31.929,34.866,'ליד מגדל המים','','נשרפה. יש מי שזוכר שתי ספינות, השנייה אחרי שהראשונה נשרפה','fire',''),
  ('Near the water tower', '', 'Burned. Some remember two ships, the second one after the first burned'),
 ('אריאל',32.105,35.185,'','','נשרפה, ובמקומה נבנה גן משחקים','fire','ariel'),
  ('', '', 'Burned. A playground was built in its place'),
 ('עפולה עילית',32.628,35.320,'ליד הספורטק','','נשרפה','fire','afula'),
  ('Next to the Sportek sports park', '', 'Burned'),
 ('נוף הגליל',32.710,35.325,'נצרת עילית של אז','עמדה כבר ביוני 1988','','unknown',''),
  ('Then called Nazareth Illit', 'Already standing in June 1988', ''),
 ('קריית אתא',32.810,35.105,'פארק הרצל. יש מי שזוכר גם את גן כצנלסון','','','unknown',''),
  ('Herzl Park. Some also remember Gan Katznelson', '', ''),
 ('אילת',29.557,34.951,'הגן שמול מרכז מור','עמדה כבר ביוני 1988','נשרפה','fire','eilat'),
  ('The park opposite the Mor Center', 'Already standing in June 1988', 'Burned'),
 ('אילת',29.557,34.951,'רחוב לוס אנג׳לס. ספינה קטנה יותר','','','unknown',''),
  ('Los Angeles Street. A smaller ship', '', ''),
 ('דימונה',31.069,35.033,'בין התחנה המרכזית הישנה למרכז דמרי. על הגוף נכתב ״קפטיין הוק״','עמדה כבר ביוני 1988','נשרפה','fire','dimona'),
  ('Between the old central bus station and the Damari Center. The hull said "Captain Hook"', 'Already standing in June 1988', 'Burned'),
 ('רכסים',32.749,35.099,'פארק יונאי, ״גן האונייה״','','','unknown','rekhasim'),
  ('Park Yonai, the "Ship Garden"', '', ''),
 ('ירושלים',31.752,35.196,'הקטמונים, ״גן האונייה״','','','unknown',''),
  ('Katamonim, the "Ship Garden"', '', ''),
 ('חיפה',32.826,34.957,'שער העלייה, ״גן האונייה״','','','unknown',''),
  ('Sha\'ar HaAliya, the "Ship Garden"', '', ''),
 ('קריית חיים',32.828,35.057,'קריית חיים המערבית, ליד הים','','','unknown',''),
  ('West Kiryat Haim, near the sea', '', ''),
 ('קריית מלאכי',31.731,34.746,'הפארק העירוני','','הוצתה כמה פעמים, ואז נעלמה','fire',''),
  ('The city park', '', 'Set on fire several times, then gone'),
 ('כוכב יאיר',32.222,34.996,'','','שרדה שריפה ב־2007. פורקה ב־2025, כי לא עמדה בתקן','removed',''),
  ('', '', 'Survived a fire in 2007. Taken down in 2025 for not meeting the standard'),
 ('עמנואל',32.160,35.137,'','','עמדה עוד ב־2018','unknown','emanuel'),
  ('', '', 'Still standing in 2018'),
 ('אורנית',32.130,34.990,'','','','unknown',''),
  ('', '', ''),
 ('נהריה',33.006,35.095,'','','','unknown',''),
  ('', '', ''),
 ('קריית מוצקין',32.837,35.078,'','','','unknown',''),
  ('', '', ''),
 ('יבנה',31.878,34.739,'','נקנתה עד פברואר 1989','','unknown',''),
  ('', 'Bought by February 1989', ''),
 ('עין גב',32.782,35.640,'בקיבוץ, ליד הכנרת','עמדה בשנות ה־90','פורקה, ונשארה ממנה סירה פשוטה','removed',''),
  ('On the kibbutz, by the Sea of Galilee. A kibbutz is a communal village', 'Standing in the 1990s', 'Stripped down to a plain boat'),
]
ROWS=S[0::2]; EN=S[1::2]
assert len(ROWS)==len(EN)
if __name__=='__main__':
    NAMES=json.load(open('names_en.json',encoding='utf8'))
    towns={}
    for (t,la,lo,place,when,fate,end,photo),(pe,we,fe) in zip(ROWS,EN):
        assert bool(place)==bool(pe) and bool(when)==bool(we) and bool(fate)==bool(fe), t
        d=towns.setdefault(t,{'town':t,'lat':la,'lon':lo,'ships':[]})
        d['ships'].append({'place':place,'when':when,'fate':fate,'end':end,'photos':photo.split(),'en':{'place':pe,'when':we,'fate':fe}})
    for t in towns.values(): t['en']={'name':NAMES[t['town']]}
    from PIL import Image
    ph={}
    for k,v in PH.items():
        if k.endswith('#en'): continue
        e=PH[k+'#en']; w,h=Image.open(f'photos/{k}.jpg').size
        ph[k]={'cap':v[0],'credit':v[1],'url':v[2],'alt':v[3],'w':w,'h':h,'en':{'cap':e[0],'credit':e[1],'alt':e[2]}}
    out={'towns':sorted(towns.values(),key=lambda d:-d['lat']),'n':len(ROWS),'photos':ph,'album':['givatayim','migdal-1','dimona','kiryat-shmona','rekhasim','migdal-2','afula','eilat','emanuel']}
    json.dump(out,open('data.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(len(ROWS),'ships in',len(towns),'towns', {e:sum(1 for s in ROWS if s[6]==e) for e in ('fire','removed','unknown')})
