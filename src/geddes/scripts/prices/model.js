// Run in the browser pane on the odata.org.il tab, after the fetch in step 0 and locate_deals.js (ROWS is filled).
// Step 0, fetch (run first, in the same tab; not kept as a file):
//   PARC: Tel Aviv GIS IView2/MapServer/524 (parcels), envelope 34.764,32.068,34.792,32.102, outSR 4326,
//         key "gush-helka" -> [lon, lat, area] of the ring centroid.
//   DEALS: datastore_search_sql on the three resources of odata.org.il/dataset/nadlan
//         (24eabceb-..., 742a49d3-..., 78d33b90-...), WHERE city_name LIKE 'תל אביב%' AND split_part(gush,'-',1) IN (gushim of PARC).
const GB = new Set(['A 1-4','B 1-3','B 4','B 5','B 6-7','C 1-3','C 5','C-D 6-7','D 4','D 5','E 1-3','E 4','E 5','E 8','F 8','G 2-3','G 5','G 6-7','G 8','H 6','H 8','I 3','I 4','J 0','J 1','K 2','L 2']);
const PB = new Set(['A 5','A 8','D 1-3','E 6-7','F 1-3','F 5','F 6-7','G-H 1','G 4','H 4','I 1','J 2','J 4']);
const MAINS = ['דיזנגוף','בן יהודה','גבירול','הירקון','ארלוזורוב',"ג'ורג"];
const ORD = [['עשרים',20],['עשרה',11],['עשירית',10],['תשיעית',9],['שמינית',8],['שביעית',7],['שישית',6],['ששית',6],['חמישית',5],['רביעית',4],['שלישית',3],['שניה',2],['שנייה',2],['ראשונה',1],['קרקע',0],['עמודים',0],['מרתף',-1]];
const med = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

// ROWS columns: block,x,y,dist_garden,near_garden,date,price,area,rooms,floor,build_year,floors,street,parcel,parcel_area,kind,new_project,key
let R = ROWS.map(r => ({ b: r[0], x: r[1], y: r[2], d: r[3], yr: +r[5].slice(0, 4), price: r[6], area: r[7], flraw: r[9], by: +r[10] || null, st: r[12], parcel: r[13] }))
  .filter(r => r.area >= 20 && r.area <= 250 && r.yr >= 2003);
R.forEach(r => {
  r.pps = r.price / r.area;
  r.t = GB.has(r.b) ? 'g' : PB.has(r.b) ? 'p' : 'n';
  r.sea = (r.x - (-1048 + 0.322 * (r.y + 300))) * 0.952;           // straight coast line
  const s = r.flraw || ''; let f = null; const m = s.match(/קומה\s*‎?(-?\d+)/);
  if (m) f = +m[1]; else for (const [w, v] of ORD) if (s.includes(w)) { f = v; break; }
  r.f = f; r.roof = /גג/.test(s) ? 1 : 0; r.main = MAINS.some(w => (r.st || '').includes(w)) ? 1 : 0;
});
const byYear = rows => { const o = {}; for (const r of rows) (o[r.yr] = o[r.yr] || []).push(r.pps); for (const y in o) o[y] = med(o[y]); return o; };
let YM = byYear(R);
R = R.filter(r => { const q = r.pps / YM[r.yr]; return q > 0.4 && q < 2.5; });
YM = byYear(R); R.forEach(r => r.rel = r.pps / YM[r.yr]);

// OLS of log(price per m2) with standard errors clustered by block
function ols(rows, cols) {
  const names = cols.map(c => c[0]), k = names.length, n = rows.length;
  const X = rows.map(r => cols.map(c => c[1](r))), y = rows.map(r => Math.log(r.pps));
  const A = Array.from({ length: k }, () => new Float64Array(k)), b = new Float64Array(k);
  for (let i = 0; i < n; i++) { const x = X[i]; for (let a = 0; a < k; a++) { b[a] += x[a] * y[i]; for (let c = a; c < k; c++) A[a][c] += x[a] * x[c]; } }
  for (let a = 0; a < k; a++) for (let c = 0; c < a; c++) A[a][c] = A[c][a];
  const M = A.map((row, i) => { const e = new Float64Array(2 * k); e.set(row); e[k + i] = 1; return e; });
  for (let i = 0; i < k; i++) {
    let p = i; for (let j = i + 1; j < k; j++) if (Math.abs(M[j][i]) > Math.abs(M[p][i])) p = j;
    [M[i], M[p]] = [M[p], M[i]]; const d = M[i][i]; if (Math.abs(d) < 1e-10) return { err: 'singular at ' + names[i] };
    for (let c = 0; c < 2 * k; c++) M[i][c] /= d;
    for (let j = 0; j < k; j++) if (j != i) { const f = M[j][i]; if (f) for (let c = 0; c < 2 * k; c++) M[j][c] -= f * M[i][c]; }
  }
  const inv = M.map(r => r.slice(k)), beta = inv.map(r => r.reduce((s, v, j) => s + v * b[j], 0));
  const cl = {}; let sse = 0, sst = 0; const ybar = y.reduce((a, c) => a + c, 0) / n;
  for (let i = 0; i < n; i++) {
    let p = 0; for (let a = 0; a < k; a++) p += X[i][a] * beta[a];
    const e = y[i] - p; sse += e * e; sst += (y[i] - ybar) ** 2;
    const s = cl[rows[i].b] || (cl[rows[i].b] = new Float64Array(k)); for (let a = 0; a < k; a++) s[a] += X[i][a] * e;
  }
  const G = Object.keys(cl).length, meat = Array.from({ length: k }, () => new Float64Array(k));
  for (const g in cl) { const s = cl[g]; for (let a = 0; a < k; a++) for (let c = 0; c < k; c++) meat[a][c] += s[a] * s[c]; }
  const adj = G / (G - 1) * (n - 1) / (n - k);
  const se = names.map((_, a) => { let v = 0; for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) v += inv[a][i] * meat[i][j] * inv[a][j]; return Math.sqrt(v * adj); });
  const out = { n, G, r2: +(1 - sse / sst).toFixed(3) };
  names.forEach((nm, i) => { if (!nm.startsWith('y20')) out[nm] = [+beta[i].toFixed(4), +se[i].toFixed(4), +(beta[i] / se[i]).toFixed(2)]; });
  return out;
}

const yrs = [...new Set(R.map(r => r.yr))].sort().slice(1);
const yd = ys => [['const', r => 1], ...ys.map(y => ['y' + y, r => r.yr == y ? 1 : 0])];
const ctrl = [['lnArea', r => Math.log(r.area)], ['flGround', r => r.f !== null && r.f <= 0 ? 1 : 0], ['fl3_4', r => r.f >= 3 && r.f <= 4 ? 1 : 0], ['fl5plus', r => r.f >= 5 ? 1 : 0],
  ['flUnk', r => r.f === null ? 1 : 0], ['roof', r => r.roof], ['new2000', r => r.by >= 2000 ? 1 : 0], ['byUnk', r => r.by ? 0 : 1],
  ['sea100', r => r.sea / 100], ['north100', r => r.y / 100], ['main', r => r.main]];
const base = [...yd(yrs), ...ctrl];
const gB = ['gardenBlock', r => r.t == 'g' ? 1 : 0];
const dB = [['d0_50', r => r.d < 50 ? 1 : 0], ['d50_100', r => r.d >= 50 && r.d < 100 ? 1 : 0], ['d100_150', r => r.d >= 100 && r.d < 150 ? 1 : 0]];
const rec = R.filter(r => r.yr >= 2015), ry = yrs.filter(y => y > 2015);
const rowFE = [...new Set(R.map(r => r.b[0]))].sort().slice(1).map(L => ['y20row' + L, r => r.b[0] == L ? 1 : 0]);

JSON.stringify({
  noControls: ols(R, [...yd(yrs), gB]),
  gardenBlock: ols(R, [...base, gB]),
  types: ols(R, [...base, ['pubNoGarden', r => r.t == 'p' ? 1 : 0], ['nothing', r => r.t == 'n' ? 1 : 0]]),
  distance: ols(R, [...base, ...dB]),
  recentBlock: ols(rec, [...yd(ry), ...ctrl, gB]),
  recentDistance: ols(rec, [...yd(ry), ...ctrl, ...dB]),
  rowFE: ols(R, [...base, ...rowFE, gB]),
  innerStreets: ols(R.filter(r => !r.main), [...base.filter(c => c[0] != 'main'), gB]),
  oldBuildings: ols(R.filter(r => !(r.by >= 2000)), [...base.filter(c => c[0] != 'new2000'), gB]),
});
