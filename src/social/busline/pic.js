// X picture 1080x1350 for the "find your line" post. Numbers come from the page's own data, both directions averaged.
// usage: NODE_PATH=$(npm root -g) node src/social/busline/pic.js <index.json> <node_modules with @fontsource/rubik> <out.png>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),[,,IDX,NM,OUT]=process.argv;
const PICK=[['תל אביב','תל אביב יפו','4'],['ביתר עילית','ביתר עילית','1'],['הקריות','קרית מוצקין','3','מטרונית, קו 3'],['ירושלים','ירושלים','18']];
const D=JSON.parse(fs.readFileSync(IDX)).rows;
// average of the line's directions, like the page's ranking; a line with several routes (v) is refused
const rows=PICK.map(([lab,c,n,sub])=>{const g=D.find(x=>x.num===n&&x.ca[0]===c&&x.cb[0]===c).g,r=D.filter(x=>x.g===g&&x.num===n);if(r.some(x=>x.v))throw Error('several routes '+c+n);const a=r.reduce((t,x)=>t+x.avg,0)/r.length;console.log(lab,n,r.map(x=>x.avg+'/'+x.days+'d'),a);return{lab,n,sub:sub||'קו '+n,k:Math.round(100/a)}});
const ff=(s,w)=>`@font-face{font-family:R;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(NM,'@fontsource/rubik/files',`rubik-${s}-${w}-normal.woff2`)).toString('base64')});unicode-range:${s==='hebrew'?'U+0590-05FF':'U+0000-00FF'}}`;
let F='';for(const s of ['hebrew','latin'])for(const w of [500,700,900])F+=ff(s,w);
const bus=(x,c,n)=>`<g transform="translate(${x} 0)"><rect width="96" height="58" rx="10" fill="${c}"/><text x="48" y="40" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">${n}</text><circle cx="24" cy="60" r="10" fill="${c}" stroke="#fff" stroke-width="4"/><circle cx="72" cy="60" r="10" fill="${c}" stroke="#fff" stroke-width="4"/></g>`;
const row=(r)=>`<div class="r"><div class="l">${r.lab}<small>${r.sub}</small></div><svg width="224" height="76">${bus(0,'#d3202a',r.n)}${bus(116,'#14161a',r.n)}</svg><div class="k">1 מכל ${r.k}</div></div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.setContent(`<html dir="rtl"><style>${F}*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#fff;color:#14161a;font-family:R;display:flex;flex-direction:column}
.y{background:#ffd200;padding:56px 64px 48px}h1{font-weight:900;font-size:92px;line-height:1.04}p{font-weight:700;font-size:38px;margin-top:20px}
.r{flex:1;display:flex;align-items:center;gap:36px;margin:0 64px;border-bottom:3px solid #e2e4e8}.l{flex:1;font-weight:700;font-size:46px;line-height:1.15}.l small{display:block;font-weight:500;font-size:36px;color:#454a53}.k{width:330px;text-align:left;font-weight:900;font-size:82px;white-space:nowrap}text{font-family:R}
.me{flex:1.15;background:#14161a;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font-weight:900;font-size:76px}.me b{background:#fff;color:#14161a;width:128px;height:128px;border-radius:22px;display:flex;align-items:center;justify-content:center;font-size:96px}</style>
<div class="y"><h1>כמה פעמים הקו שלכם מגיע בזוגות?</h1><p>כל כמה אוטובוסים אחד מגיע צמוד לקודם</p></div>${rows.map(row).join('')}<div class="me"><span>והקו שלכם?</span><b>?</b></div></html>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:OUT});await b.close()})();
