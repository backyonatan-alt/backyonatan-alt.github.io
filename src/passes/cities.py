"""Today's cities for the passes map: CBS localities (positions from the streams story's data.json, CBS 2023 file).
Jenin and Nablus are not in the CBS file: placed at the Itiner-e road nodes Ginae and Neapolis.
python3 -I cities.py <src/streams/data.json> <out dir>  -> cities.json"""
import sys, json
EN = {'חיפה': 'Haifa', 'תל אביב-יפו': 'Tel Aviv', 'ירושלים': 'Jerusalem', 'נתניה': 'Netanya', 'חדרה': 'Hadera', 'עפולה': 'Afula', 'נצרת': 'Nazareth',
      'טבריה': 'Tiberias', 'פתח תקווה': 'Petah Tikva', 'ראש העין': 'Rosh HaAyin', 'אום אל-פחם': 'Umm al-Fahm', 'יקנעם עילית': 'Yokneam Illit',
      'זכרון יעקב': 'Zikhron Yaakov', 'בית שאן': 'Beit She\'an', 'מודיעין-מכבים-רעות': 'Modiin', 'אשדוד': 'Ashdod', 'אשקלון': 'Ashkelon',
      'כפר סבא': 'Kfar Saba', 'לוד': 'Lod', 'רמלה': 'Ramla', 'כרמיאל': 'Karmiel', 'עכו': 'Akko', 'נהרייה': 'Nahariya', 'צפת': 'Safed',
      'בית שמש': 'Beit Shemesh', 'הרצלייה': 'Herzliya', 'ראשון לציון': 'Rishon LeZion', 'רחובות': 'Rehovot'}
BIG = {'Haifa', 'Tel Aviv', 'Jerusalem'}
out = [{'n': EN[n], 'he': n, 'la': la, 'lo': lo, 'big': EN[n] in BIG} for n, la, lo in json.load(open(sys.argv[1]))['towns'] if n in EN]
out += [{'n': 'Jenin', 'he': "ג'נין", 'la': 32.462, 'lo': 35.301, 'big': False}, {'n': 'Nablus', 'he': 'שכם', 'la': 32.219, 'lo': 35.263, 'big': False}]
assert len(out) == len(EN) + 2
json.dump(out, open(sys.argv[2] + '/cities.json', 'w'), ensure_ascii=False, indent=0)
print(len(out), 'cities')
