// Renders the share images, 1200x630: passes/preview.png (Hebrew) and passes/card.png (English page and English home row).
// The 3D map is photographed from the built drafts, so the image cannot disagree with the article. Run build.py first.
// usage: NODE_PATH=$(npm root -g) node src/passes/og.js [fontsource dir] [local three.min.js, when cdnjs is blocked]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const D=__dirname,OUT=path.join(D,'../../passes'),FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/',THREE=process.argv[3];
const S=JSON.parse(fs.readFileSync(path.join(D,'strings.json'),'utf8'));
const f=(fam,pkg,sub,w,range)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';unicode-range:'+range+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
const HE='U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F',LA='U+0000-00FF,U+2000-206F';
let FF='';for(const w of [400,700])FF+=f('OgH','heebo','hebrew',w,HE)+f('OgH','heebo','latin',w,LA);for(const w of [400,600])FF+=f('OgI','inter','latin',w,LA);FF+=f('OgM','jetbrains-mono','latin',500,LA);
// the page is shot 1800 wide and cut to 1200 so the pass sits beside the text, not under it
const T={he:{ox:560,page:'draft.html',out:'preview.png',dir:'rtl',side:'right',k:'סיפור בנתונים · 8 מעברים',fam:'OgH',fs:54,w:700},
         en:{ox:40,page:'draft-en.html',out:'card.png',dir:'ltr',side:'left',k:'DATA STORY · 8 PASSES',fam:'OgI',fs:50,w:600}};
(async()=>{const s=http.createServer((q,r)=>{fs.readFile(path.join(D,decodeURIComponent(q.url.split('?')[0])),(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const L of ['he','en']){const c=T[L],p=await b.newPage({viewport:{width:1800,height:630}});
 if(THREE)await p.route('**/three.min.js',r=>r.fulfill({path:THREE,contentType:'application/javascript'}));
 await p.goto(`http://localhost:${s.address().port}/${c.page}?still`);await p.waitForSelector('html[data-ready]',{timeout:120000});
 await p.addStyleTag({content:FF+`#stage .hd,#st,.top,header,nav,.lang,#more,.co{display:none!important}
  .ogt{position:fixed;z-index:60;top:0;bottom:0;left:${c.ox+(c.side==='right'?580:0)}px;width:620px;box-sizing:border-box;padding:64px 56px;direction:${c.dir};color:#fff;background:linear-gradient(to ${c.side},rgba(5,6,7,0) 0,rgba(5,6,7,.86) 30%,#050607 100%)}
  .ogt .k{font:500 19px/1 OgM,OgH;color:#46e3ff;letter-spacing:.08em}.ogt .t{font:${c.w} ${c.fs}px/1.08 ${c.fam};margin-top:22px;letter-spacing:-.015em}.ogt .s{font:400 24px/1.4 OgH,OgI;margin-top:22px;color:#b9c4c8}`});
 await p.evaluate(()=>window.passesGo(0,1.2));await p.waitForTimeout(300);
 await p.evaluate(([c,t,sub])=>{const d=document.createElement('div');d.className='ogt';d.innerHTML='<div class="k"></div><div class="t"></div><div class="s"></div>';d.querySelector('.k').textContent=c.k;d.querySelector('.t').textContent=t;d.querySelector('.s').textContent=sub;document.body.appendChild(d)},[c,S[L].h1,S[L].sub.replace(/ (בחרו|Pick).*$/,'')]);
 await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 fs.mkdirSync(OUT,{recursive:true});await p.screenshot({path:path.join(OUT,c.out),clip:{x:c.ox,y:0,width:1200,height:630}});await p.close();console.log(c.out)}
await b.close();s.close()})();
