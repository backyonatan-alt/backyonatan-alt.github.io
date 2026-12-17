// An Israel Railways double-deck coach (the red Bombardier stock), drawn in the map's
// isometric view. One function, window.TrainArt.drawCar, used by app.js for every car of a
// train. It knows nothing about the map: it is given at3(u, w, z), which turns a point on the
// car (u metres along it from its middle, forwards positive; w across it, left positive;
// z up from the rail) into a screen point, and the light: which way is up the screen.
//
// The body is a box with a rounded roof, built as an extrusion of its cross-section; a cab
// car's front is a sloped grey nose. Faces are drawn far to near and only those that face the
// viewer. On the sides: a grey skirt, the red lower deck with its windows, a pale band, the
// upper deck's windows in a grey band, grey doors near each end, and on a cab car the
// louvred grilles behind the cab. The front: a black buffer beam, a red nose with two pairs
// of lamps, a big windscreen in a grey frame and the orange destination display.
(function () {
  const L = 26.4;            // length of a coach, metres
  const B = 1.42;            // half its width
  const Z0 = 0.95, Z1 = 4.25, ZT = 4.62;  // underside of the body, top of the walls, roof top
  const NOSE = 1.9;          // how far the cab's front leans back at the top
  const NOSE_Z = 2.05;       // where the lean starts
  const C = {
    red: "#d3202a", pale: "#e4e6e8", skirt: "#8f959b", band: "#737a82", roof: "#9aa0a6",
    door: "#b4b9be", grey: "#80878f", frame: "#6b727a", glass: "#1b232c", glassNight: "#ffd98a",
    under: "#24272b", buffer: "#15181b", led: "#ff9a1f", lamp: "#fff4cc", vent: "#5b6168",
    louvre: "#5d1015", gap: "#1c1f23",
  };

  // the cross-section, counter-clockwise seen from the front: [w, z]
  const SECTION = [[-B, Z0], [B, Z0], [B, NOSE_Z], [B, Z1], [B * 0.72, ZT - 0.04], [B * 0.32, ZT],
    [-B * 0.32, ZT], [-B * 0.72, ZT - 0.04], [-B, Z1], [-B, NOSE_Z]];

  function shade(hex, k) {
    const n = parseInt(hex.slice(1), 16);
    const f = (v) => Math.max(0, Math.min(255, Math.round(v * k)));
    return `rgb(${f((n >> 16) & 255)},${f((n >> 8) & 255)},${f(n & 255)})`;
  }

  // opts: { at3, ctx, cab: +1 (cab at the front) | -1 (at the back) | 0, night, pxPerM,
  //         dim(hex, k) (optional: the map's own shading, for night) }
  function drawCar(o) {
    const { ctx, at3 } = o, px = o.pxPerM || 2, h = L / 2;
    const tone = o.dim || ((hex, k) => shade(hex, o.night ? k * 0.5 : k));
    const poly = (pts, col) => {
      ctx.beginPath();
      pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.closePath(); ctx.fillStyle = col; ctx.fill();
    };
    const area = (p) => { let s = 0; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; s += a[0] * b[1] - b[0] * a[1]; } return s; };
    // the top of the roof faces the viewer in this view: its winding tells which sign means "facing"
    const facing = Math.sign(area([at3(-1, -1, ZT), at3(-1, 1, ZT), at3(1, 1, ZT), at3(1, -1, ZT)])) || 1;
    const seen = (p) => Math.sign(area(p)) === -facing;
    // light: faces turned up and towards the bottom left of the screen are the brightest
    const light = (nu, nw, nz) => {
      const [x0, y0] = at3(0, 0, 0), [x1, y1] = at3(nu, nw, 0);
      const sx = x1 - x0, sy = y1 - y0, len = Math.hypot(sx, sy) || 1;
      const side = (-sx * 0.55 + sy * 0.85) / len;   // towards the viewer and the left
      return nz > 0.85 ? 1 : 0.66 + 0.3 * Math.max(0, side) * (1 - nz) + 0.3 * nz;
    };
    // where the front (cab +1) or back (cab -1) of the body is at height z
    const endU = (end, z) => {
      if (o.cab !== end) return end * h;
      return end * (h - (z > NOSE_Z ? NOSE * (z - NOSE_Z) / (ZT - NOSE_Z) : 0));
    };

    // shadow on the ground
    poly([at3(h + 0.3, B + 0.3, 0), at3(-h - 0.3, B + 0.3, 0), at3(-h - 0.3, -B - 0.3, 0), at3(h + 0.3, -B - 0.3, 0)],
      "rgba(20,26,34,0.42)");
    if (px < 0.35) {  // far away: a red bar with a grey roof is enough
      poly([at3(h, B, Z0), at3(-h, B, Z0), at3(-h, B, Z1), at3(h, B, Z1)], tone(C.red, 0.85));
      poly([at3(h, -B, Z1), at3(-h, -B, Z1), at3(-h, B, Z1), at3(h, B, Z1)], tone(C.roof, 1));
      return;
    }
    // bogies and the underframe
    for (const u of [-(h - 2.6), h - 2.6]) {
      const box = (u0, u1, w, z0, z1, col) => {
        poly([at3(u1, w, z0), at3(u0, w, z0), at3(u0, w, z1), at3(u1, w, z1)], col);
        poly([at3(u1, -w, z0), at3(u0, -w, z0), at3(u0, -w, z1), at3(u1, -w, z1)], col);
      };
      box(u - 1.5, u + 1.5, B * 0.8, 0.25, Z0, tone(C.under, 1));
    }

    // the body: the faces of the extruded section, far first
    const faces = [];
    const n = SECTION.length;
    for (let i = 0; i < n; i++) {
      const [w0, z0] = SECTION[i], [w1, z1] = SECTION[(i + 1) % n];
      const q = [at3(endU(-1, z0), w0, z0), at3(endU(-1, z1), w1, z1), at3(endU(1, z1), w1, z1), at3(endU(1, z0), w0, z0)];
      const nw = z1 - z0, nz = -(w1 - w0), m = Math.hypot(nw, nz) || 1;
      faces.push({ q, nw: nw / m, nz: nz / m, i });
    }
    const end = (e) => {  // the end cap, in two flat parts where the nose bends
      const lo = SECTION.filter(([, z]) => z <= NOSE_Z + 1e-6), hi = SECTION.filter(([, z]) => z >= NOSE_Z - 1e-6);
      const order = (pts) => (e > 0 ? pts : pts.slice().reverse());
      const cap = (pts) => order(pts).map(([w, z]) => at3(endU(e, z), w, z));
      const lean = o.cab === e ? NOSE / (ZT - NOSE_Z) : 0;
      return [{ q: cap(lo), nu: e, nz: 0, end: e, part: "lo" },
        { q: cap(hi), nu: e, nz: lean, end: e, part: "hi" }];
    };
    for (const e of [-1, 1]) faces.push(...end(e));
    const depth = (f) => f.q.reduce((s, p) => s + p[1], 0) / f.q.length;
    const visible = faces.filter((f) => seen(f.q)).sort((a, b) => depth(a) - depth(b));

    const glass = o.night ? C.glassNight : C.glass;
    for (const f of visible) {
      if (f.end) { drawEnd(f); continue; }
      const roofish = f.nz > 0.3;
      poly(f.q, tone(roofish ? C.roof : C.red, light(0, f.nw, f.nz)));
      if (!roofish && Math.abs(f.nw) > 0.9 && f.q.length === 4) drawSide(f.nw > 0 ? B : -B, f);
    }
    // roof vents
    if (px > 0.9) for (const u of [-(h - 5), -1.5, 3.5, h - 6]) {
      const z = ZT + 0.01;
      poly([at3(u - 1.1, -0.5, z), at3(u + 1.1, -0.5, z), at3(u + 1.1, 0.5, z + 0.12), at3(u - 1.1, 0.5, z + 0.12)], tone(C.vent, 0.95));
    }

    // a long side: everything is painted on the plane w = side
    function drawSide(side, f) {
      const k = light(0, side > 0 ? 1 : -1, 0);
      const s = side * 1.002;
      const U = (u) => Math.max(endU(-1, 0), Math.min(endU(1, 0), u));
      const pane = (u0, u1, z0, z1, col, kk) => {
        // clip to the body's ends where a cab's nose leans back
        const a0 = Math.max(u0, endU(-1, z1)), a1 = Math.min(u1, endU(1, z1));
        if (a1 <= a0) return;
        poly([at3(U(u0), s, z0), at3(U(u1), s, z0), at3(a1, s, z1), at3(a0, s, z1)], kk ? tone(col, kk) : col);
      };
      pane(-h, h, Z0, 1.32, C.skirt, k);            // grey skirt
      pane(-h, h, 2.5, 2.88, C.pale, k);            // the pale band between the decks
      // passenger doors near each end; on a cab car the one at the cab end stands further
      // back, behind the driver's door and the two grilles
      const c = o.cab || 0, D = 4.1, DC = 7.9;
      const doorAt = (e) => e * (h - (c === e ? DC : D));
      const lo = doorAt(-1), hi = doorAt(1);        // the stretch of windows lies between the doors
      if (px < 0.9) { pane(lo + 0.9, hi - 0.9, 3.25, 4.05, C.band, k * 0.9); return; }
      pane(lo + 0.9, hi - 0.9, 3.22, 4.08, C.band, k * 0.9);   // the upper deck's window band
      const bays = Math.round((hi - lo - 2.2) / 2.05), span = (hi - lo - 2.2) / bays;
      for (let i = 0; i < bays; i++) {
        const u0 = lo + 1.1 + i * span;
        pane(u0 + 0.13, u0 + span - 0.13, 3.3, 4.0, glass);      // upper deck
        pane(u0 + 0.18, u0 + span - 0.18, 1.45, 2.36, glass);    // lower deck
      }
      for (const u of [lo, hi]) {                   // the doors: grey, two tall windows each
        pane(u - 0.8, u + 0.8, Z0 + 0.02, 3.05, C.door, k);
        pane(u - 0.62, u - 0.1, 1.75, 2.85, glass);
        pane(u + 0.1, u + 0.62, 1.75, 2.85, glass);
      }
      for (const e of [-1, 1]) {                    // over the bogies: a short window between the decks
        if (c === e) continue;
        const u = e * (h - 1.9);
        pane(u - 0.75, u + 0.75, 2.95, 3.85, glass);
      }
      if (c) {                                      // a cab car: the driver's door and two louvred grilles
        pane(c * (h - 2.55) - 0.45, c * (h - 2.55) + 0.45, 1.5, 3.75, C.door, k);
        pane(c * (h - 2.55) - 0.3, c * (h - 2.55) + 0.3, 2.7, 3.45, glass);
        for (const u of [c * (h - 4.3), c * (h - 5.75)]) {
          pane(u - 0.55, u + 0.55, 1.45, 3.95, C.louvre, k * 1.4);
          if (px > 2) for (let z = 1.57; z < 3.85; z += 0.22) pane(u - 0.5, u + 0.5, z, z + 0.07, "rgba(0,0,0,0.35)");
        }
        if (px > 2) pane(c * (h - 1.5) - 0.4, c * (h - 1.5) + 0.4, 1.36, 1.56, "#f5c21b");  // the number
      }
    }

    // an end: a plain grey end with a dark gangway, or the cab's face
    function drawEnd(f) {
      const e = f.end, k = light(e, 0, f.nz * 0.5);
      if (o.cab !== e) {
        poly(f.q, tone(C.grey, k));
        if (f.part === "lo") return;
        const g = (w, z) => at3(e * (h + 0.01), w, z);
        poly([g(-0.55, 1.2), g(0.55, 1.2), g(0.55, 4.0), g(-0.55, 4.0)], tone(C.gap, 1));
        return;
      }
      const at = (w, z) => at3(endU(e, z) + e * 0.01, w, z);
      const face = (w0, w1, z0, z1, col) => poly([at(w0, z0), at(w1, z0), at(w1, z1), at(w0, z1)], col);
      if (f.part === "lo") {
        poly(f.q, tone(C.red, k));
        face(-B, B, Z0, 1.25, tone(C.frame, k));                        // grey lower edge
        face(-B * 0.95, B * 0.95, 0.55, 1.05, tone(C.buffer, 1));        // buffer beam
        if (px > 0.9) for (const w of [-B * 0.62, -B * 0.4, B * 0.4, B * 0.62]) {   // two pairs of lamps
          const [x, y] = at(w, 1.72);
          ctx.fillStyle = C.lamp; ctx.beginPath(); ctx.arc(x, y, Math.max(0.7, 0.16 * px), 0, 7); ctx.fill();
        }
        face(-B * 0.75, -B * 0.25, 1.55, 1.9, "rgba(0,0,0,0.25)");
        face(B * 0.25, B * 0.75, 1.55, 1.9, "rgba(0,0,0,0.25)");
        return;
      }
      poly(f.q, tone(C.grey, k));                                         // the grey sloped nose
      face(-B * 0.86, B * 0.86, NOSE_Z + 0.25, 3.85, tone(C.frame, k * 0.9));   // frame
      face(-B * 0.78, B * 0.78, NOSE_Z + 0.35, 3.72, o.night ? "#2b3644" : "#141b23");  // windscreen
      if (px > 1.5) face(-0.05, 0.05, NOSE_Z + 0.35, 3.72, "rgba(255,255,255,0.12)");
      face(-B * 0.62, B * 0.62, 3.9, 4.18, "#20150a");                    // destination display
      face(-B * 0.56, B * 0.56, 3.96, 4.12, C.led);
    }
  }

  window.TrainArt = { drawCar, LENGTH: L, GAP: 1.1 };
})();
