// Renders the share images, 1200x630: preview.png (Hebrew) and card.png (English home row and English share image).
// The chart is photographed from the built draft page, so the image can never disagree with the article.
// Fonts come from local @fontsource packages (frank-ruhl-libre, assistant): pass their node_modules folder.
// usage: python3 src/nehorai/build.py && NODE_PATH=$(npm root -g) node src/nehorai/og.js <node_modules> [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const NM=process.argv[2]||path.join(__dirname,'node_modules');
const OUT=process.argv[3]||path.join(__dirname,'../../nehorai');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(NM,'@fontsource',pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+') format("woff2");unicode-range:'+(sub=='hebrew'?'U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F':'U+0000-00FF,U+2013-2014,U+2018-201D,U+2022,U+00B7')+'}';
let FF='';for(const sub of ['hebrew','latin']){FF+=ff('Frank Ruhl Libre','frank-ruhl-libre',sub,900);for(const w of [400,800])FF+=ff('Assistant','assistant',sub,w)}
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json'),'utf8'));
const D=JSON.parse(fs.readFileSync(path.join(__dirname,'data.json'),'utf8'));
const age=Math.round(D.ages[0].age);
const T={he:{dir:'rtl',page:'draft.html',a:'הנהוראי הממוצע בן'},en:{dir:'ltr',page:'draft-en.html',a:'The average Nehorai is'}};
const html=(L,img)=>{const c=T[L];return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#111;font-family:Assistant;overflow:hidden;padding:0 60px}
.rule{height:12px;background:#111;margin-top:44px}
.k{display:inline-block;background:#e4002b;color:#fff;font-weight:800;font-size:24px;padding:3px 14px;margin-top:22px}
.t{font-family:"Frank Ruhl Libre";font-weight:900;font-size:${L=='he'?96:66}px;white-space:nowrap;line-height:1;margin-top:14px}
.row{display:flex;gap:40px;align-items:flex-end;margin-top:26px}
.age{flex:none;width:250px;border-inline-end:2px solid #111;padding-inline-end:30px}
.age b{display:block;font-family:"Frank Ruhl Libre";font-weight:900;font-size:150px;line-height:.9;color:#e4002b}
.age span{font-size:26px;font-weight:800;line-height:1.2;display:block;margin-bottom:8px}
img{width:760px;height:auto;display:block}
</style></head><body><div class="rule"></div><div class="k">${S[L].kicker}</div><div class="t">${S[L].title}</div>
<div class="row"><div class="age"><span>${c.a}</span><b>${age}</b></div><img src="${img}"></div></body></html>`};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
for(const [L,out] of [['he','preview.png'],['en','card.png']]){
  const p=await b.newPage({viewport:{width:700,height:1400},deviceScaleFactor:2});await p.route('**fonts.g**',r=>r.abort());
  await p.goto('file://'+path.join(__dirname,T[L].page));await p.waitForTimeout(400);await p.addStyleTag({content:'.proto{display:none}'});
  const img='data:image/png;base64,'+(await (await p.$('#c1')).screenshot()).toString('base64');await p.close();
  const q=await b.newPage({viewport:{width:1200,height:630}});await q.setContent(html(L,img));await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(300);
  await q.screenshot({path:path.join(OUT,out)});await q.close();console.log(out)}
await b.close()})();
