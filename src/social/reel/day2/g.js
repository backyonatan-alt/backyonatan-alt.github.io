// Titles, clock and counter over the base frames. node g.js <height> <base dir> <out dir> <shard i/n | t1,t2,...>
const {chromium}=require('playwright'),fs=require('fs');const [,,HH,B0,O,SH]=process.argv,H=+HH,tall=H===1920;
const F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';
const f=w=>['hebrew','latin'].map(s=>`@font-face{font-family:H;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const T0=tall?250:64,B=tall?1430:1110,R=tall?150:60;
const T=JSON.parse(fs.readFileSync(B0+'/t.json')),C=JSON.parse(fs.readFileSync(__dirname+'/day.json'));
const cl=x=>Math.max(0,Math.min(1,x)),hm=m=>{m=Math.floor(m)%1440;return `${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`};
const cnt=m=>{const t=m*60,a=Math.floor(t/300)*300,g=x=>C[Math.min(x,Math.max(...Object.keys(C)))];return Math.round(g(a)+(g(a+300)-g(a))*(t-a)/300)};
// from, to, title. Timed to the memo
const TI=[[0,3.8,'4 לפנות בוקר.<br>בכל גוש דן נוסעים<br><em>5 אוטובוסים</em><small>האורות הלבנים הם בניינים ופנסי רחוב</small>'],[4.1,6.35,'אפשר להריץ<br>במפה <em>יום שלם</em>'],[6.4,8.35,'ולראות את העיר<br><em>מתעוררת</em><small>צהוב: אוטובוס. אדום ותכלת: רכבות</small>'],
[8.5,10.1,'ככה זה נראה<br><em>מלמעלה</em>'],[10.15,12.6,'כל אור הוא<br><em>אוטובוס או רכבת</em>'],[12.85,16.4,'8:15 בבוקר:<br><em>כמעט 2,900</em>'],[17.7,19.5,'ובלילה<br><em>הכול נכבה</em>'],
[19.85,21.2,'בוחרים <em>שעה</em>'],[21.25,23.1,'ומתקרבים<br><em>לאזור שלכם</em>']];
// 1 Jan 2027: everything eases. The dark band behind the titles stays on between titles instead of blinking
const ss=x=>{x=cl(x);return x*x*(3-2*x)};
const G1=t=>Math.min(1-.55*ss((t-16.4)/.7)*(1-ss((t-17.1)/.7)),1-ss((t-23.3)/.7));
function st(n){const t=n/30,k=TI.find(k=>t>=k[0]&&t<k[1]),m=T[n],i=k?(k[0]?ss((t-k[0])/.35):1):0,o=k?ss((k[1]-t)/.22):0;
 return{tw:t<12.9,ti:k?k[2]:'',a:Math.min(i,o),y:k?(1-i)*18:0,g1:G1(t),k:m==null?'':hm(m),n:m==null?null:cnt(m),r:1-ss((t-19.15)/.45),z:1+.12*ss((t-14.2)/.5)*(1-ss((t-15.9)/.6)),e:ss((t-23.2)/.8),ey:(1-ss((t-23.3)/.9))*24}}
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:H}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.setContent(`<!doctype html><meta charset=utf-8><style>${f(500)}${f(800)}body{margin:0;width:1080px;height:${H}px;position:relative;overflow:hidden;font-family:H;direction:rtl;color:#fff;background:#05070b}
#i{position:absolute;inset:0;width:1080px;height:${H}px}.g{position:absolute;left:0;right:0}
#g1{top:0;height:${T0+520}px;background:linear-gradient(#05070be0 0,#05070bd9 ${T0+230}px,#05070b00)}
#g2{top:${B-190}px;height:${tall?470:430}px;background:linear-gradient(#05070b00,#05070bd9 45%,#05070bd9 ${tall?'70%,#05070b00':'82%,#05070b 88%'})}
#t{position:absolute;right:64px;left:64px;top:${T0}px;font:800 ${tall?96:88}px/1.1 H;letter-spacing:-.01em}#t small{display:block;font:500 40px/1.3 H;letter-spacing:0;margin-top:20px;color:#e6ebf1}em{font-style:normal;color:#ffd24a}
#r{position:absolute;left:64px;right:${R}px;top:${B}px;display:flex;justify-content:space-between;align-items:flex-end}
#k{font:800 84px/1 H;font-variant-numeric:tabular-nums;direction:ltr}#c b{display:block;font:800 128px/.95 H;color:#ffd24a;font-variant-numeric:tabular-nums;transform-origin:100% 100%}#c small{display:block;font:500 34px/1.3 H}
#f{position:absolute;left:24px;bottom:${tall?18:14}px;font:500 19px/1.35 H;color:#ffffffc0;text-align:left;text-shadow:0 0 5px #000,0 0 2px #000;direction:rtl}
#cr{position:absolute;right:24px;bottom:14px;font:500 19px/1.35 H;color:#ffffffd9;direction:ltr;text-align:right;white-space:pre-line${tall?';display:none':''}}
#e{position:absolute;inset:0;background:#05070bc9;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;${tall?'padding-bottom:140px;box-sizing:border-box':''}}#e>*{transform:translateY(var(--y))}#e b{font:800 104px/1.12 H}#e i{font:800 44px H;font-style:normal;margin-top:64px;background:#fff;color:#05070b;padding:16px 36px;border-radius:99px;direction:ltr}#e u{text-decoration:none;font:500 40px/1.4 H;margin-top:28px;color:#dfe5ec}</style>
<img id=i><div class=g id=g1></div><div class=g id=g2></div><div id=t></div><div id=r><div id=c><b></b><small>אוטובוסים בכל גוש דן</small></div><div id=k></div></div>
<div id=f>יום שלישי, 15.12.2026. אוטובוסים ששידרו מיקום בכל 5 דקות<br>נתונים: משרד התחבורה, Open Bus (הסדנא)</div>
<div id=cr></div><div id=e><b>מה קורה ברחוב שלכם<br><em>ב-8 בבוקר?</em></b><i>bengurion.yonatanback.com</i><u>בוחרים יום שלם, שעה ואזור</u></div>`);
await p.evaluate(()=>document.fonts.ready);fs.mkdirSync(O,{recursive:true});
let fr;if(SH.includes('/')){const [i,n]=SH.split('/').map(Number);fr=T.map((_,x)=>x).filter(x=>x%n===i)}else fr=SH.split(',').map(x=>Math.round(x*30));
for(const n of fr){const s=st(n),x=String(n).padStart(4,'0'),u='data:image/jpeg;base64,'+fs.readFileSync(`${B0}/${x}.jpg`).toString('base64');
await p.evaluate(async([s,u])=>{const $=x=>document.getElementById(x);$('i').src=u;await $('i').decode();$('t').innerHTML=s.ti;$('t').style.opacity=s.a;$('t').style.transform=`translateY(${s.y}px)`;$('g1').style.opacity=s.g1;$('r').style.opacity=$('g2').style.opacity=s.r;$('k').textContent=s.k;if(s.n!=null)$('c').firstChild.textContent=s.n.toLocaleString('en');$('c').firstChild.style.transform=`scale(${s.z})`;$('e').style.opacity=s.e;$('e').style.setProperty('--y',s.ey+'px');$('cr').style.opacity=s.r;$('cr').textContent='Map © OpenStreetMap contributors'+(s.tw?'\nTowers: Harel Kleiner, architecture-atlas.com':'')},[s,u]);
await p.screenshot({path:`${O}/${x}.jpg`,type:'jpeg',quality:94})}await b.close()})();
