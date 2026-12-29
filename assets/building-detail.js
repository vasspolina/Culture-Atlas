// THE BUILDINGS UP CLOSE (user, 29 Dec 2026, with three architects' drawings: "add details like this to buildings from above
// when on Zoom"). From afar a museum is its volumes and their edges; close in, its roof was one flat field of colour. Here the
// drawing gets what those sheets have: a parapet and a structural grid ruled over each flat roof, seams down each pitched
// one, joints on the walls, a fine dash hatch at the last zoom, and people around it for scale.
// All of it is drawing convention worked out from the shape of the building, as the trees are from the green. Nothing is
// drawn that would state a fact about the place: no windows, rooflights, doors, stairs or rooms. Those come from
// photographs, in the drawing by hand (tools/by_hand/).
// Only geometry is here: index.html puts it on the map (xrayDetailSync). A part is { rings, base, eave, top, shape, dir,
// across }, rings in [lon, lat], the rest in metres; a line is [[lon, lat, metres], [lon, lat, metres]].
(function (root) {
  'use strict';
  const BAY = 6, BAY_SMALL = 3, STOREY = 4, SEAM = 1.5, INSET = 0.6, LIFT = 0.05, HATCH_MAX = 5000;
  const RIDGED = /^(gabled|hipped|half-hipped|gambrel|saltbox|round)$/;

  const open = r => (r.length > 1 && r[0][0] === r[r.length - 1][0] && r[0][1] === r[r.length - 1][1] ? r.slice(0, -1) : r);
  const signed = r => { let a = 0; for (let i = 0; i < r.length; i++) { const p = r[i], q = r[(i + 1) % r.length]; a += p[0] * q[1] - q[0] * p[1]; } return a / 2; };
  function inside(rings, x, y) {
    let hit = false;
    for (const r of rings) for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
      if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) hit = !hit;
    }
    return hit;
  }
  // The direction most of the wall runs in, square to it counted as the same: every edge votes with its length.
  function axis(ring) {
    let c = 0, s = 0;
    for (let i = 0; i < ring.length; i++) {
      const p = ring[i], q = ring[(i + 1) % ring.length], dx = q[0] - p[0], dy = q[1] - p[1], len = Math.hypot(dx, dy), t = Math.atan2(dy, dx) * 4;
      c += len * Math.cos(t); s += len * Math.sin(t);
    }
    return Math.atan2(s, c) / 4;
  }
  // Where the line of points p with p.v = t runs inside the rings, as [from, to] along u, drawn in by `pad` at each end.
  function runs(rings, u, v, t, pad) {
    const at = [], out = [];
    for (const r of rings) for (let i = 0; i < r.length; i++) {
      const p = r[i], q = r[(i + 1) % r.length], a = p[0] * v[0] + p[1] * v[1] - t, b = q[0] * v[0] + q[1] * v[1] - t;
      if ((a > 0) === (b > 0)) continue;
      const f = a / (a - b); at.push((p[0] + (q[0] - p[0]) * f) * u[0] + (p[1] + (q[1] - p[1]) * f) * u[1]);
    }
    at.sort((a, b) => a - b);
    for (let i = 0; i + 1 < at.length; i += 2) if (at[i + 1] - at[i] > pad * 2 + 0.3) out.push([at[i] + pad, at[i + 1] - pad]);
    return out;
  }
  function span(ring, w) { let lo = Infinity, hi = -Infinity; for (const p of ring) { const t = p[0] * w[0] + p[1] * w[1]; if (t < lo) lo = t; if (t > hi) hi = t; } return [lo, hi]; }
  // The ring drawn in by d. A corner too sharp to draw in, or one that lands outside, ends the line there.
  function parapet(rings, d) {
    const out = [];
    rings.forEach((r, hole) => {
      const n = r.length, side = (signed(r) > 0 ? 1 : -1) * (hole ? -1 : 1), pts = [];
      for (let i = 0; i < n; i++) {
        const a = r[(i + n - 1) % n], b = r[i], c = r[(i + 1) % n], l1 = Math.hypot(b[0] - a[0], b[1] - a[1]), l2 = Math.hypot(c[0] - b[0], c[1] - b[1]);
        if (l1 < 1e-6 || l2 < 1e-6) { pts.push(null); continue; }
        const n1 = [-(b[1] - a[1]) / l1 * side, (b[0] - a[0]) / l1 * side], n2 = [-(c[1] - b[1]) / l2 * side, (c[0] - b[0]) / l2 * side], k = 1 + n1[0] * n2[0] + n1[1] * n2[1];
        const p = k > 0.3 ? [b[0] + (n1[0] + n2[0]) * d / k, b[1] + (n1[1] + n2[1]) * d / k] : null;
        pts.push(p && inside(rings, p[0], p[1]) ? p : null);
      }
      for (let i = 0; i < n; i++) {
        const p = pts[i], q = pts[(i + 1) % n], a = r[i], b = r[(i + 1) % n];
        // A short wall between two corners can turn round when it is drawn in: it is left out.
        if (p && q && (q[0] - p[0]) * (b[0] - a[0]) + (q[1] - p[1]) * (b[1] - a[1]) > 0) out.push([p, q]);
      }
    });
    return out;
  }

  // The lines of one building: `grid` for close in, `hatch` for closest.
  function of(parts) {
    const grid = [], hatch = [];
    const big = parts.reduce((a, q) => { const s = Math.abs(signed(open(q.rings[0]))); return s > a.s ? { s, q } : a; }, { s: 0, q: null }).q;
    if (!big) return { grid, hatch };
    const o = big.rings[0][0], kx = 111320 * Math.cos(o[1] * Math.PI / 180), ky = 111320;
    const P = (x, y, z) => [o[0] + x / kx, o[1] + y / ky, z];
    const local = parts.map(q => {
      const rings = q.rings.map(r => open(r).map(p => [(p[0] - o[0]) * kx, (p[1] - o[1]) * ky])).filter(r => r.length > 2);
      return rings.length ? { q, rings, area: Math.abs(signed(rings[0])), x: span(rings[0], [1, 0]), y: span(rings[0], [0, 1]) } : null;
    }).filter(Boolean);
    const main = axis(local.reduce((a, b) => (b.area > a.area ? b : a)).rings[0]);
    // Under a higher part altogether: its roof is never seen.
    const buried = a => local.some(b => b !== a && b.q.base <= a.q.top && b.q.eave > a.q.top + 0.01 && b.rings.length === 1 && b.x[0] <= a.x[0] + 0.01 && b.x[1] >= a.x[1] - 0.01 && b.y[0] <= a.y[0] + 0.01 && b.y[1] >= a.y[1] - 0.01 && a.rings[0].every(p => inside(b.rings, p[0] + (b.x[0] + b.x[1] - 2 * p[0]) * 1e-4, p[1] + (b.y[0] + b.y[1] - 2 * p[1]) * 1e-4)));
    const flats = [];
    local.forEach(a => {
      const { q, rings, area } = a;
      if (q.eave - q.base >= 2.5 && area >= 15) walls(a);   // not a column or a chimney
      if (area < 15 || q.top < 2.5) return;
      if (q.shape) { if (area >= 40) seams(a); return; }   // a pane of a glass roof is a line drawing already
      if (buried(a)) return;
      let t = axis(rings[0]);
      const off = Math.abs(Math.atan2(Math.sin((t - main) * 4), Math.cos((t - main) * 4)) / 4);
      if (off < 0.06) t = main;   // the parts of one building share one grid, so it runs on from roof to roof
      const u = [Math.cos(t), Math.sin(t)], v = [-u[1], u[0]], z = q.top + LIFT;
      parapet(rings, INSET).forEach(([p, r]) => grid.push([P(p[0], p[1], z), P(r[0], r[1], z)]));
      if (area < 40) return;
      const bay = area < 200 ? BAY_SMALL : BAY;
      [[u, v], [v, u]].forEach(([along, square]) => {
        const [lo, hi] = span(rings[0], square);
        for (let k = Math.ceil((lo + INSET * 2) / bay); k * bay < hi - INSET * 2; k++) runs(rings, along, square, k * bay, INSET).forEach(([s0, s1]) => {
          const at = s => P(along[0] * s + square[0] * k * bay, along[1] * s + square[1] * k * bay, z);
          grid.push([at(s0), at(s1)]);
        });
      });
      flats.push({ rings, area, u, v, z });
    });
    // The dash hatch, staggered row by row. One spacing for the whole building, wider on a very large one.
    const wide = Math.max(1, Math.sqrt(flats.reduce((s, f) => s + f.area, 0) / 2.7 / HATCH_MAX));
    flats.forEach(({ rings, u, v, z }) => {
      const row = 1.5 * wide, step = 1.8 * wide, dash = 0.7 * wide, [lo, hi] = span(rings[0], v);
      for (let k = Math.ceil(lo / row); (k + 0.5) * row < hi; k++) runs(rings, u, v, (k + 0.5) * row, INSET + 0.3).forEach(([s0, s1]) => {
        const shift = k % 2 ? step / 2 : 0, t = (k + 0.5) * row;
        for (let s = Math.ceil((s0 - shift) / step) * step + shift; s + dash <= s1; s += step) hatch.push([P(u[0] * s + v[0] * t, u[1] * s + v[1] * t, z), P(u[0] * (s + dash) + v[0] * t, u[1] * (s + dash) + v[1] * t, z)]);
      });
    });
    return { grid, hatch };

    // A wall's joints: a course at every storey, and uprights that part each straight run evenly. Outside the wall by a hand.
    function walls({ q, rings }) {
      rings.forEach((r, hole) => {
        const n = r.length, side = (signed(r) > 0 ? 1 : -1) * (hole ? -1 : 1);
        for (let i = 0; i < n; i++) {
          const a = r[i], b = r[(i + 1) % n], len = Math.hypot(b[0] - a[0], b[1] - a[1]); if (len < 0.4) continue;
          const ox = (b[1] - a[1]) / len * side * LIFT, oy = -(b[0] - a[0]) / len * side * LIFT;
          const at = (f, z) => P(a[0] + (b[0] - a[0]) * f + ox, a[1] + (b[1] - a[1]) * f + oy, z);
          for (let z = (Math.floor(q.base / STOREY) + 1) * STOREY; z < q.eave - 0.8; z += STOREY) if (z > q.base + 0.8) grid.push([at(0, z), at(1, z)]);
          const bays = Math.round(len / BAY_SMALL);
          if (len >= BAY_SMALL * 2) for (let k = 1; k < bays; k++) hatch.push([at(k / bays, q.base), at(k / bays, q.eave)]);
        }
      });
    }
    // The seams of a pitched roof run down its slope. The roof is the one index.html draws (xrayRoof): the box that fits the
    // outline tightest, the ridge along its long side, across it where the part says so.
    function seams({ q, rings }) {
      if (rings.length > 1 || !(q.top > q.eave)) return;
      const ring = rings[0], rise = q.top - q.eave;
      const down = typeof q.dir === 'number' ? [Math.sin(q.dir * Math.PI / 180), Math.cos(q.dir * Math.PI / 180)] : null;
      let box = null;
      ring.forEach((a, i) => {
        const b = ring[(i + 1) % ring.length], len = Math.hypot(b[0] - a[0], b[1] - a[1]); if (len < 0.05) return;
        const u = [(b[0] - a[0]) / len, (b[1] - a[1]) / len], v = [-u[1], u[0]], s = span(ring, u), t = span(ring, v), size = (s[1] - s[0]) * (t[1] - t[0]);
        if (!box || size < box.size) box = { size, u, v, s, t };
      });
      if (!box) return;
      const turn = () => { box = { u: box.v, v: [-box.u[0], -box.u[1]], s: box.t, t: [-box.s[1], -box.s[0]] }; };
      if (box.s[1] - box.s[0] < box.t[1] - box.t[0]) turn();
      if (q.shape === 'skillion') {
        const d = down || box.v, e = [-d[1], d[0]], [lo, hi] = span(ring, d), side = span(ring, e), z = t => q.eave + rise * (1 - (t - lo) / (hi - lo || 1)) + LIFT;
        for (let k = Math.ceil(side[0] / SEAM); k * SEAM < side[1]; k++) runs([ring], d, e, k * SEAM, 0).forEach(([a, b]) => grid.push([P(d[0] * a + e[0] * k * SEAM, d[1] * a + e[1] * k * SEAM, z(a)), P(d[0] * b + e[0] * k * SEAM, d[1] * b + e[1] * k * SEAM, z(b))]));
        return;
      }
      if (!RIDGED.test(q.shape)) return;
      if (down ? Math.abs(down[0] * box.u[0] + down[1] * box.u[1]) > Math.abs(down[0] * box.v[0] + down[1] * box.v[1]) : q.across) turn();
      const { u, v, s: [s0, s1], t: [t0, t1] } = box, mid = (t0 + t1) / 2, half = (t1 - t0) / 2;
      const inset = q.shape === 'hipped' ? Math.min(half, (s1 - s0) / 2) : q.shape === 'half-hipped' ? Math.min(half, (s1 - s0) / 2) * 0.4 : 0;
      const at = (s, t, z) => P(u[0] * s + v[0] * t, u[1] * s + v[1] * t, z + LIFT);
      const high = t => { const c = Math.max(0, 1 - Math.abs(t - mid) / half); return q.eave + rise * (q.shape === 'round' ? Math.sqrt(1 - (1 - c) * (1 - c)) : c); };
      for (let k = 1; s0 + k * SEAM < s1 - 0.3; k++) {
        const s = s0 + k * SEAM, stop = inset ? half * Math.max(0, 1 - Math.min(s - s0, s1 - s) / inset) : 0;   // on a hipped end the seam stops at the hip
        runs([ring], v, u, s, 0).forEach(([a, b]) => {
          [[a, Math.min(b, mid - stop)], [Math.max(a, mid + stop), b]].forEach(([p, r]) => {
            if (r - p < 0.2) return;
            const n = q.shape === 'round' ? 6 : 1;
            for (let i = 0; i < n; i++) { const e = p + (r - p) * i / n, f = p + (r - p) * (i + 1) / n; grid.push([at(s, e, high(e)), at(s, f, high(f))]); }
          });
        });
      }
      // The hipped ends: seams down toward the end wall, from the hip.
      if (inset) for (let t = mid - Math.floor(half / SEAM) * SEAM; t < t1; t += SEAM) {
        const reach = inset * (1 - Math.abs(t - mid) / half); if (reach < 0.2) continue;
        runs([ring], u, v, t, 0).forEach(([a, b]) => {
          if (a < s0 + reach) grid.push([at(a, t, q.eave + rise * (a - s0) / inset), at(s0 + reach, t, high(t))]);
          if (b > s1 - reach) grid.push([at(b, t, q.eave + rise * (s1 - b) / inset), at(s1 - reach, t, high(t))]);
        });
      }
    }
  }

  // PEOPLE, for scale: in ones, twos and threes near the walls, more of them on the side the building is looked at from.
  // The same people every time: the place of each comes from the building's own first corner. `blocked(lon, lat)` says where
  // nobody can stand (a house, a street, water).
  function crowd(parts, view, blocked) {
    const spots = [];
    // Every part that stands on the ground has walls to stand by: a museum's largest block can be shut in by its others.
    // Not a column: a colonnade is all wall and has nowhere to stand.
    const low = parts.filter(q => q.base < 1 && open(q.rings[0]).length > 2), k0 = 111320 * 111320 * Math.cos((low.length ? low[0].rings[0][0][1] : 0) * Math.PI / 180);
    const large = low.filter(q => q.eave - q.base >= 2.5 && Math.abs(signed(open(q.rings[0]).map(p => [p[0] - q.rings[0][0][0], p[1] - q.rings[0][0][1]]))) * k0 >= 15), ground = large.length ? large : low;
    if (!ground.length) return spots;
    const o = ground[0].rings[0][0], kx = 111320 * Math.cos(o[1] * Math.PI / 180), ky = 111320;
    const solid = parts.filter(q => q.base < 2).map(q => q.rings.map(r => open(r).map(p => [(p[0] - o[0]) * kx, (p[1] - o[1]) * ky])));
    let h = (Math.imul(Math.round(o[0] * 1e6), 374761393) + Math.imul(Math.round(o[1] * 1e6), 668265263)) | 0;
    const rnd = () => { h = (Math.imul(h ^ (h >>> 13), 1274126177) + 1013904223) | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
    const b = (view || 0) * Math.PI / 180, front = [-Math.sin(b), -Math.cos(b)];
    const walls = [];
    let total = 0, round = 0;
    ground.forEach(g => { const pts = open(g.rings[0]).map(p => [(p[0] - o[0]) * kx, (p[1] - o[1]) * ky]), side = signed(pts) > 0 ? 1 : -1; pts.forEach((p, i) => {
      const q = pts[(i + 1) % pts.length], len = Math.hypot(q[0] - p[0], q[1] - p[1]); if (len < 0.2) return;
      const out = [(q[1] - p[1]) / len * side, -(q[0] - p[0]) / len * side], w = len * (out[0] * front[0] + out[1] * front[1] > 0.4 ? 5 : 1);
      total += w; round += len; walls.push({ p, q, out, upto: total });
    }); });
    const want = Math.min(34, Math.round(12 + round / 20));
    const clear = (x, y) => [[0, 0], [0.8, 0], [-0.8, 0], [0, 0.8], [0, -0.8]].every(d => !solid.some(r => inside(r, x + d[0], y + d[1]))) && !blocked(o[0] + x / kx, o[1] + y / ky);
    for (let tries = 0; tries < want * 20 && spots.length < want; tries++) {
      const pick = rnd() * total, w = walls.find(e => e.upto >= pick), f = rnd(), far = 2.5 + rnd() * rnd() * 24, n = 1 + Math.floor(rnd() * rnd() * 3.4);
      const x = w.p[0] + (w.q[0] - w.p[0]) * f + w.out[0] * far, y = w.p[1] + (w.q[1] - w.p[1]) * f + w.out[1] * far, t = rnd() * Math.PI;
      for (let k = 0; k < n && spots.length < want; k++) {
        const px = x + Math.cos(t) * k * 0.85, py = y + Math.sin(t) * k * 0.85, tall = 0.9 + rnd() * 0.16, pose = Math.floor(rnd() * 3), flip = rnd() < 0.5 ? -1 : 1;
        if (clear(px, py)) spots.push({ at: [o[0] + px / kx, o[1] + py / ky], tall: k === 2 ? tall * 0.65 : tall, pose, flip });
      }
    }
    return spots;
  }
  // A figure, seen from the front, as half-outlines in metres: across, up. Standing, walking, and with a bag.
  const POSES = [
    [[[-0.2, 1.42], [0.2, 1.42], [0.27, 0.85], [0.17, 0.85], [0.15, 0.02], [0.03, 0.02], [0, 0.75], [-0.03, 0.02], [-0.15, 0.02], [-0.17, 0.85], [-0.27, 0.85]]],
    [[[-0.16, 1.42], [0.18, 1.42], [0.32, 0.95], [0.16, 0.95], [0.34, 0.04], [0.2, 0.02], [0.02, 0.7], [-0.26, 0.06], [-0.36, 0.14], [-0.14, 0.9], [-0.26, 1]]],
    [[[-0.2, 1.42], [0.2, 1.42], [0.25, 0.9], [0.15, 0.85], [0.13, 0.02], [0.02, 0.02], [0, 0.72], [-0.04, 0.02], [-0.16, 0.02], [-0.18, 0.85], [-0.25, 0.9]], [[0.22, 0.88], [0.5, 0.88], [0.5, 0.55], [0.22, 0.55]]]
  ];
  const HEAD = Array.from({ length: 8 }, (_, i) => [Math.cos(i * Math.PI / 4) * 0.115, 1.6 + Math.sin(i * Math.PI / 4) * 0.14]);
  const DRAWN = POSES.map(shapes => {   // each shape's outline, and its inside filled with level strokes
    const segs = [];
    shapes.concat([HEAD]).forEach(s => {
      s.forEach((p, i) => segs.push([p, s[(i + 1) % s.length]]));
      const [lo, hi] = span(s, [0, 1]);
      for (let z = lo + 0.05; z < hi; z += 0.09) runs([s], [1, 0], [0, 1], z, 0).concat().forEach(([a, b]) => segs.push([[a, z], [b, z]]));
    });
    return segs;
  });
  // The people as lines, turned to face the camera; from straight above, each is a head and shoulders.
  function people(spots, bearing, pitch) {
    const out = [], b = bearing * Math.PI / 180;
    spots.forEach(({ at, tall, pose, flip }) => {
      const kx = 111320 * Math.cos(at[1] * Math.PI / 180), ky = 111320;
      if (pitch < 25) {
        const t = b + pose * 1.1 * flip, c = Math.cos(t), s = Math.sin(t), N = 10;
        [[0.3, 0.15], [0.12, 0.12]].forEach(([rx, ry]) => {
          for (let i = 0; i < N; i++) { const e = k => { const w = k / N * Math.PI * 2, x = Math.cos(w) * rx * tall, y = Math.sin(w) * ry * tall; return [at[0] + (x * c - y * s) / kx, at[1] + (x * s + y * c) / ky, 0.05]; }; out.push([e(i), e(i + 1)]); }
        });
        return;
      }
      const x = Math.cos(b) * flip * tall / kx, y = -Math.sin(b) * flip * tall / ky;
      DRAWN[pose].forEach(([p, q]) => out.push([[at[0] + p[0] * x, at[1] + p[0] * y, p[1] * tall], [at[0] + q[0] * x, at[1] + q[0] * y, q[1] * tall]]));
    });
    return out;
  }

  root.AtlasBuildingDetail = { of, crowd, people, inside };
})(typeof window !== 'undefined' ? window : globalThis);
