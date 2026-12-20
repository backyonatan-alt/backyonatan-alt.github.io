// Renders the share images, 1200x630: preview.png (Hebrew) and card.png (English home row and English share image).
// The map is photographed from the built draft page (Friday 23:00), so the image matches the page.
// usage: python3 src/outside/build.py && NODE_PATH=$(npm root -g) node src/outside/og.js [out dir]
// fonts: npm i @fontsource/heebo @fontsource/inter in a folder on NODE_PATH (or /home/claude/fonts)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=process.argv[2]||path.join(__dirname,'../../outside');
let FD;try{FD=path.join(require.resolve('@fontsource/heebo/package.json'),'../..')}catch(e){FD='/home/claude/fonts/node_modules/@fontsource'}
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+') format("woff2");unicode-range:'+(sub=='hebrew'?'U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F':'U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+00B7')+'}';
let FF='';for(const sub of ['hebrew','latin'])for(const w of [400,800])FF+=ff('Heebo','heebo',sub,w);
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json'),'utf8'));
const T={he:{dir:'rtl',page:'draft.html',k:'סיפור בנתונים · תל אביב',s:'ביום, הורים לילדים קטנים וצעירים בחוץ כמעט באותה מידה. בליל שישי ב־23:00 הפער הוא כמעט פי 5.',c:'שישי 23:00'},
         en:{dir:'ltr',page:'draft-en.html',k:'DATA STORY · TEL AVIV',s:'By day, parents of small kids and young people are out at about the same rate. At 11 PM on a Friday the gap is almost 5x.',c:'Friday 23:00'}};
const html=(L,img)=>{const c=T[L];return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#0b0e12;color:#eef2f5;font-family:Heebo;overflow:hidden;display:flex}
.m{width:520px;height:630px;flex:none;background:url(${img}) center/cover no-repeat}
.x{padding:64px 60px;display:flex;flex-direction:column;justify-content:center;gap:18px}
.k{font-weight:400;font-size:22px;letter-spacing:.04em;color:#46e3ff}
.t{font-weight:800;font-size:${L=='he'?74:64}px;line-height:1.02}
.s{font-size:27px;color:#b9c3cc;line-height:1.4}
.c{font-weight:400;font-size:22px;color:#7d8995;direction:ltr;text-align:${L=='he'?'right':'left'}}
</style></head><body><div class="m"></div><div class="x"><div class="k">${c.k}</div><div class="t">${S[L].title}</div><div class="s">${c.s}</div></div></body></html>`};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
for(const [L,out] of [['he','preview.png'],['en','card.png']]){
  const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});await p.route('**fonts.g**',r=>r.abort());
  await p.goto('file://'+path.join(__dirname,T[L].page)+'?d=0&t=18.5&still');await p.waitForTimeout(1500);
  await p.addStyleTag({content:'.mleg,.zm,.tapme,.hcard{display:none!important}'});
  const bb=await (await p.$('#map')).boundingBox();
  // the city sits in the middle of the map column; take a portrait slice around it
  const w=Math.round(bb.height*520/630),x=bb.x+Math.max(0,(bb.width-w)/2+10);
  const img='data:image/png;base64,'+(await p.screenshot({clip:{x,y:bb.y,width:w,height:bb.height}})).toString('base64');await p.close();
  const q=await b.newPage({viewport:{width:1200,height:630}});await q.setContent(html(L,img));await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);
  await q.screenshot({path:path.join(OUT,out)});await q.close();console.log(out)}
await b.close()})();
