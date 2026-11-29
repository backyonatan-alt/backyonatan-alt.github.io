// Block article reel: the page's own simulation, three states one after another, Hebrew captions burnt in at the top.
// Uses src/block/core.js, basemap.js and engine.js, so the map and the cars are the same as on the page.
// usage: NODE_PATH=$(npm root -g) node reel.js [45]          -> frames in f/ or f45/ (jpg), then the ffmpeg line in src/social/README.md
//        NODE_PATH=$(npm root -g) node reel.js [45] 2,9,14,20 -> preview stills p<t>.png
//        NODE_PATH=$(npm root -g) node reel.js card           -> block-card-4x5.png (1080x1350 still for LinkedIn)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const FD=process.env.FONTS||'/home/claude/fonts/node_modules/@fontsource/';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('Plex','ibm-plex-sans-hebrew',sub,700)}
const B=path.join(D,'../../../block/'),rd=f=>fs.readFileSync(B+f,'utf8');
const CORE=rd('core.js').replace(/if\(typeof module.*\n/,'')+rd('basemap.js'),ENGINE=rd('engine.js');
const THEME=rd('page.html').match(/var THEME=(\{.*?\});/)[1];
const args=process.argv.slice(2),CARD=args.includes('card'),FEED=CARD||args.includes('45'),H=FEED?1350:1920;
const still=args.find(a=>/^[\d.,]+$/.test(a)&&a!=='45');
// Scenes: [start, end, state, caption]. The numbers in the captions come from the page (see script.md).
const SC=[[0,3.2,'A',null],
 [3.2,7.6,'A','קינג ג\'ורג\' בתל אביב<br>היה <em class="g">דו-סטרי</em>'],
 [7.6,12.6,'B','אחרי העבודות: <em>רק דרומה</em>.<br>שלושה קטעי רחוב היו נשארים כמעט מנותקים'],
 [12.6,17.4,'C','אז הפכו כיוון של חצי רחוב:<br><em class="g">שמשון הגיבור</em>'],
 [17.4,22.4,'C','נשאר רק קטע אחד כזה.<br>והסיבוב לחניה קצר ב-<em class="g">24%</em>']];
const END=22.6,DUR=26.5,LAB={A:'לפני העבודות',B:'אילו לא היו הופכים',C:'היום'};
const MT=FEED?286:500,MH=918;
const html=`<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>${FF}
*{margin:0;box-sizing:border-box}
body{width:1080px;height:${H}px;background:#f6f2e8;color:#1c1f24;font-family:Heebo;position:relative;overflow:hidden}
.k{position:absolute;top:${FEED?46:120}px;right:60px;font-weight:700;font-size:28px;color:#d93a2b;letter-spacing:.03em}
.t,.cap{position:absolute;top:${FEED?92:186}px;right:60px;left:60px;font-family:Plex;font-weight:700;font-size:${FEED?58:64}px;line-height:1.16}
.cap{font-size:${FEED?50:56}px;opacity:0}.cap em,.t em{font-style:normal;color:#d93a2b}.cap em.g{color:#1f8a4c}
#map{position:absolute;top:${MT}px;left:0;width:1080px;height:${MH}px;overflow:hidden}
svg.map{width:100%;height:100%;display:block}svg.map text{direction:rtl;unicode-bidi:plaintext}.north{display:none}
.lbl{font:500 19px Heebo;fill:#7b828d}.lbl.in{fill:#3f4753}
.st{position:absolute;top:${MT+22}px;right:28px;background:#1c1f24;color:#fff;font-weight:700;font-size:34px;padding:8px 22px;border-radius:999px}
.leg{position:absolute;top:${MT+MH+18}px;right:60px;left:60px;font-size:27px;color:#4b5563;display:flex;gap:30px;flex-wrap:wrap}
.leg i{display:inline-block;width:30px;height:10px;border-radius:5px;margin-inline-end:9px;vertical-align:3px}.leg i.c{width:16px;height:16px;border-radius:50%;vertical-align:0}.leg i.b{width:26px;height:15px;border-radius:3px;vertical-align:0}
.src{position:absolute;top:${MT+MH+(FEED?68:74)}px;right:60px;font-size:22px;color:#8a8f98}
.end{position:absolute;inset:0;background:#f6f2e8;opacity:0;display:flex;flex-direction:column;justify-content:center;padding:0 70px ${FEED?0:200}px}
.end .t2{font-family:Plex;font-weight:700;font-size:${FEED?96:104}px;line-height:1.08}
.end .s2{font-size:44px;color:#4b5563;margin-top:36px;line-height:1.3}
.end .u{font-weight:700;font-size:50px;color:#d93a2b;margin-top:56px;direction:ltr;text-align:right}
.tiles{position:absolute;top:${MT+MH-250}px;right:28px;left:28px;display:none;grid-template-columns:repeat(3,1fr);gap:14px}
.tiles div{background:rgba(255,255,255,.94);border-radius:14px;padding:14px 16px;border-top:6px solid #2e9e5b;font-size:23px;color:#4b5563;line-height:1.25;box-shadow:0 2px 10px rgba(0,0,0,.08)}
.tiles div.bad{border-color:#d93a2b}.tiles b{display:block;font-size:54px;line-height:1.1;color:#1f8a4c}.tiles .bad b{color:#d93a2b}.tiles small{font-size:26px;margin-inline-start:4px}
</style></head><body>
<div class="k">סיפור בנתונים · תל אביב</div>
<div class="t" id="t">הפכו כיוון של חצי רחוב.<br><em>זה עזר?</em></div>
<div class="cap" id="cap"></div>
<div id="map"></div><div class="st" id="st"></div>
<div class="tiles" id="tiles"></div>
<div class="leg"><span><i style="background:#2e9e5b"></i>פתוח</span><span><i style="background:#d93a2b"></i>נסגר</span><span><i class="c" style="background:#1c1f24"></i>מכונית מחפשת חניה</span><span><i class="b" style="background:#2e9e5b"></i>חניה פנויה</span></div>
<div class="src">סימולציה, לא ספירת תנועה. מפה: © OpenStreetMap</div>
<div class="end" id="end"><div class="t2">הפכו כיוון של חצי רחוב.<br>זה עזר?</div><div class="s2">סימולציה של בלוק תל אביבי אחד.<br>לפני, אחרי, ומה היה קורה בלי זה.</div><div class="u">yonatanback.com/block</div></div>
<script>Element.prototype.animate=undefined;${CORE}</script>
<script>(function(){${ENGINE}
var THEME=${THEME},SC=${JSON.stringify(SC)},LAB=${JSON.stringify(LAB)},END=${END};
var m=new MapView(document.getElementById('map'),{mode:'change',state:'A',seed:21,plain:true,cut:'entry',theme:THEME});
m.el.setAttribute('viewBox','70 95 800 680');
var cur='A',$=function(i){return document.getElementById(i);},ease=function(x){return Math.max(0,Math.min(1,x));};
$('st').textContent=LAB.A;
// one frame: 1/30 s of video, three sim seconds per video second
window.frame=function(t){
  var s=null;for(var i=0;i<SC.length;i++)if(t>=SC[i][0]&&t<SC[i][1])s=SC[i];
  if(s&&s[2]!==cur){cur=s[2];m.setState(cur);$('st').textContent=LAB[cur];}
  for(var k=0;k<3;k++)m.step(1/30);
  $('t').style.opacity=ease(1-(t-2.8)/0.4);
  if(s&&s[3]){$('cap').innerHTML=s[3];$('cap').style.opacity=ease((t-s[0])/0.35)*ease((s[1]-t)/0.3);}else $('cap').style.opacity=0;
  $('end').style.opacity=ease((t-END)/0.5);
};
window.card=function(tiles){m.setState('C');$('st').textContent=LAB.C;for(var k=0;k<200;k++)m.step(1/30);$('tiles').style.display='grid';$('tiles').innerHTML=tiles;};
window.nums=function(){var G={A:build('A'),B:build('B'),C:build('C')},g=function(t){return function(a){return a===t;};},r={};
  ['A','B','C'].forEach(function(s){var t=G[s].inner.s1,lp=after(G[s],t,g(t)),w=fromGate(G[s],'GW',g(t));r[s]={loop:lp?sum(lp)*M_PER_UNIT:null,west:w?(sum(w)-t.len)*M_PER_UNIT:null,one:INNER.filter(function(k){return GATES_IN.filter(function(gt){return fromGate(G[s],gt,g(G[s].inner[k]));}).length===1;}).length};});return r;};
})();</script></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:H}});
 p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const n=await p.evaluate(()=>nums());const r10=x=>Math.round(x/10)*10;
 console.log('numbers from the model:',JSON.stringify(n),'loop shorter by',Math.round((1-n.C.loop/n.A.loop)*100)+'%');
 if(CARD){
  const tiles=`<div><b>${n.C.one}</b>קטע רחוב עם כניסה אחת, במקום ${n.B.one} בלי ההיפוך</div><div><b>${r10(n.C.loop)}<small>מ'</small></b>סיבוב נוסף לחניה, במקום ${r10(n.A.loop)} לפני העבודות</div><div class="bad"><b>${r10(n.C.west)}<small>מ'</small></b>המחיר: מזמנהוף ממערב לשמשון, במקום ${r10(n.A.west)}</div>`;
  await p.evaluate(t=>card(t),tiles);await p.screenshot({path:path.join(D,'block-card-4x5.png')});
 }else if(still){const ts=still.split(',').map(Number);let i=0;for(const t of ts){for(;i<=Math.round(t*30);i++)await p.evaluate(x=>frame(x),i/30);await p.screenshot({path:path.join(D,'p'+(FEED?'45_':'')+t+'.png')})}}
 else{const dir=path.join(D,FEED?'f45':'f');fs.mkdirSync(dir,{recursive:true});const N=Math.round(DUR*30);
  for(let i=0;i<N;i++){await p.evaluate(x=>frame(x),i/30);await p.screenshot({path:path.join(dir,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:92})}
  await p.evaluate(x=>frame(x),14.5);}
 await b.close();console.log('done')})();
