// Renders the share images, 1200x630: skyline/preview.png (Hebrew) and skyline/card.png (English page and English home row).
// The 3D model is photographed from the built draft pages, so the image cannot disagree with the article. Run build.py first.
// usage: NODE_PATH=$(npm root -g) node src/skyline/og.js [fontsource dir] [local three.min.js, when cdnjs is blocked]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=path.join(__dirname,'../../skyline');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/',THREE=process.argv[3];
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json'),'utf8'));
const f=(fam,pkg,sub,w,range)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';unicode-range:'+range+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
const HE='U+0590-05FF,U+200C-2010,U+20AA,U+FB1D-FB4F',LA='U+0000-00FF,U+2000-206F';
let FF='';for(const w of [300,700])FF+=f('Plex','ibm-plex-sans-hebrew','hebrew',w,HE)+f('Plex','ibm-plex-sans-hebrew','latin',w,LA);for(const w of [400,700])FF+=f('Heebo','heebo','hebrew',w,HE)+f('Heebo','heebo','latin',w,LA);
const T={he:{page:'draft.html',out:'preview.png',dir:'rtl',side:'right',k:'סיפור בנתונים · תל אביב',t:'34 שנה כמעט כלום.<br>ואז מאה מגדלים<br>בתל אביב והסביבה',fs:56,view:[.25,.3,44,930,585]},
         en:{page:'draft-en.html',out:'card.png',dir:'ltr',side:'left',k:'DATA STORY · TEL AVIV',t:'Almost Nothing<br>for 34 Years.<br>Then a Hundred Towers<br>in and Around Tel Aviv',fs:48,view:[.25,.3,44,930,985]}};
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const L of ['he','en']){const c=T[L],p=await b.newPage({viewport:{width:1200,height:630}});
  if(THREE)await p.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(THREE),contentType:'application/javascript'}));
  await p.addInitScript(()=>{Object.defineProperty(window,'innerWidth',{get:()=>1200})});
  await p.goto('file://'+path.join(__dirname,c.page));await p.waitForTimeout(500);
  await p.addStyleTag({content:FF+`#C .stage{position:fixed!important;top:0;left:0;width:1200px;height:630px;aspect-ratio:auto;z-index:50}
   #C .hud,#C .zoom,#C .drag,#C .lab,#C .tag,#C .zn{display:none!important}
   .ogt{position:fixed;z-index:60;top:0;bottom:0;${c.side}:0;width:700px;padding:70px 60px;direction:${c.dir};color:#16202a;background:linear-gradient(to ${c.side},rgba(238,241,244,0) 0,rgba(238,241,244,.94) 26%,#eef1f4 100%)}
   .ogt .k{font:700 22px/1 Heebo;color:#e8590c;letter-spacing:.03em}.ogt .t{font:700 ${c.fs}px/1.1 Plex;margin-top:22px}.ogt .s{font:400 27px/1.4 Heebo;margin-top:24px;color:#3d4853}`});
  await p.evaluate(([c,sub])=>{const d=document.createElement('div');d.className='ogt';d.innerHTML=`<div class="k">${c.k}</div><div class="t">${c.t}</div><div class="s">${sub}</div>`;document.body.appendChild(d);
    const r=document.querySelector('#C input[type=range]');r.value=2027;r.dispatchEvent(new Event('input'));window.dispatchEvent(new Event('resize'));window.__fly(c.view)},[c,S[L].hook]);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(5000);
  await p.screenshot({path:path.join(OUT,c.out)});await p.close();console.log(c.out)}
await b.close()})();
