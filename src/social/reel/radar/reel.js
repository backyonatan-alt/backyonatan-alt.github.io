// Olympic Radar reel: films the built radar site (served locally) frame by frame.
// Seven-sport home (22 Dec 2026). usage: node reel.js <base url of radar/out> <fonts base url> <outdir> [45]
// 9:16 = 360x640 @3, 4:5 = 432x540 @2.5. Captions follow SC (retime to his voice).
const {chromium}=require('playwright');
const fs=require('fs');
const [,,BASE,FONTS,OUT,FMT]=process.argv;
const FEED=FMT==='45';
// name and address on the end card and in the page header: renamed 22 Dec 2026, env overrides
const NAME=process.env.NAME||'הרדאר האולימפי של ישראל', ADDR=process.env.ADDR||'israelolympicsradar.yonatanback.com';
const VW=FEED?432:360, VH=FEED?540:640, DSF=FEED?2.5:3, FPS=30;
// [start,end,text] (Hebrew, <em> = blue highlight)
const SC=[
 [0,2.85,'כמה מדליות<br>ישראל תביא מלוס אנג׳לס?'],
 [2.85,8.7,'בניתי רדאר שמריץ את האולימפיאדה<br><em>אלפי פעמים</em>, לפי תוצאות אמת בשבעה ענפים'],
 [8.7,14.5,'אחרי פריז הוא אמר 4.2.<br>היום: <em>3</em>'],
 [14.5,20.7,'הוועד האולימפי שם יעד של <em>8 מדליות</em>.<br>הסיכוי לזה בשבעת הענפים: פחות מ-1%'],
 [20.7,27.7,'הכי קרובות: גלישת הרוח של הנשים, <em>66%</em>.<br>אחריהן דולגופיאט, 34%'],
 [27.7,34.35,'אבל הפתעות קורות. שנה וחצי לפני פריז המודל<br>נתן לענבר לניר <em>5%</em>, והיא לקחה מדליה'],
 [34.35,39.6,'הרדאר מתעדכן אחרי כל תחרות.<br><em>מצאו את הספורטאי שלכם</em>'],
];
// timed to his voice memo of 22 Dec with its first 0.6 s cut
const END=39.6, DUR=42.1;
// camera: [t, page, y-target selector or px]
const CAM=[
 [0,'/','top'],[2.7,'/','top'],
 [3.6,'/','.sp'],[8.4,'/','.sp+420'],
 [9.1,'/','.chart'],[14.2,'/','.chart'],
 [14.9,'/','.cols'],[17.2,'/','.cols'],
 [18.2,'/','.gap'],[20.4,'/','.gap'],
 [21.2,'/','.rows'],[27.4,'/','.rows+60'],
 [28.2,'/','.gap'],[34.0,'/','.gap'],
 [34.9,'/','top'],[39.6,'/','top'],
];
// histogram bars grow in this window
const GROW=[14.9,16.7];
// optional env SHARD=i/n renders every n-th frame, so runs can go side by side
const [SI,SN]=(process.env.SHARD||'0/1').split('/').map(Number);
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const FONTCSS=`@font-face{font-family:Heebo;font-weight:400;src:url(${FONTS}/heebo/files/heebo-hebrew-400-normal.woff2)}
@font-face{font-family:Heebo;font-weight:400;src:url(${FONTS}/heebo/files/heebo-latin-400-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:Heebo;font-weight:700;src:url(${FONTS}/heebo/files/heebo-hebrew-700-normal.woff2)}
@font-face{font-family:Heebo;font-weight:700;src:url(${FONTS}/heebo/files/heebo-latin-700-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:Heebo;font-weight:800;src:url(${FONTS}/heebo/files/heebo-hebrew-800-normal.woff2)}
@font-face{font-family:Heebo;font-weight:800;src:url(${FONTS}/heebo/files/heebo-latin-800-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:"IBM Plex Sans Hebrew";font-weight:700;src:url(${FONTS}/ibm-plex-sans-hebrew/files/ibm-plex-sans-hebrew-hebrew-700-normal.woff2)}
@font-face{font-family:"IBM Plex Sans Hebrew";font-weight:700;src:url(${FONTS}/ibm-plex-sans-hebrew/files/ibm-plex-sans-hebrew-latin-700-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:"IBM Plex Sans";font-weight:700;src:url(${FONTS}/ibm-plex-sans/files/ibm-plex-sans-latin-700-normal.woff2)}`;
const OVER=`
#rc{position:fixed;left:0;right:0;bottom:${FEED?'5%':'20%'};display:flex;justify-content:center;z-index:99;pointer-events:none}
#rc div{direction:rtl;background:#14181f;color:#fff;font:800 ${FEED?18:19}px/1.35 Heebo;text-wrap:balance;padding:12px 18px;border-radius:14px;text-align:center;max-width:88%;box-shadow:0 6px 24px rgba(0,0,0,.18);transition:none}
#rc em{font-style:normal;color:#7fb0ff}
#end{position:fixed;inset:0;background:#1d5fb4;z-index:100;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;direction:rtl;font-family:Heebo;opacity:0}
#end b{text-align:center;max-width:88%;text-wrap:balance;font:800 ${FEED?34:38}px/1.2 "IBM Plex Sans Hebrew",Heebo}
#end p{font:700 20px/1.4 Heebo;margin:14px 0 0;opacity:.9}
#end i{font:700 ${FEED?18:15.5}px/1 "IBM Plex Sans",Heebo;font-style:normal;margin-top:26px;background:#fff;color:#1d5fb4;padding:10px 18px;border-radius:999px;direction:ltr}`;
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:VW,height:VH},deviceScaleFactor:DSF});
 await ctx.route(/googletagmanager|google-analytics/,r=>r.fulfill({body:''}));
 await ctx.route(/fonts\.googleapis\.com/,r=>r.fulfill({body:FONTCSS,contentType:'text/css'}));
 const pages={};
 for(const u of ['/']){
  const p=await ctx.newPage(); await p.goto(BASE+u,{waitUntil:'networkidle'});
  await p.addStyleTag({content:OVER+'html{scroll-behavior:auto!important}'});
  await p.evaluate(([NM,AD])=>{const c=document.createElement('div');c.id='rc';c.innerHTML='<div></div>';document.body.append(c);
   const e=document.createElement('div');e.id='end';e.innerHTML='<b>'+NM+'</b><p>מצאו את הספורטאי שלכם</p><i>'+AD+'</i>';document.body.append(e);
   const br=document.querySelector('.brand');if(br&&br.lastChild)br.lastChild.textContent=NM;document.querySelectorAll('.chart path').forEach(p=>{if(p.getAttribute('stroke-width')==='2.5'){const L=p.getTotalLength();p.style.strokeDasharray=L;p.dataset.len=L;p.classList.add('rv')}});
   window.__y=s=>{if(s==='top')return 0;const [sel,add]=s.split('+');const el=document.querySelector(sel.startsWith('#')?sel:sel)||document.getElementById(sel.slice(1));if(!el)return 0;const r=el.getBoundingClientRect();return Math.max(0,r.top+scrollY-innerHeight*0.2+(+add||0))};},[NAME,ADDR]);
  await p.evaluate(()=>document.fonts.ready);
  pages[u]=p;
 }
 // chart reveal windows per page: [page, t0, t1]
 const REV={'/':[9.2,13.0]};
 const N=Math.round(DUR*FPS);
 for(let f=SI;f<N;f+=SN){
  const t=f/FPS;
  let i=CAM.findIndex(c=>c[0]>t); if(i<0)i=CAM.length; const a=CAM[Math.max(0,i-1)], c2=CAM[Math.min(i,CAM.length-1)];
  const pg=a[1]; const p=pages[pg];
  let y;
  if(c2[1]!==pg||c2===a) y=await p.evaluate(s=>__y(s),a[2]);
  else{const y0=await p.evaluate(s=>__y(s),a[2]),y1=await p.evaluate(s=>__y(s),c2[2]);const k=ease(Math.min(1,(t-a[0])/(c2[0]-a[0])));y=y0+(y1-y0)*k}
  const sc=SC.find(s=>t>=s[0]&&t<s[1]);const cap=sc?sc[2]:'';
  const [r0,r1]=REV[pg]; const rk=t<r0?0:t>r1?1:ease((t-r0)/(r1-r0));
  const endO=t<END?0:Math.min(1,(t-END)/0.4);
  const gk=t<GROW[0]?0:t>GROW[1]?1:ease((t-GROW[0])/(GROW[1]-GROW[0]));
  await p.evaluate(([y,cap,rk,endO,gk])=>{scrollTo(0,y);const d=document.querySelector('#rc div');d.innerHTML=cap||'';d.style.display=cap?'block':'none';
   document.querySelectorAll('path.rv').forEach(q=>{q.style.strokeDashoffset=q.dataset.len*(1-rk)});
   document.querySelectorAll('.chart circle').forEach(q=>{if(q.getAttribute('r')==='4.5')q.style.opacity=rk>.98?1:0});document.querySelectorAll('.chart text.v').forEach(q=>{q.style.opacity=rk>.98?1:0});
   document.getElementById('end').style.opacity=endO;document.querySelectorAll('.cols .c i').forEach(q=>{if(!q.dataset.h)q.dataset.h=parseFloat(q.style.height);q.style.height=(q.dataset.h*gk)+'px'});document.querySelectorAll('.cols .c b').forEach(q=>{q.style.opacity=gk>.98?1:0});
   },[y,cap,rk,endO,gk]);
  await p.screenshot({path:`${OUT}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});
 }
 await b.close();
})();
