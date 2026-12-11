// Renders minifigs/preview.png (Hebrew) and minifigs/card.png (English), 1200x630, from the grid photos and the titles in strings.json.
// Needs a local server at the repo root: python3 -m http.server 8765
// NODE_PATH=$(npm root -g) node src/minifigs/og.js
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
const R=path.resolve(__dirname,'../..'); const S=JSON.parse(fs.readFileSync(__dirname+'/strings.json','utf8'));
const D=JSON.parse(fs.readFileSync(__dirname+'/data.json','utf8'));
const pics=D.figs.filter(f=>'RM'.includes(f[2])).map(f=>f[0]);
const pick=[];for(let i=0;i<56;i++)pick.push(pics[Math.floor(i*pics.length/56)]);
(async()=>{const b=await chromium.launch();
for(const [lang,out] of [['he','preview.png'],['en','card.png']]){
 const s=S[lang],rtl=lang==='he';
 const tiles=pick.map(p=>`<img src="http://localhost:8765/minifigs/img/t/${p}.jpg">`).join('');
 const html=`<html dir="${rtl?'rtl':'ltr'}"><head><link href="https://fonts.googleapis.com/css2?family=Rubik:wght@800&family=Heebo:wght@500&display=swap" rel="stylesheet"><style>
 body{margin:0;width:1200px;height:630px;background:#f7f5f0;display:flex;font-family:Heebo}
 .t{width:520px;padding:52px 44px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center}
 .k{color:#d33a2c;font-weight:500;font-size:22px;letter-spacing:.06em}
 h1{font-family:Rubik;font-weight:800;font-size:${rtl?58:48}px;line-height:1.08;margin:16px 0;color:#1c1c1e}
 .g{width:680px;display:grid;grid-template-columns:repeat(8,1fr);gap:3px;padding:6px;box-sizing:border-box;align-content:center}
 .g img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:3px}</style></head><body>
 <div class="t"><div class="k">${s.kicker}</div><h1>${s.title}</h1></div><div class="g">${tiles}</div></body></html>`;
 const p=await b.newPage({viewport:{width:1200,height:630}});await p.setContent(html,{waitUntil:'networkidle'});await p.waitForTimeout(500);
 await p.screenshot({path:`${R}/minifigs/${out}`});console.log('wrote',out);}
await b.close();})();
