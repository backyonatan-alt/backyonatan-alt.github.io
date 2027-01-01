// Six pictures for the X names thread, v5 (1 Jan 2027, late): the shapes, plus one number on a dot where the post has one. Posts 2 to 7; post 1 quotes the viral post.
// node shapes.js <shapes/data.json> <outdir>. Curves as on /nametypes/: share of births, 5-year average, against the name's own peak.
const {chromium}=require('playwright'),fs=require('fs');const [,,J,OUT]=process.argv,D=JSON.parse(fs.readFileSync(J));
const FD='/home/claude/fonts/node_modules/@fontsource/';
const f=(fam,d,w)=>['hebrew','latin'].map(s=>`@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${FD}${d}/files/${d}-${s}-${w}-normal.woff2`).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF,U+200F':'U+0000-024F,U+2000-200E,U+2010-206F'}}`).join('');
const A='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',dec=s=>s.match(/../g).map(c=>(A.indexOf(c[0])*62+A.indexOf(c[1]))/3843);
const T=['תמיד כאן','הלכו וחזרו','של סבא וסבתא','הבזק','גל ארוך','עכשיו'];
// pictures: title, columns, rows, names [name, sex, type index], first one on the right
const P=[
['הבזק',1,1,[['קרן',0,3,[[1975,'1975: השם הכי נפוץ לבנות',-26,8,'l'],[2024,'2024: נולדו 10',0,-34,'l']]]]],
['גם אלה היו הבזק',4,1,[['גלית',0,3],['לימור',0,3],['מורן',0,3],['ספיר',0,3]]],
['תמיד כאן',1,1,[['דוד',1,0,[[1990,'עד 1990: מקום ראשון',0,-34,'m'],[2015,'מ-2015: שוב ראשון',0,62,'m']]]]],
['הלכו וחזרו',3,1,[['רות',0,1],['נעמי',0,1],['גולדה',0,1]]],
['לביא: הדוד הבא או הקרן הבאה?',3,1,[['לביא',1,5],['דוד',1,0],['קרן',0,3]]],
['איזו צורה יש לשם שלכם?',3,2,[['יונתן',1,4],['דוד',1,0],['קרן',0,3],['רות',0,1],['יפה',0,2],['לביא',1,5]],1]];
const X0=60,X1=1508,GAP=70;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1568,height:763},deviceScaleFactor:2});
for(const [i,[h,c,r,N,sub]] of P.entries()){const top=r>1?140:158,bot=r>1?708:690,w=(X1-X0-GAP*(c-1))/c,ph=(bot-top)/r,ns=r>1?58:c>3?76:c>2?88:100;
 const s=N.map(([n,g,k,M=[]],j)=>{const d=D.names[n][g];if(d[1]!==k)throw n;const q=dec(d[9]),right=X1-(j%c)*(w+GAP),left=right-w,y0=top+Math.floor(j/c)*ph,base=y0+ph-(r>1?66:46),ct=y0+ns+(r>1?22:sub?76:44),H=base-ct;
  return `<text x="${right}" y="${y0+ns*.86}" class="n" style="font-size:${ns}px">${n}</text>`+(sub?(r>1?`<text x="${left}" y="${y0+ns*.8}" class="y" text-anchor="end">${T[k]}</text>`:`<text x="${right}" y="${y0+ns*.86+50}" class="y">${T[k]}</text>`):'')
  +`<line x1="${left}" x2="${right}" y1="${base}" y2="${base}" stroke="#8d8d8d" stroke-width="2.5"/><path d="${q.map((v,m)=>`${m?'L':'M'}${(left+m/75*w).toFixed(1)},${(base-v*H).toFixed(1)}`).join('')}" stroke-width="${r>1?5:6.5}"/>`
  +[1949,2024].map((y,z)=>`<text x="${z?right:left}" y="${base+36}" class="t" direction="ltr" text-anchor="${z?'end':'start'}">${y}</text>`).join('')
  +M.map(([y,tx,dx,dy,a])=>{const cx=left+(y-1949)/75*w,cy=base-q[y-1949]*H;return `<circle cx="${cx}" cy="${cy}" r="11" fill="#111" stroke="#fff" stroke-width="3"/><text x="${cx+dx}" y="${cy+dy}" class="a" text-anchor="${a==='m'?'middle':'start'}">${tx}</text>`}).join('')}).join('');
 await p.setContent(`<!doctype html><meta charset=utf-8><style>${f('Fr','frank-ruhl-libre',900)}${f('As','assistant',400)}${f('As','assistant',700)}*{margin:0}body{width:1568px;height:763px;background:#fff;color:#111;direction:rtl;position:relative;overflow:hidden}
 .b{position:absolute;left:60px;right:60px;top:26px;height:8px;background:#111}h1{position:absolute;right:60px;top:48px;font:900 74px/1 Fr}svg{position:absolute;left:0;top:0}path{fill:none;stroke:#111;stroke-linejoin:round;stroke-linecap:round}
 .n{font-family:Fr;font-weight:900;fill:#111;direction:rtl}.a{font:700 46px As;fill:#111;direction:rtl}.y{font:400 40px As;fill:#444;direction:rtl}.t{font:400 30px As;fill:#666}.k{position:absolute;right:60px;bottom:18px;font:400 29px As;color:#666}</style><div class=b></div><h1>${h}</h1><svg width=1568 height=763>${s}</svg><div class=k>כל קו: כמה הורים בחרו בשם לאורך השנים, לעומת השיא שלו. יהודים, נתוני הלמ״ס.</div>`);
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${OUT}/${i+2}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
