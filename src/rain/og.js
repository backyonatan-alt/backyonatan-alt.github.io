// Renders the share images, 1200x630: preview.png (Hebrew) and card.png (English home row and English share image).
// The week strip is photographed from the built draft page, so the image can never disagree with the article.
// usage: python3 src/rain/build.py && NODE_PATH=$(npm root -g) node src/rain/og.js [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=process.argv[2]||path.join(__dirname,'../../rain');
const FD=path.join(require.resolve('@fontsource/heebo/package.json'),'../..');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+') format("woff2");unicode-range:'+(sub=='hebrew'?'U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F':'U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+00B7')+'}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('Rubik','rubik',sub,800)}
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json'),'utf8'));
const T={he:{dir:'rtl',page:'draft.html',k:'סיפור בנתונים · גשם',s:'חמישה ימים ברצף עם 10 שעות גשם ויותר. לא קרה מאז 1973.'},
         en:{dir:'ltr',page:'draft-en.html',k:'DATA STORY · RAIN',s:'Five days in a row with 10+ hours of rain. A first since 1973.'}};
const html=(L,img)=>{const c=T[L];return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#f4f6f8;color:#16202c;font-family:Heebo;overflow:hidden;padding:52px 60px}
.k{font-weight:700;font-size:22px;letter-spacing:.05em;color:#1f6fd1}
.t{font-family:Rubik;font-weight:800;font-size:${L=='he'?62:58}px;line-height:1.05;margin-top:12px}
.s{font-size:26px;color:#3a4656;margin-top:8px;line-height:1.35}
img{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);width:930px;height:auto}
</style></head><body><div class="k">${c.k}</div><div class="t">${S[L].title}</div><div class="s">${c.s}</div><img src="${img}"></body></html>`};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
for(const [L,out] of [['he','preview.png'],['en','card.png']]){
  const p=await b.newPage({viewport:{width:1000,height:1200},deviceScaleFactor:2});await p.route('**fonts.g**',r=>r.abort());await p.emulateMedia({reducedMotion:'reduce'});
  await p.goto('file://'+path.join(__dirname,T[L].page));await p.waitForTimeout(400);
  const img='data:image/png;base64,'+(await (await p.$('#c-week')).screenshot()).toString('base64');await p.close();
  const q=await b.newPage({viewport:{width:1200,height:630}});await q.setContent(html(L,img));await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);
  await q.screenshot({path:path.join(OUT,out)});await q.close();console.log(out)}
await b.close()})();
