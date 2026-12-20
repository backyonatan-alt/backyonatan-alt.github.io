// Renders the home page share images, 1200x630: /preview.png (English) and /he/preview.png (Hebrew, RTL).
// Text block plus a 3x3 grid of the first nine home-row images, read from index.html / he/index.html in page order.
// Re-run whenever a story row is added (after src/home/build.py). Fonts from npm @fontsource (sofia-sans-extra-condensed, ibm-plex-sans, ibm-plex-mono, heebo).
// usage: NODE_PATH=$(npm root -g) node src/home/og.js [fontsource dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const ROOT=path.join(__dirname,'../..');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-latin-'+w+'-normal.woff2')).toString('base64')+')}';
const fh=(sub,w,range)=>'@font-face{font-family:"Heebo";font-weight:'+w+';unicode-range:'+range+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,'heebo','files','heebo-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
const HE='U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F',LA='U+0000-00FF,U+2000-206F';
const FF=ff('Sofia Sans Extra Condensed','sofia-sans-extra-condensed',900)+ff('IBM Plex Sans','ibm-plex-sans',400)+ff('IBM Plex Mono','ibm-plex-mono',600)
  +[400,600,900].map(w=>fh('hebrew',w,HE)+fh('latin',w,LA)).join('');
const LANGS={
  en:{src:'index.html',out:'preview.png',dir:'ltr',k:'Interactive pages by Yonatan',t:'Data<br>Stories',s:'One subject per page, explained through its numbers.',css:''},
  he:{src:'he/index.html',out:'he/preview.png',dir:'rtl',k:'מאת יונתן בק',t:'סיפורי<br>דאטה',s:'דברים שרציתי לדעת, ובדקתי.',
      css:'.k{font:600 24px/1 Heebo;letter-spacing:0}.t{font:900 150px/.95 Heebo;text-transform:none}.s{font:400 27px/1.4 Heebo}'},
};
const page=L=>{
const home=fs.readFileSync(path.join(ROOT,L.src),'utf8');
const row=home.slice(home.indexOf('<div class="row">'));
const imgs=[...row.matchAll(/<img src="([^"]+)"/g)].map(m=>/^https:/.test(m[1])?m[1]:path.join(path.dirname(path.join(ROOT,L.src)),m[1])).slice(0,9);
if(imgs.length<9)throw new Error('found only '+imgs.length+' home-row images in '+L.src);
const uri=f=>/^https:/.test(f)?f:'data:image/png;base64,'+fs.readFileSync(f).toString('base64');   // a story on its own site gives a full address, loaded live
return `<!doctype html><html><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#0e1730;color:#e9edf7;overflow:hidden;display:flex;align-items:center;gap:44px;padding:0 56px}
.txt{flex:0 0 440px}
.k{font:600 19px/1 "IBM Plex Mono";letter-spacing:.14em;text-transform:uppercase;color:#e8b93e;white-space:nowrap}
.t{font:900 168px/.88 "Sofia Sans Extra Condensed";text-transform:uppercase;margin-top:22px}
.s{font:400 25px/1.4 "IBM Plex Sans";margin-top:26px}
.g{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.g img{display:block;width:100%;aspect-ratio:1200/630;object-fit:cover;border:1px solid #2a3860}
${L.css}
</style></head><body dir="${L.dir}">
<div class="txt"><div class="k">${L.k}</div><div class="t">${L.t}</div><div class="s">${L.s}</div></div>
<div class="g">${imgs.map(f=>`<img src="${uri(f)}">`).join('')}</div>
</body></html>`;};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const L of Object.values(LANGS)){
await p.setContent(page(L));await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r}))));await p.waitForTimeout(300);
await p.screenshot({path:path.join(ROOT,L.out)});console.log('ok',L.out);}
await b.close()})();
