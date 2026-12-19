// Forecast reel: the article's own playable map (AI model next to the physical model, 7 days ahead to 1), filmed frame by frame.
// It loads the built forecast/index.html, so every colour, circle and percent is the page's own.
// usage: NODE_PATH=$(npm root -g) node reel.js <path to forecast/index.html> [45]   -> frames in f/ or f45/
//        ... node reel.js <path> [45] 2,8,16                                       -> preview stills
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);for(const w of [700,800])FF+=ff('Rubik','rubik',sub,w)}
const args=process.argv.slice(2),FEED=args.includes('45'),H=FEED?675:960;
const src=args.find(a=>/\.html$/.test(a)),still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
const STORM='Byron';
// Lines: [start, end, subtitle]. Empty until Yonatan's voice memo is in.
// timed to Yonatan's voice memo (19 Dec): speech at 1.38-11.04, 11.59-15.98, 16.71-24.25 s
const SC=[[1.3,5.9,'הידעתם שכמעט כל תחזית מזג אוויר בעולם<br>נשענת על אותו <em>קומץ מודלים</em>?'],[5.9,11.3,'בדקתי ארבעה מהם מול הגשם שירד כאן בחורף שעבר.<br>אחד מהם הוא <em>AI</em>.'],[11.4,16.4,'זו הסערה ביירון,<br>מהתחזית של שבוע מראש ועד יום לפני'],[16.5,24.6,'והתחזית של ה-AI <em>משבוע מראש</em> הייתה טובה<br>מזו של המודל הפיזיקלי <em>מאתמול</em>']];
// the forecast runs from 7 days ahead (T.play) to 1 day ahead (T.full), holds, then the end card
const T={play:6.0,full:20.0,END:24.7,DUR:27.6};
const Z=FEED?0.655:0.86,TOP=FEED?76:172;
const html=fs.readFileSync(src,'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace(/<script src="\/more\.js"[^>]*><\/script>/,'')
 .replace('<head>','<head><script>window.IntersectionObserver=function(){this.observe=function(){};this.disconnect=function(){}};</script>')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:540px;height:${H}px;overflow:hidden;background:#0e1730!important}
body>*:not(.rr):not(#fm){display:none!important}
#fm{position:absolute;left:${Math.round((540-540*Z)/2/Z)}px;top:${Math.round(TOP/Z)}px;width:540px;margin:0!important;border-radius:0!important;zoom:${Z};box-sizing:border-box}
#b-st,#pl,#fm .key,#tm{display:none!important}
.rr{position:absolute;z-index:9;font-family:Heebo;color:#e9edf7;direction:rtl}
.cap{top:${FEED?16:84}px;right:26px;left:26px;font-family:Rubik;font-weight:800;font-size:${FEED?20:25}px;line-height:1.2;text-wrap:balance}
.cap em{font-style:normal;color:#ffd166}
.srcl{bottom:${FEED?5:16}px;right:26px;left:26px;font-size:11px;color:#8794b0}
.rend{left:0;right:0;top:0;height:${H}px;background:#0e1730;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 34px;box-sizing:border-box}
.rend .t2{font-family:Rubik;font-weight:800;font-size:${FEED?40:46}px;line-height:1.12}.rend .t2 em{font-style:normal;color:#ffd166}
.rend .u{font-weight:700;font-size:${FEED?24:27}px;color:#7fc8ff;margin-top:18px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="rr cap" id="rcap"></div>
<div class="rr srcl">הסערה ביירון, דצמבר 2025. תחזיות: Open-Meteo. גשם נמדד: השירות המטאורולוגי. חורף אחד, חמש סערות</div>
<div class="rr rend" id="rend"><div class="t2">מי ידע<br><em>שיירד גשם?</em></div><div class="u">yonatanback.com/forecast</div></div>
<script>(function(){
var SC=${JSON.stringify(SC)},T=${JSON.stringify(T)},cl=function(x){return Math.max(0,Math.min(1,x))};
document.body.appendChild(document.getElementById('fm'));
setStorm('${STORM}');
var HOOK='הסערה ביירון, דצמבר 2025.<br>מי ידע עליה <em>שבוע מראש</em>?';
window.reel=function(t){stop();pos=cl((t-T.play)/(T.full-T.play))*6;showFrame();
  var c=null;SC.forEach(function(s){if(t>=s[0]&&t<s[1])c=s});document.getElementById('rcap').innerHTML=SC.length?(c?c[2]:''):HOOK;
  document.getElementById('rend').style.opacity=cl((t-T.END)/0.5)};})();</script></body>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:H},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.setContent(html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>reel(0));await p.waitForTimeout(500);
 if(still){for(const t of still.split(',').map(Number)){await p.evaluate(x=>reel(x),t);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close()})();
