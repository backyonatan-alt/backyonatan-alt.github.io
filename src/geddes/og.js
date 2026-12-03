// Renders geddes/preview.png (Hebrew share image) and geddes/card.png (English home row), 1200x630.
// The map is the page's own live map, taken from the built page, so run `python3 src/geddes/build.py site` first.
// usage: NODE_PATH=$(npm root -g) node src/geddes/og.js [fontsource dir] [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const OUT=process.argv[3]||path.join(__dirname,'../../geddes');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,700)}
const T={he:{dir:'rtl',k:'סיפור בנתונים · תל אביב',t:'חיפשתי גינה ללכת אליה עם הילדה.<br>מצאתי כמה היא שווה',ts:40,s:'לדירה שנמצאת עד 50 מטר מגינה.<br>מטר אחרי: כלום.',f:'12,179 דירות · 64 בלוקים · 29 גינות'},
         en:{dir:'ltr',k:'DATA STORY · TEL AVIV',t:'I Looked for a Garden for My Daughter. I Found What It Is Worth',ts:36,s:'for an apartment within 50 m of a garden.<br>A few steps further: nothing.',f:'12,179 apartments · 64 blocks · 29 gardens · Tel Aviv'}};
// Layout A (Yonatan's pick): the number leads, the map on the side.
function html(L,map){const c=T[L],side=c.dir==='rtl'?'right':'left',other=c.dir==='rtl'?'left':'right';
 return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#1c1f24;font-family:Heebo;position:relative;overflow:hidden}
.txt{position:absolute;top:44px;${side}:52px;width:540px}
.k{font-weight:700;font-size:20px;letter-spacing:.04em;color:#b04c18}
.t{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${c.ts}px;line-height:1.14;margin-top:14px}
.n{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:150px;line-height:1;margin-top:26px;color:#d9652a;direction:ltr;text-align:${side}}
.s{font-size:27px;line-height:1.35;margin-top:8px}.f{font-size:19px;color:#4b5563;margin-top:18px}
.map{position:absolute;top:26px;${other}:28px;width:560px;height:578px;border-radius:14px;overflow:hidden}.map img{display:block;width:100%;height:100%}
</style></head><body>
<div class="txt"><div class="k">${c.k}</div><div class="t">${c.t}</div><div class="n">+5.5%</div><div class="s">${c.s}</div><div class="f">${c.f}</div></div>
<div class="map"><img src="${map}"></div>
</body></html>`}
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
// the map comes from the page in the same language: Hebrew labels for preview.png, English labels for card.png
async function grab(file){const m=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:2});
await m.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await m.goto('file://'+path.join(OUT,file));await m.addStyleTag({content:FF+'#stage{width:560px!important;height:578px!important;border-radius:0!important}.zb,#hint,#card{display:none!important}'});
await m.evaluate(()=>document.fonts.ready);await m.evaluate(()=>{window.dispatchEvent(new Event('resize'));window.geddesMap.fly({x:-235,y:-60,s:0.23},0)});await m.waitForTimeout(700);
const map='data:image/png;base64,'+(await (await m.$('#stage canvas')).screenshot()).toString('base64');await m.close();return map}
const MAPS={he:await grab('index.html'),en:await grab('en/index.html')};
const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [L,out] of [['he','preview.png'],['en','card.png']]){await p.setContent(html(L,MAPS[L]));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(OUT,out)})}
await b.close();console.log('ok',OUT)})();
