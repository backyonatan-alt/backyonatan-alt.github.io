import json,base64
from PIL import Image
KY,KX=110574,94401.6
x0,x1,y0,y1=-14500,-1500,13200,-800;k=1080/(x1-x0);H=round((y0-y1)*k);print(H)
Image.open('../pair/base.png').crop(((x0+20000)//4,(18000-y0)//4,(x1+20000)//4,(18000-y1)//4)).resize((2160,H*2),Image.LANCZOS).convert('RGB').save('b.jpg',quality=92)
P=lambda la,lo:(((lo-34.877)*KX-x0)*k,(y0-(la-32.003)*KY)*k)
r=json.load(open('route189.json'));pts=' '.join('%.1f,%.1f'%P(*q) for q in r)
B=lambda p:base64.b64encode(open(p,'rb').read()).decode();ff=open('../pair/v2.html').read().split('<style>')[1].split(' html,body')[0]
K=lambda km:tuple(r[round(km/.04)])
G=[([K(4.92),K(4.96),K(5.24)],3,'חולון','r',1),([K(12.28),K(12.60),K(12.64)],3,'ליד רחוב המסגר, תל אביב','l',2),([K(19.96),K(20.24)],2,'צפון תל אביב, רחוב שטרית','l',3)]
o=''
for bs,n,nm,side,i in G:
  cx=sum(P(*b)[0] for b in bs)/len(bs);cy=sum(P(*b)[1] for b in bs)/len(bs)
  o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="42" fill="#ffd91a22" stroke="#ffd91a" stroke-width="4"/>'+''.join(f'<circle cx="{P(*b)[0]:.1f}" cy="{P(*b)[1]:.1f}" r="8" fill="#ffd91a" stroke="#141921" stroke-width="2"/>' for b in bs)
  tx=cx+(62 if side=='r' else -62);an='end' if side=='r' else 'start'
  o+=f'<text x="{tx:.0f}" y="{cy-2:.0f}" text-anchor="{an}" font-size="40" font-weight="800" fill="#ffd91a" class=t>{n} אוטובוסים ביחד</text><text x="{tx:.0f}" y="{cy+34:.0f}" text-anchor="{an}" font-size="27" font-weight="700" fill="#fff" class=t>{nm}</text>'
x,y=P(*K(1.08));o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#ffd91a" stroke="#141921" stroke-width="2"/>'
for i,t in((225,'7 ק״מ בלי אף אוטובוס'),(410,'7.3 ק״מ בלי אף אוטובוס')):
  x,y=P(*r[i]);o+=f'<text x="{x+30:.0f}" y="{y:.0f}" text-anchor="end" font-size="28" font-weight="700" fill="#ff8a6e" class=t>{t}</text>'
open('m.html','w').write(f'''<!doctype html><meta charset=utf-8><html dir=rtl><style>{ff}body{{margin:0;width:1080px;height:{H+150}px;background:#141921;font-family:Heebo;color:#fff;position:relative}}img,svg{{position:absolute;left:0;top:150px;width:1080px;height:{H}px}}.t{{paint-order:stroke;stroke:#141921;stroke-width:8px;stroke-linejoin:round}}h1{{margin:0;padding:22px 40px 0;font:800 46px/1.15 Heebo}}h1 b{{color:#ffd91a}}p{{position:absolute;left:0;right:0;bottom:10px;margin:0;text-align:center;font:500 18px Heebo;color:#b9c1ca}}</style><h1>קו 189, 7:30 בבוקר.<br><b>8 מתוך 9 אוטובוסים נוסעים בקבוצות</b></h1><img src="data:image/jpeg;base64,{B('b.jpg')}"><svg viewBox="0 0 1080 {H}" direction=rtl><polyline points="{pts}" fill="none" stroke="#141921" stroke-width="12"/><polyline points="{pts}" fill="none" stroke="#ffd91a99" stroke-width="5"/>{o}</svg><p>תרשים עבודה, לא הסרטון. לכיוון צפון, יום שלישי 15.12. מיקומים משוערים בין דיווח לדיווח. משרד התחבורה, הסדנא, OpenStreetMap</p>''')
