// "A different city every hour" reel: films the built /outside/ page frame by frame.
// usage: NODE_PATH=$(npm root -g) node src/social/reel/outside/reel.js <repo root> <@fontsource dir> <outdir> [45]
// SHARD=i/n renders every n-th frame. ONLY=1.5,6 renders stills at those seconds. Timed to his memo of 30 Dec 2026 (first 0.25 s cut; audio.sh).
const {chromium}=require('playwright');const fs=require('fs');const hook=require('./hook.js');
const [,,ROOT,FONTS,OUT,FMT]=process.argv;const FEED=FMT==='45';
const VW=FEED?432:360,VH=FEED?540:640,DSF=FEED?2.5:3,FPS=30;
// [start, end, caption]
const SC=[
 [0,3.65,'במוצאי שבת בלילה נסעתי בתל אביב,<br><em>ולא זיהיתי את העיר</em>'],
 [3.65,7.95,'אני בן 40, עם ילדה קטנה.<br>בשעה הזאת אני כמעט תמיד בבית'],
 [7.95,10.85,'אז בניתי מפה של העיר,<br>שעה אחר שעה'],
 [10.85,14.6,'כל נקודה היא 250 אנשים,<br><em>והצבע הוא הגיל</em>'],
 [14.6,18.15,'בשמונה בבוקר <em>הילדים</em><br>בדרך לגן ולבית הספר'],
 [18.15,22.3,'בליל שישי, באחת בלילה,<br>כמעט כל מי שבחוץ <em>צעיר</em>'],
 [22.3,24.85,'בדקתי גם בנתונים אמיתיים,<br>מסקר אמריקאי'],
 [24.85,30.6,'בליל שישי ב-11 צעירים בלי ילדים בחוץ<br><em>כמעט פי 5</em> מהורים לילדים קטנים'],
 [30.6,35.6,'אותה עיר, בכל שעה אנשים אחרים.<br><em>מי בחוץ עכשיו בשכונה שלכם?</em>'],
];
const END=35.6,DUR=38;
// map shots: [t0,t1,day,hour0,hour1,highlighted age (-1 all, 0 kids,1 young,2 adults),neighborhood,zoom0,zoom1,focus neighborhood]
const C='לב תל אביב',F='פלורנטין';
const SH=[
 [0,3.65,2,22.2,24.4,-1,null,2.3,1.9,C],
 [3.65,7.95,2,22.6,24.2,2,null,1.9,1.6,C],
 [7.95,14.6,0,6.5,10,-1,null,1,1.15,C],
 [14.6,18.15,0,7,8.7,0,null,1.15,1.35,C],
 [18.15,22.3,1,23.4,25.1,-1,null,1.7,2.1,C],
 [22.3,30.6,1,23,23,-1,null,2,2,C],
 [30.6,35.6,1,11,25.5,-1,F,2.4,3.1,F],
 [35.6,99,1,25.5,25.5,-1,F,3.1,3.1,F],
];
const ease=k=>k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,cl=(a,b,x)=>Math.max(a,Math.min(b,x));
const CSS=`html,body{overflow:hidden!important;background:#0c0f14!important}
section,footer,.panel,.tlrow,.zm,.tapme,.hcard{display:none!important}
.stage{position:static!important}.cvwrap{position:fixed!important;inset:0!important;height:auto!important;max-height:none!important}
.mleg{top:${FEED?16:58}px!important;right:14px!important;left:auto!important;direction:rtl;font-size:13px!important;padding:9px 11px!important}.mleg .tap,.mleg .r:nth-last-child(1),.mleg div.r{display:none!important}
.mleg .t{font:700 13px/1.2 Heebo!important;color:#fff!important;margin-bottom:2px}
#hud{position:fixed;top:${FEED?16:58}px;left:14px;z-index:9;direction:ltr;color:#eef2f5;text-shadow:0 0 14px #0c0f14,0 0 6px #0c0f14}
#hud b{display:block;font:300 ${FEED?52:56}px/1 Inter;font-variant-numeric:tabular-nums;letter-spacing:-.02em}#hud span{display:block;font:700 17px/1.3 Heebo;direction:rtl;text-align:left}
#hud i{display:inline-block;font:500 12px/1 Heebo;font-style:normal;direction:rtl;color:#c3ccd5;border:1px solid #c3ccd566;padding:4px 7px;margin-top:7px;background:#0b0e12b3}
#rc{position:fixed;left:0;right:0;bottom:${FEED?'5%':'20%'};display:flex;justify-content:center;z-index:99}
#rc div{direction:rtl;background:#f4f7f9;color:#0c0f14;font:800 ${FEED?18:18.5}px/1.35 Heebo;text-wrap:balance;padding:11px 16px;border-radius:12px;text-align:center;max-width:92%}
#rc em{font-style:normal;color:#0a6fb8}
#ch{position:fixed;inset:0;background:#fbfbf9;z-index:20;direction:rtl;color:#16181d;padding:${FEED?'26px 18px':'60px 14px'};opacity:0}
#ch h3{font:800 ${FEED?25:25}px/1.2 Heebo;margin:0 0 4px}#ch p{font:500 14px/1.4 Heebo;color:#4a525c;margin:0 0 10px}#ch .k{font:700 15px/1.6 Heebo}#ch .k i{display:inline-block;width:22px;height:4px;vertical-align:middle;margin-left:7px}
#ch svg{width:100%;display:block;direction:ltr;margin-top:2px}
#end{position:fixed;inset:0;background:#0c0f14e8;z-index:100;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;direction:rtl;opacity:0}
#end b{font:800 ${FEED?44:39}px/1.15 Heebo;white-space:nowrap;text-align:center}#end p{font:500 19px/1.4 Heebo;margin:12px 0 0;color:#c3ccd5}#end i{font:500 17px/1 'JetBrains Mono';font-style:normal;margin-top:26px;background:#fff;color:#0c0f14;padding:11px 16px;border-radius:999px;direction:ltr}`;
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:VW,height:VH},deviceScaleFactor:DSF});await hook(ctx,ROOT,FONTS);
 const p=await ctx.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});
 await p.goto('https://site.local/outside/');await p.addStyleTag({content:CSS});
 const at=JSON.parse(fs.readFileSync(ROOT+'/src/outside/data/atus_hourly_2022_2024.json','utf8'));
 await p.evaluate(([y,pa,feed])=>{const add=(id,h)=>{const e=document.createElement('div');e.id=id;e.innerHTML=h;document.body.append(e)};
  add('hud','<b></b><span></span><i>המפה היא מודל</i>');add('rc','<div></div>');add('end','<b>עיר אחרת בכל שעה</b><p>לוחצים על השכונה, ורואים מי בחוץ</p><i>yonatanback.com/outside</i>');
  // real survey chart, Friday, redrawn large from the page's own data
  const W=360,H=feed?250:255,L=34,R=12,T=8,B=26,x=i=>L+(i+.5)/24*(W-L-R),yy=v=>H-B-v/70*(H-T-B);let s='';
  for(const v of [0,20,40,60])s+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+yy(v)+'" y2="'+yy(v)+'" stroke="#e3e3df"/><text x="'+(L-5)+'" y="'+(yy(v)+4)+'" text-anchor="end" font-size="12" fill="#4a525c">'+v+'%</text>';
  for(const i of [0,4,8,12,16,20])s+='<text x="'+x(i)+'" y="'+(H-7)+'" text-anchor="middle" font-size="12" fill="#4a525c">'+String((i+4)%24).padStart(2,'0')+':00</text>';
  const pl=(a,c,w)=>'<polyline class="ln" pathLength="1" fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="round" points="'+a.map((v,i)=>x(i)+','+yy(v)).join(' ')+'"/>';
  s+=pl(y,'#16181d',3)+pl(pa,'#e8472b',3.4)+'<g class="mk"><circle cx="'+x(19)+'" cy="'+yy(y[19])+'" r="5" fill="#16181d"/><circle cx="'+x(19)+'" cy="'+yy(pa[19])+'" r="5" fill="#e8472b"/><line x1="'+x(19)+'" x2="'+x(19)+'" y1="'+(yy(y[19])-8)+'" y2="'+(yy(y[19])-84)+'" stroke="#16181d"/><text x="'+(W-R)+'" y="'+(yy(y[19])-92)+'" text-anchor="end" direction="rtl" style="text-anchor:start" font-size="17" font-weight="800" fill="#16181d">פי '+(y[19]/pa[19]).toFixed(1)+' ב-23:00</text></g>';
  add('ch','<h3>מי לא בבית ביום שישי</h3><p>סקר שימושי הזמן האמריקאי, 2022 עד 2024</p><div class="k"><i style="background:#16181d"></i>בני 20 עד 34 בלי ילדים</div><div class="k"><i style="background:#e8472b"></i>הורים לילד עד גיל 5</div><svg viewBox="0 0 '+W+' '+H+'" font-family="Heebo">'+s+'</svg>');
  document.querySelectorAll('.ln').forEach(l=>l.style.strokeDasharray=1);document.querySelector('.mleg .t').textContent='כמה מכל גיל בחוץ';__o.resize();
 },[at.young20_34_nokids.away[1],at.parents_young_kid.away[1],FEED]);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.evaluate(()=>__o.resize());
 const N=Math.round(DUR*FPS),[SI,SN]=(process.env.SHARD||'0/1').split('/').map(Number);
 const fr=process.env.ONLY?process.env.ONLY.split(',').map(s=>Math.round(s*FPS)):Array.from({length:N},(_,i)=>i).filter(i=>i%SN===SI);
 for(const f of fr){const T=f/FPS;const s=SH.find(q=>T>=q[0]&&T<q[1]);const k=cl(0,1,(T-s[0])/(s[1]-s[0]));const cap=SC.find(q=>T>=q[0]&&T<q[1]);
  await p.evaluate(([s,k,cap,chO,ln,mk,end,names])=>{const h=s[3]+(s[4]-s[3])*k,z=s[7]*Math.pow(s[8]/s[7],k);
   const [a,b,c,d]=__o.box(s[9]),w=__o.home(),fz=Math.min(1,(z-1)/.6);__o.set(s[2],h,s[5]===-1?-1:s[5],s[6],z,w[0]+((a+b)/2-w[0])*fz,w[1]+((c+d)/2-w[1])*fz);
   const q=Math.floor(h*60+1e-6);document.querySelector('#hud b').textContent=String(Math.floor(q/60)%24).padStart(2,'0')+':'+String(q%60).padStart(2,'0');document.querySelector('#hud span').textContent=s[2]===1&&h<17.5?'יום שישי':names[s[2]];
   document.querySelectorAll('#mleg [data-g]').forEach(e=>e.setAttribute('aria-pressed',String(+e.dataset.g===s[5])));
   const D=document.querySelector('#rc div');D.innerHTML=cap;D.style.display=cap?'':'none';document.getElementById('ch').style.opacity=chO;
   document.querySelectorAll('.ln').forEach((l,i)=>l.style.strokeDashoffset=1-ln[i]);document.querySelector('.mk').style.opacity=mk;document.getElementById('end').style.opacity=end},
  [s,k,cap?cap[2]:'',Math.min(cl(0,1,(T-22.3)/.3),cl(0,1,(30.6-T)/.3)),[ease(cl(0,1,(T-22.9)/2.6)),ease(cl(0,1,(T-25.4)/2))],cl(0,1,(T-27.55)/.3),cl(0,1,(T-END)/.4),['יום חול','ליל שישי','מוצאי שבת']]);
  await p.screenshot({path:`${OUT}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
 await b.close()})();
