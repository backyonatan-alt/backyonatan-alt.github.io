# python3 names_en.py -> names_en.json: Hebrew locality name (as in data.json) -> English name.
# Source: the English name column of the same CBS files prep.py reads, plus name_en in data/gone_research.csv.
import json, os, csv, re
import openpyxl, xlrd
D = os.path.dirname(os.path.abspath(__file__))
def fix(s):
    s = re.sub(r'\s+', ' ', str(s).strip()).replace(' - ', '-').replace(' -', '-').replace('- ', '-')
    if s.isupper():  # the 2004 file is all caps
        s = re.sub(r"[A-Za-z]+('[A-Za-z]+)?", lambda m: m.group(0).capitalize(), s.lower())
    return s
def cbs_names():
    """Hebrew name -> cleaned English name for every locality in the CBS 2023 and 2004 files and gone_research.csv."""
    out = {}
    ws = openpyxl.load_workbook(D + '/data/bycode2023.xlsx', read_only=True, data_only=True).active
    it = ws.iter_rows(values_only=True); H = next(it)
    for r in it:
        r = dict(zip(H, r))
        if r['שם יישוב'] and r['שם יישוב באנגלית']:
            out[r['שם יישוב'].strip().replace(' -', '-')] = fix(r['שם יישוב באנגלית'])
    sh = xlrd.open_workbook(D + '/data/bycode2004.xls').sheet_by_index(0); H4 = sh.row_values(0)
    for i in range(1, sh.nrows):
        r = dict(zip(H4, sh.row_values(i)))
        n = str(r['שם יישוב מלא']).strip()
        if n and n not in out and r['שם יישוב באנגלית']:
            out[n] = fix(r['שם יישוב באנגלית'])
    for r in csv.DictReader(open(D + '/data/gone_research.csv', encoding='utf-8')):
        out.setdefault(r['name_he'], r['name_en'])
    return out
# The CBS names use academic spelling (Qiryat, Kefar, Newe, Herzliyya). A light cleanup for readers,
# then the usual English spelling for well-known places. Change COMMON to fix a name.
RULES = [(r'\bQiryat\b', 'Kiryat'), (r'\bKefar\b', 'Kfar'), (r'\bBet\b', 'Beit'), (r'\bBene\b', 'Bnei'),
         (r'\bSede\b', 'Sde'), (r'\bMizpe\b', 'Mitzpe'), (r'\bGanne\b', 'Ganei'), (r'\bZur\b', 'Tzur'),
         (r"\bGiv'at", 'Givat'), ('q', 'k'), ('Q', 'K'), ('w', 'v'), ('W', 'V'), ('yy', 'y'), (r'\bZiyon\b', 'Zion'), (r'(\S)\(', r'\1 (')]
COMMON = {'ירושלים': 'Jerusalem', 'חיפה': 'Haifa', 'טבריה': 'Tiberias', 'צפת': 'Safed', 'תל אביב-יפו': 'Tel Aviv-Yafo',
  'מקווה ישראל': 'Mikveh Israel', 'פתח תקווה': 'Petah Tikva', 'זכרון יעקב': 'Zichron Yaakov', 'ראש פינה': 'Rosh Pina',
  'ראשון לציון': 'Rishon LeZion', 'נס ציונה': 'Ness Ziona', 'רעננה': "Ra'anana", 'גבעתיים': 'Givatayim', 'בני ברק': 'Bnei Brak',
  'הרצליה': 'Herzliya', 'קריית אתא': 'Kiryat Ata', 'נהריה': 'Nahariya', 'אשקלון': 'Ashkelon', 'באר שבע': 'Beersheba',
  'קריית שמונה': 'Kiryat Shmona', 'אילת': 'Eilat', 'ירוחם': 'Yeruham', 'מבשרת ציון': 'Mevaseret Zion',
  'קריית מלאכי': 'Kiryat Malachi', 'שדרות': 'Sderot', 'כרמיאל': 'Karmiel', 'מעלה אדומים': "Ma'ale Adumim", 'אריאל': 'Ariel',
  'קיסריה': 'Caesarea', 'קצרין': 'Katzrin', 'מודיעין-מכבים-רעות': "Modi'in-Maccabim-Re'ut", 'מודיעין עילית': "Modi'in Illit",
  'כפר עציון': 'Kfar Etzion', 'כפר סבא': 'Kfar Saba', 'עכו': 'Acre', 'בית שאן': "Beit She'an", 'נהלל': 'Nahalal',
  'דגניה א\'': 'Degania Alef', 'מטולה': 'Metula', 'גדרה': 'Gedera', 'נגבה': 'Negba', 'רביבים': 'Revivim'}
def tidy(he, en):
    if he in COMMON: return COMMON[he]
    for a, b in RULES: en = re.sub(a, b, en)
    return en

if __name__ == '__main__':
  out = {k: tidy(k, v) for k, v in cbs_names().items()}
  data = json.load(open(D + '/data.json', encoding='utf-8'))
  need = [p[0] for p in data['pts'] + data['old']]
  res = {n: out[n] for n in need if n in out}
  missing = [n for n in need if n not in out]
  json.dump(res, open(D + '/names_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
  print(len(res), 'names, missing:', missing)
