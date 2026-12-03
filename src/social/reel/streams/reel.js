// Streams article reel: the page's own map, filmed frame by frame. Hebrew subtitles burnt in.
// It loads the built streams/index.html, so the streams, colours, labels and drops are the same as on the page.
// The page clock is replaced with a virtual one, so every frame is drawn at an exact time.
// usage: python3 src/streams/build.py site, then
//        NODE_PATH=$(npm root -g) node reel.js [45]            -> frames in f/ or f45/ (jpg), then the ffmpeg line in src/social/README.md
//        NODE_PATH=$(npm root -g) node reel.js [45] 2,8,16,24  -> preview stills p<t>.png
//        NODE_PATH=$(npm root -g) node reel.js cover           -> cover.jpg (9:16 still)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,700)}
const args=process.argv.slice(2),COVER=args.includes('cover'),FEED=args.includes('45'),H=FEED?1350:1920;
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// Lines: [start, end, subtitle]. The subtitle is what Yonatan says. {P} and {K} are filled from the page's own numbers.
// TIMING: taken from the pauses in Yonatan's recording of 3 Dec 2026 (voice/narration.m4a, 37.2 s, kept out of the repo).
// The video clock is the recording's clock. A new recording means new times here and in T.
// Line 7 was recorded short. Its wording here is a guess until Yonatan confirms it (see script.md).
const SC=[
 [0.75,6.95,'בסערה האחרונה, עם כל הגשם<br>והשיטפונות, שאלתי את עצמי:<br>לאן כל המים האלה הולכים?'],
 [7.1,11.7,'אז בניתי מפה של כל הנחלים בארץ.<br>כל נחל צבוע לפי הים שהוא מגיע אליו'],
 [12.0,15.3,'<em class="b">כחול</em> זורם לים התיכון.<br><em class="p">ורוד</em> זורם לים המלח'],
 [15.48,21.45,'הכי הפתיע אותי: <em class="p">{P} מהשטח</em><br>זורם פנימה, לים המלח,<br>ולא מגיע לים'],
 [21.7,24.2,'נצרת ועפולה רחוקות<br>{K} קילומטרים'],
 [24.3,26.42,'הגשם של נצרת<br>מגיע <em class="b">לים התיכון</em>'],
 [26.66,28.9,'הגשם של עפולה<br>מגיע <em class="p">לים המלח</em>'],
 [29.62,32.92,'רק שרוב הנחלים האלה<br>יבשים כמעט כל השנה'],
 [33.5,36.46,'חפשו את היישוב שלכם, ותראו<br>לאן הגשם שלכם הולך']];
if(FEED)SC.forEach(s=>{s[2]=s[2].replace(/<br>/g,' ')});   // the feed cut has a narrow text column: let the lines wrap on their own
// fill..fillEnd: the streams draw themselves under the first two lines (the page's 4.5 s opening, slowed to fit the narration)
const T={fill:0.3,fillEnd:11.4,names:4.6,pink:15.5,back:21.55,drop1:24.35,drop2:26.72,END:36.8,DUR:40.8};
// layout: 9:16 has the subtitles above a centred map; 4:5 has the map on the left and the subtitles beside it
const L=FEED?{mw:500,mx:30,my:70,capTop:150,capR:40,capL:570,capF:47,tagTop:88,bigTop:640,bigR:40,bigF:150,srcTop:1206,srcR:40,srcL:570}
            :{mw:600,mx:240,my:440,capTop:176,capR:60,capL:60,capF:58,tagTop:112,bigTop:846,bigR:742,bigF:118,srcTop:392,srcR:60,srcL:60};
const site=fs.readFileSync(path.join(D,'../../../../streams/index.html'),'utf8');
const html=site.replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'')
 // virtual clock, set before the page's own script runs
 .replace('<head>','<head><script>window.__t=1;window.requestAnimationFrame=function(){return 0};performance.now=function(){return window.__t};</script>')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:1080px;height:${H}px;overflow:hidden;background:#060a13!important}
.wrap{padding:0!important;max-width:none!important}
.art,.note,.proto,.side,.replay,.back{display:none!important}
.stage{display:block!important;padding:0!important;margin:0!important;border-radius:0!important;background:transparent!important}
#mapbox{position:absolute!important;left:${L.mx}px;top:${L.my}px;width:${L.mw}px!important;border-radius:0!important}
.r{position:absolute;font-family:Heebo;color:#e8edf6;direction:rtl}
.tag{top:${L.tagTop}px;right:${L.capR}px;font-weight:700;font-size:28px;color:#ff4fd2;letter-spacing:.03em}
.cap{top:${L.capTop}px;right:${L.capR}px;left:${L.capL}px;font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L.capF}px;line-height:1.2;color:#fff;opacity:0}
.cap em{font-style:normal}.cap em.p,.big b{color:#ff4fd2}.cap em.b{color:#35b6ff}
.big{top:${L.bigTop}px;right:${L.bigR}px;opacity:0;text-align:right}
.big b{display:block;font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L.bigF}px;line-height:1}
.big span{display:block;font-size:34px;line-height:1.25;color:#c9d1df;margin-top:10px}
.src{top:${L.srcTop}px;right:${L.srcR}px;left:${L.srcL}px;font-size:22px;line-height:1.4;color:#7f8aa0}
${FEED?'.cap{text-wrap:balance}':''}
.end{inset:0;background:#060a13;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 70px ${FEED?0:200}px}
.end .t2{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${FEED?104:112}px;line-height:1.08;color:#fff}
.end .s2{font-size:44px;color:#c9d1df;margin-top:36px;line-height:1.3}
.end .u{font-weight:700;font-size:52px;color:#ff4fd2;margin-top:56px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="r tag">סיפור בנתונים</div><div class="r cap" id="rcap"></div>
<div class="r big" id="rbig"><b id="rpct"></b><span>מהשטח זורם פנימה,<br>אל ים המלח</span></div>
<div class="r src">חישוב לפי מפת גבהים, לא מדידה של מים · נחלים: © OpenStreetMap</div>
<div class="r end" id="rend"><div class="t2">לאן הולך<br>הגשם שלכם?</div><div class="s2">געו במפה, או חפשו יישוב,<br>וראו לאן המים זורמים משם.</div><div class="u">yonatanback.com/streams</div></div>
<script>(function(){
var SC=${JSON.stringify(SC)},T=${JSON.stringify(T)},$=function(i){return document.getElementById(i)},ease=function(x){return Math.max(0,Math.min(1,x))};
var na=town('נצרת'),af=town('עפולה'),PCT=Math.round(D.stats.both[2]*100)+'%',KM=Math.round(kmBetween(na,af));
window.nums={pct:PCT,km:KM,nazareth:na.r,afula:af.r};
$('rpct').textContent=PCT;SC.forEach(function(s){s[2]=s[2].replace('{P}',PCT).replace('{K}',KM)});
var css0={},R=document.documentElement.style,st={fill:0,pink:0,back:0,d1:0,d2:0},BIG0=null,baked=null;
['--med','--red','--out'].forEach(function(k){css0[k]=R.getPropertyValue(k)});
function rings(){var g=topc.getContext('2d');g.setTransform(sc,0,0,sc,0,0);[na,af].forEach(function(t){var q=xy(t.lat,t.lon);g.strokeStyle='rgba(6,10,19,.9)';g.lineWidth=3;g.beginPath();g.arc(q[0],q[1],5,0,7);g.stroke();g.strokeStyle='#fff';g.lineWidth=1.4;g.beginPath();g.arc(q[0],q[1],5,0,7);g.stroke()})}
function redraw(){land();ptr=0;grow(order.length);drawTop();if(st.back)rings();if(baked)bake(baked)}
// a finished drop line, kept on the label layer so the next drop can start
function bake(tr){var g=topc.getContext('2d');g.setTransform(sc,0,0,sc,0,0);g.lineCap='round';g.lineJoin='round';g.beginPath();
 tr.pts.forEach(function(p,i){if(i)g.lineTo(p[0],p[1]);else g.moveTo(p[0],p[1])});
 g.strokeStyle='rgba(6,10,19,.9)';g.lineWidth=5;g.stroke();g.strokeStyle=col(tr.dest);g.globalAlpha=.45;g.lineWidth=4.4;g.stroke();g.globalAlpha=1;g.strokeStyle='#fff';g.lineWidth=1.7;g.stroke();
 var e=tr.pts[tr.pts.length-1],s=tr.pts[0];g.fillStyle='#fff';g.beginPath();g.arc(s[0],s[1],2.6,0,7);g.fill();g.fillStyle=col(tr.dest);g.globalAlpha=.4;g.beginPath();g.arc(e[0],e[1],8,0,7);g.fill();g.globalAlpha=1;g.fillStyle='#fff';g.beginPath();g.arc(e[0],e[1],3.4,0,7);g.fill()}
var NAMES=STREAMS.splice(0,STREAMS.length);size();land();ptr=0;rev0=0;drawTop();
// one frame of video at time t (seconds). Frames must be asked for in order.
window.reel=function(t){
 // virtual page time: slowed while the streams draw themselves, real speed after that
 var K=4.5/(T.fillEnd-T.fill);__t=1000+1000*(t<T.fill?0:t<T.fillEnd?(t-T.fill)*K:(T.fillEnd-T.fill)*K+(t-T.fillEnd));
 if(t>=T.fill&&!st.fill){st.fill=1;land();ptr=0;rev0=0}
 if(t>=T.names&&NAMES.length){NAMES.forEach(function(s){STREAMS.push(s)});NAMES=[];drawTop()}
 if(t>=T.pink&&!st.pink){st.pink=1;R.setProperty('--med','#1c3b57');R.setProperty('--red','#1d4a38');R.setProperty('--out','#2c313b');
  BIG0=BIG;var b={};for(var k in BIG)if(k.charAt(0)==='2')b[k]=BIG[k];BIG=b;redraw()}
 if(t>=T.back&&!st.back){st.back=1;for(var k in css0)R.setProperty(k,css0[k]);BIG=BIG0;
  LABELS.push(['נצרת',na.lat,na.lon],['עפולה',af.lat,af.lon]);redraw()}
 if(t>=T.drop1&&!st.d1){st.d1=1;drop(na.lat,na.lon,na.n);trail.dur=2150}
 if(t>=T.drop2&&!st.d2){st.d2=1;baked=trail;bake(baked);drop(af.lat,af.lon,af.n);trail.dur=3000}
 if(st.fill)frame(__t);
 var s=null;for(var i=0;i<SC.length;i++)if(t>=SC[i][0]&&t<SC[i][1])s=SC[i];
 if(s){$('rcap').innerHTML=s[2];$('rcap').style.opacity=ease((t-s[0])/0.3)*ease((s[1]-t)/0.25)}else $('rcap').style.opacity=0;
 $('rbig').style.opacity=ease((t-T.pink-0.5)/0.5)*ease((T.back-t)/0.4);
 $('rend').style.opacity=ease((t-T.END)/0.5);
};
window.cover=function(){NAMES.forEach(function(s){STREAMS.push(s)});NAMES=[];land();ptr=0;grow(order.length);drawTop();$('rcap').innerHTML='לאן הולך הגשם שלכם?';$('rcap').style.opacity=1};
})();</script></body>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:H}});
 p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 console.log('numbers from the page:',JSON.stringify(await p.evaluate(()=>nums)));
 if(COVER){await p.evaluate(()=>cover());await p.screenshot({path:path.join(D,'cover.jpg'),type:'jpeg',quality:92})}
 else if(still){const ts=still.split(',').map(Number);let i=0;for(const t of ts){for(;i<=Math.round(t*30);i++)await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close();console.log('done')})();
