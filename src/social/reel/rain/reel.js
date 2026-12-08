// Rain reel: the article's own playable week, streak chart and race chart, filmed frame by frame, Hebrew subtitles burnt in.
// It loads the built rain/index.html, so every cell, count and line is the page's own.
// usage: NODE_PATH=$(npm root -g) node reel.js <path to rain/index.html> [45]      -> frames in f/ or f45/
//        ... node reel.js <path> [45] 2,8,16                                       -> preview stills
// then: ffmpeg -framerate 30 -i f/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart rain-reel-silent-9x16.mp4
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);for(const w of [700,800])FF+=ff('Rubik','rubik',sub,w)}
const args=process.argv.slice(2),FEED=args.includes('45'),H=FEED?675:960;      // CSS px, filmed at 2x: 1080x1350 or 1080x1920
const src=args.find(a=>/\.html$/.test(a))||path.join(D,'../../../../rain/index.html');
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// Lines: [start, end, subtitle]. TIMING: from the pauses in Yonatan's recording of 8 Dec 2026 (35.6 s, first 1.7 s of silence cut, kept out of the repo). The line-to-pause mapping is a guess until he confirms it: there is no Hebrew transcription tool.
const SC=[
 [0.5,3.45,'בשבוע שעבר הרגשתי<br>שהגשם פשוט לא מפסיק'],
 [3.8,9.8,'אז בדקתי. ספרתי כמה שעות ירד גשם<br>בתל אביב, שעה אחרי שעה, מאז 1973'],
 [10.5,14.7,'ב-3 בדצמבר ירד גשם<br>ב-<em>20 מתוך 24</em> שעות'],
 [15.1,18.85,'וחמישה ימים ברצף ירד גשם<br><em>עשר שעות ויותר</em> ביום'],
 [19.3,24.5,'ב-53 שנה זה לא קרה אף פעם.<br>השיא היה ארבעה ימים'],
 [24.75,31.2,'ביחד זה <em>79 שעות גשם</em> בחמישה ימים.<br>תיקו עם הסערה הגדולה של דצמבר 2013'],
 [31.7,33.5,'ומתי אתם זוכרים גשם כזה?']];
if(FEED)SC.forEach(s=>{s[2]=s[2].replace(/<br>/g,' ')});
// play: the week fills from T.play; it reaches the end of 3 Dec at T.d3, waits, and runs on from T.go to the last hour at T.full
const T={play:3.8,d3:10.5,go:15.1,full:18.6,streak:19.2,race:24.6,END:34.0,DUR:37.6};
const L=FEED?{capTop:24,capF:24,top:128}:{capTop:92,capF:28,top:214};
const html=fs.readFileSync(src,'utf8').replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'').replace(/<script src="\/more\.js"[^>]*><\/script>/,'')
 .replace('<head>','<head><script>window.IntersectionObserver=function(){this.observe=function(){};this.disconnect=function(){}};</script>')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:540px;height:${H}px;overflow:hidden;background:#f4f6f8!important}
.wrap{max-width:none!important;margin:0!important;padding:0 10px!important}
.back,.lang,.proto,header,.brief,.method,footer,.wrap>p,.wrap>h2,.ctl,#sl,.upd,#f-play>.key,#more-stories,.ms-bar{display:none!important}
.rr{position:absolute;font-family:Heebo;color:#16202c;direction:rtl}
.cap{top:${L.capTop}px;right:28px;left:28px;font-family:Rubik;font-weight:800;font-size:${L.capF}px;line-height:1.22;opacity:0}
${FEED?'.cap{text-wrap:balance}':''}
.cap em{font-style:normal;color:#1f6fd1}
.pan{position:absolute;left:10px;width:520px;margin:0!important;transition:none}
#pA{top:${L.top}px}
#pB,#pC{top:${FEED?L.top+26:L.top+376}px}
.pan .ftitle{font-size:19px}
.tiles b{font-size:44px!important}.tiles span{font-size:15px!important}
svg text{font-size:13px!important}
.srcl{bottom:${FEED?8:14}px;right:28px;left:28px;font-size:11.5px;color:#677283}
.end{left:0;right:0;top:0;height:${L.top-8}px;background:#f4f6f8;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 28px}
.end .t2{font-family:Rubik;font-weight:800;font-size:${FEED?34:44}px;line-height:1.1}
.end .t2 em{font-style:normal;color:#1f6fd1}
.end .u{font-weight:700;font-size:${FEED?23:28}px;color:#1f6fd1;margin-top:${FEED?8:16}px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="rr cap" id="rcap"></div>
<div class="rr srcl">שעות גשם: דיווחי מזג האוויר של נמל התעופה בן גוריון, 1973 עד 2026</div>
<div class="rr end" id="rend"><div class="t2">נגנו את השבוע,<br><em>שעה אחרי שעה</em></div><div class="u">yonatanback.com/rain</div></div>
<script>(function(){
var SC=${JSON.stringify(SC)},T=${JSON.stringify(T)},FEED=${FEED},$=function(i){return document.getElementById(i)},ease=function(x){return Math.max(0,Math.min(1,x))};
var fp=$('f-play'),st=$('c-streak').parentNode,rc=$('c-race');
var pA=document.createElement('div'),pB=document.createElement('div'),pC=document.createElement('div');
pA.id='pA';pB.id='pB';pC.id='pC';[pA,pB,pC].forEach(function(p){p.className='pan';document.body.appendChild(p)});
pA.appendChild(fp.querySelector('.tiles'));pA.appendChild($('c-week'));
var rt=rc.previousElementSibling.previousElementSibling,rk=rc.previousElementSibling;rt.style.marginTop='0';
pC.appendChild(rt);pC.appendChild(rk);pC.appendChild(rc);
pB.appendChild(st.querySelector('.ftitle'));pB.appendChild(st.querySelector('.key'));pB.appendChild($('c-streak'));document.querySelector('.wrap').style.display='none';
var sl=$('sl'),last=+sl.max,W=${'D'}.week,d3=(W.findIndex(function(r){return r[0]==='2026-12-03'})+1)*24-1,d2=d3-48;
function show(i){sl.value=Math.round(i);sl.oninput()}
window.nums={last:last,d3:d3,h:null,s:null};
window.reel=function(t){
 var i=last;
 if(t>=T.play&&t<T.d3)i=d2+(d3-d2)*(t-T.play)/(T.d3-T.play);
 else if(t>=T.d3&&t<T.go)i=d3;
 else if(t>=T.go&&t<T.full)i=d3+(last-d3)*(t-T.go)/(T.full-T.go);
 show(Math.max(0,i));
 var b=ease((t-T.streak)/0.4)*ease((T.race-t)/0.3),c=1-b;
 if(FEED){var cc=ease((t-T.race)/0.4);pA.style.opacity=(1-b)*(1-cc)+0;pB.style.opacity=b;pC.style.opacity=cc;if(t>=T.race){pA.style.opacity=0}}
 else{pB.style.opacity=b;pC.style.opacity=c}
 var s=null;for(var k=0;k<SC.length;k++)if(t>=SC[k][0]&&t<SC[k][1])s=SC[k];
 if(s){$('rcap').innerHTML=s[2];$('rcap').style.opacity=ease((t-s[0])/0.3)*ease((s[1]-t)/0.25)}else $('rcap').style.opacity=0;
 $('rend').style.opacity=ease((t-T.END)/0.5);
 nums.h=$('n-h').textContent;nums.s=$('n-s').textContent;
};})();</script></body>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:H},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 await p.evaluate(()=>reel(0));console.log('numbers from the page:',JSON.stringify(await p.evaluate(()=>nums)));
 if(still){for(const t of still.split(',').map(Number)){await p.evaluate(x=>reel(x),t);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close();console.log('done')})();
