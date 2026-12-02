// Renders geddes/preview.png (Hebrew share image) and geddes/card.png (English home row), 1200x630.
// The map is the page's own live map, taken from the built page, so run `python3 src/geddes/build.py site` first.
// usage: NODE_PATH=$(npm root -g) node src/geddes/og.js [fontsource dir] [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const OUT=process.argv[3]||path.join(__dirname,'../../geddes');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,700)}
const T={he:{dir:'rtl',k:'סיפור בנתונים · תל אביב',t:'חיפשתי גינה ללכת אליה עם הילדה.<br>מצאתי כמה היא שווה',s:'גינה לכל בלוק, הבטיחו ב-1925. 27 מתוך 64 קיבלו.',a:'בלוק עם גינה',b:'בלי גינה',c:'גינת גדס'},
         en:{dir:'ltr',k:'DATA STORY · IN HEBREW',t:'I Looked for a Garden for My Daughter. I Found What It Is Worth',s:'Tel Aviv, 1925: a garden promised to every block. 27 of 64 got one.',a:'garden block',b:'no garden',c:'garden'}};
function html(L,map){const c=T[L],side=c.dir==='rtl'?'right':'left',other=c.dir==='rtl'?'left':'right';
 return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#1c1f24;font-family:Heebo;position:relative;overflow:hidden}
.txt{position:absolute;top:64px;${side}:52px;width:452px}
.k{font-weight:700;font-size:21px;letter-spacing:.04em;color:#b04c18}
.t{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L==='he'?50:46}px;line-height:1.14;margin-top:18px}
.s{font-size:26px;color:#4b5563;margin-top:22px;line-height:1.35}
.key{position:absolute;bottom:56px;${side}:52px;font-size:19px;color:#4b5563;display:flex;gap:18px;white-space:nowrap}
.key i{display:inline-block;width:18px;height:18px;border-radius:4px;margin-inline-end:7px;vertical-align:-3px}
.map{position:absolute;top:26px;${other}:28px;width:640px;height:578px;border-radius:14px;overflow:hidden}.map img{display:block;width:100%;height:100%}
</style></head><body>
<div class="txt"><div class="k">${c.k}</div><div class="t">${c.t}</div><div class="s">${c.s}</div></div>
<div class="key"><span><i style="background:#eba783"></i>${c.a}</span><span><i style="background:#f8dfcc"></i>${c.b}</span><span><i style="background:#7ccf6b"></i>${c.c}</span></div>
<div class="map"><img src="${map}"></div>
</body></html>`}
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
const m=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:2});
await m.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await m.goto('file://'+path.join(OUT,'index.html'));await m.addStyleTag({content:FF+'#stage{width:640px!important;height:578px!important;border-radius:0!important}.zb,#hint,#card{display:none!important}'});
await m.evaluate(()=>document.fonts.ready);await m.evaluate(()=>{window.dispatchEvent(new Event('resize'));window.geddesMap.fly({x:-235,y:-60,s:0.262},0)});await m.waitForTimeout(700);
const map='data:image/png;base64,'+(await (await m.$('#stage canvas')).screenshot()).toString('base64');await m.close();
const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [L,out] of [['he','preview.png'],['en','card.png']]){await p.setContent(html(L,map));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(OUT,out)})}
await b.close();console.log('ok',OUT)})();
