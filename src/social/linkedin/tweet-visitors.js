// Picture for the LinkedIn post "one tweet, 12,857 people in a day".
// Data: Google Analytics, users on /nehorai/ per day, read 1 Jan 2027. Full days only.
const {chromium}=require('playwright'),fs=require('fs');
const F='/home/claude/fonts/node_modules/@fontsource/';
const face=(n,w,s)=>`@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(F+s).toString('base64')})}`;
const fonts=['hebrew','latin'].map(x=>face('FR'+x[0],800,`frank-ruhl-libre/files/frank-ruhl-libre-${x}-800-normal.woff2`)+face('AS'+x[0],600,`assistant/files/assistant-${x}-600-normal.woff2`)+face('AS'+x[0],700,`assistant/files/assistant-${x}-700-normal.woff2`)).join('');
const D=[['שבת','26.12',4],['ראשון','27.12',610],['שני','28.12',282],['שלישי','29.12',33],['רביעי','30.12',364],['חמישי','31.12',12857]];
const W=960,H=720,base=H,bw=112,step=(W-bw)/5,max=12857;
const fmt=n=>n.toLocaleString('en-US');
let s='';
D.forEach(([d,t,v],i)=>{const x=i*step,h=Math.max(v/max*(H-60),3),r=i==5;
 s+=`<rect x="${x}" y="${base-h}" width="${bw}" height="${h}" fill="${r?'#e4002b':'#111'}"/>
 <text x="${x+bw/2}" y="${base-h-16}" class="n" font-size="${r?40:32}" fill="${r?'#e4002b':'#111'}">${fmt(v)}</text>
 <text x="${x+bw/2}" y="${base+42}" class="d">${d}</text><text x="${x+bw/2}" y="${base+76}" class="t">${t}</text>`});
const note=(i,top,lines,y2)=>{const x=i*step+bw/2;return `<line x1="${x}" x2="${x}" y1="${top+lines.length*36-12}" y2="${y2}" stroke="#999" stroke-width="2"/>`+lines.map((l,k)=>`<text x="${x}" y="${top+k*36}" class="a" ${k?'':'style="font-weight:700;fill:#111"'}>${l}</text>`).join('')};
s+=note(1,480,['סרטון ב-X','על השם נהוראי'],base-610/max*(H-60)-52);
s+=note(4,370,['ציוץ בערב:','תמונה ושאלה,','בן כמה','השם שלכם?'],base-364/max*(H-60)-52);
const html=`<style>${fonts}*{margin:0}body{width:1080px;height:1350px;background:#fff;color:#111;font-family:ASh,ASl;position:relative}
.b{position:absolute;left:60px;right:60px;top:48px;height:12px;background:#111}
h1{position:absolute;right:60px;top:84px;font:800 92px/1.08 FRh,FRl;direction:rtl}h1 b{color:#e4002b;font-weight:800}
p{position:absolute;right:60px;direction:rtl;font-weight:600}
svg{position:absolute;left:60px;top:420px;overflow:visible}text{text-anchor:middle;direction:rtl;font-family:ASh,ASl;font-weight:600}
.n{font-family:FRl;font-weight:800;direction:ltr}.d{font-size:30px;font-weight:700}.t{font-size:26px;fill:#666;direction:ltr}.a{font-size:29px;fill:#444}</style>
<div class=b></div><h1>יום שלישי: 33 איש<br>יום חמישי: <b>12,857</b></h1><p style="top:304px;font-size:36px;color:#444">כמה נכנסו לעמוד השמות באתר שלי, בכל יום</p>
<svg width=${W} height=${H+90}>${s}<line x1="0" x2="${W}" y1="${base}" y2="${base}" stroke="#888" stroke-width="4"/></svg>
<p style="top:1268px;font-size:26px;color:#666">נתוני Google Analytics. העמוד עלה לאוויר ב-26 בדצמבר 2026.</p>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],type:'jpeg',quality:92});await b.close()})();
