// Live trains: the working-out, with no drawing and no page in it, so it can be tested on its
// own (tests/test_rail.mjs). app.js feeds it the relay's answers (/api/trains, /api/rail-day)
// and the static data/rails.json and data/stations.json, and draws what it says.
//
// Positions arrive one to two minutes late and about once a minute, and the line a report
// lies on is only roughly known, so:
//   - every report is pulled onto the nearest railway line (snap);
//   - between reports a train runs on along its line at its reported speed (advance), for at
//     most RUN_ON_S, and stops at a station of its trip until its time to leave;
//   - a train whose position has not changed for minutes while it says it is moving is
//     sending a frozen position, and is not drawn (stale);
//   - the delay is where the train is against where its timetable puts it then (delayAt).
(function () {
  const RUN_ON_S = 120;          // longest a train runs on past its last report
  const SNAP_M = 150;            // a report further than this from any line is not drawn
  const JOIN_M = 4;              // two lines whose ends are this close continue into each other
  const OLD_S = 300;             // a train not heard from for this long is gone
  const FROZEN_S = 150;          // the same spot for this long at speed: a frozen position
  const AIRPORT = 17090;         // Ben Gurion Airport station

  // the railway lines: each with its points [e, n], the distance along it at each point,
  // its tunnels [from, to] in metres along it, and which line continues from each end
  function buildNet(rails) {
    const lines = rails.map((r) => {
      const cum = [0];
      for (let i = 1; i < r.p.length; i++) cum.push(cum[i - 1] + Math.hypot(r.p[i][0] - r.p[i - 1][0], r.p[i][1] - r.p[i - 1][1]));
      const xs = r.p.map((p) => p[0]), ys = r.p.map((p) => p[1]);
      return { p: r.p, cum, len: cum[cum.length - 1], tun: r.tun || [],
        box: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)], next: [[], []] };
    });
    // ends that meet: for line a's end k (0 start, 1 end), the lines and ends it runs into
    lines.forEach((a, i) => [0, 1].forEach((k) => {
      const pa = k ? a.p[a.p.length - 1] : a.p[0];
      lines.forEach((b, j) => {
        if (i === j) return;
        [0, 1].forEach((kb) => {
          const pb = kb ? b.p[b.p.length - 1] : b.p[0];
          if (Math.hypot(pa[0] - pb[0], pa[1] - pb[1]) < JOIN_M) a.next[k].push([j, kb]);
        });
      });
    }));
    return lines;
  }

  // the nearest point on any line: { li, s (metres along), d (metres away), de, dn (the line's
  // direction there) }, or null when nothing is within SNAP_M
  function snap(net, e, n, maxD = SNAP_M, only = -1) {
    let best = null;
    net.forEach((ln, li) => {
      if (only >= 0 && li !== only) return;
      const [x0, y0, x1, y1] = ln.box;
      if (e < x0 - maxD || e > x1 + maxD || n < y0 - maxD || n > y1 + maxD) return;
      for (let i = 1; i < ln.p.length; i++) {
        const [ax, ay] = ln.p[i - 1], [bx, by] = ln.p[i], dx = bx - ax, dy = by - ay, L2 = dx * dx + dy * dy || 1;
        const f = Math.max(0, Math.min(1, ((e - ax) * dx + (n - ay) * dy) / L2));
        const d = Math.hypot(ax + f * dx - e, ay + f * dy - n);
        if (d < maxD && (!best || d < best.d)) {
          const L = Math.sqrt(L2);
          best = { li, s: ln.cum[i - 1] + f * L, d, de: dx / L, dn: dy / L };
        }
      }
    });
    return best;
  }

  // the point and direction s metres along line li
  function pointAt(net, li, s) {
    const ln = net[li], u = Math.max(0, Math.min(ln.len, s));
    let lo = 0, hi = ln.cum.length - 1;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; ln.cum[m] <= u ? (lo = m) : (hi = m); }
    const [e0, n0] = ln.p[lo], [e1, n1] = ln.p[hi], seg = ln.cum[hi] - ln.cum[lo] || 1, f = (u - ln.cum[lo]) / seg;
    return [e0 + (e1 - e0) * f, n0 + (n1 - n0) * f, (e1 - e0) / seg, (n1 - n0) / seg];
  }

  // move d metres from { li, s, dir } (dir +1: the way the line's points run), on to the line
  // that continues from its end when there is one; past a dead end it stops there
  function advance(net, pos, d) {
    let { li, s, dir } = pos, left = d;
    for (let hop = 0; hop < 8; hop++) {
      const ln = net[li], to = s + dir * left;
      if (to >= 0 && to <= ln.len) return { li, s: to, dir };
      const k = to > ln.len ? 1 : 0;
      left -= k ? ln.len - s : s;
      const on = ln.next[k][0];
      if (!on) return { li, s: k ? ln.len : 0, dir };
      const [j, kb] = on;
      li = j; s = kb ? net[j].len : 0; dir = kb ? -1 : 1;
    }
    return { li, s, dir };
  }

  const inTunnel = (net, li, s) => net[li].tun.some(([a, b]) => s > a && s < b);

  // a train's reports [t, lat, lon, km/h, bearing] say nothing true any more: none lately, or
  // the same spot for minutes while it claims to be moving
  function stale(pts, now) {
    const last = pts[pts.length - 1];
    if (!last || now - last[0] > OLD_S) return true;
    let i = pts.length - 1;
    while (i > 0 && pts[i - 1][1] === last[1] && pts[i - 1][2] === last[2]) i--;
    return last[0] - pts[i][0] >= FROZEN_S && (last[3] || 0) > 5;
  }

  // ---------------------------------------------------------------- timetable
  // a station name as the timetable writes it, tidied: '' is a gershayim
  const tidy = (s) => String(s || "").replace(/''/g, "״").replace(/\s*-\s*/g, " - ").replace(/\s+/g, " ").trim();
  // the station a route's end names ("station-city", where the station's own name may also
  // have a dash in it): the longest station name it starts with
  function stationOf(raw, stations) {
    const s = tidy(raw);
    let best = null, len = 0;
    for (const [code, [he]] of Object.entries(stations)) {
      const name = tidy(he);
      if (name.length > len && (s === name || s.startsWith(name + " - ") || s.startsWith(name))) { best = Number(code); len = name.length; }
    }
    return best;
  }
  // its name in the page's language; an unknown one in the timetable's own words
  const stationName = (code, stations, lang, raw) =>
    (stations[code] && stations[code][lang === "he" ? 0 : 1]) || tidy(String(raw || "").split("-")[0]);

  // how late a train is (minutes, + late), from where it was at time t against where its
  // trip's timetable has it then; null when the trip's stops on the map don't bracket it
  function delayAt(ride, stations, world, t, e, n) {
    let best = null;
    const st = ride.stops;
    for (let i = 1; i < st.length; i++) {
      const [ca, qa, , da] = st[i - 1], [cb, qb, ab] = st[i];
      if (qb !== qa + 1 || !stations[ca] || !stations[cb] || da == null || ab == null) continue;
      const [ax, ay] = world(stations[ca][2], stations[ca][3]), [bx, by] = world(stations[cb][2], stations[cb][3]);
      const dx = bx - ax, dy = by - ay, L2 = dx * dx + dy * dy || 1;
      const f = Math.max(0, Math.min(1, ((e - ax) * dx + (n - ay) * dy) / L2));
      const d = Math.hypot(ax + f * dx - e, ay + f * dy - n);
      if (!best || d < best.d) best = { d, when: da + f * (ab - da) };
    }
    // the timetable's stations are joined by straight lines, and a railway bends: a train far
    // from all of them, or one an hour adrift, is matched wrongly
    if (!best || best.d > 2500) return null;
    const late = (t - best.when) / 60;
    return late < -4 || late > 60 ? null : late;
  }

  // the trains to show now: each live train with its trip, its delay and its place on a line
  // trains: the relay's list; day: the timetable answer; skew: local clock minus server clock
  function liveTrains(trains, day, stations, net, world, now, skew) {
    const out = [];
    for (const tr of trains || []) {
      const pts = (tr.pts || []).map((p) => [p[0] + skew, ...p.slice(1)]);
      if (!pts.length || stale(pts, now)) continue;
      const last = pts[pts.length - 1], [e, n] = world(last[1], last[2]);
      const at = snap(net, e, n);
      if (!at) continue;
      // which way along the line: from the reports before, else from the bearing
      let dir = 0;
      for (let i = pts.length - 2; i >= 0 && !dir; i--) {
        const [pe, pn] = world(pts[i][1], pts[i][2]), q = snap(net, pe, pn);
        if (q && q.li === at.li && Math.abs(q.s - at.s) > 30) dir = Math.sign(at.s - q.s);
      }
      if (!dir && last[4]) {
        const b = last[4] * Math.PI / 180;
        dir = Math.sign(Math.sin(b) * at.de + Math.cos(b) * at.dn) || 1;
      }
      const ride = day && day.rides && day.rides[`${tr.line}|${tr.start}`];
      const late = ride ? delayAt(ride, stations, world, last[0], e, n) : null;
      out.push({ n: tr.n, key: `${tr.line}|${tr.start}`, ride, late, t: last[0], v: last[3] || 0,
        at: { li: at.li, s: at.s, dir: dir || 1 }, e, north: n });
    }
    return out;
  }

  // where a station lies on line li (each track of a double line is a line of its own), worked
  // out once
  const stationSnaps = new WeakMap();
  function stationOnLine(net, stations, world, code, li) {
    let m = stationSnaps.get(net);
    if (!m) stationSnaps.set(net, m = new Map());
    const k = `${code}|${li}`;
    if (!m.has(k)) {
      const st = stations[code];
      m.set(k, st ? snap(net, ...world(st[2], st[3]), 300, li) : null);
    }
    return m.get(k);
  }

  // where a train is now: run on from its last report at its speed, at most RUN_ON_S, and
  // not past a station of its trip it is due to stop at and leave later
  function placeNow(tr, net, stations, world, now) {
    const run = Math.min(RUN_ON_S, Math.max(0, now - tr.t)) * tr.v / 3.6;
    if (!run) return tr.at;
    let stop = Infinity;
    const late = Math.max(0, tr.late || 0) * 60;
    // with its trip known, the stations it is still due to leave; without (the day's timetable
    // not out yet), every station: it waits at the next one ahead for the next report
    const due = tr.ride ? tr.ride.stops.filter(([code, , , dep]) => stations[code] && dep != null && dep + late >= now)
      : Object.keys(stations).map((code) => [Number(code)]);
    for (const [code] of due) {
      const q = stationOnLine(net, stations, world, code, tr.at.li);
      if (!q) continue;
      const ahead = (q.s - tr.at.s) * tr.at.dir;
      if (ahead > (tr.ride ? -20 : 60) && ahead < stop) stop = Math.max(0, ahead);
    }
    return advance(net, tr.at, Math.min(run, stop));
  }

  // ---------------------------------------------------------------- the airport's next trains
  // the next trips leaving Ben Gurion Airport: { dep (timetable time), to (station code or
  // null), toRaw, late (minutes, or null when its train is not yet on the map), n (train
  // number when it is) }, soonest first
  function airportBoard(day, live, stations, now, ahead = 90 * 60, max = 5) {
    const byKey = new Map((live || []).map((tr) => [tr.key, tr]));
    const out = [];
    for (const [key, ride] of Object.entries((day && day.rides) || {})) {
      const st = ride.stops.find((s) => s[0] === AIRPORT);
      if (!st || st[3] == null) continue;
      const to = stationOf(ride.to, stations);
      if (to === AIRPORT) continue;  // ends here: nobody boards it
      const tr = byKey.get(key), late = tr && tr.late != null ? tr.late : null;
      const leaves = st[3] + Math.max(0, late || 0) * 60;
      if (leaves < now - 30 || st[3] > now + ahead) continue;
      out.push({ dep: st[3], to, toRaw: ride.to, late, n: tr ? tr.n : null, key });
    }
    return out.sort((a, b) => a.dep - b.dep).slice(0, max);
  }

  window.RailLogic = { buildNet, snap, pointAt, advance, inTunnel, stale, tidy, stationOf, stationName,
    delayAt, liveTrains, placeNow, airportBoard, AIRPORT };
})();
