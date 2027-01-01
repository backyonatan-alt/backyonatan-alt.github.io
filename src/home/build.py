"""Builds the home page in two languages from one list of stories.

  index.html     English home  (/)
  he/index.html  Hebrew home   (/he/)

Edit STORIES (newest first), then run:  python3 src/home/build.py
Each story has its page language ('en' or 'he'). The home page in the other
language shows a small tag on that row. Hebrew rows use the Hebrew share image
(preview.png) on the Hebrew home and the English card on the English home.
"""
import html, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
SITE = 'https://yonatanback.com/'

# langs: languages the story exists in (default: its page language). paths: address per language if not slug/.
# url: for a story that lives on its own site (Israel Olympics Radar on israelolympicsradar.yonatanback.com): full address per language. Its images are
# full addresses too, read live from that site, because the number on them changes with every update.
# slug, page language, English card image, Hebrew home image, alt (en), title (en), blurb (en), title (he), blurb (he)
STORIES = [
  dict(slug='nametypes', lang='he', langs=['he', 'en'], paths={'en': 'nametypes/en/'}, img_en='nametypes/card.png', img_he='nametypes/preview.png',
       alt='Title card: What Kind of Name Is That? A red line for Keren with one sharp peak in the 1970s, and a grey line for David that never disappears',
       t_en='What Kind of Name Is That?',
       b_en='Meet an Israeli called Keren and you can guess her age. Meet a David and you have no idea. Common names in Israel sorted into six shapes: type yours and see which one it is.',
       t_he='איזה מין שם זה?',
       b_he='פגשתם מישהי בשם קרן? אפשר לנחש בת כמה היא. פגשתם דוד? אין לכם מושג. מיינתי את השמות הנפוצים בישראל לשש צורות: הקלידו את השם שלכם ותראו איזו צורה יש לו.'),
  dict(slug='jumps', lang='he', langs=['he', 'en'], paths={'en': 'jumps/en/'}, img_en='jumps/card.png', img_he='jumps/preview.png',
       alt='Title card: What Happened That Year? A line of girls named Sivan, flat for years, then a red jump from 109 to 973 in 1981',
       t_en='What Happened That Year?',
       b_en='In 1980 there were 109 girls named Sivan in Israel. A year later, 973. Guess what was behind 63 names that jumped, from pop songs to Turkish soaps, or just read the stories.',
       t_he='מה קרה באותה שנה?',
       b_he='ב-1980 נולדו 109 סיון, ושנה אחר כך 973. נחשו מה עמד מאחורי 63 שמות שקפצו בבת אחת, משירים ועד סדרות טורקיות, או פשוט תקראו את הסיפורים.'),
  dict(slug='busline', lang='he', langs=['he', 'en'], paths={'en': 'busline/en/'}, img_en='busline/card.png', img_he='busline/preview.png',
       alt='Title card: How often does your bus come in pairs? A bus stop with two line 4 buses, one right behind the other, two minutes or less apart',
       t_en='How Often Does Your Bus Come in Pairs?',
       b_en='Type your bus line and see how often two of its buses come together, where on the route it happens, and how much longer the ride takes at 5 PM.',
       t_he='כמה פעמים הקו שלכם מגיע בזוגות?',
       b_he='הקלידו את מספר הקו שלכם וגלו כמה פעמים שניים מגיעים יחד, איפה במסלול זה קורה, וכמה הנסיעה מתארכת ב-5 אחר הצהריים.'),
  dict(slug='nehorai', lang='he', langs=['he', 'en'], paths={'en': 'nehorai/en/'}, img_en='nehorai/card.png', img_he='nehorai/preview.png',
       alt='Title card: Whatever Happened to Nehorai? A red line of boys named Nehorai born each year, rising to 765 in 2010 and falling to 309, and a big red 15, the average age',
       t_en='Whatever Happened to Nehorai?',
       b_en='In 2010 almost one in 80 Jewish boys born in Israel was named Nehorai. The average Nehorai is now 15. Fifty fashionable names show the same cycle: about 16 years up, then half gone ten years later.',
       t_he='מה קרה לנהוראי?',
       b_he='ב-2010 כמעט אחד מכל 80 בנים יהודים שנולדו בישראל נקרא נהוראי. היום הנהוראי הממוצע בן 15. חמישים שמות אופנתיים עוברים את אותו מחזור: כ-16 שנה עולים, ואחרי עשר שנים נשאר חצי.'),
  dict(slug='radar', lang='he', langs=['he', 'en'], whole=True,
       url={'he': 'https://israelolympicsradar.yonatanback.com/', 'en': 'https://israelolympicsradar.yonatanback.com/en/'},
       img_en='https://israelolympicsradar.yonatanback.com/en/preview.png', img_he='https://israelolympicsradar.yonatanback.com/preview.png',
       alt='Title card: Israel Olympics Radar. How many medals will Israel win in Los Angeles? A big blue number of expected medals',
       t_en='Israel Olympics Radar: How Many Medals Will Israel Win in Los Angeles?',
       b_en="A live forecast in 11 sports, from judo and windsurfing to lacrosse and show jumping. Israel's medal odds for Los Angeles 2028, worked out from real results and updated after each competition.",
       t_he='הרדאר האולימפי של ישראל: כמה מדליות ישראל תביא מלוס אנג׳לס?',
       b_he='תחזית חיה ב-11 ענפים, מג׳ודו וגלישת רוח ועד לקרוס וקפיצות ראווה. הסיכוי של ישראל למדליות בלוס אנג׳לס 2028, מחושב מתוצאות אמת ומתעדכן אחרי כל תחרות.'),
  dict(slug='outside', lang='he', langs=['he', 'en'], paths={'en': 'outside/en/'}, img_en='outside/card.png', img_he='outside/preview.png',
       alt='Title card: A Different City Every Hour. A dark map of Tel Aviv with colored dots for people out of home, one color per age',
       t_en='A Different City Every Hour',
       b_en='By day, parents of small kids and young people are out at about the same rate. After 8 PM they split. A live map of Tel Aviv, quarter hour by quarter hour: who is out, by age, in your neighborhood.',
       t_he='עיר אחרת בכל שעה',
       b_he='ביום, הורים לילדים קטנים וצעירים בחוץ כמעט באותה מידה. אחרי 20:00 הם נפרדים. מפה חיה של תל אביב, רבע שעה אחר רבע שעה: מי בחוץ, לפי גיל, בשכונה שלכם.'),
  dict(slug='minifigs', lang='he', langs=['he', 'en'], paths={'en': 'minifigs/en/'}, img_en='minifigs/card.png', img_he='minifigs/preview.png',
       alt='Title card: This Pile of LEGO Is Worth $330. Claude Helped Me Find Out. A grid of photos of LEGO minifigures on a wooden table',
       t_en='This Pile of LEGO Is Worth $330. Claude Helped Me Find Out',
       b_en='How Claude, an AI, helped turn a bin of loose LEGO into a priced list: the first blurry try, 146 photos, the swaps and the mistakes. Then find the one figure worth more than ten of the others.',
       t_he='ערימת הלגו הזו שווה 970 שקל. Claude עזר לי לגלות',
       b_he='איך Claude עזר להפוך ארגז לגו לרשימה עם מחירים: הניסיון הראשון, 146 תמונות, ההחלפות והטעויות. ואז מצאו את הדמות ששווה יותר מעשר אחרות.'),
  dict(slug='passes', lang='he', langs=['he', 'en'], paths={'en': 'passes/en/'}, img_en='passes/card.png', img_he='passes/preview.png',
       alt='Title card: Every Road from Africa to Europe Runs Through a Few Small Spots in Israel. A dark 3D relief map of Wadi Ara with the pass in red and a beam of light on Megiddo',
       t_en='Every Road from Africa to Europe Runs Through a Few Small Spots in Israel',
       b_en='The hills leave only a few passes, and whoever held them held the road. Eight passes on a 3D map you can turn: pick one and watch forts rise, burn and rise again on the same spot, from Megiddo to Latrun.',
       t_he='כל הדרכים מאפריקה לאירופה עוברות בכמה נקודות קטנות בארץ',
       b_he='ההרים משאירים רק כמה מעברים, ומי ששלט בהם שלט בדרך. שמונה מעברים על מפה תלת ממדית שאפשר לסובב: בוחרים מעבר ורואים מבצרים קמים, נחרבים וקמים שוב באותו מקום, ממגידו ועד לטרון.'),
  dict(slug='rain', lang='he', langs=['he', 'en'], paths={'en': 'rain/en/'}, img_en='rain/card.png', img_he='rain/preview.png',
       alt="Title card: The Week the Rain Didn't Stop. A grid of every hour from 28 November to 6 December 2026, blue where it rained, solid blue from 2 December on",
       t_en="The Week the Rain Didn't Stop",
       b_en='For five days in a row it rained ten hours or more a day in Tel Aviv, a first since 1973. Play the week hour by hour and race it against the biggest storms: 79 hours of rain in five days, a tie with December 2013.',
       t_he='השבוע שבו הגשם לא הפסיק',
       b_he='חמישה ימים ברצף ירד גשם בתל אביב עשר שעות ויותר ביום, לראשונה מאז 1973. נגנו את השבוע שעה אחרי שעה ותראו אותו מול הסערות הגדולות: 79 שעות גשם בחמישה ימים, תיקו עם דצמבר 2013.'),
  dict(slug='skyline', lang='he', langs=['he', 'en'], paths={'en': 'skyline/en/'}, img_en='skyline/card.png', img_he='skyline/preview.png',
       alt='Title card: Almost Nothing for 34 Years. Then a Hundred Towers in and Around Tel Aviv. A white 3D model of the Tel Aviv area with its towers in grey and orange',
       t_en='Almost Nothing for 34 Years. Then a Hundred Towers in and Around Tel Aviv',
       b_en='In 1999 the Tel Aviv area had four buildings over 120 meters. Today it has a hundred. A 3D model you can turn and play through the years, with every tower in its place.',
       t_he='34 שנה כמעט כלום. ואז מאה מגדלים בתל אביב והסביבה',
       b_he='ב־1999 היו בגוש דן ארבעה בניינים מעל 120 מטר. היום יש מאה. מודל תלת־ממדי שאפשר לסובב ולהריץ בשנים, עם כל מגדל במקום שלו.'),
  dict(slug='forecast', lang='he', langs=['he', 'en'], paths={'en': 'forecast/en/'}, img_en='forecast/card.png', img_he='forecast/preview.png',
       alt='Title card: Who Knew It Would Rain? Two dark maps of Israel a week before a storm: the AI model already shows the rain, the physics model is almost empty',
       t_en='Who Knew It Would Rain?',
       b_en='Almost every weather forecast rests on the same handful of global models. Four of them, one an AI, against the rain that fell in Israel last winter. Play the map: a week before the storm, the AI model already saw most of the rain.',
       t_he='מי ידע שיירד גשם?',
       b_he='כמעט כל תחזית מזג אוויר נשענת על אותו קומץ מודלים עולמיים. ארבעה מהם, אחד מהם AI, מול הגשם שירד בארץ בחורף שעבר. מפה שאפשר לנגן: שבוע לפני הסערה, מודל ה-AI כבר ראה את רוב הגשם.'),
  dict(slug='geddes', lang='he', langs=['he', 'en'], paths={'en': 'geddes/en/'}, img_en='geddes/card.png', img_he='geddes/preview.png',
       alt='Title card: I Looked for a Garden for My Daughter. I Found What It Is Worth. A map of central Tel Aviv with the blocks of the 1925 Geddes plan in orange and their small gardens in green',
       t_en='I Looked for a Garden for My Daughter. I Found What It Is Worth',
       b_en='In 1925 every block in Tel Aviv was promised a small garden. 27 of 64 got one. A live map of the blocks, and what a garden adds to the price of an apartment: 5.5% if you live right on it, nothing a few steps away.',
       t_he='חיפשתי גינה ללכת אליה עם הילדה. מצאתי כמה היא שווה',
       b_he='ב-1925 הובטחה לכל בלוק בתל אביב גינה קטנה. 27 מתוך 64 קיבלו אחת. מפה חיה של הבלוקים, וכמה גינה מוסיפה למחיר דירה: 5.5% אם גרים ממש עליה, כלום כמה צעדים משם.'),
  dict(slug='streams', lang='he', langs=['he', 'en'], paths={'en': 'streams/en/'}, img_en='streams/card.png', img_he='streams/preview.png',
       alt='Title card: Where Does Your Rain Go? A dark map of Israel with every stream drawn in the color of the sea it ends in: blue for the Mediterranean, pink for the Dead Sea',
       t_en='Where Does Your Rain Go?',
       b_en='Tap anywhere in Israel, or search a town, and follow a raindrop downstream to its sea. Almost half the land never reaches the Mediterranean: it drains inland, to the Dead Sea.',
       t_he='לאן הולך הגשם שלכם?',
       b_he='לחצו על כל נקודה בארץ, או חפשו יישוב, ועקבו אחרי טיפת גשם עד הים שלה. כמעט חצי מהשטח לא מגיע לים התיכון: המים זורמים פנימה, לים המלח.'),
  dict(slug='block', lang='he', langs=['he', 'en'], paths={'en': 'block/en/'}, img_en='block/card.png', img_he='block/preview.png',
       alt='Title card: They Flipped Half a Street. Did It Help? A map of one Tel Aviv block with King George Street in red and the flipped half of Shimshon Street in green',
       t_en='They Flipped Half a Street. Did It Help?',
       b_en='King George Street in Tel Aviv went one-way, and half of one small street was flipped with it. A running simulation of one city block, before and after: who can still drive in, and who finds parking.',
       t_he='הפכו כיוון של חצי רחוב. זה עזר?',
       b_he="רחוב המלך ג'ורג' בתל אביב הפך לחד-סטרי, וחצי מרחוב קטן אחד התהפך איתו. סימולציה רצה של בלוק אחד, לפני ואחרי: מי עוד יכול להיכנס, ומי מוצא חניה."),
  dict(slug='settlements', lang='he', langs=['he', 'en'], paths={'en': 'settlements/en/'}, img_en='settlements/card.png', img_he='settlements/preview.png',
       alt='Title card: When Was Your Town Founded? A map of Israel with a dot for every Jewish locality, colored by the period it was founded in',
       t_en='When Was Your Town Founded?',
       b_en='Every Jewish locality in Israel by founding year, 1870 to today. 1,119 dots on a map you can play and search, eight periods, and how settlement moved south.',
       t_he='מתי קם היישוב שלכם?',
       b_he='כל יישוב יהודי בישראל לפי שנת הקמה, מ-1870 ועד היום. 1,119 נקודות על מפה שאפשר להריץ ולחפש בה, שמונה תקופות, ואיך ההתיישבות זזה דרומה.'),
  dict(slug='ships', lang='he', langs=['he', 'en'], paths={'en': 'ships/en/'}, img_en='ships/card.png', img_he='ships/preview.png',
       alt='Title card: Every Kid Thought the Ship Was Theirs. A 3D model of a wooden pirate ship playground',
       t_en='Every Kid Thought the Ship Was Theirs',
       b_en='The wooden pirate ships that landed in Israeli playgrounds in 1988: a map of where they stood, who built them, how they ended, and a 3D ship to climb on.',
       t_he='כל ילד היה בטוח שרק לו יש ספינה',
       b_he='ספינות הפיראטים מעץ שנחתו בגני השעשועים בארץ ב-1988: מפה של המקומות שבהם עמדו, מי בנה אותן, מה עלה בגורלן, וספינה בתלת-ממד לטפס עליה.'),
  dict(slug='winter', lang='he', langs=['he', 'en'], paths={'en': 'winter/en/'}, img_en='winter/card.png', img_he='winter/preview.png',
       alt='Title card: One Day in Five. A class of 16 toddlers, sick kids per day through one winter',
       t_en='One Day in Five',
       b_en='How often a toddler in daycare gets sick in winter, when it peaks, and whether it pays off later. A simulated class of 16, run through one winter.',
       t_he='יום אחד מכל חמישה',
       b_he='כמה פעמים פעוט בגן חולה בחורף, מתי זה בשיא, והאם זה משתלם אחר כך. גן מדומה של 16 ילדים, לאורך חורף אחד.'),
  dict(slug='windsurf', lang='he', langs=['he', 'en'], paths={'en': 'windsurf/en/'}, img_en='windsurf/card.png', img_he='windsurf/preview.png',
       alt='Title card: The Best Team Ever? Half of It. Every Israeli windsurfing result since 1992 on one chart',
       t_en='The Best Team Ever? Half of It.',
       b_en="Israel's Olympic windsurfers, 1992-2026: best ever for the women, not for the men. 1,224 results, one chart.",
       t_he='הנבחרת הכי טובה שהייתה לנו? חצי ממנה.',
       b_he='גולשי הרוח האולימפיים של ישראל, 1992-2026: הכי טובים אי פעם אצל הנשים, לא אצל הגברים. 1,224 תוצאות, גרף אחד.'),
  dict(slug='flyers', lang='en', langs=['en', 'he'], paths={'he': 'flyers/he/'}, img_en='flyers/preview.png', img_he='flyers/he/preview.png',
       alt='Frequent Flyers title card: a map of the United States covered with the flight routes of all 30 NBA teams',
       t_en='Frequent Flyers',
       b_en='An NBA team flies 45,000 miles a season. Watch all 30 do it on one animated map, then see what the miles actually cost.',
       t_he='נוסעים מתמידים',
       b_he='קבוצת NBA טסה 72,000 ק"מ בעונה. צפו בכל 30 הקבוצות עושות את זה על מפה מונפשת אחת, ואז ראו כמה הטיסות באמת עולות.'),
  dict(slug='dogfight', lang='en', langs=['en', 'he'], paths={'he': 'dogfight/he/'}, img_en='dogfight/preview.png', img_he='dogfight/he/preview.png',
       alt='Dogfight Ground School title card: a blue jet follows a red jet around a turn over the sea',
       t_en='Dogfight Ground School',
       b_en="A beginner's ground school for anyone who has tried a flight simulator: why the jet you are chasing keeps getting away, and six classic maneuvers in 3D.",
       t_he='קרב אוויר למתחילים',
       b_he='קורס קרקע לכל מי שניסה סימולטור טיסה: למה המטוס שאתם רודפים אחריו ממשיך לברוח, ושישה תמרונים קלאסיים בתלת-ממד.'),
  dict(slug='expected-goals', lang='en', langs=['en', 'he'], paths={'he': 'expected-goals/he/'}, img_en='expected-goals/preview.png', img_he='expected-goals/he/preview.png',
       alt='Expected goals by the numbers title card',
       t_en='Expected Goals by the Numbers',
       b_en='What xG is, whether it predicts anything, and why the league table lies.',
       t_he='שערים צפויים במספרים',
       b_he='מה זה xG, האם הוא מנבא משהו, ולמה טבלת הליגה משקרת.'),
  dict(slug='moreyball', lang='en', langs=['en', 'he'], paths={'he': 'moreyball/he/'}, img_en='moreyball/preview.png', img_he='moreyball/he/preview.png',
       alt='Moreyball by the numbers title card',
       t_en='Moreyball by the Numbers',
       b_en='How the NBA moved its shots to two places on the floor, told through 4.4 million shot locations.',
       t_he='מוריבול במספרים',
       b_he='איך ה-NBA העבירה את הזריקות לשני מקומות במגרש, דרך 4.4 מיליון מיקומי זריקה.'),
  dict(slug='moneyball', lang='en', langs=['en', 'he'], paths={'he': 'moneyball/he/'}, img_en='moneyball/preview.png', img_he='moneyball/he/preview.png',
       alt='Moneyball by the numbers title card',
       t_en='Moneyball by the Numbers',
       b_en="The 2002 Oakland A's rebuilt from the raw season data: how a poor team bought wins cheaply.",
       t_he='מאניבול במספרים',
       b_he='אוקלנד אתלטיקס של 2002, משוחזרת מנתוני העונה הגולמיים: איך קבוצה ענייה קנתה ניצחונות בזול.'),
  dict(slug='cousins', lang='en', langs=['en', 'he'], paths={'he': 'cousins/he/'}, img_en='cousins/cousins-preview.png', img_he='cousins/he/preview.png',
       alt='World map with circles showing Jewish population by region around 1922',
       t_en='A Nation of Cousins',
       b_en='3,000 years of the Jewish people on one animated map, and why any two Ashkenazi Jews are about fourth cousins.',
       t_he='עם של בני דודים',
       b_he='3,000 שנה של העם היהודי על מפה מונפשת אחת, ולמה כל שני יהודים אשכנזים הם בערך בני דודים מדרגה רביעית.'),
]

# Topics for the "More stories" block at the end of every article (src/more/more.js).
# Every story should sit in at least one topic: the block shows stories that share a topic first, then the newest.
TOPICS = {
  'move':    dict(en='Getting around', he='בדרכים', slugs=['busline', 'block', 'flyers']),
  'tlv':     dict(en='Tel Aviv up close', he='תל אביב מקרוב', slugs=['outside', 'skyline', 'geddes', 'block']),
  'map':     dict(en='Israel on a map', he='ישראל על המפה', slugs=['passes', 'streams', 'settlements', 'forecast', 'ships']),
  'weather': dict(en='Weather', he='מזג אוויר', slugs=['rain', 'forecast', 'streams']),
  'kids':    dict(en='Growing up', he='ילדים', slugs=['nametypes', 'jumps', 'nehorai', 'outside', 'minifigs', 'winter', 'ships', 'geddes']),
  'sport':   dict(en='Sports by the numbers', he='ספורט במספרים', slugs=['radar', 'windsurf', 'flyers', 'expected-goals', 'moreyball', 'moneyball']),
  'past':    dict(en='History', he='היסטוריה', slugs=['nametypes', 'jumps', 'passes', 'cousins', 'settlements', 'ships']),
  'sky':     dict(en='In the air', he='באוויר', slugs=['dogfight', 'flyers', 'forecast']),
}


def link(s, lang, base, medium):
    """Where a story's row points: its page here, or its own site with a tag that says the visit came from this one."""
    if 'url' in s:
        return s['url'][lang] + '?utm_source=yonatanback&utm_medium=' + medium
    return base + s.get('paths', {}).get(lang, s['slug'] + '/')


def pic(s, lang, base):
    f = s['img_he'] if lang == 'he' else s['img_en']
    return f if f.startswith('https://') else base + f


def stories_json():
    """The story list for the More stories block, written to /stories.json."""
    out = dict(topics={k: dict(en=v['en'], he=v['he']) for k, v in TOPICS.items()}, stories=[])
    for s in STORIES:
        langs = s.get('langs', [s['lang']])
        out['stories'].append(dict(
            slug=s['slug'],
            topics=[k for k, v in TOPICS.items() if s['slug'] in v['slugs']],
            href={l: link(s, l, '/', 'more_stories') for l in langs},
            img={l: pic(s, l, '/') for l in ('en', 'he')},
            t={'en': s['t_en'], 'he': s['t_he']},
        ))
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))


UI = {
  'en': dict(dir='ltr', base='', title="Yonatan's Data Stories",
             desc='Interactive pages that explain one subject through its numbers.',
             kicker='Interactive pages by Yonatan', h1='Data Stories',
             intro='Each page takes one subject and explains it through its numbers, with charts and maps you can play with.',
             other='he', other_label='עברית', other_href='he/',
             tag='In Hebrew', open='Open &rarr;', follow_text='New stories go up on LinkedIn first.',
             follow='Follow on LinkedIn &rarr;', linkedin='LinkedIn &#8599;',
             bn_new='New', bn_t='Ben Gurion 3D', bn_path='',
             bn_b='Planes landing and taking off at Ben Gurion airport, live, on a map you can zoom.',
             bn_go='Open &rarr;', bn_alt='3D map of the Ben Gurion airport terminal with planes parked at the gates'),
  'he': dict(dir='rtl', base='../', title='סיפורי דאטה של יונתן',
             desc='עמודים אינטראקטיביים שמסבירים נושא אחד דרך המספרים שלו.',
             kicker='מאת יונתן בק', h1='סיפורי דאטה',
             intro='דברים שרציתי לדעת, ובדקתי.',
             other='en', other_label='English', other_href='../',
             tag='באנגלית', open='לפתיחה &larr;', follow_text='סיפורים חדשים עולים קודם בלינקדאין.',
             follow='לעקוב בלינקדאין &larr;', linkedin='LinkedIn &#8599;',
             bn_new='חדש', bn_t='נתב״ג 3D', bn_path='he',
             bn_b='מטוסים נוחתים וממריאים בנתב״ג בזמן אמת, על מפה שאפשר להתקרב בה.',
             bn_go='לפתיחה &larr;', bn_alt='מפת 3D של טרמינל נתב״ג עם מטוסים בשערים'),
}

FONTS = ('https://fonts.googleapis.com/css2?family=Sofia+Sans+Extra+Condensed:wght@800;900'
         '&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@600'
         '&family=Heebo:wght@400;600;800;900&display=swap')

CSS = """
:root{--sea:#0e1730;--on:#e9edf7;--mut:#98a5c2;--line:#2a3860;--gold:#e8b93e;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--sea);color:var(--on);font:400 17px/1.55 "IBM Plex Sans",system-ui,sans-serif}
main{max-width:980px;margin-inline:auto;padding-inline:20px;padding-block:48px 80px;display:flex;flex-direction:column;gap:32px}
.k{font:600 12px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
h1{font:900 clamp(52px,10vw,104px)/.92 "Sofia Sans Extra Condensed","Arial Narrow",Impact,sans-serif;text-transform:uppercase;margin:10px 0 0;text-wrap:balance}
p{margin:0;max-width:60ch}
.card{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);border:1px solid var(--line);color:inherit;text-decoration:none}
.card img{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:1200/630;min-width:0}
.card>div{padding:22px;display:flex;flex-direction:column;gap:10px;justify-content:center;min-width:0}
.card h2{font:800 40px/.95 "Sofia Sans Extra Condensed","Arial Narrow",Impact,sans-serif;text-transform:uppercase;margin:0}
.card span{color:var(--mut);font-size:15.5px}
.card b,.li b{font:600 12px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);white-space:nowrap}
.card .meta{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.card i{font:600 11px/1 "IBM Plex Mono",ui-monospace,monospace;font-style:normal;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);border:1px solid var(--line);padding:4px 7px}
.card:hover,.card:focus-visible{border-color:var(--on);outline:none}
.top{display:flex;justify-content:space-between;align-items:baseline;gap:8px 12px;flex-wrap:wrap}
.nav{display:flex;gap:18px}
.tl{font:600 11px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);text-decoration:none;white-space:nowrap}
.tl:hover,.tl:focus-visible{color:var(--on);outline:none}
.tl.lang{color:var(--on);border:1px solid var(--line);padding:5px 8px;margin-block:-5px}
.tl.lang:hover,.tl.lang:focus-visible{border-color:var(--on)}
.li{display:flex;justify-content:space-between;align-items:center;gap:16px;border:1px solid var(--line);padding:20px 22px;color:inherit;text-decoration:none}
.li span{color:var(--mut);font-size:15.5px}
.li:hover,.li:focus-visible{border-color:var(--on);outline:none}
.row{display:flex;flex-direction:column;gap:16px}
.row .card{grid-template-columns:minmax(0,340px) minmax(0,1fr)}
.row .card h2{font-size:38px}
/* Hebrew: Heebo for everything, no letter tracking */
[lang=he] body{font-family:Heebo,system-ui,sans-serif}
[lang=he] .k,[lang=he] .card b,[lang=he] .li b,[lang=he] .card i,[lang=he] .tl:not([lang=en]){font-family:Heebo,system-ui,sans-serif;letter-spacing:0;font-size:14px}
[lang=he] h1{font-family:Heebo,system-ui,sans-serif;font-weight:900;line-height:1}
[lang=he] .card img{height:auto;align-self:center}
/* a row image with text right up to its edges (the radar card) is shown whole, never cropped */
.card img.whole{height:auto;align-self:center}
[lang=he] .card h2{font:800 30px/1.15 Heebo,system-ui,sans-serif}
[lang=he] .row .card h2{font-size:28px}
[lang=en] .tl.lang{font-family:Heebo,system-ui,sans-serif;letter-spacing:0;font-size:14px}
/* Banner for the Ben Gurion 3D site, above the header: a big card with a screenshot */
.bn{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);border:2px solid var(--gold);background:#16224a;color:inherit;text-decoration:none}
.bn img{display:block;width:100%;height:100%;object-fit:cover;aspect-ratio:1200/630;min-width:0}
.bn .tx{padding:26px 28px;display:flex;flex-direction:column;gap:12px;justify-content:center;min-width:0}
.bn em{align-self:flex-start;font:600 12px/1 "IBM Plex Mono",ui-monospace,monospace;font-style:normal;letter-spacing:.1em;text-transform:uppercase;background:var(--gold);color:var(--sea);padding:5px 8px}
.bn strong{color:var(--on);font:900 54px/.92 "Sofia Sans Extra Condensed","Arial Narrow",Impact,sans-serif;text-transform:uppercase}
.bn .tx>span{color:var(--mut);font-size:17px;line-height:1.45}
.bn b{font:600 13px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--gold)}
.bn:hover,.bn:focus-visible{background:#1c2b5c;outline:none}
[lang=he] .bn strong{font:900 46px/1 Heebo,system-ui,sans-serif}
[lang=he] .bn em,[lang=he] .bn b{font-family:Heebo,system-ui,sans-serif;letter-spacing:0;font-size:14px}
@media (max-width:700px){
  .bn{grid-template-columns:minmax(0,1fr)}
  .bn img{height:auto}
  .bn .tx{padding:16px 16px 18px;gap:10px}
  .bn strong{font-size:40px}
  [lang=he] .bn strong{font-size:34px}
  main{padding-block:28px 56px;gap:22px}
  h1{font-size:clamp(46px,15vw,72px)}
  .row .card{grid-template-columns:minmax(0,1fr)}
  .card img{height:auto}
  .card>div{padding:16px 16px 18px;gap:8px}
  .row .card h2{font-size:30px}
  [lang=he] .row .card h2{font-size:24px}
  .li{flex-direction:column;align-items:flex-start;gap:10px;padding:16px}
}
"""

GA = """<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-ZHETPL7EV5"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-ZHETPL7EV5');</script>
<!-- Site icon (favicon.svg, favicon.ico, apple-touch-icon.png at the site root) -->
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">"""

e = html.escape


def card(s, lang):
    u = UI[lang]
    href = e(link(s, lang, u['base'], 'home'))
    native = lang in s.get('langs', [s['lang']])
    img = pic(s, lang, u['base'])
    title, blurb = s['t_' + lang], s['b_' + lang]
    tag = '' if native else f'<i>{u["tag"]}</i>'
    hl = '' if native else f' hreflang="{s["lang"]}"'
    return (f'    <a class="card" href="{href}"{hl}>\n'
            f'      <img src="{img}"{' class="whole"' if s.get('whole') else ''} alt="{e(s["alt"])}" width="1200" height="630">\n'
            f'      <div><h2>{e(title)}</h2><span>{e(blurb)}</span><div class="meta"><b>{u["open"]}</b>{tag}</div></div>\n'
            f'    </a>')


def page(lang):
    u = UI[lang]
    url = SITE + ('he/' if lang == 'he' else '')
    rows = '\n'.join(card(s, lang) for s in STORIES)
    return f"""<!doctype html>
<html lang="{lang}" dir="{u['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(u['title'])}</title>
<meta name="description" content="{e(u['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="he" href="{SITE}he/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:title" content="{e(u['title'])}">
<meta property="og:description" content="{e(u['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{'he_IL' if lang == 'he' else 'en_US'}">
<meta property="og:image" content="{url}preview.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1730">
<link rel="stylesheet" href="{FONTS}">
<style>{CSS}</style>
{GA}
</head>
<body>
<main>
  <a class="bn" href="https://bengurion.yonatanback.com/{u['bn_path']}?utm_source=yonatanback&amp;utm_medium=banner&amp;utm_campaign=bengurion-launch" onclick="typeof gtag=='function'&&gtag('event','banner_click',{{banner:'bengurion',page_lang:'{lang}'}})">
    <img src="/bengurion-banner.jpg" alt="{e(u['bn_alt'])}" width="1200" height="630">
    <span class="tx"><em>{u['bn_new']}</em><strong>{u['bn_t']}</strong><span>{e(u['bn_b'])}</span><b>{u['bn_go']}</b></span>
  </a>
  <header>
    <div class="top"><span class="k">{e(u['kicker'])}</span><nav class="nav"><a class="tl lang" href="{u['other_href']}" lang="{u['other']}" hreflang="{u['other']}">{u['other_label']}</a><a class="tl" lang="en" href="https://www.linkedin.com/in/yonatan-back/" target="_blank" rel="noopener">{u['linkedin']}</a></nav></div>
    <h1>{e(u['h1'])}</h1>
  </header>
  <p>{e(u['intro'])}</p>
  <div class="row">
{rows}
  </div>
  <a class="li" href="https://www.linkedin.com/in/yonatan-back/" target="_blank" rel="noopener"><span>{e(u['follow_text'])}</span><b>{u['follow']}</b></a>
</main>
</body>
</html>
"""


if __name__ == '__main__':
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page('en'))
    os.makedirs(os.path.join(ROOT, 'he'), exist_ok=True)
    with open(os.path.join(ROOT, 'he', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page('he'))
    with open(os.path.join(ROOT, 'stories.json'), 'w', encoding='utf-8') as f:
        f.write(stories_json())
    with open(os.path.join(ROOT, 'src', 'more', 'more.js'), encoding='utf-8') as f, \
         open(os.path.join(ROOT, 'more.js'), 'w', encoding='utf-8') as g:
        g.write(f.read())
    for s in STORIES:
        if not any(s['slug'] in v['slugs'] for v in TOPICS.values()):
            print('warning: no topic for', s['slug'], '(add it to TOPICS)')
    for s in STORIES:
        for l in s.get('langs', [s['lang']]):
            f = os.path.join(ROOT, s.get('paths', {}).get(l, s['slug'] + '/'), 'index.html')
            if os.path.exists(f) and '/more.js' not in open(f, encoding='utf-8').read():
                print('warning: no More stories block in', os.path.relpath(f, ROOT), '(its build must add <script src="/more.js" defer>, see src/i18n.py head())')
            if os.path.exists(f) and '/favicon.svg' not in open(f, encoding='utf-8').read():
                print('warning: no site icon in', os.path.relpath(f, ROOT), '(its build must add the favicon links, see src/i18n.py head())')
    print('ok: index.html, he/index.html, stories.json, more.js,', len(STORIES), 'stories')
