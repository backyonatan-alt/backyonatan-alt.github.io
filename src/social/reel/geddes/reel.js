// Geddes reel: the article's own live map, filmed frame by frame, Hebrew subtitles burnt in.
// It loads the built geddes/index.html, so blocks, gardens, houses and numbers are the page's own.
// The page clock and requestAnimationFrame are replaced with a virtual clock, so every frame is exact.
// usage: NODE_PATH=$(npm root -g) FONTS=<node_modules>/@fontsource/ node reel.js [45]        -> frames in f/ or f45/
//        ... node reel.js [45] 2,8,16                                                      -> preview stills
// then: ffmpeg -framerate 30 -i f/%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart geddes-reel-silent-9x16.mp4
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('IBM Plex Sans Hebrew','ibm-plex-sans-hebrew',sub,700)}
const args=process.argv.slice(2),FEED=args.includes('45'),H=FEED?1350:1920;
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// Lines: [start, end, subtitle]. TIMING: from the pauses in Yonatan's recording of 6 Dec 2026 (45.3 s, kept out of the repo). The line-to-pause mapping is a guess until he confirms it: there is no Hebrew transcription tool. {G} {N} {P} {K} come from the page.
const SC=[
 [0.9,4.7,'כשנהייתי אבא התחלתי לחפש גינה<br>קרובה ללכת אליה עם הילדה'],
 [5.1,13.35,'וגיליתי שב-1925 פטריק גדס תכנן<br>את תל אביב ככה שבלב כל בלוק<br>תהיה <em class="g">גינה קטנה לשכנים</em>'],
 [13.5,20.2,'את המסחר הוא שם ברחובות האורך,<br>כמו <em>דיזנגוף ואבן גבירול</em>. רחובות הרוחב,<br>כמו <em class="e">גורדון וארלוזורוב</em>, מובילים לים'],
 [20.8,25.5,'בדקתי מה נשאר מזה היום:<br>רק ב-{G} מתוך {N} בלוקים יש גינה'],
 [25.9,34.0,'ודירה עד 50 מטר מגינה נמכרת<br>ב-<em>{P}%</em> יותר מדירה דומה.<br>בערך {K} אלף שקל'],
 [34.25,36.5,'50 מטר אחרי, הפער נעלם'],
 [36.95,41.2,'הבלוק הכי קלאסי: <em class="g">גינת רות</em>.<br>גינה בלב הבלוק'],
 [41.8,44.6,'ולכם, יש גינה בלב הבלוק?<br>איך קוראים לה?']];
if(FEED)SC.forEach(s=>{s[2]=s[2].replace(/<br>/g,' ')});
const T={plan:4.9,ns:13.5,ew:17.3,blocks:20.7,big1:20.9,dist:25.9,big2:26.4,past:34.2,rut:36.9,back:41.7,END:45.0,DUR:48.8};
const L=FEED?{capTop:70,capF:46,mapTop:330,mapH:1020,tagTop:30}:{capTop:150,capF:56,mapTop:560,mapH:930,tagTop:90};
const site=fs.readFileSync(path.join(D,'../../../../geddes/index.html'),'utf8');
const html=site.replace(/<link[^>]*fonts\.g[^>]*>/g,'').replace(/<script async src="https:\/\/www\.googletagmanager[^>]*><\/script>/,'')
 .replace('<head>','<head><script>window.__t=1000;window.__raf=[];window.requestAnimationFrame=function(f){window.__raf.push(f);return window.__raf.length};window.cancelAnimationFrame=function(){window.__raf=[]};performance.now=function(){return window.__t};</script>')
 .replace("(b.kind=='n'?a*.55:a)","(b.kind=='n'?a*.95:a)")   // blocks with no public plot: stronger tint than on the page, so video compression does not turn them grey
 .replace('window.geddesMap={','window.geddesMap={ramp:function(r){BCOL=r;draw()},S:S,')
 .replace('</head>',`<style>${FF}
html,body{margin:0!important;padding:0!important;width:1080px;height:${H}px;overflow:hidden;background:#fff!important}
.wrap>*:not(#stage){display:none!important}.wrap{padding:0!important;max-width:none!important;margin:0!important}
#stage{position:absolute!important;left:0;top:${L.mapTop}px;width:1080px;height:${L.mapH}px!important;border-radius:0!important}
#stage .zb,#hint,#card{display:none!important}
.r{position:absolute;font-family:Heebo;color:#1c1f24;direction:rtl}
.tag{top:${L.tagTop}px;right:60px;font-weight:700;font-size:28px;color:#d9652a}
.cap{top:${L.capTop}px;right:60px;left:60px;font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${L.capF}px;line-height:1.22;opacity:0}
${FEED?'.cap{text-wrap:balance;top:80px}':''}
.cap em{font-style:normal;color:#d9652a}.cap em.e{color:#55627a}.cap em.g{color:#2e9e47}
#rov{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}
.big{right:50px;top:${L.mapTop+40}px;background:rgba(255,255,255,.94);border-radius:18px;padding:22px 30px;box-shadow:0 6px 24px rgba(0,0,0,.14);opacity:0;text-align:right}
.big b{display:block;font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:110px;line-height:1;color:#d9652a}
.big span{display:block;font-size:32px;line-height:1.25;color:#3f4753;margin-top:8px}
.src{top:${L.mapTop+L.mapH+14}px;right:60px;left:60px;font-size:22px;color:#8b919d}
.end{left:0;right:0;top:0;height:${L.mapTop}px;background:#fff;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 60px}
.end .t2{font-family:"IBM Plex Sans Hebrew";font-weight:700;font-size:${FEED?66:88}px;line-height:1.1}
.end .t2 em{font-style:normal;color:#2e9e47}
.end .u{font-weight:700;font-size:${FEED?44:54}px;color:#d9652a;margin-top:${FEED?18:34}px;direction:ltr;text-align:right}
</style></head>`)
 .replace('</body>',`<div class="r cap" id="rcap"></div>
<div class="r big" id="rb1"><b id="rb1n"></b><span>בלוקים עם גינת גדס</span></div>
<div class="r big" id="rb2"><b id="rb2n"></b><span>יותר למטר, לדירה דומה<br>עד 50 מטר מהגינה</span></div>
<div class="r big" id="rb3"><b>0</b><span>פער מעבר ל-50 מטר</span></div>
${FEED?'':'<div class="r src">מפה: © OpenStreetMap · מחירים: עסקאות נדל״ן 2003-2024</div>'}
<div class="r end" id="rend"><div class="t2">מצאו את <em>הגינה</em><br>של הבלוק שלכם</div><div class="u">yonatanback.com/geddes</div></div>
<script>(function(){
var G=window.geddesMap,SC=${JSON.stringify(SC)},T=${JSON.stringify(T)},$=function(i){return document.getElementById(i)},ease=function(x){return Math.max(0,Math.min(1,x))};
var P=D.prices,b50=P.bands[0].pct,K=$('p_nis').textContent;
window.nums={g:G.S.g,n:G.S.n,p:b50,k:K};
$('rb1n').innerHTML=G.S.g+' <small style="font-size:52px;color:#3f4753">מתוך '+G.S.n+'</small>';$('rb2n').textContent=b50+'%';
SC.forEach(function(s){s[2]=s[2].replace('{G}',G.S.g).replace('{N}',G.S.n).replace('{P}',b50).replace('{K}',K)});
var RAMP=['#b8501f','#dd7a42','#f0aa7f','#f3d6c2','#dcdde3'],ONLY50=['#b8501f','#dcdde3','#dcdde3','#dcdde3','#dcdde3'];
var rut=G.D.blocks.filter(function(b){return b.c=='I 4'})[0],plan=G.fit(bbAll(),.04),st={};
function bbAll(){var a=[1e9,1e9,-1e9,-1e9];G.D.blocks.forEach(function(b){if(b.kind=='x')return;a[0]=Math.min(a[0],b.bb[0]);a[1]=Math.min(a[1],b.bb[1]);a[2]=Math.max(a[2],b.bb[2]);a[3]=Math.max(a[3],b.bb[3])});return a}
// opening: close on the Rut block area with houses visible, then pull back to the whole plan
var ov=document.createElement('canvas');ov.id='rov';ov.width=1080*2;ov.height=${L.mapH}*2;document.getElementById('stage').appendChild(ov);var oc=ov.getContext('2d');
var NSN={'הירקון':1,'בן יהודה':1,'דיזנגוף':1,'אבן גבירול':1},EWN={'פרישמן':1,'גורדון':1,'ארלוזורוב':1};
function streets(){oc.setTransform(1,0,0,1,0,0);oc.clearRect(0,0,ov.width,ov.height);if(!st.ns)return;var W=1080,H=${L.mapH},c=G.cam,X=function(x){return W/2+(x-c.x)*c.s},Y=function(y){return H/2-(y-c.y)*c.s};
 oc.setTransform(2,0,0,2,0,0);oc.lineCap='round';oc.lineJoin='round';
 function route(L,col,wd,names){L.forEach(function(q){[['#fff',wd+4],[col,wd]].forEach(function(k){oc.strokeStyle=k[0];oc.lineWidth=k[1];oc.beginPath();q[1].forEach(function(r){for(var i=0;i<r.length;i+=2){var x=X(r[i]),y=Y(r[i+1]);if(i)oc.lineTo(x,y);else oc.moveTo(x,y)}});oc.stroke()})})}
 function tag(L,names,col,pick){L.forEach(function(q){var e=pick(q);if(!e)return;var x=X(e[0]),y=Y(e[1]);var big=!!names[q[0]];oc.font=(big?'700 26px':'500 21px')+' Heebo';var w=oc.measureText(q[0]).width+(big?24:18);x=Math.max(w/2+6,Math.min(W-w/2-6,x));oc.fillStyle='#fff';oc.shadowColor='rgba(0,0,0,.2)';oc.shadowBlur=8;oc.beginPath();oc.roundRect(x-w/2,y-(big?20:16),w,big?40:32,10);oc.fill();oc.shadowBlur=0;oc.fillStyle=col;oc.textAlign='center';oc.textBaseline='middle';oc.fillText(q[0],x,y+1)})}
 var dim=st.ew?0.35:1;oc.globalAlpha=dim;route(G.D.grid.ns,'#d9652a',7,NSN);oc.globalAlpha=1;
 if(st.ew)route(G.D.grid.ew,'#55627a',6,EWN);
 function mid(q){var pts=[];q[1].forEach(function(r){for(var i=0;i<r.length;i+=2)pts.push([r[i],r[i+1]])});pts.sort(function(a,b){return a[1]-b[1]});return pts[Math.floor(pts.length*({'הירקון':.8,'בן יהודה':.6,'דיזנגוף':.35,'אבן גבירול':.5}[q[0]]||.5))]}
 function west(q){var b=null;q[1].forEach(function(r){for(var i=0;i<r.length;i+=2)if(!b||r[i]<b[0])b=[r[i],r[i+1]]});return b}
 if(!st.ew)tag(G.D.grid.ns,NSN,'#b04c18',mid);else tag(G.D.grid.ew,EWN,'#3d4759',west)}
function pulse(t){if(t>=T.plan+1)return;var W=1080,H=${L.mapH},c=G.cam,X=function(x){return W/2+(x-c.x)*c.s},Y=function(y){return H/2-(y-c.y)*c.s};oc.setTransform(2,0,0,2,0,0);
 var k=(t%1.6)/1.6,fade=Math.max(0,Math.min(1,(T.plan+1-t)/1));
 G.D.gardens.forEach(function(g){var x=X(g.c[0]),y=Y(g.c[1]);if(x<-80||y<-80||x>W+80||y>H+80)return;var r0=Math.sqrt(g.a||800)*c.s*.75;
  oc.strokeStyle='rgba(46,158,71,'+(.75*(1-k)*fade)+')';oc.lineWidth=7;oc.beginPath();oc.arc(x,y,r0+k*70,0,7);oc.stroke()});
 if(t<T.plan){oc.globalAlpha=Math.min(1,t/.5);var m=MK[0],x=X(m[1]),y=Y(m[2])-58;oc.font='700 30px Heebo';var w=oc.measureText(m[0]).width+30;oc.fillStyle='#fff';oc.shadowColor='rgba(0,0,0,.22)';oc.shadowBlur=9;oc.beginPath();oc.roundRect(x-w/2,y-23,w,46,11);oc.fill();oc.shadowBlur=0;oc.fillStyle=m[4];oc.textAlign='center';oc.textBaseline='middle';oc.fillText(m[0],x,y+1);oc.globalAlpha=1}}
function marks(){if(!st.mk)return;var W=1080,H=${L.mapH},c=G.cam,X=function(x){return W/2+(x-c.x)*c.s},Y=function(y){return H/2-(y-c.y)*c.s};oc.setTransform(2,0,0,2,0,0);
 MK.forEach(function(m){var x=X(m[1]),y=Y(m[2])+m[3];oc.font='700 28px Heebo';var w=oc.measureText(m[0]).width+28;x=Math.max(w/2+8,Math.min(W-w/2-8,x));oc.fillStyle='#fff';oc.shadowColor='rgba(0,0,0,.22)';oc.shadowBlur=9;oc.beginPath();oc.roundRect(x-w/2,y-22,w,44,11);oc.fill();oc.shadowBlur=0;oc.fillStyle=m[4];oc.textAlign='center';oc.textBaseline='middle';oc.fillText(m[0],x,y+1)})}
var gd=function(n){return G.D.gardens.filter(function(g){return g.n==n})[0]},dz=G.D.labels.filter(function(l){return l[0].indexOf('כיכר דיזנגוף')==0})[0];
var MK=[['גינת רות',gd('רות').c[0],gd('רות').c[1],-52,'#1f7a36'],['כיכר דיזנגוף',dz[2],dz[3],-56,'#3f4753']];
G.D.blocks.forEach(function(b){if(b.kind=='x')b.path=new Path2D()});   // C 4 is on the survey map but not in its table: not counted, so not drawn here
var rf=G.fit(rut.bb,1.6);G.setMode('none');G.cam.x=rf.x;G.cam.y=rf.y;G.cam.s=rf.s;G.draw();
window.reel=function(t){__t=1000+t*1000;
 if(t<T.plan){var k=t/T.plan;G.cam.s=rf.s*Math.pow(1.12,k);G.draw()}
 if(t>=T.plan&&!st.plan){st.plan=1;G.fly(plan,6500)}
 if(t>=T.ns&&!st.nm){st.nm=1;G.setMode('none')}
 st.ns=t>=T.ns&&t<T.blocks;st.mk=t>=T.rut+1.4&&t<T.back;st.ew=t>=T.ew&&t<T.blocks;
 if(t>=T.blocks&&!st.bl){st.bl=1;G.setMode('blocks')}
 if(t>=T.dist&&!st.dist){st.dist=1;G.ramp(ONLY50);G.setMode('dist');var f=G.fit(rut.bb,2.2);G.fly(f,2200)}
 if(t>=T.past&&!st.past){st.past=1;G.ramp(['#b8501f','#9aa0aa','#9aa0aa','#dcdde3','#dcdde3'])}
 if(t>=T.rut&&!st.rut){st.rut=1;G.ramp(RAMP);G.setMode('blocks');G.fly(G.fit(rut.bb,1.5),2400)}
 if(t>=T.back&&!st.back){st.back=1;G.fly(plan,2600)}
 var q=__raf;__raf=[];q.forEach(function(f){f(__t)});streets();marks();pulse(t);
 var s=null;for(var i=0;i<SC.length;i++)if(t>=SC[i][0]&&t<SC[i][1])s=SC[i];
 if(s){$('rcap').innerHTML=s[2];$('rcap').style.opacity=ease((t-s[0])/0.3)*ease((s[1]-t)/0.25)}else $('rcap').style.opacity=0;
 $('rb1').style.opacity=ease((t-T.big1-0.4)/0.4)*ease((T.dist-t)/0.3);
 $('rb2').style.opacity=ease((t-T.big2-0.4)/0.4)*ease((T.past-t)/0.3);
 $('rb3').style.opacity=ease((t-T.past-0.3)/0.4)*ease((T.rut-t)/0.3);
 $('rend').style.opacity=ease((t-T.END)/0.5);
};})();</script></body>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:H}});
 p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 console.log('numbers from the page:',JSON.stringify(await p.evaluate(()=>nums)));
 if(still){const ts=still.split(',').map(Number);let i=0;for(const t of ts){for(;i<=Math.round(t*30);i++)await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(T.DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>reel(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}}
 await b.close();console.log('done')})();
