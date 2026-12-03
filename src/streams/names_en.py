# python3 names_en.py -> names_en.json: English names for the English page.
#   towns: every locality in data.json, from the CBS English name column with the cleanup in ../settlements/names_en.py
#   streams: the stream names, from streams_en.txt (one per line, same order as data.json "names").
# The stream names are a transliteration (Nahal X, Wadi X, plus the usual English names for the big rivers),
# not from a source: the raw OpenStreetMap file with name:en is not in the repo. Fix a name in streams_en.txt.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'settlements'))
from names_en import cbs_names, tidy
# Localities with no English name in the CBS file (mostly industrial zones and institutions). Written by hand.
EXTRA = {'אורון': 'Oron', 'אזור תעסוקה משגב(תרדיון)': 'Misgav business park (Tradion)', 'אזור תעשייה אכזיב (מילואות)': 'Achziv industrial zone (Milu\'ot)',
  'אזור תעשייה הר-טוב': 'Har Tuv industrial zone', 'אזור תעשייה נעמן (מילואות)': 'Na\'aman industrial zone (Milu\'ot)', 'אילון תבור*': 'Ilan Tavor',
  'בי"ס אזורי מקיף (אשר)': 'Asher regional school', 'בית חולים פוריה': 'Poriya hospital', 'בר-לב': 'Bar-Lev', 'גבעת חביבה': 'Givat Haviva',
  'ים המלח-בתי מלון': 'Dead Sea hotels', 'מגדל תפן': 'Migdal Tefen', 'מפעלי ברקן': 'Barkan industrial park', 'מפעלי גליל עליון': 'Upper Galilee industrial zone',
  'מפעלי גרנות': 'Granot industrial zone', 'מפעלי העמק (יזרעאל)': 'HaEmek industrial zone (Jezreel)', 'מפעלי חבל מודיעים': 'Hevel Modi\'in industrial zone',
  'מפעלי ים המלח(סדום)': 'Dead Sea Works (Sodom)', 'מפעלי כנות': 'Knot industrial zone', 'מפעלי מישור רותם': 'Mishor Rotem industrial zone',
  'מפעלי מעון': 'Ma\'on industrial zone', 'מפעלי צומת מלאכי': 'Malachi Junction industrial zone', 'מפעלי צין-ערבה': 'Zin-Arava industrial zone',
  'מפעלי צמח': 'Tzemah industrial zone', 'מפעלי שאן': 'She\'an industrial zone', 'מרכז אזורי כדורי': 'Kadoorie regional center',
  'מרכז אזורי מרום הגליל': 'Merom HaGalil regional center', 'מרכז אזורי משגב': 'Misgav regional center', 'מרכז אזורי שוהם': 'Shoham regional center',
  'מרכז כ"ח': 'Merkaz Kaf Het', 'מרכז מיר"ב*': 'Merkaz Mirav', 'נאות חובב': 'Ne\'ot Hovav', 'נווה אילן*': 'Neve Ilan',
  'נמל תעופה בן-גוריון': 'Ben Gurion Airport', 'עד הלום': 'Ad Halom', 'פארק תעשיות ספירים': 'Sapirim industrial park',
  'פארק תעשיות עמק חפר': 'Emek Hefer industrial park', 'פורייה-כפר עבודה': 'Poriya-Kfar Avoda', 'פורייה-נווה עובד': 'Poriya-Neve Oved',
  'קמה (אזור תעשייה חקלאית)': 'Kama (agricultural industry zone)', 'קריית חינוך מרחבים*': 'Merhavim education campus', 'קרית חינוך עזתה': 'Azata education campus',
  'קרית תעופה': 'Kiryat Te\'ufa', 'שבלי-אום אל-גנם': 'Shibli-Umm al-Ghanam', 'שלומציון': 'Shlomtzion', 'תל חי (מכללה)': 'Tel Hai (college)',
  'תעשיון דלתון': 'Dalton industrial zone', 'תעשיון השרון': 'HaSharon industrial zone', 'תעשיון חבל יבנה': 'Hevel Yavne industrial zone',
  'תעשיון חצב*': 'Hatzav industrial zone', 'תעשיון מבצע*': 'Mivtza industrial zone', 'תעשיון מיתרים': 'Meitarim industrial zone',
  'תעשיון צריפין': 'Tzrifin industrial zone', 'תעשיון ראם*': 'Re\'em industrial zone', 'תעשיון שח"ק': 'Shahak industrial zone',
  'תעשיות גליל תחתון': 'Lower Galilee industrial zone', 'ניצנה (קהילת חינוך)': 'Nitzana'}
data = json.load(open(D + '/data.json', encoding='utf-8'))
cbs = cbs_names()
towns, missing = {}, []
for t in data['towns']:
    n = t[0]
    if n in EXTRA: towns[n] = EXTRA[n]
    elif n in cbs: towns[n] = tidy(n, cbs[n])
    else: missing.append(n)
en = [l.rstrip('\n') for l in open(D + '/streams_en.txt', encoding='utf-8') if l.strip()]
assert len(en) == len(data['names']), (len(en), len(data['names']))
json.dump({'towns': towns, 'streams': en}, open(D + '/names_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(towns), 'towns,', len(en), 'streams, towns missing:', missing)
