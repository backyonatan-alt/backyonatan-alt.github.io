// Renders the share images, 1200x630: preview.png (Hebrew) and card.png (English home row and English share image).
// The two maps are photographed from the built draft page at "a week before the storm" for the 26-29 December storm,
// and the two percentages are read from the same page, so the image can never disagree with the article.
// usage: python3 src/forecast/build.py && NODE_PATH=$(npm root -g) node src/forecast/og.js [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=process.argv[2]||path.join(__dirname,'../../forecast');
const FD=path.join(require.resolve('@fontsource/heebo/package.json'),'../..');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+') format("woff2");unicode-range:'+(sub=='hebrew'?'U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F':'U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+00B7')+'}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('Rubik','rubik',sub,800)}
const T={he:{dir:'rtl',page:'draft.html',k:'סיפור בנתונים · מזג אוויר',t:'מי ידע<br>שיירד גשם?',s:(a,b)=>`שבוע לפני הסערה מודל ה-AI<br>כבר חזה ${a} מהגשם.<br>המודל הפיזיקלי חזה ${b}.`,ai:'מודל AI',ph:'מודל פיזיקלי',w:'שבוע לפני הסערה'},
         en:{dir:'ltr',page:'draft-en.html',k:'DATA STORY · WEATHER',t:'Who Knew It<br>Would Rain?',s:(a,b)=>`A week before the storm the AI model<br>already forecast ${a} of the rain.<br>The physics model forecast ${b}.`,ai:'AI model',ph:'Physics model',w:'A week before the storm'}};
const html=(L,m)=>{const c=T[L],side=c.dir=='rtl'?'right':'left',other=c.dir=='rtl'?'left':'right';return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#0e1730;color:#e9edf7;font-family:Heebo;position:relative;overflow:hidden}
.txt{position:absolute;top:70px;${side}:64px;width:640px}
.k{font-weight:700;font-size:22px;letter-spacing:.05em;color:#ff8a6b}
.t{font-family:Rubik;font-weight:800;font-size:${L=='he'?100:84}px;line-height:1.02;margin-top:18px;color:#fff}
.s{font-size:31px;color:#c5cee2;margin-top:26px;line-height:1.35}
.maps{position:absolute;top:30px;${other}:56px;display:flex;gap:22px;direction:${c.dir}}
.m{width:190px;text-align:center}.m img{display:block;width:190px;height:464px;object-fit:cover;object-position:top;border-radius:10px}
.m h4{font-size:22px;font-weight:700;margin-bottom:8px}.m.ai h4{color:#ff8a6b}
.m b{display:block;font-family:Rubik;font-weight:800;font-size:40px;line-height:1;margin-top:10px;color:#fff}
</style></head><body>
<div class="txt"><div class="k">${c.k}</div><div class="t">${c.t}</div><div class="s">${c.s(m.a,m.b)}</div></div>
<div class="maps"><div class="m ai"><h4>${c.ai}</h4><img src="${m.ai}"><b>${m.a}</b></div><div class="m"><h4>${c.ph}</h4><img src="${m.ifs}"><b>${m.b}</b></div></div>
</body></html>`};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
for(const [L,out] of [['he','preview.png'],['en','card.png']]){
  const p=await b.newPage({viewport:{width:900,height:1400},deviceScaleFactor:2});await p.route('**fonts.g**',r=>r.abort());
  await p.goto('file://'+path.join(__dirname,T[L].page));await p.waitForTimeout(400);
  await p.evaluate(()=>{auto=true;setStorm('Dec 26-29');stop();pos=0;showFrame()});await p.waitForTimeout(300);
  const m={a:await p.$eval('#s-ai',e=>e.textContent),b:await p.$eval('#s-ifs',e=>e.textContent)};
  for(const k of ['ai','ifs'])m[k]='data:image/png;base64,'+(await (await p.$('#m-'+k)).screenshot()).toString('base64');
  await p.close();
  const q=await b.newPage({viewport:{width:1200,height:630}});await q.setContent(html(L,m));await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);
  await q.screenshot({path:path.join(OUT,out)});await q.close();console.log(out,m.a,m.b)}
await b.close();console.log('ok',OUT)})();
