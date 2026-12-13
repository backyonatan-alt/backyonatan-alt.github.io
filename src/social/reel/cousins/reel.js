// Cousins reel: the Hebrew page's own animated map and timeline, filmed frame by frame.
// It loads the built cousins/he/index.html, so every dot, number and arc is the page's own.
// usage: NODE_PATH=$(npm root -g) node reel.js <path to cousins/he/index.html> [45]   -> frames in f/ or f45/
//        ... node reel.js <path> [45] 2,8,16                                         -> preview stills
// then: ffmpeg -framerate 30 -i f/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart cousins-reel-silent-9x16.mp4
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const w of [400,500,600,700])for(const s of ['hebrew','latin'])FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',s,w);
for(const w of [400,500,600])FF+=ff('IBM Plex Sans','ibm-plex-sans','latin',w);
for(const w of [400,600])FF+=ff('IBM Plex Mono','ibm-plex-mono','latin',w);
for(const w of [600,800,900])FF+=ff('Sofia Sans Extra Condensed','sofia-sans-extra-condensed','latin',w);
const args=process.argv.slice(2),FEED=args.includes('45'),H=FEED?675:960;      // CSS px, filmed at 2x: 1080x1350 or 1080x1920
const src=args.find(a=>/\.html$/.test(a))||path.join(D,'../../../../cousins/he/index.html');
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// Lines: [start, end, subtitle]. TIMING: from the pauses in Yonatan's recording of 13 Dec 2026 (27.9 s, kept out of the repo). The line-to-pause mapping is a guess from the script he read: there is no Hebrew transcription tool.
const SC=[
 [0.0,2.7,'קחו שני אשכנזים, מכל מקום בעולם'],
 [2.9,6.0,'ה-DNA שלהם יגיד שהם בערך<br><em>בני דודים מדרגה רביעית</em>'],
 [6.4,7.3,'איך זה קרה?'],
 [7.5,10.4,'שמתי <em>3,000 שנה</em> של העם היהודי<br>על מפה אחת'],
 [10.8,14.6,'בימי הביניים האשכנזים עברו<br>דרך <em>צוואר בקבוק</em>'],
 [15.0,18.0,'כל מי שחי היום יצא<br>מקבוצת מייסדים <em>קטנה מאוד</em>'],
 [18.3,21.7,'מהקבוצה הזאת צמחו <em>מיליונים</em><br>במזרח אירופה'],
 [22.2,24.7,'ואז השואה.<br>ואחריה הקמת מדינת ישראל'],
 [25.1,27.0,'ואיפה המשפחה שלכם על המפה?']];
if(FEED)SC.forEach(s=>{s[2]=s[2].replace(/<br>/g,' ')});
// the year follows the voice: [time, year] keys, straight lines between them on the page's own stretched time axis
const KEY=[[0,-1000],[6.4,135],[10.8,1000],[14.6,1350],[18.3,1800],[21.7,1900],[22.2,1939],[23.4,1945],[24.7,1950],[26.7,2025]];
const T={END:27.5,DUR:30.6};
const L=FEED?{top:96,mapH:470,tlH:64}:{top:206,mapH:604,tlH:78};
const html=fs.readFileSync(src,'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace(/<script src="\/more\.js"[^>]*><\/script>/,'')
 .replace('const S={p:0,','const S=window.S_={p:0,').replace('function chapterAt(p){','window.p2y_=function(p){return p2y(p)};function chapterAt(p){')
 .replace('<head>','<head><script>window.__raf=[];window.requestAnimationFrame=function(f){window.__raf.push(f);return 1};window.IntersectionObserver=function(){this.observe=function(){};this.disconnect=function(){}};</script>')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:540px;height:${H}px;overflow:hidden;background:#0b1226!important}
body>*:not(.rr):not(#mapbox):not(#tlwrap){display:none!important}
#mapbox{position:absolute!important;left:12px;top:${L.top}px;width:516px!important;height:${L.mapH}px!important;min-height:0!important}
#tlwrap{position:absolute!important;left:12px;top:${L.top+L.mapH+8}px;width:516px!important;height:${L.tlH}px!important}
#zin,#zout,#zworld,#lost,#lostbtn,#tip{display:none!important}
#yr,.yr{color:#e9edf7!important}
.rr{position:absolute;z-index:5;font-family:"IBM Plex Sans Hebrew";color:#eef2fa;direction:rtl}
.hd{top:${FEED?18:96}px;right:28px;left:28px}
.hd .t1{font-weight:700;font-size:${FEED?34:46}px;line-height:1.05}
.hd .t1 em{font-style:normal;color:#e8b93e}
.hd .t2{font-size:${FEED?15:18}px;color:#aab6d0;margin-top:${FEED?4:8}px}
.cap{top:${FEED?18:92}px;right:28px;left:28px;font-weight:700;font-size:${FEED?23:27}px;line-height:1.25;opacity:0;text-wrap:balance}
.cap em{font-style:normal;color:#e8b93e}
.totb{left:24px;top:${L.top+12}px;direction:rtl;text-align:left;text-shadow:0 1px 6px #0b1226}
.totb .a{font-family:"IBM Plex Mono";font-size:11px;color:#aab6d0}
.totb .b{font-family:"Sofia Sans Extra Condensed","IBM Plex Sans Hebrew";font-weight:800;font-size:34px;line-height:1}
.srcl{bottom:${FEED?6:22}px;right:28px;left:28px;font-size:11px;color:#8794b0}
.end{left:0;right:0;top:0;bottom:0;background:#0b1226;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 36px}
.end .t2{font-weight:700;font-size:${FEED?44:52}px;line-height:1.1}
.end .t2 em{font-style:normal;color:#e8b93e}
.end .u{font-weight:600;font-size:${FEED?24:28}px;color:#e8b93e;margin-top:18px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="rr hd" id="rhd"><div class="t1">עם של <em>בני דודים</em></div><div class="t2">3,000 שנה · 36 אזורים · 29 קהילות</div></div>
<div class="rr cap" id="rcap"></div>
<div class="rr totb"><div class="a" id="rta"></div><div class="b" id="rtb"></div></div>
<div class="rr srcl">לפני 1800 הנתונים לפי אזור הם שחזור. מ-1880 הסך העולמי לפי דלה-פרגולה</div>
<div class="rr end" id="rend"><div class="t2">המפה המלאה,<br><em>3,000 שנה</em></div><div class="u">yonatanback.com/cousins/he</div></div>
<script>(function(){
var SC=${JSON.stringify(SC)},KEY=${JSON.stringify(KEY)},T=${JSON.stringify(T)},$=function(i){return document.getElementById(i)},cl=function(x){return Math.max(0,Math.min(1,x))};
document.body.appendChild($('mapbox'));document.body.appendChild($('tlwrap'));
window.dispatchEvent(new Event('resize'));
function y2p(y){var a=0,b=1;for(var i=0;i<40;i++){var m=(a+b)/2;if(p2y_(m)<y)a=m;else b=m}return (a+b)/2}
var KP=KEY.map(function(k){return [k[0],y2p(k[1])]});
window.reel=function(t){
  S_.playing=false;S_.auto=true;
  var u=KP[KP.length-1][1];for(var i=1;i<KP.length;i++)if(t<KP[i][0]){u=KP[i-1][1]+(KP[i][1]-KP[i-1][1])*cl((t-KP[i-1][0])/(KP[i][0]-KP[i-1][0]));break}S_.p=u;
  for(var k=0;k<2;k++){var q=__raf;__raf=[];q.forEach(function(f){f(t*1000+k*8)})}
  $('rta').textContent=$('totlab').textContent;$('rtb').textContent=$('tot').textContent;
  var c=null;SC.forEach(function(s){if(t>=s[0]&&t<s[1])c=s});
  $('rcap').innerHTML=c?c[2]:'';$('rcap').style.opacity=c?1:0;$('rhd').style.opacity=SC.length?0:1;
  $('rend').style.opacity=cl((t-T.END)/0.5);
};})();</script></body>`);
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:540,height:H},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.setContent(html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
 if(still){for(const t of still.split(',').map(Number)){for(let i=0;i<=Math.round(t*30);i+=1)await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close()})();
