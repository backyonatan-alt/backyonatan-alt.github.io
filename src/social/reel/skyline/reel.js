// Towers reel: the article's own 3D model (skyline/index.html), filmed frame by frame, Hebrew subtitles burnt in.
// requestAnimationFrame is replaced, so each video frame runs exactly one frame of the page; the camera and the year are driven from here.
// usage: NODE_PATH=$(npm root -g) node reel.js <skyline/index.html> <local three.min.js r128> [45] [stills 2,8,16]
// then: ffmpeg -framerate 30 -i f/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart skyline-reel-silent-9x16.mp4
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,700])FF+=ff('Heebo','heebo',sub,w);for(const w of [300,700])FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,w)}
const args=process.argv.slice(2),SRC=args.find(a=>/\.html$/.test(a)),THREE=args.find(a=>/three\.min\.js$/.test(a)),FEED=args.includes('45'),H=FEED?675:960;
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// [start, end, subtitle]. Timed to Yonatan's voice memo (10 Dec, 22.6 s) by its pauses.
const SC=[
 [0.6,4.2,'נסעתי השבוע באיילון,<br>ופתאום ראיתי את כל המגדלים'],
 [4.4,6.7,'מתי תל אביב התחילה<br>להיראות כמו <em>מנהטן</em>?'],
 [7.0,11.5,'אז בדקתי. ספרתי כל מגדל<br>מעל 120 מטר בתל אביב והסביבה'],
 [11.9,14.4,'ב-1999 היו <em>ארבעה</em>'],
 [14.7,15.9,'היום יש <em>מאה</em>'],
 [16.1,19.9,'34 שנה כמעט כלום,<br>ואז פיצוץ'],
 [20.2,22.9,'ומה המגדל שאתם רואים מהחלון?']];
if(FEED)SC.forEach(s=>{s[2]=s[2].replace(/<br>/g,' ')});
// Yonatan (10 Dec): more towers rising, less empty map. 2026 opens, rewinds to 1965 on the question, rises to 1999, then the boom runs to "פיצוץ".
const T={back:4.4,y65:7.0,y99:11.9,now:13.6,y26:19.6,END:23.4,DUR:27.0};
const L=FEED?{capTop:24,capF:25,top:112,h:563}:{capTop:84,capF:30,top:228,h:732};
const html=fs.readFileSync(SRC,'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace(/<script src="\/more\.js"[^>]*><\/script>/,'')
 .replace('<head>','<head><script>window.__raf=[];window.requestAnimationFrame=function(f){window.__raf.push(f);return 1};</script>')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:540px;height:${H}px;overflow:hidden;background:#eef1f4!important}
body *{visibility:hidden}#C,#C *,.rr,.rr *{visibility:visible}
#C{position:fixed!important;inset:0;margin:0!important;z-index:40;background:#eef1f4}
#C .stage{position:absolute!important;left:0;top:${L.top}px;width:540px;height:${L.h}px!important;aspect-ratio:auto!important}
#C .ctrl,#C .views,#C .key,#C .src,#C .zoom,#C .drag,#C .tip,#C .news{display:none!important}
#C .hud{top:14px!important}#C .yr{font-size:58px!important}#C .cnt{font-size:16px!important}#C .cnt b{font-size:30px!important;color:#e8590c}
.rr{position:absolute;font-family:Heebo;color:#16202a;direction:rtl;z-index:60}
.cap{top:${L.capTop}px;right:28px;left:28px;font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L.capF}px;line-height:1.22;opacity:0}
${FEED?'.cap{text-wrap:balance}':''}
.cap em{font-style:normal;color:#e8590c}
.srcl{bottom:${FEED?8:14}px;right:28px;left:28px;font-size:11.5px;color:#5c6670}
.end{left:0;right:0;top:0;height:${L.top-6}px;background:#eef1f4;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 28px}
.end .t2{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${FEED?32:40}px;line-height:1.12}
.end .t2 em{font-style:normal;color:#e8590c}
.end .u{font-weight:700;font-size:${FEED?22:27}px;color:#e8590c;margin-top:${FEED?6:14}px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="rr cap" id="rcap"></div>
<div class="rr srcl">מגדלים מעל 120 מטר · מפה: © OpenStreetMap · המודל להמחשה</div>
<div class="rr end" id="rend"><div class="t2">סובבו את העיר,<br><em>שנה אחרי שנה</em></div><div class="u">yonatanback.com/skyline</div></div></body>`);
const REEL=`(function(){var SC=${JSON.stringify(SC)},T=${JSON.stringify(T)},$=function(i){return document.getElementById(i)},ease=function(x){return Math.max(0,Math.min(1,x))},
 sm=function(x){x=ease(x);return x*x*(3-2*x)},lerp=function(a,b,k){return a.map(function(v,i){return v+(b[i]-v)*k})},
 rg=document.querySelector('#C input[type=range]'),Y0=-1;
 function year(y){y=Math.round(y);if(y!==Y0){Y0=y;rg.value=y;rg.oninput()}}
 var A=[-1.35,.2,44,950,775],B=[-0.2,.3,62,905,720],C=[0.35,.34,74,890,735],Dv=[1.1,.3,60,910,720];
 window.reel=function(t){
  if(t<T.back)year(2026);else if(t<T.y65)year(2026-(2026-1965)*sm((t-T.back)/(T.y65-0.2-T.back)));else if(t<T.y99)year(1965+(1999-1965)*ease((t-T.y65)/(T.y99-T.y65)));else if(t<T.now)year(1999);else year(1999+(2026-1999)*sm((t-T.now)/(T.y26-T.now)));
  var v;if(t<4.2)v=lerp(A,[-1.1,.22,46,950,775],t/4.2);else if(t<7.8)v=lerp([-1.1,.22,46,950,775],B,sm((t-4.2)/3.4));else if(t<T.now)v=lerp(B,C,(t-7.8)/(T.now-7.8));else v=lerp(C,Dv,ease((t-T.now)/(T.DUR-T.now)));
  window.__fly(v);
  for(var k=0;k<2;k++){var q=__raf;__raf=[];q.forEach(function(f){f(performance.now())})}
  var s=null;for(var i=0;i<SC.length;i++)if(t>=SC[i][0]&&t<SC[i][1])s=SC[i];
  if(s){$('rcap').innerHTML=s[2];$('rcap').style.opacity=ease((t-s[0])/0.3)*ease((s[1]-t)/0.25)}else $('rcap').style.opacity=0;
  $('rend').style.opacity=ease((t-T.END)/0.5);
  return document.querySelector('#C .yr').textContent+' '+document.querySelector('#C .cnt b').textContent};})()`;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:540,height:H},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.route('**/three.min.js',r=>r.fulfill({body:fs.readFileSync(THREE),contentType:'application/javascript'}));
 const tmp=path.join(path.dirname(SRC),'_reel'+(FEED?'45':'')+'.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);fs.unlinkSync(tmp);
 await p.evaluate(()=>window.dispatchEvent(new Event('resize')));await p.evaluate(REEL);
 for(const y of [1965,1999,2026]){console.log('count',y,await p.evaluate(y=>{const r=document.querySelector('#C input[type=range]');r.value=y;r.oninput();return document.querySelector('#C .cnt b').textContent},y))}
 if(still){for(const t of still.split(',').map(Number)){let i=0;for(;i<=Math.round(t*30);i++)await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close();console.log('done')})();
