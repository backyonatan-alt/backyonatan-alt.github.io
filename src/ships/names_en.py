# python3 -I src/ships/names_en.py -> src/ships/names_en.json: English town names for the English page.
# Source: the CBS English name column with the cleanup in ../settlements/names_en.py (cbs_names, tidy).
# CBS: which CBS locality a ship town belongs to, when the page uses a shorter or older name.
# EXTRA: places the CBS file has no row for (neighborhoods, parts of a city), plus everyday spellings
# where the CBS spelling is academic. Written by hand. Fix a name here, not in the json.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'settlements'))
from names_en import cbs_names, tidy
CBS = {'נהריה': 'נהרייה'}
EXTRA = {'מעלות': "Ma'alot", 'רעות': 'Reut', 'עפולה עילית': 'Afula Illit', 'קריית חיים': 'Kiryat Haim',
         'כוכב יאיר': 'Kokhav Yair', 'עמנואל': 'Emanuel', 'עין גב': 'Ein Gev'}
if __name__ == '__main__':
    import importlib.util
    sp = importlib.util.spec_from_file_location('ships_prep', D + '/prep.py'); prep = importlib.util.module_from_spec(sp); sp.loader.exec_module(prep)
    cbs = cbs_names()
    out, missing = {}, []
    for t in dict.fromkeys(s[0] for s in prep.ROWS):
        k = CBS.get(t, t)
        if t in EXTRA: out[t] = EXTRA[t]
        elif k in cbs: out[t] = tidy(k, cbs[k])
        else: missing.append(t)
    json.dump(out, open(D + '/names_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(len(out), 'names, missing:', missing)
