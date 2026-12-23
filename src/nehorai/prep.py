"""Pull one name's yearly series out of the CBS first-names table.

Source: CBS media release 391/2025 (published 8 Dec 2025), table 1,
https://www.cbs.gov.il/he/mediarelease/DocLib/2025/391/11_25_391t1.xlsx
Counts are the CURRENT first names of people born in each year (1949-2024)
who are in the population register, not names given at birth. '..' means
fewer than 5 (suppressed by CBS) and is written as an empty cell.

Usage: python3 src/nehorai/prep.py [name] [sheet]
"""
import csv, os, sys
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1] if len(sys.argv) > 1 else 'נהוראי'
sheet = sys.argv[2] if len(sys.argv) > 2 else 'בנים יהודים'
ws = openpyxl.load_workbook(os.path.join(HERE, 'data', 'cbs_391_2025_t1.xlsx'), read_only=True)[sheet]
rows = ws.iter_rows(values_only=True)
years = None
for r in rows:
    if r[0] == 'prati1':
        years = r[2:]
    elif years and str(r[0]).strip() == name:
        out = os.path.join(HERE, 'data', f'series_{name}.csv')
        with open(out, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['year', 'n'])
            for y, v in zip(years, r[2:]):
                if y is None:
                    continue
                w.writerow([y, '' if v == '..' else v])
        print('total', r[1], '->', out)
        break
else:
    sys.exit(f'{name} not found in {sheet}')
