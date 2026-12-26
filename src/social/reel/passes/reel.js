// Passes reel: the live page's own 3D map of one pass (Wadi Ara / Megiddo), filmed frame by frame.
// Serves the built site folder, so the terrain, roads, labels and era texts are the page's own.
// usage: NODE_PATH=$(npm root -g) node reel.js <site root> <three.min.js> [45]      -> frames in f/ or f45/
//        ... node reel.js <site root> <three.min.js> [45] 2,8,16                    -> preview stills
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const s of ['hebrew','latin']){for(const w of [400,500,700,800])FF+=ff('Heebo','heebo',s,w);for(const w of [600,700])FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',s,w)}
for(const w of [400,500,600,700])FF+=ff('Inter','inter','latin',w);for(const w of [400,500])FF+=ff('JetBrains Mono','jetbrains-mono','latin',w);
const args=process.argv.slice(2),FEED=args.includes('45'),H=FEED?675:960;
const ROOT=args[0],THREE=args[1],still=args.slice(2).find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
const PASS=0;   // Wadi Ara
// Lines: [start, end, subtitle]. Empty until Yonatan's voice memo is in.
// timed to Yonatan's voice memo (19 Dec): speech 0.71-5.70, 6.26-7.61, 7.95-10.20, 10.85-13.46, 13.82-16.71, 17.22-20.04, 20.55-26.57 s
const SC=[[0.6,6.0,'תמיד תהיתי למה הדרך צפונה עוברת<br>בוואדי עארה או בוואדי מילק.'],[6.0,7.8,'למה תמיד <em>ואדי</em>?'],[7.8,10.5,'כי ואדי הוא פרצה בהרים.'],[10.5,13.6,'ומי שהחזיק בפרצה, <em>החזיק בדרך כולה</em>.'],[13.6,17.0,'מגידו, בפתח של ואדי עארה,<br>נחרבה שוב ושוב.'],[17.0,20.3,'ובכל פעם מישהו בנה אותה מחדש,<br><em>בדיוק באותו מקום</em>.'],[20.3,26.9,'כנענים, מצרים, רומאים, צלבנים, עות׳מאנים, בריטים.<br>השליטים התחלפו, <em>הקרקע לא</em>.']];
// the pass's five moments (3 s each on the page) are stretched from T.play to T.full; the map turns the whole time
const T={play:1.0,full:25.5,END:26.9,DUR:29.9};
const CSS=`${FF}
html,body{margin:0!important;overflow:hidden!important;background:#06090c!important}
#stage{height:${H}px!important;min-height:0!important}
.top,.hd,.nav,.ctl #play,.hint,.chips,#nxt{display:none!important}
.rr{position:absolute;z-index:50;font-family:"IBM Plex Sans Hebrew",Heebo;color:#f2f5f7;direction:rtl}
.hk{top:${FEED?20:84}px;right:26px;left:26px;font-weight:700;font-size:${FEED?25:31}px;line-height:1.2;text-wrap:balance;text-shadow:0 2px 14px #000,0 0 3px #000}
.hk em{font-style:normal;color:#ff6a4d}
.rend{left:0;right:0;top:0;height:${H}px;background:#06090c;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 34px;box-sizing:border-box}
.rend .t2{font-weight:700;font-size:${FEED?40:46}px;line-height:1.12}.rend .t2 em{font-style:normal;color:#ff6a4d}
.rend .u{font-family:Inter;font-weight:600;font-size:${FEED?24:27}px;color:#5fd3e6;margin-top:18px;direction:ltr;text-align:right}`;
(async()=>{const s=http.createServer((q,r)=>{fs.readFile(path.join(ROOT,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html')),(e,d)=>{if(e){r.writeHead(404);r.end()}else r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:540,height:H},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.route(/three\.min\.js/,r=>r.fulfill({body:fs.readFileSync(THREE),contentType:'application/javascript'}));
await p.route(/googletagmanager|fonts\.g|more\.js/,r=>r.abort());
await p.goto(`http://localhost:${s.address().port}/passes/?still`);await p.waitForSelector('html[data-ready]',{timeout:180000});
await p.addStyleTag({content:CSS});
await p.evaluate(({SC,T,PASS})=>{
 const st=document.getElementById('stage');
 st.insertAdjacentHTML('beforeend','<div class="rr hk" id="rhk"></div><div class="rr rend" id="rend"><div class="t2">שמונה מעברים,<br><em>סובבו את המפה</em></div><div class="u">yonatanback.com/passes</div></div>');
 window.dispatchEvent(new Event('resize'));
 const cl=x=>Math.max(0,Math.min(1,x)),HOOK='מגידו נחרבה שוב ושוב.<br>ובכל פעם מישהו בנה אותה מחדש, <em>בדיוק באותו מקום</em>';
 window.reel=t=>{const u=cl((t-T.play)/(T.full-T.play))*14.98;passesGo(PASS,u);
  let c=null;SC.forEach(s=>{if(t>=s[0]&&t<s[1])c=s});document.getElementById('rhk').innerHTML=SC.length?(c?c[2]:''):HOOK;
  document.getElementById('rend').style.opacity=cl((t-T.END)/0.5)}},{SC,T,PASS});
await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>reel(0));await p.waitForTimeout(500);
if(still){for(const t of still.split(',').map(Number)){await p.evaluate(x=>reel(x),t);await p.waitForTimeout(150);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
 for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
await b.close();s.close()})();
