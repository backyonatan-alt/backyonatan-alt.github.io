// Renders streams/preview.png (Hebrew share image) and streams/card.png (English home row), 1200x630.
// The map is the page's own map: the built streams/index.html is loaded, drawn without the opening animation, and cropped (Haifa to Be'er Sheva).
// usage: python3 src/streams/build.py site && NODE_PATH=$(npm root -g) node src/streams/og.js [fontsource dir] [out dir]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD=process.argv[2]||'/home/claude/fonts/node_modules/@fontsource/';
const OUT=process.argv[3]||path.join(__dirname,'../../streams');
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,700)}
// the page without anything fetched from the network, with the fonts inlined
const page=fs.readFileSync(path.join(OUT,'index.html'),'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace('</head>','<style>'+FF+'</style></head>');
const T={he:{dir:'rtl',k:'סיפור בנתונים · מפה חיה',t:'לאן הולך<br>הגשם שלכם?',s:p=>'כמעט חצי מהארץ, '+p+' מהשטח, זורם פנימה אל ים המלח. געו במפה וראו לאן המים הולכים.',key:['לים המלח','לים התיכון']},
         en:{dir:'ltr',k:'DATA STORY · IN HEBREW',t:'Where Does<br>Your Rain Go?',s:p=>'Tap anywhere in Israel and follow a raindrop to its sea. '+p+' of the land drains inland, to the Dead Sea.',key:['to the Dead Sea','to the Mediterranean']}};
function html(L,img,pct){const c=T[L],side=c.dir==='rtl'?'right':'left',other=c.dir==='rtl'?'left':'right';
 return `<!doctype html><html dir="${c.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#060a13;color:#e8edf6;font-family:Heebo;position:relative;overflow:hidden}
.txt{position:absolute;top:74px;${side}:56px;width:500px}
.k{font-weight:700;font-size:21px;letter-spacing:.04em;color:#ff4fd2}
.t{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L==='he'?78:70}px;line-height:1.06;margin-top:18px;color:#fff}
.s{font-size:27px;color:#c9d1df;margin-top:24px;line-height:1.38}
.key{position:absolute;bottom:60px;${side}:56px;font-size:21px;color:#c9d1df;display:flex;gap:26px}
.key i{display:inline-block;width:28px;height:8px;border-radius:4px;margin-inline-end:9px;vertical-align:2px}
.map{position:absolute;top:0;${other}:0;width:600px;height:630px;overflow:hidden}
.map img{position:absolute;left:0;top:-209px;width:600px}
.map:after{content:"";position:absolute;inset:0;background:linear-gradient(to ${side},rgba(6,10,19,0) 86%,#060a13)}
</style></head><body>
<div class="txt"><div class="k">${c.k}</div><div class="t">${c.t}</div><div class="s">${c.s(pct)}</div></div>
<div class="key"><span><i style="background:#ff4fd2"></i>${c.key[0]}</span><span><i style="background:#35b6ff"></i>${c.key[1]}</span></div>
<div class="map"><img src="${img}"></div>
</body></html>`}
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
 const m=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:2});m.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await m.setContent(page);await m.evaluate(()=>document.fonts.ready);
 // the whole map at 600 css px wide, no opening animation, streams and labels flattened into one picture
 const r=await m.evaluate(()=>{O.anim='off';box.style.width='600px';size();land();ptr=0;grow(order.length);drawTop();
  const c=document.createElement('canvas');c.width=base.width;c.height=base.height;const g=c.getContext('2d');g.drawImage(base,0,0);g.drawImage(topc,0,0);
  return{img:c.toDataURL('image/jpeg',.93),pct:Math.round(D.stats.both[2]*100)+'%'}});
 await m.close();const p=await b.newPage({viewport:{width:1200,height:630}});
 for(const [L,out] of [['he','preview.png'],['en','card.png']]){await p.setContent(html(L,r.img,r.pct));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(OUT,out)})}
 await b.close();console.log('ok',OUT,r.pct)})();
