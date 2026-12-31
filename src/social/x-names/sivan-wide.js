// "What happened that year" picture for X, Sivan 1981 (Fri 1 Jan 2027). node sivan.js <names.json> <out.jpg>
// sivan-wide.js is the 1568x763 version, for posting from his Chrome.
// The four answers are the ones in the game (src/jumps/stories.py). The picture never gives the answer away.
const {chromium}=require('playwright'),fs=require('fs');const [,,J,OUT]=process.argv,N=JSON.parse(fs.readFileSync(J)).n;
const FD='/home/claude/fonts/node_modules/@fontsource/';
const f=(fam,d,w)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FD}${d}/files/${d}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const c=N['סיון'].find(r=>r[0]===0)[7].map(v=>Math.max(0,v)),A=1965,W=800,H=470,K=1981-A,x=i=>i/24*W,y=v=>H-v/1000*(H-40),P=(a,b)=>Array.from({length:b-a+1},(_,i)=>`${x(a+i)},${y(c[a+i+A-1949])}`).join(' ');
const v0=c[1980-1949],v1=c[1981-1949];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1568,height:763},deviceScaleFactor:1});
await p.setContent(`<!doctype html><meta charset=utf-8><style>${f('Fr','frank-ruhl-libre',900)}${f('As','assistant',400)}${f('As','assistant',700)}
body{margin:0;width:1568px;height:763px;background:#fff;color:#111;font-family:As;direction:rtl;box-sizing:border-box;padding:40px 50px 0}
.bar{height:11px;background:#111}h1{font:900 82px/1.06 Fr;margin:26px 0 12px}h2{font:700 32px/1.25 As;margin:0 0 18px;color:#444}
.g{display:grid;grid-template-columns:620px 800px;gap:48px}svg{width:800px;direction:ltr;font-family:As;display:block;margin-top:44px}
.o div{border:3px solid #111;font:700 35px/1.2 As;padding:9px 20px 12px;margin-bottom:11px}.o b{color:#e4002b;margin-left:14px}
.f{font:400 23px/1.3 As;color:#555;margin-top:14px}</style><div class=bar></div><div class=g><div><h1>מאיפה הגיעו<br>כל הסיוניות<br>של 1981?</h1>
<div class=o><div><b>א</b>להיט של יגאל בשן</div><div><b>ב</b>מלכת יופי</div><div><b>ג</b>להיט של עפרה חזה</div><div><b>ד</b>גיבורה של ספר ילדים</div></div><div class=f>נתוני הלמ״ס, שמות של בנות יהודיות.</div></div>
<div><svg viewBox="0 -20 ${W} ${H+66}"><line x1=0 x2=${W} y1=${H} y2=${H} stroke="#9d9d9d" stroke-width=3 /><text x="${x(K)+70}" y="${H-60}" font-family=Fr font-weight=900 font-size=360 fill="#dcdcdc">?</text>
<polyline points="${P(0,K-1)}" fill=none stroke="#111" stroke-width=6 stroke-linejoin=round /><polyline points="${P(K-1,K)}" fill=none stroke="#e4002b" stroke-width=8 /><circle cx="${x(K)}" cy="${y(v1)}" r=12 fill="#e4002b"/>
<text x="${x(K)-30}" y="${y(v1)+34}" text-anchor=end font-family=Fr font-weight=900 font-size=112 fill="#e4002b">${v1}</text><text x="${x(K-1)-12}" y="${y(v0)-20}" text-anchor=end font-weight=700 font-size=54 fill="#111">${v0}</text>
<text x=0 y="${H+36}" font-size=26 fill="#6b6b6b">${A}</text><text x="${x(K)}" y="${H+36}" text-anchor=middle font-size=30 font-weight=700 fill="#111">1981</text></svg><h2 style="margin:8px 0 0">תינוקות בשם סיון, לפי שנת לידה</h2></div></div>`);
await p.evaluate(()=>document.fonts.ready);console.log(v0,v1,await p.evaluate(()=>document.querySelector('.f').getBoundingClientRect().bottom));await p.screenshot({path:OUT,type:'jpeg',quality:93});await b.close()})();
