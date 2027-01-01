"""First look picture: six panels, every name a thin line, two named examples. python3 figure.py <node_modules> <out.html>"""
import sys
from name_types import *
NM,OUT=sys.argv[1:3]
F=load(); tot=sum(f['N'] for f in F)
for f in F: f['k']=kind(f); a,b=mid(f); f['iq']=b-a
P=[('always','תמיד כאן','ירדו, אבל אף פעם לא מתחת לרבע מהשיא.',[('דוד',1),('שלמה',1)]),
('back','הלכו וחזרו','נפלו לחצי או פחות, ואז חזרו.',[('רות',0),('ישראל',1)]),
('old','של סבא וסבתא','בשיא עד 1960, ומאז לא חזרו.',[('שושנה',0),('יפה',0)]),
('flash','הבזק','עד 15 שנה מעל חצי מהשיא, וזהו.',[('קרן',0),('אלירן',1)]),
('hill','גל רחב','יותר מ-15 שנה מעל חצי מהשיא, ואז ירידה.',[('עומרי',1),('נועה',0)]),
('now','עכשיו','בשיא או קרוב אליו. עוד לא יודעים איך זה ייגמר.',[('לביא',1),('אביגיל',0)])]
W,H_,L,R_,T,B=490,250,40,12,14,26
x=lambda y:L+(y-1949)/75*(W-L-R_); yy=lambda q:T+(1-q)*(H_-T-B)
def path(q): return 'M'+'L'.join(f'{x(y):.1f},{yy(v):.1f}' for y,v in zip(Y,q))
LAB={'דוד':(1990,.64),'שלמה':(1968,.33),'רות':(1975,.1),'ישראל':(1993,.93),'שושנה':(1976,.33),'יפה':(1963,.92),'קרן':(1966,.9),'אלירן':(1994,.9),'עומרי':(1976,.8),'נועה':(2017,.9),'לביא':(2018.5,.3),'אביגיל':(1996,.5)}
h=''
for k,t,d,ex in P:
    G=[f for f in F if f['k']==k]; s=''
    for v in(0,.5,1): s+=f'<line x1={L} x2={W-R_} y1={yy(v)} y2={yy(v)} stroke="#ddd"/><text x={L-6} y={yy(v)+5} text-anchor=end class=t>{int(v*100)}%</text>'
    for y in(1950,1975,2000,2024): s+=f'<text x={x(y)} y={H_-5} text-anchor={"end" if y==2024 else "middle"} class=t>{y}</text>'
    op=min(.5,9/len(G)+.08)
    for f in G: s+=f'<path d="{path(f["q"])}" fill=none stroke="#777" stroke-opacity={op:.2f} />'
    for i,(n,g) in enumerate(ex[::-1]):
        f=[f for f in G if f['n']==n and f['g']==g][0]; c=['#111','#e4002b'][i]
        s+=f'<path d="{path(f["q"])}" fill=none stroke="{c}" stroke-width=3.5 />'
    for i,(n,g) in enumerate(ex): a,b=LAB[n]; s+=f'<text x={x(a)} y={yy(b)} text-anchor=middle class=n fill="{["#e4002b","#111"][i]}">{n}</text>'
    h+=f'''<section><h2>{t}</h2><p>{d}</p><svg viewBox="0 0 {W} {H_}" direction=ltr>{s}</svg><p class=m>{len(G)} שמות, {100*sum(f["N"] for f in G)/tot:.0f}% מהאנשים. בשם טיפוסי, חצי מהאנשים נולדו בטווח של <b>{np.median([f["iq"] for f in G]):.0f} שנים</b></p></section>'''
ff=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url({NM}/@fontsource/{p}/files/{p}-{u}-{w}-normal.woff2);unicode-range:{r}}}" for a,p,w in(('F','frank-ruhl-libre',900),('A','assistant',400),('A','assistant',700)) for u,r in(('hebrew','U+0590-05FF'),('latin','U+0000-00FF')))
open(OUT,'w').write(f'''<!DOCTYPE html><html dir=rtl><meta charset=utf-8><style>{ff}
body{{margin:0;width:1080px;padding:36px 30px;box-sizing:border-box;font:19px/1.35 A;color:#111;background:#fff}}h1{{font:900 46px/1.1 F;margin:0 0 8px}}
main{{display:grid;grid-template-columns:1fr 1fr;gap:26px 30px;margin-top:22px}}section{{border-top:3px solid #111;padding-top:8px}}h2{{font:900 31px/1.1 F;margin:0}}p{{margin:4px 0}}svg{{width:100%;display:block}}
.t{{font:15px A;fill:#666}}.n{{font:700 21px A;paint-order:stroke;stroke:#fff;stroke-width:5px}}.m{{color:#555;font-size:17px}}</style>
<h1>אפשר לחלק את השמות בישראל לשש צורות</h1><p>כל קו הוא שם. הגובה: חלקו בלידות של אותה שנה, ביחס לשיא שלו עצמו.</p><main>{h}</main>
<p class=m style="margin-top:20px">{len(F)} שמות יהודיים עם 2,000 איש ומעלה, ממוצע של חמש שנים, 1949 עד 2024. מקור: למ״ס. כולל עולים, לפי שנת הלידה והשם הנוכחי.</p></html>''')
