// Renders a share image: daily site visits by source, direct (likely WhatsApp) highlighted.
// Usage: node chart.js <fontsource node_modules dir>   -> streams-traffic-he.png, streams-traffic-en.png
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const D=__dirname;
const NM=process.argv[2];const d=JSON.parse(fs.readFileSync(path.join(D,'data.json')));
const font=(sub,w)=>`@font-face{font-family:Heebo;font-weight:${w};${sub=='latin'?'unicode-range:U+0000-00FF,U+2013-2019;':''}src:url(data:font/woff2;base64,${fs.readFileSync(path.join(NM,'@fontsource/heebo/files/heebo-'+sub+'-'+w+'-normal.woff2')).toString('base64')})}`;
const FF=[400,500,700,800].map(w=>font('hebrew',w)+font('latin',w)).join('');
const HI='#14964b',GR='#cfd2d6',INK='#1a1a1a',MUTE='#6b6f76';
const T={
 he:{dir:'rtl',lang:'he',
  kick:'לאן הולך הגשם שלכם? · מאיפה הגיעו הקוראים',
  title:'4 מכל 5 כניסות הגיעו בלי מקור. כך נראה שיתוף בוואטסאפ',
  sub:'כניסות לאתר ביום, לפי מקור. 26 בנובמבר עד 9 בדצמבר 2026',
  lgA:'בלי מקור (ישיר), כנראה וואטסאפ',lgB:'רשתות חברתיות וחיפוש',
  a1:'3 בדצמבר: הכתבה עולה',a2:['1,635 כניסות בלי מקור','ביום אחד'],
  months:['נוב׳','דצמ׳'],
  note:'<b>רק 15 מכ־8,200 הכניסות הישירות</b> נפתחו בתוך הדפדפן של אינסטגרם או פייסבוק. כל השאר נפתחו בכרום, ספארי או סמסונג, כמו קישור שנשלח בוואטסאפ או בהודעה.',
  foot:'וואטסאפ הוא הסקה, לא מדידה: גוגל אנליטיקס לא רואה וואטסאפ, וקישור משם נספר כ״ישיר״. מקור: Google Analytics של האתר.'},
 en:{dir:'ltr',lang:'en',
  kick:'Where Does Your Rain Go? · Where readers came from',
  title:'4 in 5 visits came with no source. That is what WhatsApp sharing looks like',
  sub:'Site visits per day, by source. 26 Nov to 9 Dec 2026',
  lgA:'No source (direct), likely WhatsApp',lgB:'Social networks and search',
  a1:'3 Dec: story goes live',a2:['1,635 visits with no source','in one day'],
  months:['Nov','Dec'],
  note:'<b>Only 15 of about 8,200 direct visits</b> opened inside the Instagram or Facebook app browser. The rest opened in Chrome, Safari or Samsung Internet, the way a link sent on WhatsApp or by text opens.',
  foot:'WhatsApp is inferred, not measured: Google Analytics cannot see WhatsApp, so a link from there counts as "direct". Source: the site\'s Google Analytics.'}
};
function svg(L){
 const W=820,H=430,ml=54,mr=10,mt=20,mb=44,n=d.days.length,pw=W-ml-mr,ph=H-mt-mb,max=2000;
 const bw=pw/n,gap=bw*0.22,y=v=>mt+ph-v/max*ph,x=i=>ml+i*bw+gap/2;let s='';
 for(const v of [0,500,1000,1500,2000]){s+=`<line x1="${ml}" x2="${W-mr}" y1="${y(v)}" y2="${y(v)}" stroke="${v?'#e6e7e9':'#9a9ea5'}" stroke-width="1"/><text x="${ml-8}" y="${y(v)+5}" text-anchor="end" font-size="14" fill="${MUTE}" direction="ltr">${v.toLocaleString('en-US')}</text>`}
 d.days.forEach((day,i)=>{const a=d.direct[i],b=d.social[i]+d.search[i]+d.other[i];
  s+=`<rect x="${x(i)}" y="${y(a)}" width="${bw-gap}" height="${y(0)-y(a)}" fill="${HI}"/>`;
  s+=`<rect x="${x(i)}" y="${y(a+b)}" width="${bw-gap}" height="${y(a)-y(a+b)}" fill="${GR}"/>`;
  const dd=+day.slice(8);s+=`<text x="${x(i)+(bw-gap)/2}" y="${H-mb+20}" text-anchor="middle" font-size="14" fill="${MUTE}" direction="ltr">${dd}</text>`;
  if(i==0||day.endsWith('-01'))s+=`<text x="${x(i)+(bw-gap)/2}" y="${H-mb+39}" text-anchor="middle" font-size="13" font-weight="700" fill="${MUTE}">${L.months[i==0?0:1]}</text>`;
 });
 // annotations on the data
 const i3=7,i4=8,cx3=x(i3)+(bw-gap)/2,cx4=x(i4)+(bw-gap)/2,top3=y(d.direct[i3]+d.social[i3]+d.search[i3]+d.other[i3]),top4=y(d.direct[i4]+d.social[i4]+d.search[i4]+d.other[i4]);
 const rtl=L.dir=='rtl',ya=y(820);
 s+=`<line x1="${cx3}" x2="${cx3}" y1="${top3-6}" y2="${ya-4}" stroke="${INK}" stroke-width="1"/>`;
 s+=`<text x="${cx3+6}" y="${ya+1}" direction="${L.dir}" text-anchor="${rtl?'start':'end'}" font-size="15" font-weight="500" fill="${INK}" transform="translate(-12,0)">${L.a1}</text>`;
 s+=`<text x="${x(i4)+bw-gap+8}" y="${top4+12}" direction="${L.dir}" text-anchor="${rtl?'end':'start'}" font-size="16" font-weight="700" fill="${HI}">${L.a2[0]}</text>`;
 s+=`<text x="${x(i4)+bw-gap+8}" y="${top4+32}" direction="${L.dir}" text-anchor="${rtl?'end':'start'}" font-size="15" fill="${INK}">${L.a2[1]}</text>`;
 return `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" direction="ltr" style="direction:ltr">${s}</svg>`;
}
function html(L){return `<!doctype html><html lang="${L.lang}" dir="${L.dir}"><head><meta charset="utf-8"><style>${FF}
*{margin:0;padding:0;box-sizing:border-box}body{width:900px;background:#fff;color:${INK};font-family:Heebo,sans-serif}
.w{padding:40px 40px 34px}.k{font-size:15px;font-weight:700;color:${MUTE};letter-spacing:.02em;margin-bottom:10px}
h1{text-wrap:balance;font-size:34px;line-height:1.18;font-weight:800;margin-bottom:10px}.s{font-size:17px;color:${MUTE};margin-bottom:16px}
.lg{display:flex;gap:26px;font-size:16px;margin-bottom:8px}.lg span{display:inline-flex;align-items:center;gap:8px}.lg i{width:14px;height:14px;display:inline-block}
.c{direction:ltr}.n{font-size:18px;line-height:1.5;margin-top:14px;padding-top:14px;border-top:1px solid #e6e7e9}.n b{color:${HI}}
.f{font-size:13.5px;line-height:1.5;color:${MUTE};margin-top:12px}</style></head><body><div class="w">
<div class="k">${L.kick}</div><h1>${L.title}</h1><div class="s">${L.sub}</div>
<div class="lg"><span><i style="background:${HI}"></i>${L.lgA}</span><span><i style="background:${GR}"></i>${L.lgB}</span></div>
<div class="c">${svg(L)}</div><div class="n">${L.note}</div><div class="f">${L.foot}</div></div></body></html>`}
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:900,height:600},deviceScaleFactor:2});
for(const k of ['he','en']){const f=path.join(D,'chart-'+k+'.html');fs.writeFileSync(f,html(T[k]));await pg.goto('file://'+f);await pg.waitForTimeout(400);
 await pg.screenshot({path:path.join(D,'streams-traffic-'+k+'.png'),fullPage:true});}
await b.close();console.log('ok')})();
