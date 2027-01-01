// node g.js <night|begin> <height> <outdir> <shard i/n | t1,t2,...>
const {chromium}=require('playwright'),fs=require('fs');const [,,M,HH,O,SH]=process.argv,H=+HH;
const F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';
const f=w=>['hebrew','latin'].map(s=>`@font-face{font-family:H;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const tall=H===1920,T0=M==='begin'?318:tall?270:60,B=M==='begin'?1470:tall?1400:1105;
const C=JSON.parse(fs.readFileSync('count.json'));
const DUR=M==='night'?21:11.8;
const hm=m=>{m=Math.floor(m);return `${Math.floor(m/60)}:${String(m%60).padStart(2,'0')}`},cl=x=>Math.max(0,Math.min(1,x));
function st(t){ // -> image, texts
 if(M==='night'){
  if(t<4.4)return{img:['n',t+1],ti:'3 לפנות בוקר.<br>בכל גוש דן נוסעים<br><em>9 אוטובוסים</em>',k:'3:00',n:9,e:0,a:1};
  const s=Math.min(15.9,1.3+(t-4.4)),m=270+cl((s-2)/12)*225,x=(m-270)*2,i=Math.floor(x),n=Math.round(C[i]+((C[i+1]??C[i])-C[i])*(x-i));
  return{img:['w',s],ti:'ואז העיר<br><em>מתעוררת</em>',k:hm(m),n,e:cl((t-17.6)/.4),a:cl((t-4.4)/.35)}}
 if(t<8.1){const s=1.7+t*1.52;return{img:['b',s],ti:t<4.6?'כמעט <em>חצי מהאוטובוסים</em><br>במרכז תל אביב<br>נדחסים לרחוב אחד':'הם מגיעים<br><em>מכל הכיוונים</em>',k:hm(390+cl((s-2)/12)*150),a:t<4.6?1:cl((t-4.6)/.3)}}
 return{img:['b',Math.min(19.8,14.02+(t-8.1)*1.35)],ti:'דרך בגין, ליד השלום:<br><em>אוטובוס כל 11 שניות</em>',sub:'626 אוטובוסים, בין 7 ל-9 בבוקר',k:'9:00',a:cl((t-8.1)/.3)}}
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:H}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.setContent(`<!doctype html><meta charset=utf-8><style>${f(500)}${f(800)}body{margin:0;width:1080px;height:${H}px;position:relative;overflow:hidden;font-family:H;direction:rtl;color:#fff;background:#05070b}
#i{position:absolute;inset:0;width:1080px;height:${H}px}.p{position:absolute;inset:0;background:linear-gradient(#05070b${tall?'a8':'f5'} 0,#05070bf0 ${T0-40}px,#05070bf0 ${T0+(M==='night'?150:235)}px,#05070b00 ${T0+(M==='night'?400:400)}px,#05070b00 ${B-90}px,#05070be8 ${B+80}px,#05070be8 ${B+190}px,#05070b${tall?'99':'f5'} ${tall?B+320+'px':'100%'},#05070b99 100%)}
#t{position:absolute;right:60px;left:60px;top:${T0}px;font:800 ${M==='night'?84:76}px/1.12 H;letter-spacing:-.01em}em{font-style:normal;color:#ffd24a}#s{position:absolute;right:60px;top:${T0+186}px;font:500 38px H;color:#dfe5ec}
#r{position:absolute;left:60px;right:60px;top:${B}px;display:flex;justify-content:space-between;align-items:flex-end}
#k{font:800 ${M==='night'?96:64}px/1 H;font-variant-numeric:tabular-nums;direction:ltr}#c{font:800 128px/.9 H;color:#ffd24a;font-variant-numeric:tabular-nums}#c small{font:500 42px H;color:#fff;margin-right:14px}
#f{position:absolute;left:0;right:0;top:${B+(M==='night'?142:122)}px;text-align:center;font:500 21px/1.4 H;color:#b6c0ca;white-space:nowrap}
#e{position:absolute;inset:0;background:#05070bc4;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}#e b{font:800 112px/1.1 H}#e .l{font:500 54px/1.5 H;margin-bottom:56px}#e .l u{text-decoration:none;font-weight:800;color:#ffd24a}#e i{font:800 42px H;font-style:normal;margin-top:60px;background:#fff;color:#05070b;padding:14px 32px;border-radius:99px;direction:ltr}</style>
<img id=i><div class=p></div><div id=t></div><div id=s></div><div id=r><div id=c></div><div id=k></div></div><div id=f>${M==='night'?'נספרו רק אוטובוסים, בלי רכבות ומוניות שירות. הבוקר: 15.12, הלילה: 16.12<br>נתונים: משרד התחבורה, Open Bus (הסדנא), © OpenStreetMap':'כל אור הוא אוטובוס או רכבת, 15.12. נתונים: משרד התחבורה, Open Bus (הסדנא), © OpenStreetMap'}</div>
${M==='night'?'<div id=e><div class=l>3:00 בלילה: <u>9</u><br>8:15 בבוקר: <u>2,891</u></div><b>נסעתם פעם על<br><em>אחד מהתשעה?</em></b><i>bengurion.yonatanback.com</i></div>':''}`);
await p.evaluate(()=>document.fonts.ready);fs.mkdirSync(O,{recursive:true});
const N=Math.round(DUR*30);let fr;if(SH.includes('/')){const [i,n]=SH.split('/').map(Number);fr=[...Array(N).keys()].filter(x=>x%n===i)}else fr=SH.split(',').map(x=>Math.round(x*30));
let last='';for(const n of fr){const s=st(n/30),d={n:'fn',w:'fw',b:'fb'}[s.img[0]]+H,q=fs.readdirSync(d).length,x=`${d}/${String(Math.min(q,Math.floor(s.img[1]*30)+1)).padStart(4,'0')}.jpg`;
const u=x===last?null:'data:image/jpeg;base64,'+fs.readFileSync(x).toString('base64');last=x;
await p.evaluate(async([s,u,M])=>{const $=x=>document.getElementById(x);if(u){$('i').src=u;await $('i').decode()}$('t').innerHTML=s.ti;$('t').style.opacity=s.a;$('s').textContent=s.sub||'';$('s').style.opacity=s.a;$('k').textContent=s.k;if(M==='night'){$('c').innerHTML=s.n.toLocaleString('en')+'<small>אוטובוסים</small>';$('e').style.opacity=s.e}},[s,u,M]);
await p.screenshot({path:`${O}/${String(n).padStart(4,'0')}.jpg`,type:'jpeg',quality:94})}await b.close()})();
