// Share images, 1200x630: busline/preview.png (Hebrew) and busline/card.png (English page and English home row).
// Numbers come from busline/data (line 4 in Tel Aviv, towards Reading), so the image can't disagree with the page.
// usage: NODE_PATH=$(npm root -g) node src/busline/og.js <node_modules with @fontsource/rubik and @fontsource/assistant>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),NM=process.argv[2],OUT=path.join(__dirname,'../../busline');
const ff=(f,k,s,w)=>`@font-face{font-family:"${f}";font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(NM,'@fontsource',k,'files',`${k}-${s}-${w}-normal.woff2`)).toString('base64')}) format("woff2");unicode-range:${s==='hebrew'?'U+0590-05FF,U+200C-2010':'U+0000-00FF,U+2013-2014,U+2018-201D'}}`;
let F='';for(const s of ['hebrew','latin'])F+=ff('Rubik','rubik',s,900)+ff('Rubik','rubik',s,700);
const REF=2256,r=JSON.parse(fs.readFileSync(OUT+'/data/index.json')).rows.find(x=>x.ref===REF),M=JSON.parse(fs.readFileSync(`${OUT}/data/${REF%60}.json`))[REF].mor,n=Math.round(100/r.avg);
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json')));
// the real morning, 7:30 to 9:30, same rule as the page
const A=7.5*3600,Z=9.5*3600,W=1200,H=290,X=t=>((t-A)/(Z-A)*W).toFixed(1),Y=i=>(i/20*H).toFixed(1);let g='',d='';
M.forEach((b,k)=>{for(let i=0;i<20;i++)if(b[i]!=null&&b[i+1]!=null)g+=`M${X(b[i])} ${Y(i)}L${X(b[i+1])} ${Y(i+1)}`;const near=b.map((t,i)=>t!=null&&M.some((o,j)=>j!==k&&o[i]!=null&&t-o[i]<=120&&(t>o[i]||(t===o[i]&&j<k))));for(let i=0;i<20;i++)if(near[i]&&near[i+1])d+=`M${X(b[i])} ${Y(i)}L${X(b[i+1])} ${Y(i+1)}`});
const T={he:{f:'preview.png',a:`קו 4 בתל אביב: 1 מכל ${n} צמוד לקודם. והקו שלכם?`},en:{f:'card.png',a:`Line 4 in Tel Aviv: 1 in ${n} is right behind another. And yours?`}};
(async()=>{const b=await chromium.launch();for(const L of ['he','en']){const p=await b.newPage({viewport:{width:1200,height:630}});
await p.setContent(`<html dir="${L==='he'?'rtl':'ltr'}"><style>${F}*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#14161a;font-family:Rubik;overflow:hidden}
.y{background:#ffd200;height:340px;padding:38px 56px;display:flex;align-items:center;gap:44px}h1{font-weight:900;font-size:${L==='he'?74:70}px;line-height:1.06;flex:1;text-wrap:balance}p{font-weight:700;font-size:31px;text-wrap:balance;margin-top:20px;line-height:1.2}
.b{flex:none;width:210px;height:210px;background:#fff;border:9px solid #14161a;border-radius:30px;font-weight:900;font-size:150px;display:flex;align-items:center;justify-content:center}svg{display:block}</style>
<div class="y"><div style="flex:1"><h1>${S[L].h1}</h1><p>${T[L].a}</p></div><div class="b">?</div></div>
<svg width="1200" height="290" fill="none" stroke-linecap="round"><path d="${g}" stroke="#b9bec6" stroke-width="3"/><path d="${d}" stroke="#d3202a" stroke-width="6"/></svg></html>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:`${OUT}/${T[L].f}`});await p.close();console.log(T[L].f,n)}await b.close()})();
