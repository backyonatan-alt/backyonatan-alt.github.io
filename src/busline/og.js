// Share images, 1200x630: busline/preview.png (Hebrew) and busline/card.png (English page and English home row).
// Numbers come from busline/data (line 4 in Tel Aviv, towards Reading), so the image can't disagree with the page.
// usage: NODE_PATH=$(npm root -g) node src/busline/og.js <node_modules with @fontsource/rubik and @fontsource/assistant>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),NM=process.argv[2],OUT=path.join(__dirname,'../../busline');
const ff=(f,k,s,w)=>`@font-face{font-family:"${f}";font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(NM,'@fontsource',k,'files',`${k}-${s}-${w}-normal.woff2`)).toString('base64')}) format("woff2");unicode-range:${s==='hebrew'?'U+0590-05FF,U+200C-2010':'U+0000-00FF,U+2013-2014,U+2018-201D'}}`;
let F='';for(const s of ['hebrew','latin'])F+=ff('Rubik','rubik',s,900)+ff('Rubik','rubik',s,700);
const REF=2256,r=JSON.parse(fs.readFileSync(OUT+'/data/index.json')).rows.find(x=>x.ref===REF),n=Math.round(100/r.avg);
const S=JSON.parse(fs.readFileSync(path.join(__dirname,'strings.json')));
const T={he:{f:'preview.png',a:`קו 4 בתל אביב: 1 מכל ${n} צמוד לקודם. והקו שלכם?`},en:{f:'card.png',a:`Line 4 in Tel Aviv: 1 in ${n} is right behind another. And yours?`}};
// the page's own picture of a pair: a stop, two buses, two minutes or less between them
const bus=(x,c)=>`<rect x="${x}" y="100" width="210" height="104" rx="20" fill="${c}"/><circle cx="${x+50}" cy="208" r="19" fill="${c}" stroke="#fff" stroke-width="6"/><circle cx="${x+160}" cy="208" r="19" fill="${c}" stroke="#fff" stroke-width="6"/><text x="${x+105}" y="172" text-anchor="middle" fill="#fff" font-size="58">4</text>`;
const scene=L=>`<svg width="1200" height="290" font-family="Rubik" font-weight="700"><path d="M0 230H1200" stroke="#d6d9de" stroke-width="10"/><path d="M1010 90V226" stroke="#14161a" stroke-width="9"/><rect x="962" y="16" width="96" height="78" rx="14" fill="#ffd200" stroke="#14161a" stroke-width="7"/><text x="1010" y="72" text-anchor="middle" font-size="44" fill="#14161a">4</text>${bus(690,'#14161a')}${bus(390,'#d3202a')}<path d="M495 86V64H795V86" fill="none" stroke="#d3202a" stroke-width="6"/><text x="645" y="46" text-anchor="middle" font-size="38" fill="#d3202a" direction="${L==='he'?'rtl':'ltr'}">${S[L].gap_p}</text></svg>`;
(async()=>{const b=await chromium.launch();for(const L of ['he','en']){const p=await b.newPage({viewport:{width:1200,height:630}});
await p.setContent(`<html dir="${L==='he'?'rtl':'ltr'}"><style>${F}*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#14161a;font-family:Rubik;overflow:hidden}
.y{background:#ffd200;height:340px;padding:38px 56px;display:flex;align-items:center;gap:44px}h1{font-weight:900;font-size:${L==='he'?74:70}px;line-height:1.06;flex:1;text-wrap:balance}p{font-weight:700;font-size:31px;text-wrap:balance;margin-top:20px;line-height:1.2}
.b{flex:none;width:210px;height:210px;background:#fff;border:9px solid #14161a;border-radius:30px;font-weight:900;font-size:150px;display:flex;align-items:center;justify-content:center}svg{display:block}</style>
<div class="y"><div style="flex:1"><h1>${S[L].h1}</h1><p>${T[L].a}</p></div><div class="b">?</div></div>
${scene(L)}</html>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:`${OUT}/${T[L].f}`});await p.close();console.log(T[L].f,n)}await b.close()})();
