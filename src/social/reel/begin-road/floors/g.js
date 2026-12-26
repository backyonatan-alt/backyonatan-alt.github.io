// node g.js <outdir> <i/n | t1,t2..>  1080x1920; the 4:5 is the crop y=290..1640
const {chromium}=require('playwright'),fs=require('fs');const [,,O,SH]=process.argv;
const F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';
const f=w=>['hebrew','latin'].map(s=>`@font-face{font-family:H;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const D=JSON.parse(fs.readFileSync('two.json')),DUR=30.5;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.setContent(`<!doctype html><meta charset=utf-8><style>${f(500)}${f(800)}body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#0a0d13;font-family:H;direction:rtl;color:#fff}
#g,#gs,canvas{position:absolute;left:0;top:0;width:1080px;height:1920px}#gs{background:linear-gradient(#05070ba8 0,#05070bf2 280px,#05070bee 590px,#05070b00 760px,#05070b00 1180px,#05070bf5 1420px,#05070b 100%)}
.t{position:absolute;right:60px;left:60px;top:326px;font:800 80px/1.12 H;letter-spacing:-.01em}.t em{font-style:normal;color:#ffd24a}.t i{font-style:normal;color:#ff6a6a}.t small{display:block;font:500 34px/1.3 H;color:#b9c3ce;margin-top:16px;letter-spacing:0}
#f{position:absolute;left:0;right:0;top:1592px;text-align:center;font:500 21px H;color:#a3adb8;white-space:nowrap}
#e{position:absolute;inset:0;background:#0a0d13;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}#e b{font:800 104px/1.14 H}#e em{font-style:normal;color:#ffd24a}#e span{font:500 50px H;margin-top:52px;color:#dfe5ec}#e u{text-decoration:none;font:800 42px H;margin-top:52px;background:#fff;color:#05070b;padding:14px 32px;border-radius:99px;direction:ltr}</style>
<div style="position:absolute;inset:0;overflow:hidden;direction:ltr"><img id=g></div><div id=gs></div><canvas id=c width=1080 height=1920></canvas><div class=t id=t></div><div id=f></div>
<div id=e><b>נתיב לא מספיק,<br>אם כולם מחכים<br><em>באותו צומת</em></b><span>איפה האוטובוס שלכם נתקע?</span><u>bengurion.yonatanback.com</u></div>`);
await p.evaluate(()=>document.fonts.ready);
await p.evaluate(D=>{const $=i=>document.getElementById(i),c=$('c').getContext('2d'),cl=x=>Math.max(0,Math.min(1,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)};
const Y='#ffd24a',RD='#ff5a5a',X=s=>985-s*890,SY=1040,TY=1330;// street, tunnel
const at=(p,t)=>{if(t<p[0][0]||t>p[p.length-1][0])return null;for(let i=1;i<p.length;i++)if(t<=p[i][0]){const a=p[i-1],b=p[i];return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]||1)}};
const rr=(x,y,w,h,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()};
const tx=(s,x,y,sz,col,w=500,al='center')=>{c.font=`${w} ${sz}px H`;c.fillStyle=col;c.textAlign=al;c.direction='rtl';c.fillText(s,x,y)};
const J=[[.115,'יהודית'],[.339,'קפלן'],[.776,'שאול המלך']];
const bus=(x,y,w,col,al)=>{const h=w*.44;c.globalAlpha=al;rr(x-w/2,y-h/2,w,h,w*.09,col);c.fillStyle='#10151d';const n=4,g=w*.055,ww=(w*.84-(n-1)*g)/n;for(let i=0;i<n;i++){c.beginPath();c.roundRect(x-w*.42+i*(ww+g),y-h*.32,ww,h*.36,2);c.fill()}for(const k of[-.27,.27]){c.beginPath();c.arc(x+k*w,y+h*.5,w*.075,0,7);c.fillStyle='#0a0d13';c.fill();c.lineWidth=w*.03;c.strokeStyle=col;c.stroke()}c.globalAlpha=1};
const train=(x,y,al)=>{c.globalAlpha=al;for(let i=0;i<3;i++){rr(x-96+i*66,y-24,60,46,i==0?12:6,RD);c.fillStyle='#10151d';for(let k=0;k<2;k++){c.beginPath();c.roundRect(x-96+i*66+8+k*25,y-14,19,17,3);c.fill()}}c.globalAlpha=1};
function base(a,race){c.globalAlpha=a;
 // earth, tunnel, street
 let g=c.createLinearGradient(0,SY+48,0,1545);g.addColorStop(0,'#2a2420');g.addColorStop(1,'#171310');rr(0,SY+48,1080,1560-SY-48,0,g);
 rr(0,TY-62,1080,124,0,'#0b0e14');c.strokeStyle='#5b4a3f';c.lineWidth=5;c.beginPath();c.moveTo(0,TY-62);c.lineTo(1080,TY-62);c.moveTo(0,TY+62);c.lineTo(1080,TY+62);c.stroke();c.strokeStyle='#39424e';c.lineWidth=3;c.beginPath();c.moveTo(0,TY+34);c.lineTo(1080,TY+34);c.stroke();
 rr(0,SY-62,1080,110,0,'#262d37');c.strokeStyle='#ffd24a66';c.lineWidth=3;c.setLineDash([26,20]);c.beginPath();c.moveTo(0,SY-7);c.lineTo(1080,SY-7);c.stroke();c.setLineDash([]);
 for(const [s,n] of J){const x=X(s);rr(x-19,SY-62,38,110,0,'#3b4452');tx(n,x,SY+98,32,'#e6ebf1',500)}
 c.globalAlpha=1}
const T=(h,a)=>{if($('t').innerHTML!==h)$('t').innerHTML=h;$('t').dataset.h=h;$('t').style.opacity=a};
window.draw=t=>{c.clearRect(0,0,1080,1920);
 const A=1-ez((t-3.7)/.5);$('g').style.transform=`scale(${1+Math.min(t,4.3)*.03})`;$('g').style.opacity=$('gs').style.opacity=A;$('e').style.opacity=ez((t-25.8)/.4);
 const h=(a,b)=>Math.min(ez((t-a)/.3),1-ez((t-b+.25)/.25));
 $('f').textContent=t<15.6?(t<4?'כל אור הוא אוטובוס או רכבת, 15.12. ':'שתי נסיעות אמיתיות, יום ג׳ 15.12, 17:07 ו-17:09. ')+'נתונים: משרד התחבורה, Open Bus, © OpenStreetMap':(t<20.8?'ממוצע לכיוון צפון, 15:00 עד 19:00 לעומת אחרי 21:00, כולל עצירות. ':'חציון, שני הכיוונים, כולל עצירות. ')+'נתונים: משרד התחבורה, Open Bus, 15.12';
 if(t<4.1)T('לאוטובוסים בדרך בגין<br>יש <em>נתיב כפול</em>.<br>אז למה הם תקועים?',1-ez((t-3.7)/.3));
 // race 4..15.4: 8 minutes in 8.4 s
 if(t>=3.7&&t<21){const race=1-ez((t-15.2)/.4),a=ez((t-3.8)/.4);base(a);const q=cl((t-5)/8.4)*480;
  if(race>0){for(const o of D.O){const s=at(o.p,q);if(s==null||s<-.12||s>1.12)continue;bus(X(s),o.d>0?SY+20:SY-34,54,'#8a7a45',.62*a*race)}
   const sb=at(D.bus,Math.min(q,480)),st=at(D.train,Math.min(q,199.3));
   const wb=1.0;bus(X(cl(sb)),SY+18,96,Y,a*race);train(X(cl(st)),TY,a*race);
   c.globalAlpha=a*race;const m=Math.min(q,480)/60,mt=Math.min(q,199.3)/60;
   tx('אוטובוס, קו 605',1020,770,40,Y,800,'right');tx(Math.floor(m+.02)+'',540,890,190,'#fff',800);tx('דקות',540,945,38,'#c9d2dc');
   tx('הרכבת הקלה',1020,1452,40,RD,800,'right');tx(Math.floor(mt+.02)+'',540,1510,130,'#fff',800);tx('דקות',540,1552,34,'#c9d2dc');c.globalAlpha=1}
  if(t<15.4&&t>4){if(q<205)T('אותו רחוב.<br>אותו קילומטר וחצי<small>דרך בגין, יום שלישי, 5 אחר הצהריים</small>',h(4.1,8.65));else if(t<15.4)T('למטה: <i>3 דקות</i><br>למעלה: <em>'+(q<478?'עדיין בדרך':'8')+'</em>',Math.min(ez((t-8.7)/.3),1-ez((t-15.1)/.25)))}
  // where the time goes
  if(t>=15.4){const k=ez((t-15.6)/.4);T('הזמן הולך לאיבוד<br><em>ליד הצמתים</em><small>כמה שניות נוספות בכל קטע, אחר הצהריים לעומת הלילה</small>',Math.min(k,1-ez((t-20.6)/.25)));const a2=1-ez((t-20.6)/.3);if(a2<1){c.save();c.globalAlpha=1-a2;c.fillStyle='#0a0d13';c.fillRect(0,0,1080,1920);c.restore()}
   D.X.forEach((v,i)=>{const g=ez((t-15.9-i*.12)/.6),x0=X((i+1)/8)+5,w=890/8-10,hh=v*5.7*g,hot=v>22;c.globalAlpha=a2;const G=c.createLinearGradient(0,SY-66-hh,0,SY-66);G.addColorStop(0,hot?'#ff8a3d':'#6d7787');G.addColorStop(1,hot?'#ffd24a':'#434c5a');rr(x0,SY-66-hh,w,hh,8,G);if(g>.6){c.globalAlpha=a2*cl((g-.6)/.4);tx('\u2066+'+Math.round(v)+'\u2069',x0+w/2,SY-82-hh,hot?44:32,hot?'#fff':'#aab4c0',800)}c.globalAlpha=1});
   c.globalAlpha=a2*ez((t-17.6)/.4);tx('הרכבת עוברת מתחת לכולם',540,TY+118,42,'#ffb0b0',800);c.globalAlpha=1;const s=cl((t-17.4)/2.6);train(X(-.12+s*1.24),TY,a2*ez((t-17.4)/.3))}}
 // the day 20.9..25.8
 if(t>=20.8){const a=ez((t-20.8)/.4);T('הרכבת: <i>3 דקות, כל היום</i><br>האוטובוס: <em>תלוי מתי</em>',a);c.globalAlpha=a;
  const gx=h=>110+(h-6)*(880/17),gy=m=>1470-m*92;for(const m of[2,4,6,8]){c.strokeStyle='#ffffff1c';c.lineWidth=2;c.beginPath();c.moveTo(100,gy(m));c.lineTo(1000,gy(m));c.stroke();tx(''+m,72,gy(m)+12,32,'#97a2ae')}c.strokeStyle='#ffffff55';c.beginPath();c.moveTo(100,gy(0));c.lineTo(1000,gy(0));c.stroke();
  tx('דקות לאותו קילומטר וחצי',100,664,32,'#97a2ae',500,'left');
  for(const h of[6,9,12,15,18,21])tx(h+':00',gx(h),1520,32,'#97a2ae');
  const n=ez((t-21.1)/2.4)*17;for(const [k,col] of[[2,RD],[1,Y]]){c.strokeStyle=col;c.lineWidth=11;c.lineJoin=c.lineCap='round';c.beginPath();let e;for(let i=0;i<18;i++){if(i>n+1)break;let x=gx(6+i),y=gy(D.H[i][k]);if(i>n){const z=n-(i-1);if(z<=0)break;x=gx(5+i)+(gx(6+i)-gx(5+i))*z;y=gy(D.H[i-1][k])+(gy(D.H[i][k])-gy(D.H[i-1][k]))*z}c[i?'lineTo':'moveTo'](x,y);e=[x,y]}c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(e[0],e[1],12,0,7);c.fill()}
  c.globalAlpha=a*ez((t-23)/.4);tx('17:00, 8 דקות',gx(17)+20,gy(8.05)-34,40,'#fff',800);tx('22:00, 4.5',gx(22)-10,gy(4.55)+66,36,'#fff',800);tx('הרכבת הקלה',gx(9),gy(3.3)+62,38,RD,800);tx('האוטובוסים',gx(9),gy(6.7)-34,38,Y,800);c.globalAlpha=1}
}},D);
fs.mkdirSync(O,{recursive:true});const N=Math.round(DUR*30);let fr;if(SH.includes('/')){const [i,n]=SH.split('/').map(Number);fr=[...Array(N).keys()].filter(x=>x%n===i)}else fr=SH.split(',').map(x=>Math.round(x*30));
for(const n of fr){const t=n/30;if(t<4.3){const k=Math.min(599,Math.round((17.1+t*.6)*30)+1),u='data:image/jpeg;base64,'+fs.readFileSync(`../glow/fb1920/${String(k).padStart(4,'0')}.jpg`).toString('base64');await p.evaluate(async u=>{const g=document.getElementById('g');g.src=u;await g.decode()},u)}
await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${O}/${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}await b.close()})();
