"""Writes odds.json for la2028.html: medal and gold rates by Worlds signal, for two eras,
plus the medals that came with no Worlds medal first ("from nowhere") per Games."""
import json, os, io, contextlib, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('an', f'{H}/analyze.py'); an = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(an)
def bucket(r): return 'gold' if r['best'] == 'G' else ('multi' if r['n'] >= 2 else 'single')
have = {(r['games'], r['slot']) for r in an.rows}
out = {}
for era, lo, games in [('all', 1984, [1992,1996,2000,2004,2008,2012,2016,2021,2024]), ('recent', 2016, [2016,2021,2024])]:
    past = [r for r in an.rows if lo <= r['games'] <= 2024]
    b = {}
    for k in ['gold', 'multi', 'single']:
        sub = [r for r in past if bucket(r) == k]
        b[k] = dict(n=len(sub), m=sum(r['om'] != '-' for r in sub), g=sum(r['om'] == 'G' for r in sub))
    nowhere = [o for o in an.O if (int(o['games']), o['slot']) not in have and int(o['games']) in games]
    out[era] = dict(b=b, nowhere=dict(medals=len(nowhere), golds=sum(o['medal'] == 'G' for o in nowhere), games=len(games)))
out['la'] = [dict(s=r['slot'], yrs=[(int(w['year']), w['medal'], w['athlete']) for w in an.slots[(2028, r['slot'])]])
             for r in an.rows if r['games'] == 2028]
json.dump(out, open(f'{H}/odds.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ['all', 'recent']}, indent=0))
