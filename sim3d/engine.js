// Perumba corridor micro-simulation engine (illustrative, NOT calibrated).
// One axis: x in metres from Kandoth (0) to past the Perumba bridge (L).
// Lane S: Kandoth -> bridge (dir +1). Lane N: bridge -> Kandoth (dir -1). Keep-left traffic,
// town lies on the N-lane side, so S -> town and town -> bridge are RIGHT turns (cross N lane).
var Engine = (() => {
  const L = 2600, J = { J2: 1600, J1: 2100 }, BR0 = 2260, BR1 = 2400, BUS = 1990;
  const DT = 0.25, VMAX = 11, BOX = 6, CAP = 8, POCKET = 6;
  const TOWN_LEN = 300, TOWN_V = 8; // visible length of each town road (m) and town-road speed (m/s)
  const TYPES = [
    { k: 'bike', p: .45, len: 2, vf: 1 }, { k: 'car', p: .35, len: 4.5, vf: 1 },
    { k: 'auto', p: .13, len: 3, vf: .8 }, { k: 'bus', p: .07, len: 11, vf: .85 }];
  function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

  function make(o) { // o: {m:{B1..B6}, q: veh/h per NH direction, town: veh/h leaving town, turn: share of NH traffic turning into town (default .3), seed, warm}
    const R = rng(o.seed || 7), m = o.m;
    const s = {
      t: 0, n: 0, S: [], N: [], pocket: [], bay: [], entryS: [], entryN: [],
      stub: { J1: { inq: [], outq: [], next: 0, coming: [], leaving: [] }, J2: { inq: [], outq: [], next: 0, coming: [], leaving: [] } },
      blk: { J1: { S: 0, N: 0 }, J2: { S: 0, N: 0 } }, nextSide: 0,
      done: [], exits: [], bq: 0, bqSecs: 0, warm: o.warm || 0, m
    };
    const pick = () => { let r = R(), a = 0; for (const T of TYPES) { a += T.p; if (r < a) return T; } return TYPES[1]; };
    const veh = (dir, route) => { const T = pick(); return { id: ++s.n, T, len: T.len, dir, x: 0, v: 6, route, st: 'drive', tm: 0, t0: s.t, w0: s.t, busDone: T.k !== 'bus' }; };
    const sig = () => !m.B1 ? 'NONE' : ((s.t % 60) < 42 ? 'NH' : 'SIDE');
    s.sig = sig;

    function spawn() {
      const p = o.q / 3600 * DT;
      if (R() < p) { const tw = R() < (o.turn ?? .3); const at = tw ? (m.B1 ? 'J2' : (R() < .6 ? 'J1' : 'J2')) : null; s.entryS.push(veh(1, tw ? { k: 'in', at } : { k: 'thru' })); }
      if (R() < p) { const tw = R() < (o.turn ?? .3); const at = tw ? (m.B1 ? 'J1' : (R() < .7 ? 'J1' : 'J2')) : null; s.entryN.push(veh(-1, tw ? { k: 'in', at } : { k: 'thru' })); }
      if (R() < o.town / 3600 * DT) {
        const br = R() < .5; const at = br ? 'J1' : (m.B1 ? 'J2' : (R() < .5 ? 'J1' : 'J2'));
        const v = veh(br ? 1 : -1, { k: 'out', to: br ? 'bridge' : 'kandoth', at }); v.tc = s.t; s.stub[at].coming.push(v); // drives up the town road first
      }
    }
    const body = (u) => u.dir > 0 ? [u.x - u.len, u.x] : [u.x, u.x + u.len];
    const free = (arr, lo, hi) => !arr.some(u => { const [a, b] = body(u); return b > lo && a < hi; });
    function entries() {
      if (s.entryS.length) { const v = s.entryS[0]; if (free(s.S, -1, v.len + 4)) { s.entryS.shift(); v.x = v.len; s.S.push(v); } }
      if (s.entryN.length) { const v = s.entryN[0]; if (free(s.N, L - v.len - 4, L + 1)) { s.entryN.shift(); v.x = L - v.len; s.N.push(v); } }
    }
    // gap acceptance: is lane clear in the junction box and nothing arriving within crit seconds?
    function clearN(jx, crit) {
      for (const u of s.N) {
        if (u.x + u.len > jx - BOX && u.x < jx + BOX) return false;
        if (u.x >= jx + BOX && u.st === 'drive' && (u.x - (jx + BOX)) / Math.max(u.v, .5) < crit) return false;
      } return true;
    }
    function clearS(jx, crit) {
      for (const u of s.S) {
        if (u.x > jx - BOX && u.x - u.len < jx + BOX) return false;
        if (u.x <= jx - BOX && u.st === 'drive' && ((jx - BOX) - u.x) / Math.max(u.v, .5) < crit) return false;
      } return true;
    }
    const stubFull = k => s.stub[k].inq.length >= CAP;
    function turnIn(v, k, cross) { v.gone = true; s.stub[k].inq.push({ v, ready: s.t + (cross ? 2.5 : 1) }); if (cross) s.blk[k].N = s.t + 2.5; }

    function laneStep(lane, d) {
      const arr = s[lane];
      arr.sort((a, b) => d > 0 ? b.x - a.x : a.x - b.x);
      for (let i = 0; i < arr.length; i++) {
        const v = arr[i], ld = i > 0 ? arr[i - 1] : null;
        if (v.st === 'halt' || v.st === 'dwell') { v.v = 0; v.tm -= DT; if (v.tm <= 0) { if (v.st === 'dwell') v.busDone = true; v.st = 'drive'; } continue; }
        if (v.st === 'waitR') { const k = v.route.at, cr = s.t - v.w0 > 15 ? 3 : 4.5; if (!stubFull(k) && s.blk[k].N <= s.t && clearN(J[k], cr)) turnIn(v, k, true); continue; }
        if (v.st === 'waitL') { if (!stubFull(v.route.at)) turnIn(v, v.route.at, false); continue; }
        if (v.st === 'waitP') { if (s.pocket.length < POCKET) { v.gone = true; v.st = 'pocket'; v.w0 = s.t; s.pocket.push(v); } continue; }
        let gap = 1e9;
        if (ld) gap = d * ((ld.x - d * ld.len) - v.x);
        for (const k of ['J2', 'J1']) {
          const jx = J[k], entry = jx - d * BOX, exitp = jx + d * BOX, ge = d * (entry - v.x);
          if (ge < -0.05) continue;
          let stop = s.blk[k][lane] > s.t || (k === 'J1' && sig() === 'SIDE');
          if (!stop && m.B6 && k === "J1" && ld && ld.v < 2 && d * ((ld.x - d * ld.len) - exitp) < v.len + 1 && d * (ld.x - entry) > 0) stop = true;
          if (stop) gap = Math.min(gap, ge);
        }
        const acts = [];
        if (v.route.k === 'in') {
          if (lane === 'S') { if (m.B2 && v.route.at === 'J2') acts.push([J.J2 - 45, 'P']); else acts.push([J[v.route.at] - BOX, 'R']); }
          else acts.push([J[v.route.at] + BOX, 'L']);
        }
        if (!v.busDone) acts.push([BUS, 'B']);
        let A = null;
        for (const a of acts) { const g = d * (a[0] - v.x); if (g >= -0.05 && (!A || g < A.g)) A = { p: a[0], t: a[1], g: Math.max(0, g) }; }
        const fr = (v.x > 1400 && v.x < 2250) ? (m.B4 ? .95 : .72) : 1;
        let vd = VMAX * v.T.vf * fr;
        if (A && A.t === 'L' && A.g < 25) vd = Math.min(vd, 4);
        let lim = Math.max(0, (gap - 1.2) / 1.1);
        if (A) lim = Math.min(lim, Math.max(.6, A.g / 1.1));
        const vn = Math.min(vd, v.v + 2 * DT, lim);
        let mv = Math.min(vn * DT, Math.max(0, gap - .2));
        if (A) mv = Math.min(mv, A.g);
        v.x += d * mv; v.v = mv / DT;
        if (A && A.g - mv < .05) {
          v.v = 0; v.w0 = s.t;
          if (A.t === 'R') v.st = 'waitR';
          else if (A.t === 'L') v.st = 'waitL';
          else if (A.t === 'P') { if (s.pocket.length < POCKET) { v.gone = true; v.st = 'pocket'; s.pocket.push(v); } else v.st = 'waitP'; }
          else if (A.t === 'B') { if (m.B3) { v.gone = true; s.bay.push({ v, tm: 25, lane, d }); } else { v.st = 'dwell'; v.tm = 25; } }
        }
      }
    }
    function pocketStep() {
      const h = s.pocket[0]; if (!h) return;
      const cr = s.t - h.w0 > 15 ? 3 : 4.5;
      if (!stubFull('J2') && s.blk.J2.N <= s.t && clearN(J.J2, cr)) { s.pocket.shift(); turnIn(h, 'J2', true); }
    }
    function bayStep() {
      for (const b of s.bay) {
        b.tm -= DT; if (b.tm > 0) continue;
        const arr = s[b.lane], d = b.d, lo = Math.min(BUS - d * 25, BUS + d * (b.v.len + 3)), hi = Math.max(BUS - d * 25, BUS + d * (b.v.len + 3));
        if (free(arr, lo, hi)) { const v = b.v; v.x = BUS + d * v.len; v.v = 2; v.busDone = true; v.st = 'drive'; v.gone = false; arr.push(v); b.out = true; }
      }
      s.bay = s.bay.filter(b => !b.out);
    }
    function exitStep() {
      for (const k of ['J2', 'J1']) {
        const q = s.stub[k].outq; if (!q.length) continue;
        const h = q[0], jx = J[k], wait = s.t - h.w0, toBr = h.route.to === 'bridge';
        const space = toBr ? free(s.S, jx + BOX - 1, jx + BOX + h.len + 3) : free(s.N, jx - BOX - h.len - 3, jx - BOX + 1);
        if (!space) continue;
        let go = false;
        if (m.B1 && k === 'J1') {
          go = sig() === 'SIDE' && (s.t % 60) >= 44 && s.t >= s.nextSide && clearN(jx, 0) && clearS(jx, 0);
          if (go) s.nextSide = s.t + 2.5;
        } else if (toBr) {
          const cr = wait > 20 ? 2.5 : 5;
          go = s.blk[k].N <= s.t && clearN(jx, cr) && clearS(jx, cr);
          if (go) s.blk[k].N = s.t + 3;
        } else go = clearN(jx, wait > 20 ? 2 : 3.5);
        if (!go) continue;
        q.shift(); h.t0 = s.t; h.st = 'drive'; h.v = 2;
        if (toBr) { h.x = jx + BOX + h.len; s.S.push(h); } else { h.x = jx - BOX - h.len; s.N.push(h); }
        s.exits.push({ t: s.t, w: wait, k });
      }
    }
    function stubStep() {
      for (const k of ['J2', 'J1']) {
        const st = s.stub[k], iv = k === 'J1' ? (m.B5 ? 1.6 : 3.4) : 2.0;
        if (st.inq.length && st.inq[0].ready <= s.t && s.t >= st.next) { const o = st.inq.shift(); st.next = s.t + iv; st.leaving.push({ v: o.v, t: s.t }); }
        st.leaving = st.leaving.filter(o => s.t - o.t < (TOWN_LEN - 60) / TOWN_V);
        while (st.coming.length && s.t - st.coming[0].tc >= TOWN_LEN / TOWN_V) { const v = st.coming.shift(); v.w0 = s.t; st.outq.push(v); }
      }
    }
    function halts() {
      for (const lane of ['S', 'N']) {
        if (R() >= DT / (m.B4 ? 500 : 40)) continue;
        const c = s[lane].filter(u => u.st === 'drive' && u.x > 1400 && u.x < 2250 && u.T.k !== 'bus');
        if (c.length) { const u = c[Math.floor(R() * c.length)]; u.st = 'halt'; u.tm = 5 + R() * 15; }
      }
    }
    function finish() {
      for (const u of s.S) if (u.x - u.len >= L) { u.gone = true; if (u.route.k === 'thru') s.done.push({ d: 1, tt: s.t - u.t0, t: s.t }); }
      for (const u of s.N) if (u.x + u.len <= 0) { u.gone = true; if (u.route.k === 'thru') s.done.push({ d: -1, tt: s.t - u.t0, t: s.t }); }
      s.S = s.S.filter(u => !u.gone); s.N = s.N.filter(u => !u.gone);
      let c = 0;
      for (const u of s.S.concat(s.N)) { const [a, b] = body(u); if (b > BR0 && a < BR1 && u.v < 1) c++; }
      s.bq = c; if (s.t >= s.warm && c >= 2) s.bqSecs += DT;
    }
    s.step = () => {
      spawn(); entries(); halts();
      laneStep('S', 1); laneStep('N', -1);
      s.S = s.S.filter(u => !u.gone); s.N = s.N.filter(u => !u.gone);
      pocketStep(); bayStep(); exitStep(); stubStep(); finish();
      s.t += DT;
    };
    s.metrics = (from) => {
      const r = s.done.filter(x => x.t >= from), span = Math.max(1, s.t - from);
      const avg = d => { const z = r.filter(x => x.d === d); return z.length ? z.reduce((p, c) => p + c.tt, 0) / z.length : null; };
      const ex = s.exits.filter(x => x.t >= from);
      const waiting = s.stub.J1.outq.concat(s.stub.J2.outq).map(v => s.t - v.w0);
      const allW = ex.map(x => x.w).concat(waiting);
      return {
        sb: avg(1), nb: avg(-1), thr: r.length / (span / 3600),
        exitW: allW.length ? allW.reduce((p, c) => p + c, 0) / allW.length : null,
        bqPct: s.t > s.warm ? 100 * s.bqSecs / (s.t - s.warm) : 0,
        backlog: s.entryS.length + s.entryN.length
      };
    };
    return s;
  }
  return { make, L, J, BR0, BR1, BUS, DT, BOX, POCKET, TYPES, TOWN_LEN, TOWN_V };
})();
if (typeof module !== 'undefined') module.exports = Engine;
