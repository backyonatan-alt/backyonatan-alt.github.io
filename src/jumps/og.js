// Renders the share images, 1200x630: jumps/preview.png (Hebrew) and jumps/card.png (English).
// The chart is the first question (Sivan) from the built draft, before the answer.
// usage: python3 src/jumps/build.py && NODE_PATH=$(npm root -g) node src/jumps/og.js <node_modules with @fontsource/frank-ruhl-libre and assistant>
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const NM=process.argv[2]||path.join(__dirname,'node_modules');
const OUT=process.argv[3]||path.join(__dirname,'../../jumps');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(NM,'@fontsource',pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+') format("woff2");unicode-range:'+(sub=='hebrew'?'U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F':'U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+00B7')+'}';
let FF='';for(const sub of ['hebrew','latin']){FF+=ff('Frank Ruhl Libre','frank-ruhl-libre',sub,900);for(const w of [400,800])FF+=ff('Assistant','assistant',sub,w)}
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json'),'utf8'));
const T={he:{dir:'rtl',page:'draft.html',n:'סיון',a:'109 תינוקות<br>ב-1980.<br><b>973</b>שנה אחר כך.'},en:{dir:'ltr',page:'draft-en.html',n:'Sivan',a:'109 babies<br>in 1980.<br><b>973</b>a year later.'}};
const html=(L,svg)=>{const c=T[L];return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#111;font-family:Assistant;overflow:hidden;padding:0 60px}
.rule{height:12px;background:#111;margin-top:40px}.t{font-family:"Frank Ruhl Libre";font-weight:900;font-size:${L=='he'?112:86}px;white-space:nowrap;line-height:1;margin-top:22px}
.row{display:flex;gap:36px;align-items:flex-end;margin-top:22px}.a{flex:none;width:290px;font-size:32px;font-weight:800;line-height:1.25;padding-bottom:26px}
.a i{display:block;font:900 84px/1.05 "Frank Ruhl Libre";margin-bottom:8px}.a b{display:block;font:900 118px/1 "Frank Ruhl Libre";color:#e4002b}
.c{position:relative;direction:ltr}.c:after{content:'?';position:absolute;right:120px;top:20px;font:900 230px/1 "Frank Ruhl Libre";color:#d9d9d9}svg{width:750px;height:auto;display:block;overflow:visible;direction:ltr}text{font:700 19px Assistant;fill:#555}.b{fill:#111;font-size:24px;font-weight:800}.r{fill:#e4002b;font-size:28px;font-weight:800}
</style></head><body><div class="rule"></div><div class="t">${S[L].title}</div><div class="row"><div class="a"><i>${c.n}</i>${c.a}</div><div class="c">${svg}</div></div></body></html>`};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
for(const [L,out] of [['he','preview.png'],['en','card.png']]){
  const p=await b.newPage({viewport:{width:1280,height:900}});await p.route('**fonts.g**',r=>r.abort());
  await p.goto('file://'+path.join(__dirname,T[L].page));await p.waitForTimeout(400);const svg=await p.evaluate(()=>document.querySelector('#game svg').outerHTML);await p.close();
  const q=await b.newPage({viewport:{width:1200,height:630}});await q.setContent(html(L,svg));await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);
  await q.screenshot({path:path.join(OUT,out)});await q.close();console.log(out)}
await b.close()})();
