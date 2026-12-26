// Captions and end card for the Play mode reel (24 Dec 2026), used by cut_play.py.
// usage: node overlays.js <out dir> [45]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2], R45 = process.argv[3] === '45';
const W = 1080, H = R45 ? 1350 : 1920;
const F = '/home/claude/fonts/node_modules/@fontsource/heebo/files/';
const b64 = f => fs.readFileSync(F + f).toString('base64');
const TX = process.env.TXJSON ? JSON.parse(fs.readFileSync(process.env.TXJSON)) : {
  a1: ['קבלו את נתב״ג ב-3D'],
  a2: ['המטוסים אמיתיים. בזמן אמת'],
  b: ['לחצו על מטוס: לאן הוא טס?'],
  c: ['מכל שדה התעופה ועד שער העלייה למטוס'],
  d: ['ובלילה האורות נדלקים'],
  e: ['וגם אירועי עבר על המפה'],
};
const css = `@font-face{font-family:H;font-weight:800;src:url(data:font/woff2;base64,${b64('heebo-hebrew-800-normal.woff2')})}
@font-face{font-family:H;font-weight:800;src:url(data:font/woff2;base64,${b64('heebo-latin-800-normal.woff2')});unicode-range:U+0000-00FF}
@font-face{font-family:H;font-weight:500;src:url(data:font/woff2;base64,${b64('heebo-hebrew-500-normal.woff2')})}
@font-face{font-family:H;font-weight:500;src:url(data:font/woff2;base64,${b64('heebo-latin-500-normal.woff2')});unicode-range:U+0000-00FF}
html,body{margin:0;background:transparent}body{width:${W}px;height:${H}px;font-family:H;direction:rtl;position:relative}
.t{position:absolute;top:${R45 ? 990 : 1270}px;left:0;right:0;text-align:center}
.t span{display:inline-block;background:rgba(10,16,30,.88);color:#fff;font-weight:800;font-size:62px;line-height:1.2;padding:16px 34px 20px;border-radius:22px;max-width:960px}
.s{position:absolute;top:${R45 ? 190 : 1544}px;left:0;right:0;text-align:center}
.s span{display:inline-block;background:rgba(10,16,30,.8);color:#dfe6f5;font-weight:500;font-size:30px;padding:6px 20px 8px;border-radius:12px}
.end{position:absolute;inset:0;background:#0b1326;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;color:#fff}
.end .h{font-weight:800;font-size:84px;line-height:1.15;text-align:center}
.end .u{direction:ltr;font-weight:800;font-size:50px;color:#f2b632}
.end .f{font-weight:500;font-size:44px;color:#dfe6f5}`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  for (const k in TX) {
    await p.setContent(`<style>${css}</style><div class=t ${TX[k][2] ? 'style="top:'+(R45 ? 230 : 510)+'px"' : ''}><span>${TX[k][0]}</span></div>${TX[k][1] ? `<div class=s><span>${TX[k][1]}</span></div>` : ''}`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, k + '.png'), omitBackground: true });
  }
  await p.setContent(`<style>${css}</style><div class=end><div class=h>${process.env.ENDCARD || 'את מי תזמינו<br>לתל אביב?'}</div><div class=u>bengurion.yonatanback.com</div><div class=f>בחינם, בלי הרשמה</div></div>`);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(out, 'end.png') });
  await b.close();
})();
