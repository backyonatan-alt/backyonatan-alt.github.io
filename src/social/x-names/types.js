// Six pictures for the X thread on name types (1 Jan 2027). node types.js <shapes/data.json> <outdir>
// Same curves as /nametypes/: share of births, 5-year average, against the name's own peak. Gray lines = other names of that type.
const {chromium}=require('playwright'),fs=require('fs');const [,,J,OUT]=process.argv,D=JSON.parse(fs.readFileSync(J));
const FD='/home/claude/fonts/node_modules/@fontsource/';
const f=(fam,d,w)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FD}${d}/files/${d}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const A='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',dec=s=>s.match(/../g).map(c=>(A.indexOf(c[0])*62+A.indexOf(c[1]))/3843);
// name, sex, group index, type, one line, notes [year, text, dx, dy, anchor side]
const P=[
['קרן',0,3,'הבזק','פתאום כולם, ואז כמעט אף אחד',[[1975,'1975: אחת מכל 32 בנות',-28,6,'l'],[2024,'2024: אחת מ-6,000 בערך',0,-62,'l']]],
['דוד',1,0,'תמיד כאן','נחלש, אבל אף פעם לא נעלם',[[1950,'1950: אחד מכל 22 בנים',80,-12,'r'],[2007,'2007: אחד מכל 53',0,62,'m'],[2024,'2024: אחד מכל 36',0,-34,'l']]],
['יפה',0,2,'של סבא וסבתא','היום בוחרים בו הרבה פחות',[[1956,'1956: אחת מכל 48 בנות',64,14,'r'],[2024,'2024: אחת מ-1,200 בערך',0,-36,'l']]],
['רות',0,1,'הלך וחזר','נחלש פי ארבעה, ואז חזר לאט',[[1953,'1953: אחת מכל 61 בנות',150,14,'r'],[1979,'1979: אחת מכל 255',0,58,'m'],[2023,'2023: אחת מכל 89',0,-36,'l']]],
['עומרי',1,4,'גל ארוך','הרבה שנים באופנה, ועכשיו יורד',[[1979,'1979: אחד מכל 285 בנים',-26,0,'l'],[1994,'1994: אחד מכל 128',0,-24,'m'],[2024,'2024: אחד מכל 385',0,60,'l']]],
['לביא',1,5,'עכשיו','אי אפשר לדעת כמה זה יחזיק',[[2004,'2004: אחד מכל 1,065 בנים',0,-34,'l'],[2024,'2024: אחד מכל 43',-50,14,'l']]]];
// "1 of N" = that year's Jewish boys or girls in the CBS table divided by the name's count (names.json)
const W=1448,H=404,x=y=>(y-1949)/75*W,yy=v=>H-v*(H-40);
const path=q=>q.map((v,i)=>`${i?'L':'M'}${(i/75*W).toFixed(1)},${yy(v).toFixed(1)}`).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1568,height:763},deviceScaleFactor:2});
for(const [i,[n,g,k,t,l,N]] of P.entries()){const r=D.names[n][g];if(r[1]!==k)throw n;const q=dec(r[9]);
 const s=D.groups[k].lines.map(z=>`<path d="${path(dec(z))}" stroke="#d9d9d9" stroke-width="1.5"/>`).join('')+`<path d="${path(q)}" stroke="#111" stroke-width="5"/><line x1="0" x2="${W}" y1="${H}" y2="${H}" stroke="#8d8d8d" stroke-width="3"/>`
 +[1949,1960,1970,1980,1990,2000,2010,2024].map(y=>`<text x="${x(y)}" y="${H+42}" class="t" direction="ltr" text-anchor="${y==1949?'start':y==2024?'end':'middle'}">${y}</text>`).join('')
 +N.map(([y,tx,dx,dy,a])=>{const cx=x(y),cy=yy(q[y-1949]);return `<circle cx="${cx}" cy="${cy}" r="9" fill="#111" stroke="#fff" stroke-width="3"/><text x="${cx+dx}" y="${cy+dy}" class="a" direction="rtl" text-anchor="${a==='m'?'middle':a==='r'?'end':'start'}">${tx}</text>`}).join('');
 await p.setContent(`<!doctype html><meta charset=utf-8><style>${f('Fr','frank-ruhl-libre',900)}${f('As','assistant',400)}${f('As','assistant',700)}*{margin:0}body{width:1568px;height:763px;background:#fff;color:#111;direction:rtl;position:relative;overflow:hidden}
 .b{position:absolute;left:60px;right:60px;top:30px;height:8px;background:#111}h1{position:absolute;right:60px;top:52px;font:900 118px/1 Fr}.s{position:absolute;left:60px;top:54px;text-align:left}.s b{display:block;font:900 66px/1.05 Fr}.s span{font:400 42px/1.2 As;color:#444}
 svg{position:absolute;left:60px;top:226px;overflow:visible}path{fill:none;stroke-linejoin:round;stroke-linecap:round}.t{font:400 32px As;fill:#666}.a{font:700 43px As;fill:#111;paint-order:stroke;stroke:#fff;stroke-width:11px;stroke-linejoin:round}
 .k{position:absolute;right:60px;left:60px;bottom:22px;font:400 29px As;color:#666}</style><div class=b></div><h1>${n}</h1><div class=s><b>${t}</b><span>${l}</span></div><svg width=${W} height=${H+40}>${s}</svg><div class=k>בשחור: כמה בחרו בשם בכל שנה, לעומת השיא שלו. באפור: שמות אחרים מאותו סוג. יהודים, נתוני הלמ״ס.</div>`);
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${OUT}/${i+1}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
