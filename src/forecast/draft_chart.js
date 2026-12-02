// Draft of the opening chart. Run: NODE_PATH=$(npm root -g) node src/forecast/draft_chart.js
// Reads events_summary.json (written by events.py). Writes draft_chart.html and draft_chart.png (390px wide).
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const H=__dirname, S=JSON.parse(fs.readFileSync(path.join(H,'events_summary.json')));
const F=w=>fs.readFileSync(path.join(require.resolve('@fontsource/heebo/package.json'),'..','files','heebo-hebrew-'+w+'-normal.woff2')).toString('base64');
const FL=w=>fs.readFileSync(path.join(require.resolve('@fontsource/heebo/package.json'),'..','files','heebo-latin-'+w+'-normal.woff2')).toString('base64');
const W=390,Ht=330,L=14,R=14,T=26,B=40, ymax=750;
const x=d=>L+10+ (7-d)/6*(W-L-R-64), y=v=>T+(1-v/ymax)*(Ht-T-B);
const line=(a)=>a.map((v,i)=>v==null?null:[x(i+1),y(v)]).filter(Boolean).map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ');
const ai=S.models.ecmwf_aifs025_single.total, ph=S.models.ecmwf_ifs025.total, m=S.measured_total;
const pct=v=>Math.round(100*v/m);
let g='';
for(const v of [0,250,500]) g+=`<line x1="${L}" x2="${W-R}" y1="${y(v)}" y2="${y(v)}" stroke="#dcd6c8"/><text x="${L}" y="${y(v)-4}" text-anchor="end">${v}${v==500?' מ"מ':''}</text>`;
g+=`<line x1="${L}" x2="${W-R}" y1="${y(m)}" y2="${y(m)}" stroke="#1d2230" stroke-dasharray="3 3"/><text x="${W-R}" y="${y(m)-6}" text-anchor="start" class="ink">ירד בפועל: ${Math.round(m)} מ"מ</text>`;
g+=`<path d="${line(ph)}" fill="none" stroke="#8c919c" stroke-width="2.5"/><path d="${line(ai)}" fill="none" stroke="#e0482b" stroke-width="3"/>`;
for(const [a,c] of [[ph,'#8c919c'],[ai,'#e0482b']]) for(const d of [7,1]) g+=`<circle cx="${x(d)}" cy="${y(a[d-1])}" r="4" fill="${c}"/>`;
g+=`<text x="${x(7)+8}" y="${y(ai[6])-10}" class="hi" text-anchor="end">${pct(ai[6])}% מהגשם</text>`;
g+=`<text x="${x(7)+8}" y="${y(ph[6])+18}" class="gr" text-anchor="end">${pct(ph[6])}%</text>`;
g+=`<text x="${x(1)+8}" y="${y(ai[0])+5}" class="hi" text-anchor="end">${pct(ai[0])}%</text>`;
g+=`<text x="${x(1)+8}" y="${y(ph[0])+5}" class="gr" text-anchor="end">${pct(ph[0])}%</text>`;
for(const d of [7,5,3,1]) g+=`<text x="${d==7?L:x(d)}" y="${Ht-B+18}" text-anchor="${d==7?'end':'middle'}">${d==7?'שבוע לפני':d==1?'יום לפני':d+' ימים'}</text>`;
const html=`<!doctype html><html lang="he" dir="rtl"><meta charset="utf8"><style>
@font-face{font-family:Heebo;font-weight:400;src:url(data:font/woff2;base64,${F(400)}) format('woff2');unicode-range:U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F}
@font-face{font-family:Heebo;font-weight:700;src:url(data:font/woff2;base64,${F(700)}) format('woff2');unicode-range:U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F}
@font-face{font-family:Heebo;font-weight:400;src:url(data:font/woff2;base64,${FL(400)}) format('woff2')}
@font-face{font-family:Heebo;font-weight:700;src:url(data:font/woff2;base64,${FL(700)}) format('woff2')}
body{margin:0;background:#f6f3ec;color:#1d2230;font-family:Heebo,sans-serif}
.fig{width:390px;padding:18px 0 10px;box-sizing:border-box}
h3{font-size:19px;line-height:1.3;margin:0 14px 8px;font-weight:700}
.key{display:flex;gap:14px;margin:0 14px 2px;font-size:13px;color:#3c4458}.key i{display:inline-block;width:14px;height:3px;vertical-align:middle;margin-inline-end:5px}
svg{direction:ltr;display:block}svg text{font-family:Heebo,sans-serif;font-size:12px;fill:#6a6f7c;direction:rtl;unicode-bidi:plaintext}
svg .hi{fill:#e0482b;font-weight:700;font-size:14px}svg .gr{fill:#6a6f7c;font-weight:700;font-size:14px}svg .ink{fill:#1d2230;font-weight:700}
.draft{font-size:11px;color:#6a6f7c;margin:4px 14px 0}
</style><div class="fig"><h3>שבוע לפני הסערה, מודל ה-AI כבר ראה ${pct(ai[6])}% מהגשם. המודל הפיזיקלי ראה ${pct(ph[6])}%</h3>
<div class="key"><span><i style="background:#e0482b"></i>מודל AI (AIFS)</span><span><i style="background:#8c919c"></i>מודל פיזיקלי (IFS)</span></div>
<svg width="${W}" height="${Ht}" viewBox="0 0 ${W} ${Ht}">${g}</svg>
<div class="draft">טיוטה. חמש סערות בחורף 2025-26, תל אביב, ירושלים ובאר שבע, סך הכל.</div></div></html>`;
fs.writeFileSync(path.join(H,'draft_chart.html'),html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:500},deviceScaleFactor:2});
await p.goto('file://'+path.join(H,'draft_chart.html'));await p.waitForTimeout(400);
console.log('overflow',await p.evaluate(()=>document.documentElement.scrollWidth));
await (await p.$('.fig')).screenshot({path:path.join(H,'draft_chart.png')});await b.close()})();
