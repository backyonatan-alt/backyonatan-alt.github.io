# Draft "pass by era" grid from data/forts.py. python3 grid.py <out.html>
import sys,os,html
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'data'))
from forts import R,ERAS
P=list(dict.fromkeys(r[0] for r in R))
C={(r[0],r[1]):r for r in R if r[3]!='X'}
nf=sum(1 for r in C.values() if r[3]=='F');na=len(C)
o=['<!doctype html><meta charset=utf-8><style>body{margin:0;background:#fff;font-family:"Helvetica Neue",Arial,sans-serif;color:#1c1c1c}',
'.w{width:1180px;padding:36px 40px}h1{font-size:30px;margin:0 0 6px}p{margin:0 0 18px;color:#555;font-size:16px}',
'table{border-collapse:separate;border-spacing:5px}th{font-size:12.5px;font-weight:600;color:#555;width:88px;vertical-align:bottom;padding-bottom:4px;line-height:1.15}',
'td.n{font-size:16px;font-weight:600;text-align:right;padding-right:10px;white-space:nowrap}',
'td.c{width:88px;height:54px;border-radius:5px;background:#f1efea}td.F{background:#b4532a}td.B,td.S{background:#fff;box-shadow:inset 0 0 0 3px #b4532a}',
'.k{display:flex;gap:22px;font-size:14px;color:#444;margin:14px 0 0 0;align-items:center}.k i{display:inline-block;width:22px;height:16px;border-radius:3px;vertical-align:-3px;margin-right:6px}',
'.d{font-size:12.5px;color:#888;margin-top:14px}</style><div class=w>',
'<h1>Eight passes, ten eras: a fort or garrison in %d of 80 squares</h1>'%nf,
'<p>Every one of the eight had a Crusader castle. Wadi Ara has something in 9 eras out of 10.</p><table><tr><th></th>']
for e in ERAS:o.append('<th>%s</th>'%e.replace(' and ','<br>and '))
o.append('</tr>')
for p in P:
    o.append('<tr><td class=n>%s</td>'%html.escape(p))
    for e in ERAS:
        r=C.get((p,e));o.append('<td class="c %s"></td>'%(r[3] if r else ''))
    o.append('</tr>')
o.append('</table><div class=k><span><i style="background:#b4532a"></i>Fort, walls or garrison</span><span><i style="box-shadow:inset 0 0 0 3px #b4532a"></i>Battle, army camp or road station only</span><span><i style="background:#f1efea"></i>Nothing found yet</span></div>')
o.append('<div class=d>DRAFT, first pass. Source for every square: English Wikipedia pages of the sites, listed per row in forts.csv. An empty square means nothing in the pages read so far.</div></div>')
open(sys.argv[1],'w').write(''.join(o))
