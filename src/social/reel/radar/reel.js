// Olympic Radar reel: films the built radar site (served locally) frame by frame.
// usage: node reel.js <base url of radar/out> <fonts base url> <outdir> [45]
// 9:16 = 360x640 @3, 4:5 = 432x540 @2.5. Captions follow SC (retime to his voice).
const {chromium}=require('playwright');
const fs=require('fs');
const [,,BASE,FONTS,OUT,FMT]=process.argv;
const FEED=FMT==='45';
const VW=FEED?432:360, VH=FEED?540:640, DSF=FEED?2.5:3, FPS=30;
// [start,end,text] (Hebrew, <em> = blue highlight)
const SC=[
 [0.3,4.6,'כמה מדליות בג׳ודו<br>ישראל תביא מלוס אנג׳לס?'],
 [4.6,11.5,'בניתי רדאר שמריץ את האולימפיאדה<br><em>אלפי פעמים</em>, לפי כל קרב מאז 2012'],
 [11.5,18.1,'אחרי פריז הוא אמר 1.5 מדליות.<br>היום: <em>0.9</em>'],
 [18.1,22.6,'כל ג׳ודוקא, והסיכוי שלה<br>או שלו למדליה'],
 [22.6,28.8,'רז הרשקו היא <em>מספר 1 בעולם</em>.<br>אבל הסיכוי שלה: 30%. למה?'],
 [28.8,36.2,'4 הפסדים ב-10 הקרבות האחרונים.<br>הרדאר <em>מתעדכן כל לילה</em>'],
];
const END=36.3, DUR=39.3;
// camera: [t, page, y-target selector or px]
const CAM=[
 [0,'/', 'top'],[4.0,'/','top'],
 [5.2,'/','.big'],[11.0,'/','.big'],
 [11.8,'/','.chart'],[17.8,'/','.chart'],
 [18.4,'/','.rows'],[22.4,'/','.rows+520'],
 [22.6,'/j/hershko/','top'],[28.6,'/j/hershko/','top'],
 [29.4,'/j/hershko/','.chart'],[36.3,'/j/hershko/','.chart'],
];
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
#rc{position:fixed;left:0;right:0;bottom:${FEED?'5%':'13%'};display:flex;justify-content:center;z-index:99;pointer-events:none}
#rc div{direction:rtl;background:#14181f;color:#fff;font:800 ${FEED?19:21}px/1.35 Heebo;padding:12px 18px;border-radius:14px;text-align:center;max-width:88%;box-shadow:0 6px 24px rgba(0,0,0,.18);transition:none}
#rc em{font-style:normal;color:#7fb0ff}
#end{position:fixed;inset:0;background:#1d5fb4;z-index:100;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;direction:rtl;font-family:Heebo;opacity:0}
#end b{font:800 ${FEED?34:38}px/1.2 "IBM Plex Sans Hebrew",Heebo}
#end p{font:700 20px/1.4 Heebo;margin:14px 0 0;opacity:.9}
#end i{font:700 22px/1 "IBM Plex Sans",Heebo;font-style:normal;margin-top:26px;background:#fff;color:#1d5fb4;padding:10px 18px;border-radius:999px;direction:ltr}`;
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:VW,height:VH},deviceScaleFactor:DSF});
 await ctx.route(/googletagmanager|google-analytics/,r=>r.fulfill({body:''}));
 await ctx.route(/fonts\.googleapis\.com/,r=>r.fulfill({body:FONTCSS,contentType:'text/css'}));
 const pages={};
 for(const u of ['/','/j/hershko/']){
  const p=await ctx.newPage(); await p.goto(BASE+u,{waitUntil:'networkidle'});
  await p.addStyleTag({content:OVER+'html{scroll-behavior:auto!important}'});
  await p.evaluate(()=>{const c=document.createElement('div');c.id='rc';c.innerHTML='<div></div>';document.body.append(c);
   const e=document.createElement('div');e.id='end';e.innerHTML='<b>רדאר אולימפי</b><p>מצאו את הג׳ודוקא שלכם</p><i>radar.yonatanback.com</i>';document.body.append(e);
   document.querySelectorAll('.chart path').forEach(p=>{if(p.getAttribute('stroke-width')==='2.5'){const L=p.getTotalLength();p.style.strokeDasharray=L;p.dataset.len=L;p.classList.add('rv')}});
   window.__y=s=>{if(s==='top')return 0;const [sel,add]=s.split('+');const el=document.querySelector(sel.startsWith('#')?sel:sel)||document.getElementById(sel.slice(1));if(!el)return 0;const r=el.getBoundingClientRect();return Math.max(0,r.top+scrollY-innerHeight*0.12+(+add||0))};});
  await p.evaluate(()=>document.fonts.ready);
  pages[u]=p;
 }
 // chart reveal windows per page: [page, t0, t1]
 const REV={'/':[11.8,15.4],'/j/hershko/':[29.4,33.0]};
 const N=Math.round(DUR*FPS);
 for(let f=0;f<N;f++){
  const t=f/FPS;
  let i=CAM.findIndex(c=>c[0]>t); if(i<0)i=CAM.length; const a=CAM[Math.max(0,i-1)], c2=CAM[Math.min(i,CAM.length-1)];
  const pg=a[1]; const p=pages[pg];
  let y;
  if(c2[1]!==pg||c2===a) y=await p.evaluate(s=>__y(s),a[2]);
  else{const y0=await p.evaluate(s=>__y(s),a[2]),y1=await p.evaluate(s=>__y(s),c2[2]);const k=ease(Math.min(1,(t-a[0])/(c2[0]-a[0])));y=y0+(y1-y0)*k}
  const sc=SC.find(s=>t>=s[0]&&t<s[1]);const cap=sc?sc[2]:'';
  const [r0,r1]=REV[pg]; const rk=t<r0?0:t>r1?1:ease((t-r0)/(r1-r0));
  const endO=t<END?0:Math.min(1,(t-END)/0.4);
  await p.evaluate(([y,cap,rk,endO])=>{scrollTo(0,y);const d=document.querySelector('#rc div');d.innerHTML=cap||'';d.style.display=cap?'block':'none';
   document.querySelectorAll('path.rv').forEach(q=>{q.style.strokeDashoffset=q.dataset.len*(1-rk)});
   document.querySelectorAll('.chart circle').forEach(q=>{if(q.getAttribute('r')==='4.5')q.style.opacity=rk>.98?1:0});document.querySelectorAll('.chart text.v').forEach(q=>{q.style.opacity=rk>.98?1:0});
   document.getElementById('end').style.opacity=endO;},[y,cap,rk,endO]);
  await p.screenshot({path:`${OUT}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});
 }
 await b.close();
})();
