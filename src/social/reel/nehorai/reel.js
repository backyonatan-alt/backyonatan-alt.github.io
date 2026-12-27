// "Whatever happened to Nehorai" reel. Draws every frame from the article's own data.
// usage: NODE_PATH=$(npm root -g) node reel.js <data.json> <@fontsource dir> <outdir> [45]
// SHARD=i/n renders every n-th frame. ONLY=1.5,6 renders stills. SC and T0 follow his voice.
const {chromium}=require('playwright');const fs=require('fs');
const [,,DATA,FONTS,OUT,FMT]=process.argv;const FEED=FMT==='45';const FPS=30;
const D=JSON.parse(fs.readFileSync(DATA,'utf8'));
// [start, end, subtitle]
const SC=[
 [0,2.35,'כולם מדברים על <em>נהוראי</em>'],
 [2.35,4.45,'אז בדקתי מי זה בכלל'],
 [4.45,6.65,'הנהוראי הממוצע <em>בן 15</em>'],
 [6.65,8,'הוא בתיכון'],
 [8,13.3,'ב-2010 כמעט אחד מכל 80 בנים יהודים<br>שנולדו פה <em>קיבל את השם</em>'],
 [13.3,16.9,'היום? <em>אחד מ-210</em>'],
 [16.9,19.6,'רוב השמות נשארים איתנו יותר זמן'],
 [19.6,22.4,'נהוראי? תוך עשר שנים<br><em>ירד ביותר מחצי</em>'],
 [22.4,24.25,'<em>ומה עם השם שלכם?</em>'],
 [24.25,26.8,'<em>בן כמה?</em>'],
];
// timed to his recording of 27 Dec (the first 1.1 s of it are cut)
const T0={ask:2.35,age:4.45,chart:8,peak:12.3,now:15.3,cmp:16.9,drop:19.6,find:22.4,end:26.8},DUR=29.8;
// other names in the search scene: [name, "average" line, age, peak], from names.json (CBS)
const NAMES=[["נועה","הנועה הממוצעת בת",22],["יוסי","היוסי הממוצע בן",48],["לביא","הלביא הממוצע בן",9]];
const f=(fam,w,file)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FONTS}/${file}/files/${file}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const CSS=f('FR',900,'frank-ruhl-libre')+f('AS',600,'assistant')+f('AS',800,'assistant')+`
*{box-sizing:border-box}body{margin:0;width:1080px;height:${FEED?1350:1920}px;background:#fff;color:#111;font-family:AS;direction:rtl;overflow:hidden;position:relative}
.top{position:absolute;top:${FEED?46:150}px;left:64px;right:64px;border-top:16px solid #111;padding-top:20px;display:flex;justify-content:space-between;align-items:center;font:600 30px AS;color:#6f6f6f}
.top b{background:#e4002b;color:#fff;font:800 32px AS;padding:4px 18px}
.s{position:absolute;left:64px;right:64px;top:${FEED?170:300}px;height:${FEED?860:1080}px}
h1{font:900 ${FEED?250:264}px/.95 FR;margin:0;letter-spacing:-.01em}
#a0{display:grid;grid-template-columns:1fr 1fr;height:100%;align-items:center}#a0 b{font:900 ${FEED?172:178}px/1 FR;text-align:center;white-space:nowrap}
.mid{display:flex;flex-direction:column;justify-content:center;height:100%}
#cap{position:absolute;left:50px;right:50px;top:${FEED?1085:1420}px;text-align:center}#cap div{display:inline-block;background:#111;color:#fff;font:800 ${FEED?50:54}px/1.28 AS;padding:16px 30px}#cap em{font-style:normal;color:#ff5c78}
.big{font:900 ${FEED?560:680}px/.8 FR;color:#e4002b;direction:ltr;text-align:right}
.lab{font:800 74px/1.15 AS;margin:0 0 30px}
.row{display:flex;gap:0;margin-top:${FEED?70:110}px}.row div{flex:1;border-right:2px solid #d9d9d9;padding:0 26px}.row div:first-child{border:0;padding-right:0}.row b{display:block;font:900 120px/1 FR}.row span{font:600 40px AS;color:#2b2b2b}
svg{display:block;width:100%;direction:ltr;overflow:visible}svg text{font-family:AS}
.src{position:absolute;left:64px;right:64px;bottom:${FEED?40:350}px;font:600 26px AS;color:#6f6f6f;text-align:center}
.box{border:6px solid #111;font:800 76px/1 AS;padding:30px 34px;height:142px}.box i{display:inline-block;width:5px;height:76px;background:#111;vertical-align:-14px;margin-right:6px}
#end{position:absolute;inset:0;background:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}#end h1{font-size:200px}#end p{font:800 60px AS;margin:50px 0 60px}#end i{font:800 50px AS;font-style:normal;background:#e4002b;color:#fff;padding:18px 34px;direction:ltr}`;
const HTML=`<!doctype html><meta charset=utf-8><style>${CSS}</style><body><div class=top><b>שמות בישראל</b><span>נתונים: הלמ״ס, שמות יהודים, 1949 עד 2024</span></div>
<div class=s id=a><div id=a0>${Array.from({length:10},(_,i)=>`<b style="color:${[0,3,4,7,8].includes(i)?'#111':'#e4002b'}">נהוראי</b>`).join('')}</div><div class=mid id=a1><h1 id=t1></h1></div></div>
<div class=s id=b><div class=mid><p class=lab>הנהוראי הממוצע בן</p><div class=big id=n></div><div class=row id=row></div></div></div>
<div class=s id=c><p class=lab style="margin:0 0 ${FEED?30:80}px" id=cl>בנים בשם נהוראי<br>שנולדו בכל שנה</p><svg id=g viewBox="0 0 952 ${FEED?600:740}"></svg></div>
<div class=s id=k><p class=lab style="margin:0 0 ${FEED?24:70}px">כמה נשאר מהשם<br>אחרי שנת השיא שלו?</p><svg id=kg viewBox="0 0 952 ${FEED?620:770}"></svg></div>
<div class=s id=d><div class=mid><div class=box><span id=q></span><i></i></div><p class=lab style="margin:90px 0 30px" id=l></p><div class=big id=m style="font-size:${FEED?440:560}px"></div></div></div>
<div id=cap><div></div></div>
<div id=end><h1>מה קרה<br>לנהוראי?</h1><p>חפשו את השם שלכם</p><i>yonatanback.com/nehorai</i></div>`;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:FEED?1350:1920}});
 p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.setContent(HTML);await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(([D,SC,T,NAMES,FEED])=>{const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),e=k=>1-Math.pow(1-cl(k),3);
  const n=D.nehorai.n,Y=D.years,W=952,H=FEED?600:740,B=60,x=i=>70+i/(n.length-1)*(W-90),y=v=>H-B-v/850*(H-B-20);
  const pi=Y.indexOf(2010),L=n.length-1;
  const oth=D.ages.filter(a=>a.name!=='נהוראי').slice(0,3);$('row').innerHTML=oth.map(a=>`<div><b>${Math.round(a.age)}</b><span>${a.name}</span></div>`).join('');
  // every fashion name on the page, lined up on its own peak year (share of all boys born that year)
  const C=D.cycle,KH=FEED?620:770,kx=q=>84+(q+10)/20*(W-84-262),ky=v=>KH-96-v*(KH-96-34),rel=(c,q)=>{const a=Math.floor(q),f=q-a,g=z=>c.rel[z-C.from]??0;return g(a)+(f?(g(a+1)-g(a))*f:0)};
  const line=(c,to)=>{const o=[];for(let q=-10;q<to;q++)o.push([kx(q),ky(rel(c,q))]);o.push([kx(to),ky(rel(c,to))]);return 'M'+o.map(z=>z.map(v=>v.toFixed(1)).join()).join('L')};
  const NH=C.names.find(c=>c.name==='נהוראי'),LB=[['אורי',0],['דניאל',0],['יואב',26]];
  function cmp(t){const u=t-T.cmp,g=-10+10*cl(u/.8)+10*e((u-.8)/1.3),h=-10+10*cl(u/.8)+10*e((t-T.drop-.15)/1.2);let s='';
   for(const v of [0,.5,1])s+=`<line x1=84 x2=${kx(10)} y1=${ky(v)} y2=${ky(v)} stroke="${v?'#e4e4e4':'#9d9d9d'}" stroke-width=2 /><text x=72 y=${ky(v)+10} font-size=30 text-anchor=end fill=#6f6f6f>${v*100}%</text>`;
   s+=`<line x1=${kx(0)} x2=${kx(0)} y1=${ky(1)} y2=${ky(0)} stroke=#9d9d9d stroke-width=2 stroke-dasharray="6 8" />`;
   for(const [q,x] of [[0,'שנת השיא'],[10,'10 שנים אחרי']])s+=`<text x=${kx(q)} y=${KH-52} font-size=32 font-weight=600 text-anchor=middle fill=#2b2b2b direction=rtl>${x}</text>`;
   s+=`<text x=${(84+kx(10))/2+60} y=${KH-6} font-size=30 text-anchor=middle fill=#6f6f6f direction=rtl>כל קו הוא שם של בנים. ${C.names.length} שמות שהיו באופנה</text>`;
   for(const c of C.names)if(c!==NH&&!LB.some(l=>l[0]===c.name))s+=`<path d="${line(c,g)}" fill=none stroke=#111 stroke-opacity=.17 stroke-width=3 />`;
   const lab=(x,y,n,p,c,z,o)=>`<text x=${x} y=${y} opacity=${o} font-size=${z} font-weight=800 fill=${c} text-anchor=start direction=ltr>${p}%</text><text x=${x+z*2.2} y=${y} opacity=${o} font-size=${z*.8} font-weight=800 fill=${c} text-anchor=start>${n}</text>`;
   for(const [n,dy] of LB){const c=C.names.find(q=>q.name===n),v=rel(c,10);s+=`<path d="${line(c,g)}" fill=none stroke=#444 stroke-width=5 />`+lab(kx(10)+18,ky(v)+13+dy,n,Math.round(v*100),'#111',40,cl((u-1.7)/.3))}
   const v=rel(NH,10),hy=ky(rel(NH,h));s+=`<path d="${line(NH,h)}" fill=none stroke=#fff stroke-width=20 stroke-linejoin=round /><path d="${line(NH,h)}" fill=none stroke=#e4002b stroke-width=11 stroke-linejoin=round /><circle cx=${kx(h)} cy=${hy} r=17 fill=#e4002b />`+lab(kx(10)+24,ky(v)+8,'נהוראי',Math.round(v*100),'#e4002b',54,cl((t-T.drop-1.1)/.25));
   $('kg').innerHTML=s}
  window.draw=t=>{const show=(i,v)=>$(i).style.display=v?'':'none';show('a',t<T.age);show('b',t>=T.age&&t<T.chart);show('c',t>=T.chart&&t<T.cmp);show('k',t>=T.cmp&&t<T.find);if(t>=T.cmp&&t<T.find)cmp(t);show('d',t>=T.find&&t<T.end);
   // line 1: the name piles up, everyone says it. line 2: one name, a question
   show('a0',t<T.ask);show('a1',t>=T.ask);[...$('a0').children].forEach((q,i)=>{const u=i?t-.25-i*.19:1;q.style.opacity=u>0?1:0;q.style.transform=`scale(${1.25-.25*e(u/.18)})`});
   $('t1').textContent='נהוראי?';$('t1').style.transform=`scale(${.7+.3*e((t-T.ask)/.4)})`;$('t1').style.transformOrigin='100% 50%';
   $('n').textContent=Math.round(40-(40-15)*e((t-T.age)/1.1));$('row').style.opacity=e((t-T.age-1.6)/.5);
   const k=t<T.peak?cl((t-T.chart-.2)/(T.peak-T.chart-.6))*pi:pi+cl((t-T.peak-.9)/(T.now-T.peak-1.1))*(L-pi);
   const i=Math.floor(k),fr=k-i,v=i<L?n[i]+(n[i+1]-n[i])*fr:n[L];const P=n.slice(0,i+1).map((q,j)=>[x(j),y(q)]);P.push([x(k),y(v)]);
   let s='';for(const g of [0,200,400,600,800])s+=`<line x1=70 x2=${W-20} y1=${y(g)} y2=${y(g)} stroke="${g?'#e4e4e4':'#9d9d9d'}" stroke-width=2 /><text x=56 y=${y(g)+10} font-size=30 text-anchor=end fill=#6f6f6f>${g}</text>`;
   for(const q of [1980,1990,2000,2010,2020])s+=`<text x=${x(q-1980)} y=${H-14} font-size=30 text-anchor=middle fill=#6f6f6f>${q}</text>`;
   s+=`<path d="M${P.map(q=>q.join()).join('L')}L${x(k)},${y(0)}L${x(0)},${y(0)}Z" fill=#e4002b22 /><path d="M${P.map(q=>q.join()).join('L')}" fill=none stroke=#e4002b stroke-width=9 stroke-linejoin=round /><circle cx=${x(k)} cy=${y(v)} r=15 fill=#e4002b />`;
   if(k>=pi)s+=`<circle cx=${x(pi)} cy=${y(765)} r=15 fill=#e4002b /><text x=${x(pi)-30} y=${y(765)+22} text-anchor=end font-size=62 font-weight=800 fill=#e4002b>765</text><text x=${x(pi)-62} y=${y(765)+66} text-anchor=end font-size=36 font-weight=800 fill=#111 direction=ltr>2010</text>`;
   if(k>=L)s+=`<text x=${W-20} y=${y(309)-170} text-anchor=end font-size=62 font-weight=800 fill=#e4002b>309</text><text x=${W-20} y=${y(309)-126} text-anchor=end font-size=36 font-weight=800 fill=#111>2024</text>`;
   $('g').innerHTML=s;
   const per=(T.end-T.find)/NAMES.length,z=cl(Math.floor((t-T.find)/per),0,NAMES.length-1),u=(t-T.find-z*per)/per,N=NAMES[z];$('q').textContent=N[0].slice(0,Math.ceil(cl(u/.3)*N[0].length));$('l').textContent=N[1];$('m').textContent=N[2];$('l').style.opacity=$('m').style.opacity=cl((u-.34)/.1);
   const c=SC.find(q=>t>=q[0]&&t<q[1]);$('cap').style.display=c?'':'none';if(c)$('cap').firstChild.innerHTML=c[2];
   $('end').style.display=t>=T.end?'':'none';$('end').style.opacity=cl((t-T.end)/.3)};
 },[D,SC,T0,NAMES,FEED]);
 const N=Math.round(DUR*FPS),[SI,SN]=(process.env.SHARD||'0/1').split('/').map(Number);
 const fr=process.env.ONLY?process.env.ONLY.split(',').map(s=>Math.round(s*FPS)):Array.from({length:N},(_,i)=>i).filter(i=>i%SN===SI);
 for(const q of fr){await p.evaluate(t=>draw(t),q/FPS);await p.screenshot({path:`${OUT}/${String(q).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});}
 await b.close()})();
