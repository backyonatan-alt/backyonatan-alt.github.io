import json,base64,collections
D='/mnt/user-data/uploads/TLV airport/data/'
cam=json.load(open(D+'camera.json'));b=json.load(open(D+'bus_types.json'));P={}
for t,p in zip(b['types'],b['plates']):
  s=0
  for x in p: s+=x;P[s]=t
T=4.5*3600;by=collections.defaultdict(list)
for c in (26,27):
  for n,k,line,op,num,*f in json.load(open(D+f'day/{c:03d}.json')):
    if k==0:
      for j in range(0,len(f)-4,5): by[n].append((f[j]+c*600,32+f[j+1]/1e5,34.8+f[j+2]/1e5))
S=0.3342245989304813/10000;pts=[];cn=[0,0,0]
for n,p in by.items():
  p.sort();a=[q for q in p if q[0]<=T];z=[q for q in p if q[0]>T]
  if not a or not z or z[0][0]-a[-1][0]>300: continue
  a,z=a[-1],z[0];f=(T-a[0])/(z[0]-a[0]);la=a[1]+(z[1]-a[1])*f;lo=a[2]+(z[2]-a[2])*f
  e=(lo-cam['lon0'])*cam['ke'];N=(la-cam['lat0'])*cam['kn']
  x=(e*cam['rx']+N*cam['ry'])/cam['mpp']+cam['ox'];y=cam['oy']-(e*cam['ux']+N*cam['uy'])*cam['s']/cam['mpp']
  t=P.get(int(n)) if n.isdigit() else None
  if not t or t[0].startswith('van'): continue
  y0=t[3];c=0 if y0>=2023 else 1 if y0>=2019 else 2
  cn[c]+=1;X=(x*S+2.25)/1.1*1024;Y=(y*S+.85)/1.1*1024-400
  pts.append((c,X,Y))
print(cn)
K=['#2ee6a8','#e9eef2','#ff7a45']
dots=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6.5}" fill="{K[c]}" stroke="#14181d" stroke-width="1.6"/>' for c,x,y in sorted(pts,key=lambda p:(p[1]*7919)%1))
L=[('בת ים',-12135,1599),('חולון',-9444,1522),('תל אביב',-8778,6777),('רמת גן',-5189,7312),('בני ברק',-3957,9204),('פתח תקווה',674,9065)]
lab=''
for n,e,N in L:
  x=(e*cam['rx']+N*cam['ry'])/cam['mpp']+cam['ox'];y=cam['oy']-(e*cam['ux']+N*cam['uy'])*cam['s']/cam['mpp']
  X=(x*S+2.25)/1.1*1024;Y=(y*S+.85)/1.1*1024-400
  lab+=f'<div class="l" style="left:{X/1.28:.0f}px;top:{Y/1.28:.0f}px">{n}</div>'
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-'
ff=''
import os
for w in (500,700,800):
  for s,r in (('hebrew','U+0590-05FF,U+200F'),('latin','U+0000-024F,U+2000-200E,U+2010-206F')):
    q=f'{F}{s}-{w}-normal.woff2'
    if os.path.exists(q): ff+=f"@font-face{{font-family:Heebo;font-weight:{w};src:url(data:font/woff2;base64,{B(q)});unicode-range:{r}}}"
open('m.html','w').write(f'''<!doctype html><meta charset=utf-8><html dir=rtl><style>{ff}body{{margin:0;width:1600px;height:1200px;position:relative;overflow:hidden;font-family:Heebo;color:#fff}}
svg{{position:absolute;left:0;top:0;width:1600px;height:1200px}}
.c{{position:absolute;left:36px;bottom:66px;width:520px;background:#14181df2;border-radius:24px;padding:28px 34px 30px;text-align:right}}
h1{{font:800 58px/1.08 Heebo;margin:0 0 14px}}h1 b{{color:#2ee6a8;font-weight:800}}p{{font:500 25px/1.35 Heebo;margin:0;color:#d5dbe1}}
.k{{margin-top:16px;font:500 23px Heebo;display:flex;gap:26px}}.k i{{display:inline-block;width:17px;height:17px;border-radius:50%;margin-left:9px;vertical-align:-1px}}
.g{{display:flex;gap:30px;font:500 24px/1.25 Heebo;color:#d5dbe1;margin-top:20px}}.g div{{width:230px;white-space:nowrap}}.g b{{display:block;font:800 64px/1.05 Heebo;color:#2ee6a8}}.g .w b{{color:#e9eef2}}.l{{position:absolute;transform:translate(-50%,-50%);background:#14181de8;border-radius:11px;padding:3px 13px;font:700 25px Heebo;white-space:nowrap}}.l b{{color:#2ee6a8}}.h{{background:#2ee6a8;color:#14181d;font-size:33px}}.h b{{color:#14181d}}.s{{position:absolute;right:20px;bottom:16px;font:500 16px Heebo;background:#14181dcc;padding:4px 12px;border-radius:8px;color:#d5dbe1}}</style>
<svg viewBox="0 0 2048 1536"><image href="data:image/jpeg;base64,{B('base.jpg')}" width=2048 height=1536 />{dots}</svg>
{lab}<div class=c><h1 style="font-size:52px">האוטובוס הכי ישן בגוש דן <b>צעיר מהממוצע באירופה</b></h1><div class=g><div><b>3.7</b>שנים בממוצע<br>בגוש דן</div><div class=w><b>12.5</b>שנים בממוצע<br>באיחוד האירופי</div></div><div class=k><span><i style="background:#2ee6a8"></i>2023 והלאה</span><span><i style="background:#e9eef2"></i>2019 עד 2022</span><span><i style="background:#ff7a45"></i>עד 2018</span></div></div>
<div class=s>שנת הדגם של כל אוטובוס. הנקודות: יום שלישי, 15.12, 08:30. האוטובוס הכי ישן: 2015. נתונים: משרד התחבורה, הסדנא לידע ציבורי, ACEA (אירופה, פורסם ב-2024). מפה: OpenStreetMap</div></html>''')
