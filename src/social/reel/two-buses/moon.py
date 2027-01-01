import json,glob,math,collections,base64,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
D='/mnt/user-data/uploads/TLV airport/data/'
b=json.load(open(D+'bus_types.json'));P={}
for t,p in zip(b['types'],b['plates']):
  s=0
  for x in p: s+=x;P[s]=t
T=collections.defaultdict(list);fs=sorted(glob.glob(D+'day/[01]??.json'));print(len(fs))
for f in fs:
  c=int(f[-8:-5])
  for n,k,l,o,num,*q in json.load(open(f)):
    if k!=0 or not n.isdigit() or not P.get(int(n)) or P[int(n)][0].startswith('van'): continue
    for j in range(0,len(q)-4,5): T[n].append((c*600+q[j],32+q[j+1]/1e5,34.8+q[j+2]/1e5))
W,H=2000,1500;M=np.zeros((H,W),np.float32);px=1500/29500  # px per m
X=lambda lo:(lo-34.66)*94401.6*px+470
Y=lambda la:(32.203-la)*110574*px
tot=0
# accumulate in batches so overlapping rides add up
vs=list(T.values());km=[]
for i in range(0,len(vs),12):
  im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
  for p in vs[i:i+12]:
    p.sort();last=p[0];kk=0
    for r in p[1:]:
      s=math.hypot((r[2]-last[2])*94401.6,(r[1]-last[1])*110574);dt=r[0]-last[0]
      if s<50:
        if dt>=600: last=r
        continue
      if dt>0 and s/dt<33 and dt<600:
        kk+=s
        if dt<=150 and s<1500: d.line((X(last[2]),Y(last[1]),X(r[2]),Y(r[1])),fill=255,width=1)
      last=r
    km.append(kk)
  M+=np.asarray(im,np.float32)/255
print('km',sum(km)/1000,max(km)/1000,len(vs),M.max())
v=np.log1p(M)/math.log1p(np.percentile(M[M>0],99.7));v=np.clip(v,0,1)
stops=[(0,(9,13,24)),(.18,(70,38,20)),(.5,(214,120,30)),(.8,(255,205,90)),(1,(255,250,225))]
out=np.zeros((H,W,3),np.float32)
for c in range(3): out[...,c]=np.interp(v,[s[0] for s in stops],[s[1][c] for s in stops])
im=Image.fromarray(out.astype('uint8'));g=np.asarray(im.filter(ImageFilter.GaussianBlur(7)),np.float32)
out=np.clip(out+np.clip(g-np.array([9,13,24]),0,255)*.55,0,255);Image.fromarray(out.astype('uint8')).save('routes.png')
rng=np.random.default_rng(4)
# drawn moon
R=300;yy,xx=np.mgrid[-R:R,-R:R]/R;rr=np.hypot(xx,yy);z=np.sqrt(np.clip(1-rr**2,0,1))
def noise(n,s):
  a=np.asarray(Image.fromarray((rng.random((n,n))*255).astype('uint8')).resize((2*R,2*R),Image.BICUBIC),np.float32)/255;return a*s
t=.80+noise(6,.22)+noise(14,.12)+noise(50,.07)-.2
for mx,my,ms in((-.35,-.35,.33),(.1,-.38,.26),(.38,-.15,.24),(-.5,.05,.3),(.5,.12,.16),(-.15,.25,.2)): t-=.24*np.exp(-(((xx-mx)**2+(yy-my)**2)/(ms**2))**2)
for _ in range(90):
  a,q=rng.random()*6.28,math.sqrt(rng.random())*.93;cr=.012+.05*rng.random()**3;dd=np.hypot(xx-q*math.cos(a),yy-q*math.sin(a))/cr
  t+=.10*np.exp(-((dd-1)/.22)**2)-.08*(dd<.85)
sh=np.clip(.25+.9*(z*.8+xx*.35-yy*.3),0,1.05);lum=np.clip(t*sh,0,1)
al=np.clip((1-rr)*R,0,1)
A=np.dstack([lum*250,lum*246,lum*232,al*255]).clip(0,255).astype('uint8');Image.fromarray(A,'RGBA').save('moon.png')
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';ff=''
for w in (500,700,800):
  for s,r in (('hebrew','U+0590-05FF,U+200F'),('latin','U+0000-024F,U+2000-200E,U+2010-206F')):
    q=f'{F}{s}-{w}-normal.woff2'
    if os.path.exists(q): ff+=f"@font-face{{font-family:Heebo;font-weight:{w};src:url(data:font/woff2;base64,{B(q)});unicode-range:{r}}}"
L=[('הרצליה',32.166,34.835),('תל אביב',32.08,34.775),('פתח תקווה',32.093,34.892),('בת ים',32.017,34.747),('ראשון לציון',31.965,34.80),('לוד',31.951,34.895)]
lab=''.join(f'<div class=l style="left:{X(o)/1.25:.0f}px;top:{Y(a)/1.25:.0f}px">{n}</div>' for n,a,o in L)
open('m.html','w').write(f'''<!doctype html><meta charset=utf-8><html dir=rtl><style>{ff}body{{margin:0;width:1600px;height:1200px;position:relative;overflow:hidden;font-family:Heebo;color:#fff;background:#090d18}}
.r{{position:absolute;inset:0;width:1600px;height:1200px}}.m{{position:absolute;left:70px;top:60px;width:330px;filter:drop-shadow(0 0 50px #f5edcf55)}}
.c{{position:absolute;left:60px;bottom:90px;width:500px;text-align:right;text-shadow:0 0 18px #090d18,0 0 18px #090d18}}h1{{font:800 60px/1.08 Heebo;margin:0 0 20px}}h1 b{{color:#ffcd5a;font-weight:800}}
.n{{font:800 92px/1 Heebo;color:#ffcd5a}}p{{font:500 27px/1.35 Heebo;margin:4px 0 0;color:#d5dbe1}}
.l{{position:absolute;transform:translate(-50%,-50%);background:#090d18d0;border-radius:9px;padding:2px 11px;font:700 23px Heebo;white-space:nowrap}}
.s{{position:absolute;right:20px;bottom:14px;font:500 16px Heebo;background:#090d18cc;padding:4px 12px;border-radius:8px;color:#b9c1ca}}</style>
<img class=r src="data:image/png;base64,{B('routes.png')}"><img class=m src="data:image/png;base64,{B('moon.png')}">{lab}
<div class=c><h1>ביום אחד, האוטובוסים של גוש דן <b>הגיעו לירח</b></h1><div class=n>623,000</div><p>קילומטר ביום.<br>הירח במרחק 384,000.</p></div>
<div class=s>כל הנסיעות של 5,568 אוטובוסים בשטח המפה, יום שלישי, 15.12. הירח מצויר. נתונים: משרד התחבורה, הסדנא לידע ציבורי</div></html>''')
