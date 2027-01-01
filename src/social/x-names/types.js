// Five pictures for the X thread "my names post went viral, so I dug in" (1 Jan 2027, v2, his framing). Posts 2 to 6; post 1 quotes the viral post. node types.js <shapes/data.json> <outdir>
// Same curves as /nametypes/: share of births, 5-year average, against the name's own peak. Gray lines = other names of that type.
const {chromium}=require('playwright'),fs=require('fs');const [,,J,OUT]=process.argv,D=JSON.parse(fs.readFileSync(J));
const FD='/home/claude/fonts/node_modules/@fontsource/';
const f=(fam,d,w)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FD}${d}/files/${d}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const A='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',dec=s=>s.match(/../g).map(c=>(A.indexOf(c[0])*62+A.indexOf(c[1]))/3843);
// name, sex, group index, type, one line, notes [year, text, dx, dy, anchor side]
const P=[
['קרן',0,3,'תפס מהר, נעלם מהר','פתאום כולם, ואז כמעט אף אחד',[[1975,'1975: אחת מכל 32 בנות',-28,6,'l'],[2024,'2024: אחת מ-6,000 בערך',0,-62,'l']]],
['רונית, לימור, סיון, ספיר',0,3,'','כל אחד היה להיט לכמה שנים',[],['רונית','לימור','סיון','ספיר']],
['דוד, משה, שרה',1,0,'','כמה מהתינוקות קיבלו שם שתמיד היה כאן',[[1950,'37% ב-1950',50,2,'r'],[1975,'18% ב-1975',0,62,'m'],[2024,'20% ב-2024',0,-34,'l']],'kept'],
['רות',0,1,'הלך וחזר','נחלש פי ארבעה, ואז חזר לאט',[[1953,'1953: אחת מכל 61 בנות',150,14,'r'],[1979,'1979: אחת מכל 255',0,58,'m'],[2023,'2023: אחת מכל 89',0,-36,'l']]],
['לביא',1,5,'עכשיו','אי אפשר לדעת כמה זה יחזיק',[[2004,'2004: אחד מכל 1,065 בנים',0,-34,'l'],[2024,'2024: אחד מכל 43',-50,14,'l']]]];
// "1 of N" = that year's Jewish boys or girls in the CBS table divided by the name's count (names.json)
const W=1448,H=404,x=y=>(y-1949)/75*W,yy=v=>H-v*(H-40);
const path=q=>q.map((v,i)=>`${i?'L':'M'}${(i/75*W).toFixed(1)},${yy(v).toFixed(1)}`).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1568,height:763},deviceScaleFactor:2});
for(const [i,[n,g,k,t,l,N,X]] of P.entries()){const kept=X==='kept',many=Array.isArray(X),cur=(m,g)=>{const r=D.names[m][g];if(r[1]!==k)throw m;return dec(r[9])};
 const q=kept?D.kept.map(v=>v/40):many?null:cur(n,g);
 const gray=kept?'':D.groups[k].lines.map(z=>`<path d="${path(dec(z))}" stroke="${many?'#e6e6e6':'#d9d9d9'}" stroke-width="1.5"/>`).join('');
 const black=many?X.map(m=>{const c=cur(m,g),pk=c.indexOf(1);return `<path d="${path(c)}" stroke="#111" stroke-width="4.5"/><text x="${x(1949+pk)}" y="${yy(1)-22}" class="a" direction="rtl" text-anchor="middle">${m}</text>`}).join(''):`<path d="${path(q)}" stroke="#111" stroke-width="5"/>`;
 const s=gray+black+`<line x1="0" x2="${W}" y1="${H}" y2="${H}" stroke="#8d8d8d" stroke-width="3"/>`
 +[1949,1960,1970,1980,1990,2000,2010,2024].map(y=>`<text x="${x(y)}" y="${H+42}" class="t" direction="ltr" text-anchor="${y==1949?'start':y==2024?'end':'middle'}">${y}</text>`).join('')
 +N.map(([y,tx,dx,dy,a])=>{const cx=x(y),cy=yy(q[y-1949]);return `<circle cx="${cx}" cy="${cy}" r="9" fill="#111" stroke="#fff" stroke-width="3"/><text x="${cx+dx}" y="${cy+dy}" class="a" direction="rtl" text-anchor="${a==='m'?'middle':a==='r'?'end':'start'}">${tx}</text>`}).join('');
 const foot=kept?'51 שמות שאף פעם לא נעלמו, מכל התינוקות היהודים. נתוני הלמ״ס.':many?'כל קו: כמה בחרו בשם בכל שנה, לעומת השיא שלו. באפור: עוד שמות כאלה. יהודים, נתוני הלמ״ס.':'בשחור: כמה בחרו בשם בכל שנה, לעומת השיא שלו. באפור: עוד שמות כאלה. יהודים, נתוני הלמ״ס.';
 await p.setContent(`<!doctype html><meta charset=utf-8><style>${f('Fr','frank-ruhl-libre',900)}${f('As','assistant',400)}${f('As','assistant',700)}*{margin:0}body{width:1568px;height:763px;background:#fff;color:#111;direction:rtl;position:relative;overflow:hidden}
 .b{position:absolute;left:60px;right:60px;top:30px;height:8px;background:#111}h1{position:absolute;right:60px;top:52px;font:900 118px/1 Fr}.s{position:absolute;left:60px;top:54px;text-align:left}.s b{display:block;font:900 66px/1.05 Fr}.s span{font:400 42px/1.2 As;color:#444}
 svg{position:absolute;left:60px;top:226px;overflow:visible}path{fill:none;stroke-linejoin:round;stroke-linecap:round}.t{font:400 32px As;fill:#666}.a{font:700 43px As;fill:#111;paint-order:stroke;stroke:#fff;stroke-width:11px;stroke-linejoin:round}
.s2{position:absolute;right:60px;top:134px;font:400 42px/1.2 As;color:#444} .k{position:absolute;right:60px;left:60px;bottom:22px;font:400 29px As;color:#666}</style><div class=b></div><h1${t?'':' style="font-size:78px;top:48px"'}>${n}</h1><div class=${t?'s':'s2'}>${t?`<b>${t}</b>`:''}<span>${l}</span></div><svg width=${W} height=${H+40}>${s}</svg><div class=k>${foot}</div>`);
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${OUT}/${i+2}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
