"""Check the hand-carried Itiner-e extract: each row ends with a hash computed in the browser from the original numbers.
python3 -I roads_check.py data/roads_part*.txt"""
import sys, re
bad = n = 0
for f in sys.argv[1:]:
    for ln, r in enumerate(open(f, encoding='utf-8'), 1):
        r = r.rstrip('\n')
        if not r: continue
        t, name, nums, h = r.split('|'); hh = 0
        for v in re.split('[ ;]', nums): hh = (hh * 31 + int(v) + 100000) % 999983
        n += 1
        if hh != int(h): bad += 1; print('BAD', f, ln, name)
print(n, 'rows', bad, 'bad')
