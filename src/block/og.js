// Renders block/preview.png (Hebrew share image) and block/card.png (English page and English home row), 1200x630.
// The svg also has class map, so it picks up the .map offset; in English that pushed it off the west edge, hence left:0 there.
// Map labels come from strings.json, so each image has the map in its own language.
// The map is the page's own map in the "today" state, drawn by engine.js. Fonts from npm @fontsource.
// usage: NODE_PATH=$(npm root -g) node src/block/og.js [fontsource dir] [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const OUT=process.argv[3]||path.join(__dirname,'../../block');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('Plex','ibm-plex-sans-hebrew',sub,700)}
const rd=f=>fs.readFileSync(path.join(__dirname,f),'utf8');
const STR=JSON.parse(rd('strings.json'));
const CORE=rd('core.js').replace(/if\(typeof module.*\n/,'')+rd('basemap.js'),ENGINE=rd('engine.js');
const THEME=rd('page.html').match(/var THEME=(\{.*?\});/)[1];
const T={he:{dir:'rtl',k:'סיפור בנתונים · תל אביב',t:'הפכו כיוון של חצי רחוב.<br>זה עזר?',s:'קינג ג\'ורג\' נהיה חד-סטרי. סימולציה של בלוק אחד, לפני ואחרי.'},
         en:{dir:'ltr',k:'DATA STORY · TEL AVIV',t:'They Flipped Half a Street. Did It Help?',s:'King George Street went one-way. A simulation of one Tel Aviv block, before and after.'}};
function html(L){const c=T[L],side=c.dir==='rtl'?'right':'left',other=c.dir==='rtl'?'left':'right';
 return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#1c1f24;font-family:Heebo;position:relative;overflow:hidden}
.txt{position:absolute;top:70px;${side}:56px;width:430px}
.k{font-weight:700;font-size:21px;letter-spacing:.04em;color:#d93a2b}
.t{font-family:Plex;font-weight:700;font-size:${L==='he'?62:58}px;line-height:1.1;margin-top:18px}
.s{font-size:27px;color:#4b5563;margin-top:22px;line-height:1.35}
.key{position:absolute;bottom:64px;${side}:56px;font-size:20px;color:#4b5563;display:flex;gap:22px}
.key i{display:inline-block;width:26px;height:8px;border-radius:4px;margin-inline-end:8px;vertical-align:2px}
.map{position:absolute;top:26px;${other}:28px;width:681px;height:578px;border-radius:14px;overflow:hidden}
svg.map{width:100%;height:100%;display:block}${L==='en'?'svg.map{left:0;right:auto}':''}svg.map text{direction:${c.dir};unicode-bidi:plaintext}
.lbl{font:500 19px Heebo;fill:#7b828d}.lbl.in{fill:#3f4753}
</style></head><body>
<div class="txt"><div class="k">${c.k}</div><div class="t">${c.t}</div><div class="s">${c.s}</div></div>
<div class="key"><span><i style="background:#2e9e5b"></i>${L==='he'?'התהפך':'flipped'}</span><span><i style="background:#d93a2b"></i>${L==='he'?'נסגר':'closed'}</span></div>
<div class="map" id="m"></div>
<script>var S=${JSON.stringify(STR[L])};</script><script>${CORE}</script><script>(function(){${ENGINE}
var THEME=${THEME};window.__m=new MapView(document.getElementById('m'),{mode:'change',state:'C',seed:11,plain:true,cut:'entry',theme:THEME});})();</script>
</body></html>`}
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const [L,out] of [['he','preview.png'],['en','card.png']]){await p.setContent(html(L));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:path.join(OUT,out)})}
await b.close();console.log('ok',OUT)})();
