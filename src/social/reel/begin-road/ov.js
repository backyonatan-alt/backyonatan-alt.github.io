const {chromium}=require('playwright');const fs=require('fs');const F=process.argv[2],MODE=process.argv[3];const [SI,SN]=(process.env.SHARD||'0/1').split('/').map(Number);
const f=w=>['hebrew','latin'].map(s=>`@font-face{font-family:H;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}/heebo/files/heebo-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const CSS=`<!doctype html><meta charset=utf-8><style>${f(500)}${f(800)}body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:H;direction:rtl;color:#fff}
.p{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(#05070b 0,#05070b 545px,#05070b00 640px)}
.t{position:absolute;right:60px;left:60px;top:318px;font:800 76px/1.12 H;letter-spacing:-.01em}.t em{font-style:normal;color:#ffd24a}
.k{position:absolute;color:#fff;text-align:center;width:330px}.k b{display:block;font:800 150px/1 H;font-variant-numeric:tabular-nums}.k span{font:800 40px/1.2 H;display:block}.k small{font:500 32px H;color:#c9d2dc}
.c{position:absolute;left:0;right:0;top:1592px;text-align:center;font:500 21px H;color:#a3adb8;white-space:nowrap}canvas{position:absolute;inset:0}
#e{position:absolute;inset:0;background:#05070bcc;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 60px}#e b{font:800 122px/1.08 H}#e em{font-style:normal;color:#ffd24a}#e i{font:800 44px H;font-style:normal;margin-top:60px;background:#fff;color:#05070b;padding:16px 32px;border-radius:99px;direction:ltr}</style>`;
const T=['כמעט <em>חצי מהאוטובוסים</em><br>במרכז תל אביב<br>נדחסים לרחוב אחד','דרך בגין, ליד השלום:<br><em>אוטובוס כל 11 שניות</em>','הם מגיעים<br><em>מכל הכיוונים</em>'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
if(MODE==='t'){for(let i=0;i<3;i++){await p.setContent(CSS+`<body><div class=p></div><div class=t>${T[i]}</div>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`t${i}.png`,omitBackground:true});}await b.close();return}
const D=JSON.parse(fs.readFileSync('race.json','utf8'));
await p.setContent(CSS+`<body style="background:#05070b"><canvas id=m width=1080 height=1920></canvas><canvas id=o width=1080 height=1920></canvas><div class=p style="height:600px"></div><div class=t id=t></div><div class=k id=n style="left:70px;top:960px"><span style="color:#6fd3ff">ב-22:46</span><b id=nv></b><small>דקות</small></div><div class=k id=d style="right:70px;top:960px"><span style="color:#ff6a5c">ב-16:39</span><b id=dv></b><small>דקות</small></div><div class=c>שתי נסיעות אמיתיות של קו 501, 15.12. נתונים: משרד התחבורה, Open Bus (הסדנא), © OpenStreetMap</div><div id=e><b>איזה קו שלכם<br><em>תקוע שם?</em></b><i>bengurion.yonatanback.com</i></div>`);
await p.evaluate(()=>document.fonts.ready);
await p.evaluate(D=>{const $=i=>document.getElementById(i),s=.305,X=x=>540+(x-D.cx)*s,Y=y=>1062-(y-D.cy)*s,g=$('m').getContext('2d');g.lineCap=g.lineJoin='round';
 const W={0:1,1:1.6,2:2.5,3:1.4,4:3,5:2.5};for(const q of D.S){g.strokeStyle='#2a323d';g.lineWidth=W[q[0]]||1;g.beginPath();for(let i=1;i<q.length;i+=2)g[i>1?'lineTo':'moveTo'](X(q[i]),Y(q[i+1]));g.stroke()}
 g.globalCompositeOperation='lighter';for(const q of D.BT){g.strokeStyle='rgba(70,110,170,.10)';g.lineWidth=3;g.beginPath();for(let i=0;i<q.length;i+=2)g[i?'lineTo':'moveTo'](X(q[i]),Y(q[i+1]));g.stroke()}
 const at=y=>{const c=D.cl;for(let i=0;i<c.length-1;i++)if(y<=c[i][1]&&y>=c[i+1][1]){const k=(c[i][1]-y)/(c[i][1]-c[i+1][1]);return c[i][0]+(c[i+1][0]-c[i][0])*k}return y>c[0][1]?c[0][0]:c[c.length-1][0]};
 const pos=(r,t)=>{if(t>=r[r.length-1][0])return D.G0;for(let i=0;i<r.length-1;i++)if(t<=r[i+1][0])return r[i][1]+(r[i+1][1]-r[i][1])*(t-r[i][0])/(r[i+1][0]-r[i][0])};
 const o=$('o').getContext('2d');o.lineCap=o.lineJoin='round';
 window.draw=u=>{const RT=7.2,t=Math.max(0,Math.min(1,(u-.5)/RT))*D.day[D.day.length-1][0];o.clearRect(0,0,1080,1920);
  o.strokeStyle='#ffffff30';o.lineWidth=46;o.beginPath();for(let y=D.G1,i=0;y>=D.G0;y-=30,i++)o[i?'lineTo':'moveTo'](X(at(y)),Y(y));o.stroke();
  for(const [r,c,dx] of [[D.night,'#6fd3ff',-11],[D.day,'#ff6a5c',11]]){const e=pos(r,t);o.strokeStyle=c;o.shadowColor=c;o.shadowBlur=22;o.lineWidth=11;o.beginPath();o.moveTo(X(at(D.G1))+dx,Y(D.G1));for(let y=D.G1;y>e;y-=30)o.lineTo(X(at(y))+dx,Y(y));o.lineTo(X(at(e))+dx,Y(e));o.stroke();o.fillStyle='#fff';o.beginPath();o.arc(X(at(e))+dx,Y(e),17,0,7);o.fill();o.shadowBlur=0}
  o.font='500 32px H';o.fillStyle='#fff';o.textAlign='left';o.direction='rtl';o.fillText('יהודה המכבי',X(at(D.G1))+58,Y(D.G1)+34);o.textAlign='left';o.fillText('יצחק שדה',X(at(D.G0))+58,Y(D.G0)+12);
  const nd=D.night[D.night.length-1][0],dd=D.day[D.day.length-1][0];$('nv').textContent=Math.round(Math.min(t,nd)/60);$('dv').textContent=Math.round(Math.min(t,dd)/60);
  $('t').innerHTML=t<nd?'<em>3 קילומטר</em> על הציר הזה.<br>קו 501, בשתי שעות שונות':t<dd?'ב-10 בלילה: <em>9 דקות</em>':'ב-10 בלילה: <em>9 דקות</em><br>ב-4 אחר הצהריים: <em>18</em>';
  const k=Math.max(0,Math.min(1,(u-9.6)/.35));$('e').style.opacity=k};
},D);
fs.mkdirSync('rf',{recursive:true});const N=Math.round(12.8*30);const fr=process.env.ONLY?process.env.ONLY.split(',').map(x=>Math.round(x*30)):[...Array(N).keys()].filter(i=>i%SN===SI);
for(const i of fr){await p.evaluate(t=>draw(t),i/30);await p.screenshot({path:`rf/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}await b.close()})();
