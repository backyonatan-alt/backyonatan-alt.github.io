// LEGO pile reel (silent draft, his voice goes on later).
// Frames are drawn in a page and screenshotted one by one, then joined with ffmpeg.
// usage: node reel.js <site root url, e.g. http://localhost:8765> <out.mp4> [45]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const BASE = process.argv[2], OUT = process.argv[3], R45 = process.argv[4] === '45';
const W = 1080, H = R45 ? 1350 : 1920, FPS = 30, DUR = 29.8;
const F = '/home/claude/fonts/node_modules/@fontsource/heebo/files/';
const b64 = f => fs.readFileSync(F + f).toString('base64');
const THUMBS = fs.readdirSync(process.env.THUMBDIR).filter(f => f.endsWith('.jpg') && +f.slice(0, 4) < 7000).sort(); // first shoot only: 146 photos
const css = `@font-face{font-family:H;font-weight:800;src:url(data:font/woff2;base64,${b64('heebo-hebrew-800-normal.woff2')})}
@font-face{font-family:H;font-weight:800;src:url(data:font/woff2;base64,${b64('heebo-latin-800-normal.woff2')});unicode-range:U+0000-00FF}
@font-face{font-family:H;font-weight:500;src:url(data:font/woff2;base64,${b64('heebo-hebrew-500-normal.woff2')})}
@font-face{font-family:H;font-weight:500;src:url(data:font/woff2;base64,${b64('heebo-latin-500-normal.woff2')});unicode-range:U+0000-00FF}
*{box-sizing:border-box}html,body{margin:0}body{width:${W}px;height:${H}px;overflow:hidden;background:#2a1f16;font-family:H;direction:rtl;position:relative}
.sc{position:absolute;inset:0;overflow:hidden;opacity:0}
.img{position:absolute;inset:0;background-size:cover;background-position:center}
.pill{position:absolute;left:0;right:0;text-align:center;top:${R45 ? 50 : 250}px;z-index:5}
.pill span{display:inline-block;background:#ffcf00;color:#1b1b1b;font-weight:800;font-size:${R45 ? 64 : 72}px;line-height:1.15;padding:16px 36px 22px;border-radius:18px;border:5px solid #1b1b1b;max-width:980px;box-shadow:0 8px 0 #1b1b1b}
.sub{position:absolute;left:0;right:0;text-align:center;z-index:5}
.sub span{display:inline-block;background:rgba(20,15,10,.88);color:#fff;font-weight:800;font-size:${R45 ? 44 : 50}px;line-height:1.2;padding:12px 28px 16px;border-radius:14px;max-width:960px}
.grid{position:absolute;display:flex;flex-wrap:wrap;direction:ltr}
.grid div{background-size:cover;background-position:center;opacity:0;transform:scale(.6);border:2px solid #2a1f16}
.ph{position:absolute;background-size:cover;background-position:center;border:6px solid #fff;border-radius:10px;box-shadow:0 10px 30px rgba(0,0,0,.5)}
.arrow{position:absolute;left:0;right:0;text-align:center;color:#ffcf00;font-weight:800;font-size:110px;line-height:1}
.price{position:absolute;left:0;right:0;text-align:center;z-index:5;direction:ltr}
.price span{display:inline-block;background:#ffcf00;color:#1b1b1b;font-weight:800;font-size:${R45 ? 120 : 150}px;padding:6px 40px 14px;border-radius:20px;border:6px solid #1b1b1b;box-shadow:0 10px 0 #1b1b1b}
.end{background:#ffcf00;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${R45 ? 34 : 50}px;text-align:center}
.end .h{font-weight:800;font-size:${R45 ? 92 : 104}px;line-height:1.1;color:#1b1b1b;padding:0 60px}
.end .c{font-weight:800;font-size:${R45 ? 54 : 60}px;color:#1b1b1b;background:#fff;border:5px solid #1b1b1b;border-radius:16px;padding:10px 30px 16px}
.end .u{direction:ltr;font-weight:800;font-size:${R45 ? 50 : 56}px;color:#1b1b1b;opacity:.85}
.studs{position:absolute;left:0;right:0;height:70px;display:flex;justify-content:space-around;padding:0 40px}
.studs i{width:90px;height:44px;border-radius:50%;background:#ffd84a;border:4px solid #1b1b1b;margin-top:13px}`;
const im = p => `url(${BASE}/minifigs/img/${p})`;
// grid size: fit all thumbnails between the title and the subtitle
const top = R45 ? 220 : 470, bot = R45 ? 1190 : 1580, avail = bot - top;
let cols = 6; while (Math.ceil(THUMBS.length / cols) * (W - 40) / cols > avail) cols++;
const cell = Math.floor((W - 40) / cols), rows = Math.ceil(THUMBS.length / cols);
const gx = Math.round((W - cols * cell) / 2), gy = Math.round(top + (avail - rows * cell) / 2);
const phS = R45 ? 380 : 440, afS = R45 ? 520 : 660;
const swap = (id, a, b, after, tx) => `<div class=sc id=${id}><div class=img style="background-image:${im('pile.jpg')};filter:blur(18px) brightness(.45)"></div>
 <div class=pill><span>${tx}</span></div>
 <div class=ph style="width:${phS}px;height:${phS}px;left:${W / 2 + 15}px;top:${R45 ? 250 : 520}px;background-image:${im('l/' + a + '.jpg')}"></div>
 <div class=ph style="width:${phS}px;height:${phS}px;left:${W / 2 - 15 - phS}px;top:${R45 ? 250 : 520}px;background-image:${im('l/' + b + '.jpg')}"></div>
 <div class="ph af" style="width:${afS}px;height:${afS}px;left:${(W - afS) / 2}px;top:${R45 ? 250 + phS + 70 : 520 + phS + 140}px;background-image:${im('sw/' + after + '.jpg')}"></div>
 <div class=arrow style="top:${R45 ? 250 + phS - 20 : 520 + phS + 10}px">↓</div></div>`;
const html = `<style>${css}</style>
<div class=sc id=A><div class=img id=Ai style="background-image:${im('pile.jpg')}"></div>
 <div class=pill><span>ערימת הלגו הזו<br>שווה 970 שקל</span></div></div>
<div class=sc id=B><div class=img style="background-image:${im('pile.jpg')};filter:blur(18px) brightness(.45)"></div>
 <div class=pill><span>צילמתי 146 תמונות</span></div>
 <div class=grid id=G style="left:${gx}px;top:${gy}px;width:${cols * cell}px">${THUMBS.map(t => `<div style="width:${cell}px;height:${cell}px;background-image:${im('t/' + t)}"></div>`).join('')}</div>
 <div class=sub style="top:${bot + 30}px"><span>דמות אחת בכל תמונה,<br>ונתתי ל-Claude לעבור עליהן</span></div></div>
<div class=sc id=C0><div class=img style="background-image:${im('pile.jpg')};filter:blur(18px) brightness(.45)"></div>
 <div class=pill><span>התברר שרוב הדמויות<br>לבשו חלקים של מישהו אחר</span></div>
 <div class=sub style="top:${R45 ? 1150 : 1500}px"><span>73 מתוך 127 דמויות</span></div></div>
${swap('C1', 6766, 6751, 'sw4', 'ג׳ק ספארו קיבל<br>את השיער שלו בחזרה')}${swap('C2', 6737, 6794, 'sw5', 'Claude מצא את החלקים<br>החסרים באותו ארגז')}
<div class=sc id=D><div class=img id=Di style="background-image:${im('l/6702.jpg')}"></div>
 <div class=pill id=Dq><span>והדמות הכי יקרה?</span></div><div class=pill id=Dn style="opacity:0"><span>רוזן דוקו, קירח</span></div>
 <div class=price style="top:${R45 ? 1000 : 1420}px"><span>$25-45</span></div>
 <div class=sub style="top:${R45 ? 1210 : 1640}px"><span>דמות רגילה: דולר עד שניים וחצי</span></div></div>
<div class="sc end" id=E> <div class=h>ערימת הלגו הזו<br>שווה 970 שקל</div><div class=c>Claude עזר לי לגלות</div><div class=u>yonatanback.com</div></div>`;
// scene timing [id, start, end]
// timed to Yonatan's voice memo (19 Dec): lines at 0.98, 4.24, 9.69, 14.75, 17.27, 19.96 s
const SC = [['A', 0, 4.1], ['B', 4.1, 9.4], ['C0', 9.4, 14.4], ['C2', 14.4, 17.0], ['C1', 17.0, 19.6], ['D', 19.6, 26.8], ['E', 26.8, 29.9]];
(async () => {
  const tmp = fs.mkdtempSync('/tmp/claude-0/legoframes-');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(SC => {
    const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
    window.render = t => {
      for (const [id, s, e] of SC) {
        const el = document.getElementById(id);
        el.style.opacity = Math.min(ease((t - s + 0.4) / 0.4), ease((e - t) / 0.4 + (id === 'E' ? 1 : 0)));
      }
      document.getElementById('Ai').style.transform = `scale(${1 + 0.12 * ease(t / 5.4)})`;
      const tiles = document.querySelectorAll('#G div'), n = tiles.length;
      tiles.forEach((d, i) => { const k = ease((t - 4.4 - 3.6 * i / n) / 0.35); d.style.opacity = k; d.style.transform = `scale(${0.6 + 0.4 * k})`; });
      for (const [id, s] of [['C1', 17.0], ['C2', 14.4]]) {
        const af = document.querySelector('#' + id + ' .af'), ar = document.querySelector('#' + id + ' .arrow');
        const k = ease((t - s - 0.8) / 0.5); af.style.opacity = k; af.style.transform = `scale(${0.85 + 0.15 * k})`; ar.style.opacity = ease((t - s - 0.5) / 0.3);
      }
      document.getElementById('Di').style.transform = `scale(${1.25 + 0.15 * ease((t - 19.2) / 7.4)})`;
      const pr = document.querySelector('#D .price'); const k = ease((t - 24.0) / 0.4); pr.style.opacity = k; pr.style.transform = `scale(${0.7 + 0.3 * k})`;
      document.querySelector('#D .sub').style.opacity = ease((t - 25.0) / 0.4);
      document.getElementById('Dq').style.opacity = 1 - ease((t - 21.0) / 0.2); document.getElementById('Dn').style.opacity = ease((t - 21.1) / 0.2);
    };
  }, SC);
  const N = Math.round(DUR * FPS);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => render(t), i / FPS);
    await p.screenshot({ path: path.join(tmp, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close();
  execSync(`ffmpeg -v error -y -framerate ${FPS} -i ${tmp}/%04d.jpg -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart ${OUT}`);
  fs.rmSync(tmp, { recursive: true });
})();
