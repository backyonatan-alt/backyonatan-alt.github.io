"""Writes chart_data.json for charts.html from the same slots analyze.py uses."""
import json, os, io, contextlib
H = os.path.dirname(os.path.abspath(__file__))
import importlib.util
spec = importlib.util.spec_from_file_location('an', f'{H}/analyze.py'); an = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(an)
past = [r for r in an.rows if r['games'] <= 2024]
def b(sub): return dict(m=sum(r['om'] != '-' for r in sub), n=len(sub))
buckets = [dict(k='gold', **b([r for r in past if r['best'] == 'G'])),
           dict(k='multi', **b([r for r in past if r['best'] != 'G' and r['n'] >= 2])),
           dict(k='single', **b([r for r in past if r['best'] != 'G' and r['n'] == 1]))]
have = {(r['games'], r['slot']) for r in an.rows}
olymp = [dict(g=int(r['games']), a=r['athlete'], m=r['medal'], w=(int(r['games']), r['slot']) in have) for r in an.O]
slots = [dict(g=r['games'], s=r['slot'], om=r['om'], who=r['who'], best=r['best'], n=r['n']) for r in an.rows]
la = [dict(s=r['slot'], who=r['who'], best=r['best'], n=r['n'],
           yrs=[(int(w['year']), w['medal'], w['athlete']) for w in an.slots[(2028, r['slot'])]])
      for r in an.rows if r['games'] == 2028]
json.dump(dict(buckets=buckets, olymp=olymp, slots=slots, la=la), open(f'{H}/chart_data.json', 'w'), ensure_ascii=False, indent=1)
print(buckets)
