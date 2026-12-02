// Share image options for Yonatan to pick from. Writes /tmp/og/opt-A..D.png. Not part of the build.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const FD='/home/claude/fonts/node_modules/@fontsource/',SITE=path.join(__dirname,'../../geddes/index.html'),OUT='/tmp/og';
const ff=(fam,pkg,sub,w)=>'@font-face{font-family:"'+fam+'";font-weight:'+w+';src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(FD,pkg,'files',pkg+'-'+sub+'-'+w+'-normal.woff2')).toString('base64')+')}';
let FF='';for(const sub of ['hebrew','latin']){for(const w of [400,500,700])FF+=ff('Heebo','heebo',sub,w);FF+=ff('Plex','ibm-plex-sans-hebrew',sub,700)}
const CSS=`${FF}*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fff;color:#1c1f24;font-family:Heebo;position:relative;overflow:hidden}
.k{font-weight:700;font-size:20px;letter-spacing:.04em;color:#b04c18}.t{font-family:Plex;font-weight:700;line-height:1.14}.s{color:#4b5563;line-height:1.35}
.map{position:absolute;overflow:hidden}.map img{display:block;width:100%;height:100%}.or{color:#d9652a}`;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();
async function shot(w,h,cam,mode){const m=await b.newPage({viewport:{width:1300,height:900},deviceScaleFactor:2});await m.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
 await m.goto('file://'+SITE);await m.addStyleTag({content:FF+`#stage{width:${w}px!important;height:${h}px!important;max-width:none!important;border-radius:0!important}.zb,#hint,#card{display:none!important}.wrap,main,body{max-width:none!important}`});
 await m.evaluate(()=>document.fonts.ready);await m.evaluate(([cam,mode])=>{window.dispatchEvent(new Event('resize'));if(mode)window.geddesMap.setMode(mode);window.geddesMap.fly(cam,0)},[cam,mode]);await m.waitForTimeout(800);
 const u='data:image/png;base64,'+(await (await m.$('#stage canvas')).screenshot()).toString('base64');await m.close();return u}
const page=await b.newPage({viewport:{width:1200,height:630}});
async function out(name,html){await page.setContent('<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+html+'</body></html>');await page.evaluate(()=>document.fonts.ready);await page.waitForTimeout(300);await page.screenshot({path:path.join(OUT,name)})}
const TITLE='חיפשתי גינה ללכת אליה עם הילדה.<br>מצאתי כמה היא שווה';
// A: the number leads
const mA=await shot(560,578,{x:-235,y:-60,s:0.23});
await out('opt-A.png',`<div style="position:absolute;top:44px;right:52px;width:540px"><div class="k">סיפור בנתונים · תל אביב</div>
<div class="t" style="font-size:40px;margin-top:14px">${TITLE}</div>
<div style="font-family:Plex;font-weight:700;font-size:150px;line-height:1;margin-top:26px;color:#d9652a;direction:ltr;text-align:right">+5.5%</div>
<div class="s" style="font-size:27px;margin-top:8px;color:#1c1f24">לדירה שנמצאת עד 50 מטר מגינה.<br>מטר אחרי: כלום.</div>
<div class="s" style="font-size:19px;margin-top:18px">12,179 דירות · 64 בלוקים · 29 גינות</div></div>
<div class="map" style="top:26px;left:28px;width:560px;height:578px;border-radius:14px"><img src="${mA}"></div>`);
// B: full map, title box, three numbers
const mB=await shot(1200,630,{x:-150,y:-60,s:0.42});
const chip=(n,t,hi)=>`<div style="background:#fff;border-radius:12px;padding:12px 18px;box-shadow:0 2px 14px rgba(0,0,0,.16);border-top:5px solid ${hi?'#d9652a':'#1c1f24'}"><div style="font-family:Plex;font-weight:700;font-size:46px;line-height:1;color:${hi?'#b04c18':'#1c1f24'};direction:ltr;text-align:right">${n}</div><div style="font-size:19px;color:#4b5563;margin-top:6px;white-space:nowrap">${t}</div></div>`;
await out('opt-B.png',`<div class="map" style="inset:0"><img src="${mB}"></div>
<div style="position:absolute;top:36px;right:36px;width:560px;background:#fff;border-radius:16px;padding:26px 30px;box-shadow:0 4px 24px rgba(0,0,0,.2)"><div class="k">סיפור בנתונים · תל אביב</div><div class="t" style="font-size:44px;margin-top:12px">${TITLE}</div></div>
<div style="position:absolute;bottom:36px;right:36px;display:flex;gap:14px">${chip('27 / 64','בלוקים קיבלו גינה')}${chip('+5.5%','למי שגר ממש עליה',1)}${chip('19%','מהבניינים קרובים מספיק')}</div>`);
// C: the chart leads
const P=JSON.parse(fs.readFileSync(path.join(__dirname,'prices.json'),'utf8'));const W=600,PL=20,B=330,T=40,lo=-4.5,hi=11,Y=v=>B-(v-lo)/(hi-lo)*(B-T),cw=(W-PL)/4,lab=['עד 50','50 עד 100','100 עד 150','150 ויותר'];
let svg=`<svg viewBox="0 0 ${W} 400" style="position:absolute;left:36px;top:150px;width:600px;height:400px;direction:ltr"><line x1="${PL}" x2="${W}" y1="${Y(0)}" y2="${Y(0)}" stroke="#1c1f24"/>`;
P.bands.concat([{pct:0,ref:1}]).forEach((d,i)=>{const x=PL+cw*(i+.5),f=i==0;if(!d.ref)svg+=`<line x1="${x}" x2="${x}" y1="${Y(d.hi)}" y2="${Y(d.lo)}" stroke="${f?'#e7a57e':'#c3c8d1'}" stroke-width="5" stroke-linecap="round"/>`;
 svg+=`<circle cx="${x}" cy="${Y(d.pct)}" r="${f?16:11}" fill="${f?'#d9652a':d.ref?'#fff':'#9aa0aa'}" stroke="${d.ref?'#9aa0aa':'#fff'}" stroke-width="3"/>`;
 svg+=f?`<text x="${x+26}" y="${Y(d.pct)+14}" font-family="Plex" font-weight="700" font-size="44" fill="#b04c18">+${d.pct}%</text>`:d.ref?'':`<text x="${x+18}" y="${Y(d.pct)+7}" font-size="22" fill="#6b7280">+${d.pct}%</text>`;
 svg+=`<text x="${x}" y="${B+34}" font-size="22" fill="#1c1f24" text-anchor="middle" style="direction:rtl">${lab[i]}</text>`});
svg+=`<text x="${PL+(W-PL)/2}" y="${B+64}" font-size="19" fill="#6b7280" text-anchor="middle" style="direction:rtl">מרחק מגינה, במטרים</text></svg>`;
await out('opt-C.png',`<div style="position:absolute;top:50px;right:52px;width:470px"><div class="k">סיפור בנתונים · תל אביב</div><div class="t" style="font-size:46px;margin-top:16px">${TITLE}</div>
<div class="s" style="font-size:26px;margin-top:22px">גינה שווה כסף, אבל רק למי שגר ממש עליה. 12,179 דירות בבלוקים של תוכנית גדס.</div></div>
<div style="position:absolute;left:36px;top:60px;width:600px;font-size:24px;font-weight:700;text-align:center">כמה יותר שילמו על דירה, לפי המרחק מהגינה</div>${svg}`);
// D: one garden up close, houses colored by distance
const cam={x:-204,y:-693,s:1.55},mD=await shot(640,630,cam,'dist');const r=(Math.sqrt(1340/Math.PI)+50)*cam.s;
await out('opt-D.png',`<div class="map" style="top:0;left:0;width:640px;height:630px"><img src="${mD}"><svg style="position:absolute;inset:0" viewBox="0 0 640 630"><circle cx="320" cy="315" r="${r}" fill="none" stroke="#1c1f24" stroke-width="3" stroke-dasharray="9 7"/></svg>
<div style="position:absolute;left:${320-70}px;top:${315-r-46}px;width:140px;text-align:center;background:#1c1f24;color:#fff;border-radius:8px;padding:5px 0;font-size:20px;font-weight:700">50 מטר</div></div>
<div style="position:absolute;top:50px;right:48px;width:470px"><div class="k">סיפור בנתונים · תל אביב</div><div class="t" style="font-size:44px;margin-top:16px">${TITLE}</div>
<div style="font-size:30px;margin-top:30px;line-height:1.4"><b class="or" style="font-family:Plex;font-size:40px">בתוך העיגול: 5.5%+</b><br>מחוץ לו: כלום.</div>
<div class="s" style="font-size:21px;margin-top:22px">גינת רות, תל אביב. אחת מ-29 גינות הבלוק של תוכנית גדס מ-1925.</div></div>`);
// contact sheet
const U=f=>'data:image/png;base64,'+fs.readFileSync(path.join(OUT,f)).toString('base64');
const sheet=await b.newPage({viewport:{width:1240,height:1400}});
await sheet.setContent(`<body style="margin:0;background:#e9ebef;font:700 26px Arial;padding:20px;display:grid;grid-template-columns:1fr 1fr;gap:20px">${['A','B','C','D'].map(k=>`<div>${k}<img src="${U('opt-'+k+'.png')}" style="display:block;width:100%;margin-top:6px"></div>`).join('')}</body>`);
await sheet.screenshot({path:path.join(OUT,'sheet.png'),fullPage:true});
await b.close();console.log('ok')})();
