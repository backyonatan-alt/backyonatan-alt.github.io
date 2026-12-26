import pickle,json,math,base64,os,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'.')
V,nm=pickle.load(open('pair/v.pkl','rb'));KY,KX=110574,94401.6
E0,E1,N0,N1=-17600,9200,-6900,21500;W,H=770,round(770*(N1-N0)/(E1-E0));Z=2.5;W2,H2=round(W*Z),round(H*Z);k=W2/(E1-E0)
D='/mnt/user-data/uploads/TLV airport/data/'
def base(land,sea,mi,ma):
  s=Image.open(D+'sea.png').split()[1];c=s.crop((round((E0+20485.2)/10),round((22335.9-N1)/10),round((E1+20485.2)/10),round((22335.9-N0)/10))).resize((W2,H2))
  im=Image.new('RGB',(W2,H2),land);im.paste(sea,mask=c.point(lambda v:255 if v>127 else 0));d=ImageDraw.Draw(im)
  st=json.load(open(D+'streets.json'))
  for big in(0,1):
    for r in st:
      if ((r[0]&7)>=4)!=bool(big): continue
      x,y=r[1]/2,r[2]/2;p=[((x-E0)*k,(N1-y)*k)]
      for i in range(3,len(r)-1,2): x+=r[i]/2;y+=r[i+1]/2;p.append(((x-E0)*k,(N1-y)*k))
      d.line(p,fill=ma if big else mi,width=4 if big else 2)
  return im
def dots(t):
  P={}
  for (l,n),p in V.items():
    for r in p:
      if t<=r[0]<t+300 and (n not in P or r[0]>P[n][0]): P[n]=(r[0],(r[2]-34.877*KX-E0)*k,(N1-(r[1]-32.003*KY))*k)
  return P
from PIL import ImageFilter
def panel(t,cols,r,glow,name):
  im=base(*cols).convert('RGB');P=dots(t);print(name,len(P),[ (round(a),round(b)) for _,a,b in list(P.values())[:9]])
  if glow:
    g=Image.new('L',im.size);d=ImageDraw.Draw(g)
    for _,x,y in P.values(): d.ellipse((x-55,y-55,x+55,y+55),fill=210)
    im.paste((255,205,60),mask=g.filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*.75)))
  d=ImageDraw.Draw(im)
  for _,x,y in P.values(): d.ellipse((x-r,y-r,x+r,y+r),fill=(255,217,26),outline=(20,25,33),width=2 if r<14 else 4)
  im.save(f'night/{name}.jpg',quality=92)
panel(27*3600,((14,18,28),(6,16,32),(27,33,46),(44,53,70)),17,1,'n')
panel(8.25*3600,((43,51,63),(24,66,92),(60,70,84),(88,100,117)),9,0,'d')
B=lambda p:base64.b64encode(open(p,'rb').read()).decode();ff=open('pair/v2.html').read().split('<style>')[1].split(' html,body')[0]
open('night/m.html','w').write(f'''<!doctype html><meta charset=utf-8><html dir=rtl><style>{ff}body{{margin:0;width:1600px;height:1200px;background:#0d1119;color:#fff;font-family:Heebo;position:relative;overflow:hidden}}
h1{{font:800 60px/1.1 Heebo;margin:0;text-align:center;padding-top:34px}}h1 b{{color:#ffd91a}}.p{{position:absolute;top:128px;width:770px;height:1030px}}.p img{{width:770px;position:absolute;top:0;left:0;border-radius:20px}}
.t{{position:absolute;left:0;right:0;top:832px;text-align:center}}.t i{{font:700 32px Heebo;color:#d5dbe1;font-style:normal;display:block;margin-bottom:2px}}.t b{{font:800 108px/1 Heebo;color:#ffd91a}}.t span{{font:700 34px Heebo}}
.s{{position:absolute;right:22px;bottom:14px;font:500 17px Heebo;color:#aab3bd}}</style><h1>אותה עיר, חמש שעות הבדל</h1>
<div class=p style="right:20px"><img src="data:image/jpeg;base64,{B('night/n.jpg')}"><div class=t><i>3:00 בלילה</i><b>9</b> <span>אוטובוסים</span></div></div>
<div class=p style="left:20px"><img src="data:image/jpeg;base64,{B('night/d.jpg')}"><div class=t><i>8:15 בבוקר</i><b>2,891</b> <span>אוטובוסים</span></div></div>
<div class=s>כל נקודה: אוטובוס ששידר מיקום בחמש הדקות האלה. יום שלישי, 15.12, והלילה שאחריו. נתונים: משרד התחבורה, הסדנא לידע ציבורי. מפה: OpenStreetMap</div></html>''')
