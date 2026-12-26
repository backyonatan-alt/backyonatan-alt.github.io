import json,base64
from PIL import Image,ImageDraw
R=json.load(open('pair/route.json'));B=lambda p:base64.b64encode(open(p,'rb').read()).decode();ff=open('pair/v2.html').read().split('<style>')[1].split(' html,body')[0]
def when(tr,s):
  for a,b in zip(tr,tr[1:]):
    if a[1]<=s<b[1]: return a[0]+(b[0]-a[0])*(s-a[1])/(b[1]-a[1])
top=[when(R['tr'][n],800) for n in R['N']];bot=sorted(when(R['tr'][n],16920) for n in R['N'])
h=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}'
print([h(t) for t in top],[h(t) for t in bot])
E0,N1=-20000,18000;x0,y0,x1,y1=-15600,17700,-4000,-4752 # map crop 560x856.. metres
W=620;k=W/(x1-x0);H=round((y0-y1)*k)
im=Image.open('pair/base.png').crop(((x0-E0)//4,(N1-y0)//4,(x1-E0)//4,(N1-y1)//4)).resize((W*2,H*2),Image.LANCZOS);im.save('pic/b.jpg',quality=93)
pts=' '.join(f'{(e-x0)*k:.1f},{(y0-n)*k:.1f}' for e,n in R['route'])
P=lambda s:((R['route'][s//40][0]-x0)*k,(y0-R['route'][s//40][1])*k)
u,z=P(800),P(16920)
bus=lambda x,y,s=1:f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-27" y="-23" width="54" height="46" rx="11" fill="#ffd91a" stroke="#141921" stroke-width="3"/><text y="11" text-anchor="middle" font-weight="800" font-size="31" fill="#141921">25</text></g>'
def line(ts,t0,y,lab,extra):
  X=lambda t:840-(t-t0)/60*18.6   # right to left, 18.6 px a minute
  o=f'<line x1="870" x2="60" y1="{y}" y2="{y}" stroke="#3e4856" stroke-width="5" stroke-linecap="round"/>'
  xs=[X(t) for t in ts]
  # keep pairs readable: stack a bus that would cover the one before it
  last=[];
  for i,x in enumerate(xs):
    lv=0
    while any(abs(x-a)<50 and lv==b for a,b in last): lv+=1
    last.append((x,lv));o+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y-14}" y2="{y+14}" stroke="#ffd91a" stroke-width="4"/>'+bus(x,y-44-lv*50)
  return o+extra(X)
def ex1(X): return ''.join(f'<text x="{X(t):.0f}" y="545" class="t">{h(t)}</text>' for t in top)
def ex2(X):
  a,b=X(bot[2])-34,X(bot[3])+34
  return f'<text x="{X(bot[1]):.0f}" y="905" class="t">{h(bot[0])} עד {h(bot[2])}</text><text x="{X(bot[4]):.0f}" y="905" class="t">{h(bot[4])}</text><path d="M{a:.0f} 846V822M{a:.0f} 834H{b:.0f}M{b:.0f} 846V822" stroke="#ff5a3c" stroke-width="5" fill="none"/><text x="{(a+b)/2:.0f}" y="800" class="w">31 דקות בלי אוטובוס</text>'
svg=line(top,top[0],500,'',ex1)+line(bot,bot[0],860,'',ex2)
open('pic/m.html','w').write(f'''<!doctype html><meta charset=utf-8><html dir=rtl><style>{ff}body{{margin:0;width:1600px;height:1200px;background:#141921;color:#fff;font-family:Heebo;position:relative;overflow:hidden}}
.m{{position:absolute;left:0;top:0;width:{W}px;height:1200px;overflow:hidden}}.m img,.m svg{{position:absolute;left:0;top:{(1200-H)//2}px;width:{W}px;height:{H}px}}.m:after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#14192100 88%,#141921)}}
.r{{position:absolute;left:{W}px;top:0;width:920px;height:1200px}}h1{{font:800 66px/1.12 Heebo;margin:62px 20px 0 0}}h1 b{{color:#ffd91a}}.r svg{{position:absolute;left:0;top:0;width:920px;height:1200px;font-family:Heebo}}
.h{{position:absolute;right:20px;font:700 36px Heebo}}.t{{font:700 25px Heebo;fill:#c3cad2;text-anchor:middle}}.w{{font:800 38px Heebo;fill:#ff7a5f;text-anchor:middle}}
.e{{position:absolute;right:20px;top:978px;font:700 38px/1.35 Heebo}}.e b{{color:#ffd91a}}.s{{position:absolute;right:20px;bottom:18px;font:500 17px Heebo;color:#aab3bd}}</style>
<div class=m><img src="data:image/jpeg;base64,{B('pic/b.jpg')}"><svg viewBox="0 0 {W} {H}" direction=rtl><polyline points="{pts}" fill="none" stroke="#141921" stroke-width="13" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="#ffd91a" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="{u[0]}" cy="{u[1]}" r="11" fill="#fff" stroke="#ff5a3c" stroke-width="6"/><circle cx="{z[0]}" cy="{z[1]}" r="11" fill="#fff" stroke="#ff5a3c" stroke-width="6"/>
<text x="{u[0]}" y="{u[1]-52}" text-anchor="middle" font-size="32" font-weight="700" fill="#fff">האוניברסיטה</text><text x="{z[0]+28}" y="{z[1]+10}" text-anchor="end" font-size="32" font-weight="700" fill="#fff">בת ים</text></svg></div>
<div class=r><h1>חיכיתם חצי שעה לקו 25.<br><b>ואז הגיעו שניים ביחד.</b></h1><div class=h style="top:330px">יוצאים מהאוניברסיטה: בערך כל 8 דקות</div><div class=h style="top:612px">אותם אוטובוסים בבת ים:</div><svg viewBox="0 0 920 1200" direction=rtl>{svg}</svg>
<div class=e>בקווים הכי תדירים, <b>בערך 1 מכל 5 אוטובוסים</b><br>עובר עד שתי דקות אחרי הקודם.</div><div class=s>יום שלישי, 15.12. נתונים: משרד התחבורה, הסדנא לידע ציבורי. מפה: OpenStreetMap</div></div></html>''')
