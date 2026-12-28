// Influence mode: the atlas seen from the sender's side (user, 17 Nov 2026: "switch the perspective a little from the receivers
// to the senders ... and see what kind of influence they're buying"; "build it as layer on top of the app for now like a gossip mode").
//
// It reads assets/influence.json, written by tools/build_influence.py from the reviewed entries in data/influence_review.json:
// for each pilot funder, every tie where a record says what came with the money (a name, a seat, a programme, access, a
// building, silence, a tax break, licence to operate), or that the tie ended or met protest. Nothing here is inferred: each
// entry is a sentence of the record, summarised by the editor, with the record's sources for it.
//
// Switched on, it does four things and nothing else:
//   - the map shows the funders at their head offices instead of the spaces (user, 17 Nov 2026: "Influence mode needs to
//     switch the map from culture spaces to cultural funders"); a picked funder shows its spaces, joined to its office
//     (window.atlasModeKeep, read by assets/layers.js; atlasInfluenceDraw and atlasInfluencePointer, called by index.html)
//   - the chat says in two lines what the mode is
//   - a space's record leads with "What influence the sponsorship buys" (once "What came with the money")
//   - a funder's record (assets/hq-detail.js) leads with its ledger: what it got, kind by kind, space by space
//
// The sender is the subject (user, 17 Nov 2026: "If the money doesn't go to culture it doesn't disappear so who is at
// fault?"). A space that says no ends one tie, not the money: so a funder's ledger also says where its money comes from and
// what else it pays for beside culture (hand-sourced facts, data/influence_senders.json, each with its own source), and,
// when a space ended a tie, which ties the records still date after that and do not say ended. On the map every space stays,
// faint where no money goes and darker the more funders reach it; a picked funder's spaces come up in full ink and the rest of
// the world stays pale (see "The field" below). An ended tie is a dashed line, the one line drawn unasked.
// Switched off, all four go and the page is as it was. Its look is the "INFLUENCE MODE" block at the end of assets/sheet.css.
//
// The atlas opens on this map since 6 Dec 2026 (user: "Switch influence map and museums", then "So it lands on influence
// map"), and the museums are the view a visitor switches to: see "The toggle" and init() below, and assets/landing.js for
// the addresses that still open on the museums. The same day the map took on more (user: "Add more information to
// influence map", and of four things offered, all four): the public funders (mergeMoney), a filter for each thing a funder
// got (the measures), more funders named at world zoom (the names, in atlasInfluenceDraw) and one sentence over the map
// that says what the dots are (explain).
(function () {
  let DATA = null, STUDY = null, ART = null, loading = null, on = false;
  const BY_SPACE = new Map(), BY_FUNDER = new Map();

  function load() {
    if (DATA) return Promise.resolve(DATA);
    if (loading) return loading;
    loading = fetch('assets/influence.json?v=42', { cache: 'no-cache' }).then(r => r.json()).then(d => {
      DATA = d;
      d.funders.forEach(f => {
        BY_FUNDER.set(f.key, f);
        f.ties.forEach(t => {
          if (!BY_SPACE.has(t.space)) BY_SPACE.set(t.space, []);
          BY_SPACE.get(t.space).push({ funder: f, tie: t });
        });
      });
      return d;
    }).catch(() => { loading = null; return null; });
    // The MoMA Influence Map study's entries, text only (assets/moma-influence.json, tools/build_moma_influence.mjs). Read
    // beside the ledger; if it fails to load, MoMA's record simply goes without it.
    fetch('assets/moma-influence.json?v=8d', { cache: 'no-cache' }).then(r => r.json()).then(d => { STUDY = d; mergeStudy(); }).catch(() => {});
    // What art each funder's money goes to (tools/build_art_periods.py). Read beside the ledger; without it a record
    // simply goes without the row.
    fetch('assets/art-periods.json?v=6', { cache: 'no-cache' }).then(r => r.json()).then(d => { ART = d; }).catch(() => {});
    return loading;
  }

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // What came with the money, one plain label per kind, the user's own list (user, 19 Nov 2026: "just keep this not need
  // another column"): no second wording for the influence, and no note under a ledger row's heading. assets/influence.json
  // keeps its own labels and these win. "Its name on something" became "Its name on a building, room or prize" (user, 19 Nov 2026).
  const CAME = { name: 'Its name on a building, room or prize', seat: 'A board seat', programme: 'A show or programme it paid for',
    building: 'A building or endowment', access: 'Galas and perks', silence: 'Secrecy', licence: 'An image clean-up',
    tax: 'A tax break', money: 'Money only', status: 'Honours and standing' };
  const label = k => { if (CAME[k]) return CAME[k]; const x = DATA && DATA.kinds.find(q => q.key === k); return x ? x.label : k; };
  // The ledger's title (user, 27 Nov 2026: "rename it nto What influence does museum sponsorship buy or similar"); it was
  // "What came with the money". On 28 Nov 2026 the row titles were made plain labels ("What the funder got", "Museums
  // that ended the tie" ...) and the user put eleven of them back the same day, shown the list: "actually keep these".
  // They stay as they are here and in assets/hq-detail.js: this title, An image clean-up, Galas and perks, Honours and
  // standing, When a museum said no, What art it backs, Political giving. (Funds alongside was cut: user, 6 Dec 2026.)
  // A funder's record lost three more on 19 Dec 2026 (user, on Interceramic: "these titles are redundand: Where the money
  // comes from, Money only, and Giving to museums / Gives to 1 museum"; "sometimes the title is not neded"): its record
  // opens with untitled lines (where the money comes from, how many museums it gives to, and its gifts when nothing came
  // with any of them), and "Where the money comes from" is kept only over words that do not say it themselves. A museum's
  // record lost "Money only" the same day (spacePart).
  const TITLE = 'What influence the sponsorship buys';
  const plural = (n, one, many) => `${n} ${n === 1 ? one : (many || one + 's')}`;
  // The order a ledger lists kinds: what was bought first, money alone last.
  const ORDER = ['name', 'seat', 'status', 'programme', 'building', 'access', 'silence', 'licence', 'tax', 'money'];

  // The ledger has no line under its title (user, 17 Nov 2026, of "15 ties with 14 spaces. At 7 it got something back: ...":
  // "do not add this explanation"). The rows below say what it got, kind by kind.

  // A tie's year, from a date like "2023-12" or "2019"; a date the record could not give is null.
  const yearOf = t => { const m = String(t.date || '').match(/\b(1[89]|20)\d\d\b/); return m ? +m[0] : null; };
  // The year a tie ended. An entry is sometimes dated at the gift (the Guggenheim's Sackler centre, 1995; Hay, 2017) with
  // the end in its summary ("the name was removed in 2022", "suspended in May 2024"), so it is the latest year either names.
  const endYearOf = t => { const ys = (String(t.summary || '') + ' ' + String(t.date || '')).match(/\b(1[89]|20)\d\d\b/g); return ys ? Math.max(...ys.map(Number)) : null; };
  // When a space said no: the ties that ended, and the ties the records date in or after the first refusal and do not say
  // ended, at spaces that did not end it later. Nothing is claimed about the same money moving; only what the records date.
  function afterNo(f) {
    const ended = f.ties.filter(t => t.ended);
    const ys = ended.map(endYearOf).filter(y => y != null);
    if (!ended.length || !ys.length) return { ended, first: null, kept: [] };
    const first = Math.min(...ys);
    const endedAt = new Map();
    ended.forEach(t => { const y = endYearOf(t); if (y != null) endedAt.set(t.space, Math.max(endedAt.get(t.space) || 0, y)); });
    const kept = f.ties.filter(t => !t.ended && yearOf(t) != null && yearOf(t) >= first && !(endedAt.get(t.space) >= yearOf(t)))
      .sort((a, b) => yearOf(a) - yearOf(b));
    return { ended: ended.slice().sort((a, b) => (endYearOf(a) || 0) - (endYearOf(b) || 0)), first, kept };
  }

  // ---- The money map's funders join the ledger's ----
  // The funding maps (assets/money-maps.json and the offices of assets/hq.json, through window.atlasHq) name far more private
  // funders than the ledger reads by hand. Each one with a head office joins the map as a dot, its spaces those the records
  // name it on; a ledger funder gains the spaces the funding maps name it on beyond its ledger. A funder from the maps alone
  // (moneyOnly) has no ledger: its record is its office's, which lists the spaces it funds. Public bodies stayed out until
  // 6 Dec 2026, as they do in the ledger, since the question was what private money buys. They are on the map now (user:
  // "Public funders too"): each government, ministry, arts council or city with an office on record is a dot like any
  // other, kind 'gov', with the spaces the funding maps name it on. What private money buys is still one press away, under
  // Private money, and the public side alone under Public money (the measures, below).
  let merged = false;
  function mergeMoney() {
    const hq = window.atlasHq;
    if (merged || !DATA || !hq || !hq.loaded || !hq.loaded() || !hq.moneyFunders) return;
    merged = true;
    const own = new Set(DATA.funders.map(f => f.key)), offices = new Set();
    DATA.funders.forEach(f => {
      const ledger = new Set(f.ties.map(t => t.space));
      f.moneySpaces = hq.spacesOfKey(f.key).filter(q => !ledger.has(q.id));
      const r = hq.funderRecord && hq.funderRecord(f.key); if (r && !r.noOffice) offices.add(r.key);
    });
    hq.moneyFunders().forEach(m => {
      if (offices.has(m.key) || m.keys.some(k => own.has(k))) return;
      const f = { key: m.key, name: m.name, kind: m.k === 'corp' ? 'corp' : m.k === 'priv' ? 'fund' : 'found', hq: m.hq, ties: [], moneySpaces: m.spaces, moneyOnly: true };
      DATA.funders.push(f); BY_FUNDER.set(f.key, f);
    });
    // The public funders (hq.publicFunders, assets/layers.js): one dot per body, never one the ledger or the lines above hold.
    (hq.publicFunders ? hq.publicFunders() : []).forEach(m => {
      if (m.keys.some(k => own.has(k) || BY_FUNDER.has(k))) return;
      const f = { key: m.key, name: m.name, kind: 'gov', hq: m.hq, ties: [], moneySpaces: m.spaces, moneyOnly: true };
      DATA.funders.push(f); BY_FUNDER.set(f.key, f);
    });
    DATA.funders.forEach(f => { delete f._ms; });
    fan = null;
    mergeStudy();
    repick();
    followRecord();   // a record opened from a link before the funding maps were in
    if (window.scheduleRender) window.scheduleRender();
  }
  // MoMA's funders from the MoMA Influence Map study join as dots (user, 17 Nov 2026: "show moma funders as dots on
  // the influence map"; "show government funders too"; "add the other public bodies too"; "add the other MoMA trustees as dots too"; the list and the offices are in tools/build_moma_influence.mjs). One the map already draws gains
  // MoMA among its museums; the rest are new dots at their offices, with MoMA as their one museum. Run once, after the
  // funding maps have joined, so a funder they name is never drawn twice.
  let studyMerged = false;
  // A funder picked before a file was in (a link to its record) keeps the museums that file adds too: its set was made from
  // the ledger alone, and BMW's street map in Munich said "none of 21 museums shown".
  function repick() {
    if (!picked) return;
    pickedSpaces = lensIds ? new Set([...keptSpaces(picked)].filter(id => lensIds.has(id))) : keptSpaces(picked);
    if (typeof window.atlasRefilter === 'function') window.atlasRefilter();
  }
  function mergeStudy() {
    if (studyMerged || !merged || !DATA || !STUDY || !STUDY.funders) return;
    studyMerged = true;
    const inst = (g('ALL_INSTITUTIONS') || []).find(i => i.id === STUDY.space);
    const space = { id: STUDY.space, name: inst ? inst.name : 'MoMA' };
    const norm = x => String(x || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
    STUDY.funders.forEach(s => {
      const names = new Set([s.name, ...(s.names || [])].map(norm));
      let f = (s.keys || []).map(k => BY_FUNDER.get(k)).find(Boolean) || DATA.funders.find(q => names.has(norm(q.name)));
      if (!f) {
        if (!s.hq) return;
        f = { key: 'moma-study:' + norm(s.name).replace(/ /g, '-'), name: s.name, kind: s.kind, hq: Object.assign({ n: s.name }, s.hq), ties: [], moneySpaces: [], moneyOnly: true, study: s.from, notFunder: !!s.notFunder, kindLabel: s.kindLabel || (s.notFunder ? 'Public body' : '') };
        DATA.funders.push(f); BY_FUNDER.set(f.key, f);
      }
      f.moneySpaces = f.moneySpaces || [];
      if (!f.ties.some(t => t.space === space.id) && !f.moneySpaces.some(q => q.id === space.id)) f.moneySpaces.push(space);
      delete f._ms;
    });
    fan = null;
    repick();
    if (window.scheduleRender) window.scheduleRender();
  }

  // ---- The map: the funders, not the spaces ----
  // No space is drawn while the mode is on, except the spaces of the funder picked, which come back joined to its office.
  let picked = null;   // the funder whose spaces are on the map
  // Every space a funder reaches on the map, from its ledger and, under Culture, from the funding maps (user, 17 Nov 2026:
  // "Influence mode is now money map. Combine the research"): id -> { name, open }. A space every ledger tie of which ended
  // is not open, so its line is dashed. Kept per funder and measure; mergeMoney clears it.
  function mapSpaces(f, m = MEASURE) {
    const c = f._ms || (f._ms = {}); if (c[m]) return c[m];
    const out = new Map();
    // Private money and Public money are Culture for one side only: a funder of the other side reaches nothing under them.
    if (!inSide(f, m)) return (c[m] = out);
    // Propaganda: the museums it funds that a state or regime has used for propaganda, now or in the past (propSpaces).
    // Altered or removed: the museums it funds where a work was altered, taken off display or cancelled (changedSpaces).
    if (m === 'propaganda' || m === 'changed') {
      const P = m === 'changed' ? changedSpaces() : propSpaces(); if (!P) return out;
      mapSpaces(f, 'culture').forEach((x, id) => { if (P.has(id)) out.set(id, x); });
      return (c[m] = out);
    }
    // `direct`: some tie here is not money passed through another body (Ford audit). A space reached only through one is
    // drawn dotted, so no direct money line runs from the funder to it.
    tiesFor(f, m).forEach(t => { const x = out.get(t.space) || { name: t.space_name, open: false, direct: false }; if (!t.ended) x.open = true; if (!t.via) x.direct = true; out.set(t.space, x); });
    if (WHOLE[m]) (f.moneySpaces || []).forEach(q => { if (!out.has(q.id)) out.set(q.id, { name: q.name, open: true }); });
    return (c[m] = out);
  }
  const spacesOf = f => new Set(mapSpaces(f, 'culture').keys());
  // The museums of a picked funder that stay on the map. Under Propaganda or Cancelled art only the museums that filter is
  // about stay (user, 21 Dec 2026: "canceled art filter is not working": Arts Council England, picked under Cancelled art,
  // kept every museum it funds on the map, not the three where a work was cancelled or changed).
  const keptSpaces = f => (COUNTED[MEASURE] ? new Set(mapSpaces(f).keys()) : spacesOf(f));
  let pickedSpaces = null;
  // The lens the picked funder is read through (assets/influence-lenses.js, user, 6 Dec 2026: "then five dimensions"):
  // under Reach every museum of the funder's is in ink; under the other four only the museums that lens is about.
  let LENS = 'reach', lensIds = null;
  const pickedMap = () => {
    const m = mapSpaces(picked);
    if (!lensIds) return m;
    return new Map([...m].filter(([id]) => lensIds.has(id)));
  };
  // A space opened some other way (the search, the chat, a record) stays on the map too, so its pin has somewhere to be.
  // The spaces are hidden from the moment the mode is on, while its entries are still loading too: until 7 Dec 2026 they
  // were hidden only once the 2.6 MB ledger was in, so the atlas opened on the museums' map, which went when the funders
  // came (user, 7 Dec 2026: "map on load shows museum map and is flickering"). If the ledger fails to load (`loading` is
  // cleared), the map shows the spaces again.
  // While a funder's record is in front of that space's in the Details tab (funderInFront, below), the space stays only if
  // it is one of the funder's: the map shows what the tab shows.
  // On the street map no funder is drawn, so with none picked every museum shows there: zooming in from the funders ended on
  // empty streets under "none of 39 museums shown".
  window.atlasModeKeep = () => (on && (DATA || loading) && (picked || !g('isCityStreetViewActive')) ? (i => !!(i && ((pickedSpaces && pickedSpaces.has(i.id)) || (i === g('selectedInstitution') && !funderInFront())))) : null);
  // The same for the lists beside the map (assets/desktop-maps.js): the picked funder's museums, or null for no filter.
  window.atlasModeListKeep = () => { const kept = on && pickedSpaces; return kept ? (i => !!(i && kept.has(i.id))) : null; };
  // Names the picked funder, so a list is written again when one funder follows another.
  window.atlasModeListKey = () => (on && picked ? picked.name : '');
  // The museums of the funder one of these keys names, for the lines from its office over the streets (assets/layers.js).
  window.atlasInfluenceSpaces = keys => { const f = DATA && keys.map(k => BY_FUNDER.get(k)).find(Boolean); return f ? spacesOf(f) : null; };
  function pick(f) {
    LENS = 'reach'; lensIds = null;
    picked = f; pickedSpaces = f ? keptSpaces(f) : null;
    document.body.classList.toggle('influence-picked', !!f);
    if (f) understood();
    if (typeof window.atlasRefilter === 'function') window.atlasRefilter();
    else if (window.scheduleRender) window.scheduleRender();
  }
  const isDark = () => document.documentElement.getAttribute('data-theme') === 'dark';
  // Funders in one city fan out around it, as the offices of assets/layers.js do, so London's two never sit on each other.
  let fan = null;
  function fanOut() {
    fan = new Map();
    const byCity = new Map();
    DATA.funders.filter(f => f.hq).forEach(f => { const k = f.hq.lat.toFixed(1) + ',' + f.hq.lon.toFixed(1); if (!byCity.has(k)) byCity.set(k, []); byCity.get(k).push(f); });
    // The widest-reaching funder sits on the office and the rest spiral out from it in order of reach, so the big names
    // stay nearest their city. Only the place in the spiral is kept here; spread() turns it into pixels at the map's zoom.
    byCity.forEach(list => {
      list.sort((a, b) => cultureSpaces(b) - cultureSpaces(a));
      const outer = list.length > 1 ? 18 + 6 * Math.sqrt(list.length - 1) : 0;
      list.forEach((f, i) => fan.set(f, { a: -Math.PI / 2 + i * 2.39996, rr: i === 0 ? 0 : 18 + 6 * Math.sqrt(i), outer }));
    });
  }
  // A city's spiral, in pixels, at a globe radius of r. Its natural spacing (18px out, then 6 times the root of the place)
  // took New York's several hundred funders some 120px out over the Atlantic at world zoom, a cloud of dots at sea that
  // read as places (user, 18 Nov 2026: "keep working on it", then "there are dots in the ocean"). A cap in pixels (a
  // twenty-fourth of the globe's radius, never under 10px) cleared the Atlantic but not a narrow coast: Wellington's few
  // funders still sat in the sea round New Zealand ("i still couls see some dots in the waterr"). So the cap is now a
  // distance on the ground: the spiral's outer edge is held to SPIRAL_RAD of arc, about 19km, which is r * SPIRAL_RAD in
  // pixels. At world zoom that is about a pixel, so a city's funders sit on its office; their pale dots are one shape
  // filled once, so the pile does not darken. The spiral opens as the map closes in on the city, and reaches its natural
  // spacing only where a city fills the screen and each dot can be pointed at.
  const SPIRAL_RAD = 0.003;
  function spread(o, r) {
    if (!o || !o.rr) return { dx: 0, dy: 0 };
    const k = Math.min(1, r * SPIRAL_RAD / o.outer), d = o.rr * k;
    return { dx: Math.cos(o.a) * d, dy: Math.sin(o.a) * d };
  }
  // A great-circle path from the office to a space, cut where it goes behind the globe.
  // `from`: how far the funder's dot stands from its office; the line leaves from the dot and eases onto its true way.
  function arc(ctx, project, r, cx, cy, a, b, from) {
    const rad = Math.PI / 180, v = (lon, lat) => [Math.cos(lat * rad) * Math.cos(lon * rad), Math.cos(lat * rad) * Math.sin(lon * rad), Math.sin(lat * rad)];
    const p = v(a.lon, a.lat), q = v(b.lon, b.lat);
    const w = Math.acos(Math.max(-1, Math.min(1, p[0] * q[0] + p[1] * q[1] + p[2] * q[2])));
    const n = Math.max(2, Math.ceil(w / (2 * rad)));
    const pts = [];
    for (let i = 0; i <= n; i++) {
      const t = i / n, s1 = w ? Math.sin((1 - t) * w) / Math.sin(w) : 1 - t, s2 = w ? Math.sin(t * w) / Math.sin(w) : t;
      const x = s1 * p[0] + s2 * q[0], y = s1 * p[1] + s2 * q[1], z = s1 * p[2] + s2 * q[2];
      const pt = project(Math.atan2(y, x) / rad, Math.atan2(z, Math.hypot(x, y)) / rad, r, cx, cy);
      pts.push(from ? Object.assign({}, pt, { x: pt.x + from[0] * (1 - t), y: pt.y + from[1] * (1 - t) }) : pt);
    }
    // On the flat (Winkel) map every point is "front", so a path that runs off one edge comes back in at the other: the
    // pen lifts there, as the coastlines do (index.html), or the two ends are joined by a straight line across the map.
    const flat = pts[0].lam != null;
    const seamAt = i => flat && Math.abs(pts[i].lam - pts[i - 1].lam) > Math.PI;
    ctx.beginPath();
    // On the flat map a route that wanders far out of its way, as Munich to Tokyo does over the top of the map, where the
    // pole is a line (user, 17 Nov 2026: "Shorten the Tokyo line so it doesn't run along the top edge"), is drawn as a
    // gentle bow between its two ends instead, bent the way the true route goes. "Far out of its way" is a path more than a
    // tenth longer than the straight line between its ends; the bow is at most 15% of that line. A route that crosses the
    // edge is bowed only when every crossing comes back in nearer than its two ends are to each other, as one over the pole
    // line does; a route that leaves at one side of the map and comes back at the other (Munich to Auckland) keeps its
    // two pieces, since a straight bow would invent a way across the map that the route does not take.
    if (flat) {
      const A = pts[0], B = pts[pts.length - 1], chord = Math.hypot(B.x - A.x, B.y - A.y);
      let len = 0, wide = false;
      for (let i = 1; i < pts.length; i++) {
        const d = Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y);
        if (seamAt(i)) { if (d >= chord) wide = true; } else len += d;
      }
      if (!wide && chord > 0 && len > 1.1 * chord) {
        const mx = (A.x + B.x) / 2, my = (A.y + B.y) / 2, M = pts[Math.floor(pts.length / 2)];
        const nx = -(B.y - A.y) / chord, ny = (B.x - A.x) / chord;   // the chord's normal
        const side = Math.sign((M.x - mx) * nx + (M.y - my) * ny) || 1;
        const k = 0.3 * chord * side;   // a quadratic's middle sits halfway to its control point: a bow of 15%
        ctx.moveTo(A.x, A.y);
        ctx.quadraticCurveTo(mx + nx * k, my + ny * k, B.x, B.y);
        ctx.stroke();
        return;
      }
    }
    let down = false;
    pts.forEach((pt, i) => {
      if (!pt.front) { down = false; return; }
      if (down && !seamAt(i)) ctx.lineTo(pt.x, pt.y); else { ctx.moveTo(pt.x, pt.y); down = true; }
    });
    ctx.stroke();
  }
  // Every funder is a dot (user, 17 Nov 2026: "just do dots dont do different figure"); its size says how many spaces it
  // reaches. Company or family is said in its record and in the chat, not by the shape.
  // Every dot is 6px across whatever the measure (user, 17 Nov 2026: "these dots are way too big, make all dots same size
  // and like 4px", then "make the dots a bit bigger"); the measure is said by the figure in the label, not by the size.
  const DOT = 3;
  function mark(ctx, f, x, y) {
    ctx.beginPath();
    ctx.arc(x, y, DOT, 0, Math.PI * 2);
    ctx.closePath();
  }
  // Each dot is coloured by what kind of funder it is (user, 8 Dec 2026: "color code them"): a public body, a company, a
  // foundation, or a family or private donor ('fund' in the funding maps). The colours keep clear of the link blue the
  // picked funder's museums are named in, and each is a separate hue for the common kinds of colour blindness.
  // Since 14 Dec 2026 the eight values are colours of the Displaay type foundry's typefaces page (user: "change these
  // colors to the other ones, too obvious choice", then "use colors from here https://displaay.net/typefaces"): violet,
  // red-orange, aqua and pink, in place of green, orange, amber and purple. The four differ in lightness as well as hue,
  // so they stay apart for protan, deutan and tritan sight; black text on each `dark` measures 5.8:1 or better, and `on`,
  // the pill's type on `light`, 4.5:1 or better.
  const KINDS = [
    { key: 'gov', plural: 'public bodies', label: 'Public body', light: '#8250ff', on: '#fff', dark: '#a26bff' },
    { key: 'corp', plural: 'companies', label: 'Company', light: '#ff351a', on: '#000', dark: '#ff351a' },
    { key: 'found', plural: 'foundations', label: 'Foundation', light: '#3b9291', on: '#000', dark: '#b8fbff' },
    { key: 'family', plural: 'families and private donors', label: 'Family or private donor', light: '#a2124c', on: '#fff', dark: '#ffa0ff' }
  ];
  const kindOf = f => f.kind === 'gov' || f.kind === 'corp' || f.kind === 'found' ? f.kind : 'family';
  const colourOf = f => { if (MEASURE_DOTS[MEASURE]) return MEASURE_DOTS[MEASURE]; const k = KINDS.find(q => q.key === kindOf(f)); return isDark() ? k.dark : k.light; };
  // The kinds are filters too (user, 8 Dec 2026: "make this all into filters and fill in pills with colors for last 4
  // filters instead of dots"): the key's four rows became buttons in the filter row, each filled with its dot's colour.
  // One kind at a time, on top of the measure: pressed, the map keeps only that kind's funders; pressed again, all kinds.
  let KIND = null;
  const kindOk = f => !KIND || kindOf(f) === KIND;
  // Dots never overlap (user, 8 Dec 2026: "they overlap ... make them into proper dots"). Every frame each dot looks for a
  // free place round its office, the widest-reaching first, on a sunflower spiral of trial places; the place it had last
  // frame is tried first, so a dot does not hop as the globe turns. How far a dot may stand from its office is a distance
  // on the ground (four times the old spiral's, SPIRAL_RAD), so at world zoom a city keeps a small tight cluster and its
  // other funders wait for the map to close in, as names do; never less than one ring, never more than 96px.
  const GAP = 2 * DOT + 2;
  let SPOT = new Map();
  let OFF = new Map();
  let REACH_OF = { key: null, by: new Map() };
  // ---- The measures: cultural giving next to lobbying and political giving ----
  // (user, 17 Nov 2026: "Set cultural giving next to their public lobbying, political donation and sponsorship filings
  // (filters on influence map) ... This is the part that actually answers 'who is at fault?'"). One measure at a time
  // sizes the dots and labels each with its figure. Every figure is in data/influence_senders.json under `figures`, with
  // its own source: culture from the atlas entries, US lobbying from the Lobbying Disclosure Act reports (lda.gov), EU
  // lobbying from the EU Transparency Register, political giving from corporate PAC reports to the Federal Election
  // Commission. A funder with no figure for the measure is a small hollow dot, its name only on pointing: no filing found
  // is not the same as nothing spent, so it is never drawn as zero.
  const fmtMoney = (v, cur) => {
    const sym = { USD: '$', EUR: '€', GBP: '£', AUD: 'A$', CAD: 'C$', BRL: 'R$', QAR: 'QAR ', INR: 'Rs ' }[cur] || '$';
    if (v >= 1e9) return `${sym}${(v / 1e9).toFixed(v >= 1e10 ? 0 : 1).replace(/\.0$/, '')}bn`;
    if (v >= 1e6) return `${sym}${(v / 1e6).toFixed(v >= 1e7 ? 0 : 1).replace(/\.0$/, '')}M`;
    if (v >= 1e3) return `${sym}${Math.round(v / 1e3)}k`;
    return `${sym}${Math.round(v)}`;
  };
  const fig = f => (f.sender && f.sender.figures) || {};
  const cultureSpaces = f => Math.max((fig(f).culture || {}).spaces || 0, mapSpaces(f, 'culture').size);
  // The two sides of the money (user, 6 Dec 2026: "Public funders too"). A public funder is kind 'gov': a government, a
  // ministry, an arts council, a city. WHOLE names the measures that count every space a funder is named on, the funding
  // maps' as well as the ledger's; the rest count only the ties that fit them.
  const isPublic = f => f.kind === 'gov';
  const WHOLE = { culture: 1, private: 1, public: 1 };
  const inSide = (f, m) => m === 'public' ? isPublic(f) : m === 'private' ? !isPublic(f) : true;
  // What a funder got (user, 6 Dec 2026: "What each funder got"): four of the ledger's kinds as filters of their own. Under
  // one, the map keeps only the funders the records say got that, each labelled with how many museums gave it. The count is
  // of ledger ties, which are read by hand and only for private funders, so no public funder shows under them.
  const GOT = { name: 1, seat: 1, building: 1, programme: 1 };
  // Propaganda (user, 6 Dec 2026: "Add propaganda filter on influence map"): the map keeps only the funders of museums the
  // records say a state or regime has used for propaganda, today or in the past (a record's `propaganda`, the same list as the
  // Propaganda filter over the museums, assets/layers.js), each labelled with how many such museums it funds. It counts the
  // funding maps' spaces as well as the ledger's, as Culture does. Null until the records are in, so nothing is cached empty.
  let PROP = null;
  function propSpaces() {
    if (PROP) return PROP;
    const insts = g('ALL_INSTITUTIONS') || []; if (!insts.length) return null;
    PROP = new Map(insts.filter(i => i && i.propaganda && i.propaganda.length).map(i => [i.id, i]));
    return PROP;
  }
  // Altered or removed (user, 19 Dec 2026: "i still do not see it on atlas", of the Altered or removed filter, which was on
  // the museums' filter row only and so not on the map the atlas opens on): the map keeps only the funders of museums where
  // a work was altered, taken off display or cancelled before opening (a record's `changed_works`, the same list as the
  // Altered or removed filter over the museums, assets/layers.js), each labelled with how many such museums it funds.
  let CHANGED = null;
  function changedSpaces() {
    if (CHANGED) return CHANGED;
    const insts = g('ALL_INSTITUTIONS') || []; if (!insts.length) return null;
    CHANGED = new Map(insts.filter(i => i && i.changed_works && i.changed_works.length).map(i => [i.id, i]));
    return CHANGED;
  }
  const COUNTED = { propaganda: 1, changed: 1 };
  // The figure beside a funder's name is the number alone (user, 6 Dec 2026: "Do not say 1 museum, just say number"). It
  // read "1 museum" or "14 museums" until then, on every name on the map. What the number counts is said once, by the
  // sentence over the map (LINE) and by the chat's line for each filter.
  const museums = n => (n ? String(n) : '');
  const got = (k, label, what) => ({ label, noun: label.toLowerCase(), what, value: f => mapSpaces(f, k).size || null, text: f => museums(mapSpaces(f, k).size) });
  // A funder known only from the MoMA study names MoMA instead of "1 museum" (user, 17 Nov 2026: "keep working on this"),
  // so the CIA or a trustee does not read as a museum funder at large.
  const cultureText = f => { const n = cultureSpaces(f); if (n === 1 && f.study) return 'MoMA'; return museums(n); };
  // The government a link says was lobbied: its own `gov`, or the United States or the EU for a link filed under those.
  const govOf = l => l.gov || ({ us: 'the United States', eu: 'the EU' })[l.measure] || '';
  const MEASURES = {
    // A funder with no hand-sourced figures yet (the private fortunes added 17 Nov 2026) counts the spaces its kept entries
    // name, which is how the sourced figure is counted too; culture is never a missing filing, so never a hollow dot.
    // Its button is Clear all (user, 8 Dec 2026: "Make it into button clean all", of the Culture button), so the chat calls
    // it All funders.
    culture: { label: 'All funders', what: 'how many museums it gives to',
      value: f => cultureSpaces(f) || null, text: cultureText },
    private: { label: 'Private money', noun: 'private money', what: 'how many museums it gives to',
      value: f => (isPublic(f) ? null : cultureSpaces(f) || null), text: cultureText },
    public: { label: 'Public money', noun: 'public money', what: 'how many museums it gives to',
      value: f => (isPublic(f) ? cultureSpaces(f) || null : null), text: cultureText },
    name: got('name', 'Name on a building', 'how many museums carry its name on a building, a room or a prize'),
    seat: got('seat', 'Board seat', 'how many museums gave it a seat on the board'),
    building: got('building', 'Building or endowment', 'how many museums got a building or an endowment from it'),
    programme: got('programme', 'Show or programme', 'how many museums ran a show or a programme on its money'),
    propaganda: got('propaganda', 'Propaganda', 'how many museums it funds that a government has used for propaganda'),
    // Named Cancelled art on 19 Dec 2026 (user: "not clear naming", of Altered or removed).
    changed: got('changed', 'Cancelled art', 'how many museums it funds that cancelled a show or took down or changed a work'),
    // One Lobbying filter (user, 6 Dec 2026: "just add filter lobbying", naming Philip Morris's calls through New York arts
    // groups, Chevron's and Amazon's Kennedy Center gifts on their lobbying reports and Sony's briefing for LACMA, "and check
    // other sponsors on that too"). Earlier that day the US, EU, Political giving and Other lobbying filters had gone. A
    // funder counts at a space where a link says it lobbied a government through that space or a show it paid for:
    // getting the space to call officials, a gift reported as lobbying, a briefing for the museum's ask, a sponsored festival
    // used to court a government it wanted licences from. Hospitality, openings, board seats and leases are not lobbying
    // and stay in the ledger as access. Political giving and the lobbying totals are on neither the map nor the record.
    lobbying: { label: 'Lobbying', noun: 'lobbying', what: 'which governments it lobbied through a museum',
      value: () => null,
      text: f => { const g = [...new Set(tiesFor(f, 'lobbying').flatMap(t => (t.links || []).map(govOf)).filter(Boolean))]; return g.length ? `lobbying ${g.length > 1 ? g.slice(0, -1).join(', ') + ' and ' + g[g.length - 1] : g[0]}` : ''; } },
    // Self-funded left the Influence map (user, 6 Dec 2026: "It shows cultural space rather sponsors"): every filter here is
    // about funders. It is a filter over the museums now (assets/layers.js, SPACE_TEST.self).
  };
  let MEASURE = 'culture';
  // A money measure shows only where a record ties it to a space (user, 17 Nov 2026: "the lobbying need to appear only if it
  // was shown at that particular cultural space not that the company does lobbying in general, same for other filters").
  // A company's lobbying or political giving in general says nothing about a museum; a tie's `links` (from
  // data/influence_review.json, each { measure: 'us' | 'eu' | 'politics', text, source }) is a record that it reached that
  // space: a filing that names the museum, a lobbying event held there, a candidate's fundraiser in its hall. Culture is
  // giving at a space by definition, so every tie counts for it. A funder with no linked tie is not drawn under the measure,
  // and a picked funder's lines go only to the linked spaces.
  // Under a filter for what a funder got, a tie counts when the ledger gives it that kind.
  const tiesFor = (f, m = MEASURE) => WHOLE[m] ? f.ties : GOT[m] ? f.ties.filter(t => (t.kinds || []).includes(m)) : f.ties.filter(t => (t.links || []).some(l => m === 'lobbying' ? l.measure !== 'politics' : l.measure === m));
  const shown = f => kindOk(f) && mapSpaces(f).size > 0;
  // ---- The field: the money as presence, its absence as fading ----
  // (user, 18 Nov 2026: "Maybe it's a little bit about fading out where the money doesn't go? And not using the lines as
  // much?", after Walid Raad, whose colours and lines withdraw from the artworks; then "do this": "Every space stays on the
  // map, set faint. The spaces a funder pays come up in full ink. Picking a funder no longer draws a starburst ... Lines
  // would become the exception: one appears only when you point at a space, or for an ended tie".) Before this the mode
  // took every space off the map, so where the money did not go was not drawn at all, and the lines did all the telling.
  // Now the page still hides the spaces (atlasModeKeep) and this layer draws all of them itself as small ink dots: with no
  // funder picked, a space's ink follows how many funders on the map reach it under the measure (FAINT for none, then up
  // a log scale to full ink for the most reached, MoMA); with one picked, its spaces are the page's own pins and this
  // layer's rings, and every other space is FAINT. ?lines in the address brings back the old drawing, to compare.
  const LINES = /[?&]lines(=|&|$)/.test(location.search);
  // An unreached space; a funder that is not the one in question, its dot and its name. The dots are fainter than the names:
  // at 0.3 the pale dots of Europe's hundreds of funders stacked back up into a dark mass round the picked funder's museums.
  // The pale dots are one shape filled once (below), so their ink no longer adds up where they overlap, and they have no
  // outline; 0.2 reads about as 0.15 with an outline did.
  const FAINT = 0.12, DIM_DOT = 0.3, DIM = 0.35;
  let REACH = null;
  function reach() {
    const key = MEASURE + ':' + (KIND || '') + ':' + DATA.funders.length + ':' + merged + ':' + studyMerged + ':' + !!PROP + ':' + !!CHANGED;
    if (REACH && REACH.key === key) return REACH;
    const by = new Map(); let max = 1;
    DATA.funders.forEach(f => kindOk(f) && mapSpaces(f).forEach((x, id) => { const n = (by.get(id) || 0) + 1; by.set(id, n); if (n > max) max = n; }));
    return (REACH = { key, by, max });
  }
  // Ink in eight steps, so the field is eight paths a frame and not 1,773.
  const STEPS = 8;
  const inkStep = (n, max) => n ? Math.max(1, Math.round(STEPS * Math.log(1 + n) / Math.log(1 + max))) : 0;
  const stepAlpha = k => k ? 0.3 + 0.7 * k / STEPS : FAINT;
  function field(ctx, project, r, cx, cy, ink, insts) {
    const R = reach(), sel = g('selectedInstitution'), paths = [];
    insts.forEach(i => {
      if (typeof i.lat !== 'number' || i === sel || (pickedSpaces && pickedSpaces.has(i.id))) return;
      const pt = project(i.lon, i.lat, r, cx, cy); if (!pt.front) return;
      // From 8 to 14 Dec 2026 the same ink whatever was picked (user, 8 Dec 2026: "dots still change on selection, do not
      // change them"), and then a click on a funder showed nothing (user, 14 Dec 2026: "if i click on sponsor it need to
      // show on map what it is sponsoring right now it doesnt do anything", "the rest needs to fade"). So with a funder
      // picked every space that is not its own is FAINT again; a space opened on its own still changes nothing here.
      const k = picked ? 0 : inkStep(R.by.get(i.id) || 0, R.max);
      (paths[k] || (paths[k] = [])).push(pt);
    });
    ctx.fillStyle = ink;
    paths.forEach((pts, k) => {
      if (!pts) return;
      ctx.globalAlpha = stepAlpha(k);
      ctx.beginPath();
      pts.forEach(pt => { ctx.moveTo(pt.x + 2, pt.y); ctx.arc(pt.x, pt.y, 2, 0, Math.PI * 2); });
      ctx.fill();
    });
    ctx.globalAlpha = 1;
  }
  function setMeasure(m) {
    if (!MEASURES[m] || (m === MEASURE && m !== 'culture')) m = 'culture';
    MEASURE = m;
    paintMeasureButtons();
    if (window.scheduleRender) window.scheduleRender();
    if (on && DATA) sayMeasure();
  }
  function setKind(k) {
    KIND = KINDS.some(q => q.key === k) && k !== KIND ? k : null;
    paintMeasureButtons();
    if (window.scheduleRender) window.scheduleRender();
    if (on && DATA) sayMeasure();
  }
  // The measure's name in the chat, with the kind pressed: "Culture, companies only".
  const measureName = M => {
    const k = KIND && KINDS.find(q => q.key === KIND); if (!k) return M.label;
    return MEASURE === 'culture' ? k.plural[0].toUpperCase() + k.plural.slice(1) : `${M.label}, ${k.plural} only`;
  };
  function sayMeasure() {
    const M = MEASURES[MEASURE];
    // A measure that counts museums (Culture, its two sides, what a funder got) says its top six; a money measure lists
    // every funder with the museums its record ties the money to.
    const counted = !!(WHOLE[MEASURE] || GOT[MEASURE] || COUNTED[MEASURE]);
    const ranked = DATA.funders.filter(f => shown(f) && (M.value(f) || !counted)).sort((a, b) => (M.value(b) || 0) - (M.value(a) || 0));
    if (!counted) {
      // Each funder is listed with the museums its money for this measure is recorded at, and under it what each record
      // says happened there, with its source.
      const items = ranked.map(f => {
        const fig = M.text(f), links = tiesFor(f).flatMap(t => (t.links || []).filter(l => l.measure === MEASURE).map(l => ({ t, l })));
        const sub = links.map(({ t, l }) => `<li><a href="#" class="influence-space-link" data-influence-space="${esc(t.space)}">${esc(t.space_name)}</a>: ${esc(l.text)}</li>`).join('');
        return `<li><a href="#" class="influence-funder-link" data-influence-funder="${esc(f.key)}">${esc(f.name)}</a>${fig ? ` ${esc(fig)}` : ''}<ul class="influence-funders">${sub}</ul></li>`;
      }).join('');
      say(`<div class="influence-chat"><p class="no-indent">${esc(measureName(M))} at a museum${items ? '' : ': none'}.</p>${items ? `<ul class="influence-funders">${items}</ul>` : ''}</div>`);
      return;
    }
    const top = ranked.slice(0, 6).map(f => `<li><a href="#" class="influence-funder-link" data-influence-funder="${esc(f.key)}">${esc(f.name)}</a> ${esc(M.text(f))}</li>`).join('');
    say(`<div class="influence-chat"><p class="no-indent">${esc(measureName(M))}: each dot is labelled with ${esc(M.what)}.</p><ul class="influence-funders">${top}</ul></div>`);
  }
  // The buttons sit in the map's filter row (#gmdChips on a desktop, #gmChips on a phone) and take its place while the mode is
  // on: the space filters have nothing to filter when the map shows funders. assets/layers.js rebuilds that row, so the
  // buttons are put back whenever they go.
  // Since 27 Dec 2026 both tables are inks sampled from the books and posters on Joris Kritis's site, joriskritis.com (user:
  // "change these colors to colors you can find at joris kritis web"): the bright one fills the button, a deeper one of the
  // same family is the dots on the map and the pressed button's ring. Black type reads 4.5:1 or better on all of them.
  const MEASURE_COLOURS = { culture: '#ffb066', lobbying: '#f3dd57',
    // The two sides and the four things a funder got (6 Dec 2026). Black text on each fill measures 6.7:1 or better.
    private: '#f9981d', public: '#55b447', name: '#6dcbdc', seat: '#5799d2', building: '#d3c979', programme: '#f8c595',
    propaganda: '#f67599',
    changed: '#fe5854' };
  // Under a filter every dot is that filter's own colour (user, 25 Dec 2026: "filters are not properly color coded", of a
  // green Public money over violet dots). The pressed button is outlined in this same value (filled with it until
  // 28 Dec 2026), so the button is the key to the map: a deeper ink of its fill's family, 3:1 or better on the map.
  // With no filter on, the dots are coloured by kind, and the four kind buttons are the key.
  const MEASURE_DOTS = { lobbying: '#9a7833', private: '#cd5821', public: '#189743', name: '#018a89', seat: '#488bc9', building: '#767a16', programme: '#b57a56', propaganda: '#e43775', changed: '#e94646' };
  function measureButtons() {
    [['gmdChips', 'gmd-chip'], ['gmChips', 'gm-filter-chip']].forEach(([id, cls]) => {
      const host = document.getElementById(id); if (!host || host.querySelector('[data-influence-measure]')) return;
      // Clear all (user, 8 Dec 2026: "Make it into button clean all", then "put clear all at the start of the row"): it was
      // the Culture filter, which shows every funder and so was what the map shows with no filter on. Pressed, the measure
      // and the kind go back to none; it is faint while there is nothing to clear.
      const c = document.createElement('button');
      c.type = 'button'; c.className = cls + ' ik-clear'; c.dataset.influenceClear = ''; c.textContent = 'Clear all';
      c.title = 'Clear the filters and show every funder';
      c.addEventListener('click', () => { understood(); leaveFocus(); KIND = null; MEASURE = 'culture'; setMeasure('culture'); });
      host.appendChild(c);
      Object.entries(MEASURES).forEach(([k, M]) => {
        if (k === 'culture') return;   // the Clear all button, above
        const b = document.createElement('button');
        b.type = 'button'; b.className = cls; b.dataset.influenceMeasure = k; b.textContent = M.label;
        // Each measure wears its own colour (user, 18 Nov 2026: "color code"), through the coloured-filters rules in
        // atlas.css (.has-color + --layer-color): the full fill off, text and outline on (sheet.css). Black text on every fill measures 6.7:1 or better.
        b.style.setProperty('--layer-color', MEASURE_COLOURS[k]); b.style.setProperty('--ik-dot', MEASURE_DOTS[k]); b.classList.add('has-color');
        b.title = WHOLE[k] || GOT[k] || COUNTED[k] ? `Label each funder with ${M.what}` : `${M.label} at a museum`;
        // A chip leaves one-space mode (user, 20 Nov 2026: "when i click filter map need to show spaces back and get out of
        // one space mode"): the space opened by its Money map button, or a funder picked, lets go, so the measure is read
        // across every space on the map rather than round the one.
        b.addEventListener('click', () => { understood(); leaveFocus(); setMeasure(k); });
        host.appendChild(b);
      });
      // On a phone the row is one line that scrolls sideways, and Cancelled art came eighth, three screens to the right
      // (user, 19 Dec 2026: "show it on the phone too"). There it comes first after Clear all; a desktop row wraps whole.
      if (id === 'gmChips') { const ca = host.querySelector('[data-influence-measure="changed"]'); if (ca) host.insertBefore(ca, c.nextSibling); }
      // The four kinds, each filled with the colour of its dots on the map (setKind, above), on a row of their own.
      const br = document.createElement('span'); br.className = 'ik-break'; br.setAttribute('aria-hidden', 'true'); host.appendChild(br);
      KINDS.forEach(k => {
        const b = document.createElement('button');
        b.type = 'button'; b.className = cls + ' ik-chip'; b.dataset.influenceKind = k.key; b.textContent = k.label;
        b.style.setProperty('--ik-light', k.light); b.style.setProperty('--ik-dark', k.dark); b.style.setProperty('--ik-on', k.on);
        b.title = `Show only ${k.plural}`;
        b.addEventListener('click', () => { understood(); leaveFocus(); setKind(k.key); });
        host.appendChild(b);
      });
      paintMeasureButtons();
    });
  }
  function leaveFocus() {
    hover = null; hoverSpace = null;
    if (picked) pick(null);
    const sel = g('selectedInstitution');
    if (sel && typeof window.deselectInstitution === 'function') { try { window.deselectInstitution(); } catch (e) {} }
    // The Money map button closed in on the space; the map opens back out over it to the whole world, so every space shows.
    const base = window.getBaseRadius ? window.getBaseRadius() : null;
    if (sel && base && typeof window.flyTo === 'function' && (g('targetRadius') || 0) > base * 1.05) {
      const pin = typeof window.atlasPinOf === 'function' ? window.atlasPinOf(sel) : sel;
      if (typeof window.setTargetRadius === 'function') window.setTargetRadius(base);
      if (pin && typeof pin.lat === 'number') window.flyTo(pin.lon, pin.lat, base);
    }
    if (typeof window.atlasRefilter === 'function') window.atlasRefilter();
  }
  function paintMeasureButtons() {
    document.querySelectorAll('[data-influence-measure]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.influenceMeasure === MEASURE)));
    document.querySelectorAll('[data-influence-kind]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.influenceKind === KIND)));
    document.querySelectorAll('#gmdChips,#gmChips').forEach(h => {
      h.classList.toggle('ik-picking', !!KIND);
      // Under a filter the kinds narrow its dots, which are all one colour, so their buttons wear that colour too.
      const dot = MEASURE_DOTS[MEASURE]; h.classList.toggle('ik-measured', !!dot);
      if (dot) h.style.setProperty('--ik-measure', dot); else h.style.removeProperty('--ik-measure');
    });
    // Clear all is an action, never pressed: the filter row's own painter (assets/layers.js) marks every chip that is not a
    // layer as pressed when no space filter is on, and runs before this on each atlas:filter.
    document.querySelectorAll('[data-influence-clear]').forEach(b => { b.classList.toggle('ik-idle', MEASURE === 'culture' && !KIND); b.removeAttribute('aria-pressed'); });
  }
  window.atlasInfluenceMeasure = () => MEASURE;
  window.atlasSetInfluenceMeasure = setMeasure;

  let HITS = [], SPACE_HITS = [], hover = null, hoverSpace = null, FOCUS = null;
  // The names set in the last frame, each with the place it took round its dot. The names were placed afresh every frame,
  // so while the globe turned a name that lost its place to a neighbour for one frame came back the next: in a 40-frame
  // drag the set of names changed in 35 frames and 31 names blinked off and on (user, 7 Dec 2026: "the map is flickering
  // when rotating"). A name set last frame now tries first, in the place it had, so it stays unless its place is really gone.
  let SHOWN = new Map();
  // A name not set last frame appears once it has had a free place three frames running, so a place that opens for one
  // frame as the globe turns does not flash a name on and off.
  let PEND = new Map();
  // A name no longer jumps to the other side of its dot when its place is lost: it fades out where it stood, and a new name
  // fades in. On a phone a name that reached the map's edge or a neighbour hopped 100 to 280px across its dot, and the
  // name whose place it took hopped in turn, several a second while the globe turned (user, 8 Dec 2026: "still
  // flickering on my phone", "on desctop too"). ALPHA is each name's ink last frame, FADE the names going out (their
  // text, their place beside the dot, their ink), COOL how many frames a name that went out waits before it may come back.
  let ALPHA = new Map(), FADE = new Map(), COOL = new Map(), LAST = new Map();
  const FADE_STEP = 0.2, COOL_FRAMES = 24;
  // A name keeps its place over a dot only while the map moves. Zooming in spreads a city's dots out from the office, and
  // the names set before the zoom stayed where they were, over the dots that moved under them (user, 16 Dec 2026: "fix
  // zoom in, the items largelly overlap", then "Names over the dots"). VIEW is the last frame's view, STILL how many
  // frames it has not changed; once it is still a name over a dot goes out and comes back in a place clear of the dots,
  // after a shorter wait (COOL_DOT) than a name that lost its place while the globe turned.
  let VIEW = '', STILL = 0;
  const COOL_DOT = 6;
  // The place each of the picked funder's museums' names took last frame, tried first so a name does not hop.
  let SPACE_SPOT = new Map();
  // How many of the funders known only from the funding maps try for a name in one frame, the widest-reaching first.
  const NAME_TRIES = 300;
  const FONT = '400 15px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
  window.atlasInfluenceDraw = function (ctx, project, r, cx, cy, ground, text) {
    HITS = []; SPACE_HITS = [];
    if (!on || !DATA) return;
    if (!fan) fanOut();
    const ink = text || (isDark() ? '#e6e1d7' : '#000000'), paper = ground || (isDark() ? '#151412' : '#ffffff');
    const dpr = ctx.getTransform ? (ctx.getTransform().a || 1) : 1, W = ctx.canvas.width / dpr, H = ctx.canvas.height / dpr;
    const insts = g('ALL_INSTITUTIONS') || [];
    const view = [[0, 0], [90, 0], [0, 90]].map(([lo, la]) => { const q = project(lo, la, r, cx, cy); return Math.round(q.x * 10) + ',' + Math.round(q.y * 10); }).join(';') + ';' + Math.round(r * 10);
    STILL = view === VIEW ? STILL + 1 : 0; VIEW = view;
    const settled = STILL >= 2;
    let instMap = null;
    const instById = id => (instMap || (instMap = new Map(insts.map(i => [i.id, i])))).get(id);
    ctx.save();
    if (!LINES) field(ctx, project, r, cx, cy, ink, insts);
    // The picked funder's ties. A space that ended the tie is a dashed line, a running one solid: shape, not colour, says
    // which; a space with ties of both kinds takes the solid line, since some tie there is not said to have ended. Only the
    // dashed lines are drawn unasked, and a solid one to the space pointed at (its name here, or its pin on the page); the
    // rest is said by the field, the picked funder's spaces in ink on a pale world.
    if (picked && picked.hq) {
      const byId = new Map(insts.map(i => [i.id, i]));
      const hovInst = g('hoveredInstitution'), pointed = hoverSpace || (hovInst && hovInst.id);
      ctx.strokeStyle = colourOf(picked);
      pickedMap().forEach((x, id) => {
        const i = byId.get(id); if (!i || typeof i.lat !== 'number') return;
        ctx.setLineDash(x.direct === false ? [1, 3] : x.open ? [] : [4, 4]);
        ctx.lineWidth = id === pointed ? 1.8 : 0.9;
        arc(ctx, project, r, cx, cy, picked.hq, i, OFF.get(picked));
      });
      ctx.setLineDash([]);
    }
    // The funder pointed at shows its ties before any click (user, 27 Dec 2026: "with the hover, I could see the connections
    // between funder and other places, museums"): a line from its dot to each of its museums, a small dot at each end. The
    // same marks as a picked funder's: dashed where every tie has ended. Until then only a click showed the museums.
    if (hover && hover !== picked && hover.hq) {
      const byId = new Map(insts.map(i => [i.id, i])), ends = [];
      ctx.strokeStyle = ctx.fillStyle = colourOf(hover); ctx.lineWidth = 0.9;
      mapSpaces(hover).forEach((x, id) => {
        const i = byId.get(id); if (!i || typeof i.lat !== 'number') return;
        ctx.setLineDash(x.direct === false ? [1, 3] : x.open ? [] : [4, 4]);
        arc(ctx, project, r, cx, cy, hover.hq, i, OFF.get(hover));
        const pt = project(i.lon, i.lat, r, cx, cy); if (pt.front) ends.push(pt);
      });
      ctx.setLineDash([]);
      ctx.beginPath(); ends.forEach(q => { ctx.moveTo(q.x + 2.5, q.y); ctx.arc(q.x, q.y, 2.5, 0, Math.PI * 2); }); ctx.fill();
    }
    // A space opened in the mode (its record's Money map button, the search, the chat) is joined to each funder's office, as
    // the old money map set a space's funders round it; those funders' names are placed first.
    const sel = !picked && g('selectedInstitution');
    FOCUS = sel && typeof sel.lat === 'number' ? new Set(DATA.funders.filter(f => f.hq && spacesOf(f).has(sel.id))) : null;
    // Its funders stay in full ink and the others go pale; a line goes only to the funder pointed at.
    if (FOCUS) {
      ctx.strokeStyle = ink; ctx.lineWidth = 1; ctx.setLineDash([]);
      FOCUS.forEach(f => { if (LINES || f === hover) arc(ctx, project, r, cx, cy, f.hq, sel); });
    }
    // A funder that is not the one in question (the picked funder, or a funder of the space in focus) was drawn pale, name
    // and dot, unless it was pointed at.
    // From 8 Dec 2026 no funder went pale for a selection, dot or name (user: "dots still change on selection, do not
    // change them", then "names should not go pale either"). With nothing pale a picked funder's museums could not be told
    // from the rest of the map, so since 14 Dec 2026 a picked funder sends every other funder pale again, dot and name
    // (user: "the rest needs to fade"). The dots still keep their places and get no patch or ring; only their ink changes.
    // A space opened on its own (FOCUS) still sends nothing pale.
    const dim = f => !LINES && !!picked && picked !== f && f !== hover;
    // Marks first, then names, the funders that reach most spaces first, so their names get the best place.
    const marks = [];
    const M = MEASURES[MEASURE];
    DATA.funders.forEach(f => {
      if (!f.hq) return;
      // Not tied to any space under this measure: not drawn, unless it is the funder picked (opened from the chat), which
      // keeps its dot but not the figure.
      const linked = shown(f);
      if (!linked && picked !== f) return;
      const pt = project(f.hq.lon, f.hq.lat, r, cx, cy); if (!pt.front) return;
      const o = spread(fan.get(f), r), x = pt.x + o.dx, y = pt.y + o.dy;
      const v = linked ? M.value(f) : null;
      // Culture keeps its old scale, capped so Bloomberg's 80 spaces do not cover New York; a money measure is scaled to the
      // largest figure on the map, by area. No figure: a small hollow dot.
      const s = DOT;
      // A funder tied to a space under a money measure is labelled even with no figure (lobbying of other governments has
      // no filing to total): the tie is what the filter shows.
      marks.push({ f, x, y, s, n: v || 0, none: !v && !(linked && MEASURE !== 'culture'), hx: pt.x, hy: pt.y });
    });
    {
      const reachPx = Math.max(GAP, Math.min(96, r * SPIRAL_RAD * 4)), step = Math.max(2.5, reachPx / 20);
      const grid = new Map(), cell = GAP, key = (ix, iy) => ix * 65536 + iy;
      // A dot keeps the place it had last frame while it still clears its neighbours by a hair (gap - 2: touching, never
      // overlapping); only a fresh place needs the full gap. Without that slack a dot lost its place to a neighbour the
      // projection pulled a pixel closer, moved, and pushed the name beside it off for a frame (user, 8 Dec 2026: "the map
      // titles are flickering").
      const free = (x, y, gap = GAP) => {
        const ix = Math.floor(x / cell), iy = Math.floor(y / cell);
        for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) {
          const l = grid.get(key(ix + a, iy + b)); if (!l) continue;
          for (const q of l) if ((q.x - x) * (q.x - x) + (q.y - y) * (q.y - y) < gap * gap) return false;
        }
        return true;
      };
      const put = m => { const k = key(Math.floor(m.x / cell), Math.floor(m.y / cell)); (grid.get(k) || grid.set(k, []).get(k)).push(m); };
      // Placed in the same order whatever is picked, opened or pointed at, so no dot moves on a selection (user, 8 Dec
      // 2026: "dots still change on selection, do not change them").
      const rank = () => 0;
      // A home whose every trial place was taken stays full for the rest of the frame (the grid only fills), so a city's
      // other funders, most of them at the same office, skip the search.
      const next = new Map(), kept = [], full = new Set();
      // A funder's reach is counted once per measure and data load, not in every comparison of every frame.
      const ck = reach().key; if (REACH_OF.key !== ck) REACH_OF = { key: ck, by: new Map() };
      marks.forEach(m => { let c = REACH_OF.by.get(m.f); if (c == null) REACH_OF.by.set(m.f, c = cultureSpaces(m.f)); m.c = c; m.r = rank(m.f); });
      marks.sort((a, b) => b.r - a.r || b.n - a.n || b.c - a.c || (a.f.name < b.f.name ? -1 : 1));
      marks.forEach(m => {
        if (m.x < -GAP || m.y < -GAP || m.x > W + GAP || m.y > H + GAP) return;
        const hk = Math.round(m.x) * 65536 + Math.round(m.y);
        let at = null;
        // Last frame's place is tried before the office is known to be full, so a dot set last frame is not dropped
        // because a neighbour at the same office found no room this frame.
        const last = SPOT.get(m.f);
        if (last && Math.hypot(last[0], last[1]) <= reachPx && free(m.x + last[0], m.y + last[1], GAP - 2)) at = last;
        // Squeezed out of it (near the globe's rim the projection draws offices together), a dot first edges a pixel or
        // a few away from it, so it slides instead of hopping to the first free place round its office.
        if (!at && last) {
          for (let k = 1; k <= 3 && !at; k++) for (let j = 0; j < 8 && !at; j++) {
            const dx = last[0] + Math.cos(j * Math.PI / 4) * 1.5 * k, dy = last[1] + Math.sin(j * Math.PI / 4) * 1.5 * k;
            if (Math.hypot(dx, dy) <= reachPx && free(m.x + dx, m.y + dy, GAP - 2)) at = [dx, dy];
          }
        }
        if (!at && full.has(hk) && picked !== m.f) return;
        for (let i = 0; !at; i++) {
          const d = i ? step * Math.sqrt(i) : 0; if (d > reachPx) break;
          const a = i * 2.39996, dx = Math.cos(a) * d, dy = Math.sin(a) * d;
          if (free(m.x + dx, m.y + dy)) at = [dx, dy];
        }
        // The picked funder is always drawn, at its office if no place is free.
        if (!at) { full.add(hk); if (picked !== m.f) return; at = [0, 0]; }
        m.x += at[0]; m.y += at[1]; next.set(m.f, at); put(m); kept.push(m);
      });
      SPOT = next;
      marks.length = 0; kept.forEach(m => marks.push(m));
      // How far each dot stands from its office this frame, for a zoom that holds a dot still (atlasInfluenceDot, below).
      OFF = new Map(); kept.forEach(m => OFF.set(m.f, [m.x - m.hx, m.y - m.hy]));
    }
    const placed = marks.map(m => ({ x: m.x - m.s - 2, y: m.y - m.s - 2, w: 2 * m.s + 4, h: 2 * m.s + 4 }));
    // At rest (nothing picked, no space in focus) the field is what the map says, so the funders step back: every dot is
    // drawn pale here, and only the funders whose names find a place are set again in full ink once the names are down
    // (below). With 1,216 solid dots the field could not be seen (user, 18 Nov 2026: "keep working", on the question of
    // whether the funder dots should give way); the dots keep their one size, as the user asked on 17 Nov 2026.
    const resting = !LINES && !picked && !FOCUS;
    const dot = (m, a) => {
      const hov = hover === m.f;
      // The picked funder's dot stands on a clear patch of paper: its office can sit on one of its own museums (Jeff Bezos
      // and Amazon on the Seattle Art Museum), and that museum's pin in its grade colour showed round the dot and its ring
      // as a purple bracket (user, 7 Dec 2026: "whats this weird icon??").
      // No patch of paper round the picked dot since 8 Dec 2026: it hid the dots beside it (user: "dots still change on
      // selection, do not change them").
      mark(ctx, m.f, m.x, m.y, m.s);
      ctx.globalAlpha = a;
      // Solid ink; a funder with no figure for the measure is hollow. The picked one had a ring round its dot too, which read
      // as one of its museums' rings beside it (ANZ in Melbourne, two rings side by side; user, 7 Dec 2026: "whats happening
      // with icons"): a ring is a museum, a solid dot a funder, and the picked funder is told by every other one going pale.
      // A dot in its kind's colour on a thin ring of paper, so it stands clear of the coast and the museums under it; one
      // with no figure for the measure is a ring in its colour. The one pointed at is ringed in ink.
      // Plain dots since 8 Dec 2026 (user: "why do the dots have these white fills and outlines??"): no ring of paper round
      // a dot and no ring of ink round the one pointed at, which read as white rings on the dark map; the one pointed at
      // grows instead, and one with no figure for the measure is its colour, pale, rather than a paper-filled ring.
      const col = colourOf(m.f);
      if (hov) { ctx.beginPath(); ctx.arc(m.x, m.y, DOT + 1.5, 0, Math.PI * 2); }
      if (m.none && !hov) ctx.globalAlpha = a * DIM_DOT;
      ctx.fillStyle = col; ctx.fill();
      ctx.globalAlpha = 1;
    };
    // The pale dots are drawn as one shape and filled once, so where they overlap the ink does not add up: drawn one by one,
    // a few hundred funders in one city at 0.15 each stacked into solid black, which on a phone, where a city's spiral is
    // 10px across, made the US and Europe black blots over the field again (user, 18 Nov 2026: "keep working on this").
    // The dots no longer overlap, so each is drawn whole in its colour; a funder that is not the one in question goes pale
    // (DIM_DOT), the one picked and its museums' funders stay full.
    // The plain ones are filled a colour at a time, on one path of paper rings, so a few hundred dots are a handful of
    // fills a frame; the picked one, the one pointed at and the hollow ones are drawn one by one.
    // From 8 to 14 Dec 2026 no dot went pale for a selection (user, 8 Dec: "dots still change on selection, do not change
    // them"); since 14 Dec the dots of the funders that are not the one picked go pale again (see dim, above).
    const pale = marks.filter(m => dim(m.f) && !m.none);
    const plain = marks.filter(m => !dim(m.f) && !m.none && hover !== m.f);
    const fillBy = (list, alpha, ring) => {
      if (!list.length) return;
      if (ring) { ctx.beginPath(); list.forEach(m => { ctx.moveTo(m.x + DOT + 1, m.y); ctx.arc(m.x, m.y, DOT + 1, 0, Math.PI * 2); }); ctx.fillStyle = paper; ctx.fill(); }
      const by = new Map(); list.forEach(m => { const c = colourOf(m.f); (by.get(c) || by.set(c, []).get(c)).push(m); });
      ctx.globalAlpha = alpha;
      by.forEach((l, c) => { ctx.beginPath(); l.forEach(m => { ctx.moveTo(m.x + DOT, m.y); ctx.arc(m.x, m.y, DOT, 0, Math.PI * 2); }); ctx.fillStyle = c; ctx.fill(); });
      ctx.globalAlpha = 1;
    };
    fillBy(pale, DIM_DOT, false);
    fillBy(plain, 1, false);
    const paleSet = new Set(pale.concat(plain));
    marks.forEach(m => { if (!paleSet.has(m)) dot(m, dim(m.f) ? DIM_DOT : 1); });
    ctx.font = FONT; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    const hits = (b, list) => list.some(q => b.x < q.x + q.w && q.x < b.x + b.w && b.y < q.y + q.h && q.y < b.y + b.h);
    // A place that runs off the map's edge counts as taken, so a long label turns inward.
    const off = b => b.x < 2 || b.y < 2 || b.x + b.w > W - 2 || b.y + b.h > H - 2;
    // The names set so far, kept apart from the dots: a museum's name may lie over another funder's dot (the halo keeps
    // it readable), never over another name (user, 17 Nov 2026: the picked funder's name, its museums' names and the
    // names round them were drawn over each other in Europe).
    const names = [];
    // The measure buttons sit over the map (#gmdChips on a desktop, #gmChips on a phone), so their places count as taken: a
    // name was set under them ("Samsung (Lee family)" under Other lobbying on a phone, a name cut by Political giving on
    // a desktop). A hidden row measures nothing and takes no place. The phone's top buttons (#gmTopBtns) count as well: a
    // name ran under Gossip mode and Museums (16 Dec 2026).
    const cr = ctx.canvas.getBoundingClientRect();
    ['gmdChips', 'gmChips', 'gmTopBtns'].forEach(id => {
      const h = document.getElementById(id); if (!h) return;
      h.querySelectorAll('button').forEach(b => { const q = b.getBoundingClientRect(); if (q.width && q.height) names.push({ x: q.left - cr.left - 4, y: q.top - cr.top - 4, w: q.width + 8, h: q.height + 8 }); });
    });
    // So do the atlas's name over the map on a desktop and the sentence that says what the dots are (explain): with two
    // more rows to stand in, a name reached up under the title (6 Dec 2026).
    ['gmdTitle', 'influenceLine', 'influenceKey'].forEach(id => {
      const h = document.getElementById(id); if (!h || h.hidden) return;
      const q = h.getBoundingClientRect(); if (q.width && q.height) names.push({ x: q.left - cr.left - 6, y: q.top - cr.top - 4, w: q.width + 12, h: q.height + 8 });
    });
    // The picked space's mark (index.html sets atlasSelMarkAt, with a little air, as it draws it) is drawn over this layer, so no
    // name may lie under them. A funder whose office is in that space's city sat its name on the ring: Kamehameha Schools
    // beside Bishop Museum in Honolulu (user, 22 Nov 2026: "i still see it"). A dot under the mark sets its name past it.
    const selMark = g('window.atlasSelMarkAt');
    const selBox = selMark ? { x: selMark.x - selMark.r, y: selMark.y - selMark.r, w: 2 * selMark.r, h: 2 * selMark.r } : null;
    if (selBox) names.push(selBox);
    const gapFor = (x, y, s) => selMark && Math.hypot(x - selMark.x, y - selMark.y) < selMark.r ? Math.max(s + 5, selMark.r + 4) : s + 5;
    // The picked funder's name always shows, beside its own dot: it may lie over other funders' dots (the halo keeps it
    // readable), and it is placed before any other name, so nothing else can be under it.
    const spotFor = (spots, boxAt) => spots.find(sp => !off(boxAt(sp))) || spots[0];
    // The picked funder's name first: it is what was clicked, so it gets the best place and its museums' names go round it.
    const pickedMark = picked && marks.find(m => m.f === picked);
    let pickedDone = null;
    if (pickedMark) {
      const { f, x, y, s } = pickedMark;
      const figure = shown(f) ? MEASURES[MEASURE].text(f) : '';
      const label = figure ? `${f.name}  ${figure}` : f.name, w = ctx.measureText(label).width, gap = gapFor(x, y, s);
      const spots = [[gap, 0], [-gap - w, 0], [-w / 2, gap + 8], [-w / 2, -gap - 8], [gap, 15], [gap, -15], [-gap - w, 15], [-gap - w, -15], [gap, 30], [-gap - w, 30], [gap, -30], [-gap - w, -30]];
      const boxAt = ([dx, dy]) => ({ x: x + dx - 2, y: y + dy - 9, w: w + 4, h: 18 });
      // Its museums' signs are drawn last, over the names (below), so the name keeps clear of them where it can: Tata's
      // name lay under the mark of a museum beside its office in Mumbai and read as a bare "5".
      const rings = [];
      pickedMap().forEach((q, id) => {
        const i = instById(id); if (!i || typeof i.lat !== 'number') return;
        const pt = project(i.lon, i.lat, r, cx, cy); if (!pt.front || Math.hypot(pt.x - x, pt.y - y) < DOT + 6) return;
        rings.push({ x: pt.x - 9, y: pt.y - 9, w: 18, h: 18 });
      });
      // A place clear of the other funders' dots too, where there is one; over them only where there is none.
      // Where its museums crowd round its office, as the Weston family's dozen do round London, every place within 30px
      // lay on a pin and the name was set over them (user, 21 Dec 2026: "fix", of "Weston family (Garfield Weston
      // Foundation, Loblaw)" across its London pins). It now looks further out, in rows above and below, before it would
      // lie on a pin, and a hairline joins it to its dot when it stands off.
      const far = [];
      for (let d = 45; d <= 135; d += 15) [d, -d].forEach(dy => far.push([gap, dy], [-gap - w, dy], [-w / 2, dy]));
      const clearOf = (sp, dots) => !off(boxAt(sp)) && !hits(boxAt(sp), rings) && (!dots || !hits(boxAt(sp), placed));
      const spot = spots.find(sp => clearOf(sp, true)) || spots.find(sp => clearOf(sp)) || far.find(sp => clearOf(sp, true)) || far.find(sp => clearOf(sp)) || spotFor(spots, boxAt), b = boxAt(spot);
      names.push(b);
      pickedDone = { label, lx: x + spot[0], ly: y + spot[1], b, lead: Math.abs(spot[1]) > 30 };
    }
    // The picked funder's spaces are named on the map (user, 17 Nov 2026: "show names of the museums when i click on dots
    // in influence mode"). They are placed before the other funders' names, so those give way to them; a space whose
    // every place is taken by another name waits for the map to be zoomed in, as a funder's name does.
    const museumDots = [];
    const NEXT_SPACE = new Map();
    let unsettled = false;
    const ringNames = picked ? new Map([...pickedMap()].map(([id, x]) => [id, x.name])) : null;
    if (ringNames) {
      const byId = new Map(insts.map(i => [i.id, i]));
      const spaceNames = ringNames;
      const pts = [];
      spaceNames.forEach((nm, id) => {
        const i = byId.get(id); if (!i || typeof i.lat !== 'number') return;
        const pt = project(i.lon, i.lat, r, cx, cy); if (!pt.front) return;
        pts.push({ id, x: pt.x, y: pt.y, label: i.name || nm || '' });
        museumDots.push({ id, x: pt.x, y: pt.y, inst: i });
      });
      // The space in focus is named by the globe itself, above its dot (index.html): it is not named twice here, and that
      // name's place is kept clear: it is set larger than these names and stands above the pin, so the box is wide and tall.
      const selNow = g('selectedInstitution');
      if (selNow && typeof selNow.lat === 'number') {
        const sp = project(selNow.lon, selNow.lat, r, cx, cy);
        if (sp.front) { const w = ctx.measureText(selNow.name || '').width * 1.6 + 24; names.push({ x: sp.x - w / 2, y: sp.y - 70, w, h: 64 }); }
      }
      // A space's own dot is kept clear by every name, its own and the others'.
      const spaceDots = pts.map(q => ({ x: q.x - 9, y: q.y - 9, w: 18, h: 18 }));
      if (pickedMark) spaceDots.push({ x: pickedMark.x - DOT - 5, y: pickedMark.y - DOT - 5, w: 2 * DOT + 10, h: 2 * DOT + 10 });
      pts.forEach(({ id, x, y, label }) => {
        if (!label || (selNow && selNow.id === id)) return;
        const w = ctx.measureText(label).width, gap = 9;
        const spots = [[gap, 0], [-gap - w, 0], [-w / 2, gap + 6], [-w / 2, -gap - 6], [gap, 15], [gap, -15], [-gap - w, 15], [-gap - w, -15], [gap, 30], [-gap - w, 30], [gap, -30], [-gap - w, -30]];
        const boxAt = ([dx, dy]) => ({ x: x + dx - 2, y: y + dy - 9, w: w + 4, h: 18 });
        // Clear of the funders' dots where it can be: last frame's place first, kept over a dot while the map moves, and
        // a place over the dots (they are pale, and the halo keeps the name readable) only where no other is free.
        const ok = sp => { const b = boxAt(sp); return !off(b) && !hits(b, names) && !hits(b, spaceDots); };
        const prev = SPACE_SPOT.get(id), order = prev != null && spots[prev] ? [spots[prev], ...spots.filter((_, k) => k !== prev)] : spots;
        const held = !settled && prev != null && spots[prev] && ok(spots[prev]) ? spots[prev] : null;
        const spot = held || order.find(sp => ok(sp) && !hits(boxAt(sp), placed)) || order.find(ok); if (!spot) return;
        if (held && hits(boxAt(held), placed)) unsettled = true;
        NEXT_SPACE.set(id, spots.indexOf(spot));
        const box = boxAt(spot); names.push(box);
        // The name is a link, as it is in the chat, and is set in the link blue (user, 6 Dec 2026: "Make the highlighted
        // museums blue color font"); pointed at it goes a deeper blue, clicked it opens the space.
        SPACE_HITS.push({ id, box });
        ctx.lineWidth = 4; ctx.strokeStyle = paper; ctx.strokeText(label, x + spot[0], y + spot[1]);
        ctx.fillStyle = hoverSpace === id ? (isDark() ? '#b9d8fa' : '#143f80') : (isDark() ? '#8bbdf5' : '#1f5fbf'); ctx.fillText(label, x + spot[0], y + spot[1]);
      });
      spaceDots.forEach(b => placed.push(b));
    }
    if (pickedDone) {
      const { label, lx, ly, b, lead } = pickedDone;
      if (lead) {
        const { x, y } = pickedMark, ex = Math.max(b.x, Math.min(x, b.x + b.w)), ey = y < b.y ? b.y : b.y + b.h, d = Math.hypot(ex - x, ey - y);
        if (d > DOT + 4) {
          ctx.beginPath(); ctx.moveTo(x + (ex - x) * (DOT + 2) / d, y + (ey - y) * (DOT + 2) / d); ctx.lineTo(ex, ey);
          ctx.strokeStyle = ink; ctx.lineWidth = 0.75; ctx.stroke();
        }
      }
      ctx.lineWidth = 4; ctx.strokeStyle = paper; ctx.strokeText(label, lx, ly);
      ctx.fillStyle = ink; ctx.fillText(label, lx, ly);
      HITS.push({ f: picked, x: pickedMark.x, y: pickedMark.y, s: pickedMark.s, label: b });
    }
    const first = f => picked === f ? 2 : FOCUS && FOCUS.has(f) ? 1 : 0;
    let tried = 0;
    // More funders are named at world zoom (user, 6 Dec 2026: "More funder names"). Until 8 Dec 2026 every dot at rest was
    // pale and a name could lie over one; now every dot is drawn in its kind's colour and none overlap, so a name keeps
    // clear of all of them, and of the other names. A funder whose own dot already lies under a name goes without one.
    const inked = [];
    const NEXT = new Map(), NEXT_PEND = new Map(), NEXT_ALPHA = new Map(), NEXT_LAST = new Map(), was = f => SHOWN.has(f) ? 1 : 0;
    let waiting = unsettled;
    SPACE_SPOT = NEXT_SPACE;
    // The names going out keep their place clear of new names until they are gone, so a name does not fade in over one.
    const markOf = new Map(marks.map(m => [m.f, m]));
    const fadeBoxes = [];
    FADE.forEach((q, f) => { const m = markOf.get(f); if (m) fadeBoxes.push({ x: m.x + q.dx - 2, y: m.y + q.dy - 9, w: q.w + 4, h: 18 }); });
    const NEXT_COOL = new Map(); COOL.forEach((c, f) => { if (c > 1) NEXT_COOL.set(f, c - 1); });
    marks.slice().sort((a, b) => first(b.f) - first(a.f) || was(b.f) - was(a.f) || b.n - a.n).forEach(m => {
      const { f, x, y, s } = m, sel = picked === f || (FOCUS && FOCUS.has(f)), hov = hover === f;
      if (pickedDone && f === picked) return;
      const own = { x: x - s - 2, y: y - s - 2, w: 2 * s + 4, h: 2 * s + 4 };
      // A name set last frame stays while its place is clear of other names and the map's edge: a dot that moves under it,
      // or under which its own dot moves, no longer takes it away for a frame (the halo keeps it readable over a dot).
      const kept = SHOWN.has(f);
      if (resting && !hov && !kept && hits(own, names)) { HITS.push({ f, x, y, s, label: null }); return; }
      // The name beside the mark in plain type on a halo of the map's ground, never cut short, moved round the mark
      // until it covers no other name or mark. Where every place is taken (Europe at world zoom) it waits, as a city's
      // name does, and shows once the map is zoomed in or the mark is pointed at; the picked funder's always shows.
      const figure = shown(f) ? MEASURES[MEASURE].text(f) : '';
      if (m.none && !sel && !hov) { HITS.push({ f, x, y, s, label: null }); return; }
      // The funding maps add some 1,100 funders, public ones among them; only the widest-reaching of them try for a name
      // (NAME_TRIES, 60 until 6 Dec 2026), so placing names stays quick. The rest show theirs when pointed at, picked, or
      // tied to the space in focus.
      if (f.moneyOnly && !sel && !hov && ++tried > NAME_TRIES) { HITS.push({ f, x, y, s, label: null }); return; }
      const label = figure ? `${f.name}  ${figure}` : f.name, w = ctx.measureText(label).width, gap = gapFor(x, y, s);
      const spots = [[gap, 0], [-gap - w, 0], [-w / 2, gap + 8], [-w / 2, -gap - 8], [gap, 15], [gap, -15], [-gap - w, 15], [-gap - w, -15], [gap, 30], [-gap - w, 30], [gap, -30], [-gap - w, -30]];
      // At rest a name may also stand two rows further up or down, so the funders of one city stack beside it in a short
      // column, as the names of a crowded coast do on a printed map.
      if (resting) spots.push([gap, 45], [-gap - w, 45], [gap, -45], [-gap - w, -45], [gap, 60], [-gap - w, 60], [gap, -60], [-gap - w, -60]);
      const boxAt = ([dx, dy]) => ({ x: x + dx - 2, y: y + dy - 9, w: w + 4, h: 18 });
      const clash = b => off(b) || hits(b, placed) || hits(b, names);
      const prev = SHOWN.get(f), tryOrder = prev != null && spots[prev] ? [spots[prev], ...spots.filter((_, i) => i !== prev)] : spots;
      const held = prev != null && spots[prev] && !off(boxAt(spots[prev])) && !hits(boxAt(spots[prev]), names) ? spots[prev] : null;
      // Over a dot it holds only while the map moves (see VIEW); the frames go on until the map is still.
      const onDot = !!held && hits(boxAt(held), placed);
      if (onDot && !settled) waiting = true;
      const stay = onDot && settled ? null : held;
      // A name set last frame that has lost its place goes out where it stood, fading, and waits before it tries again.
      if (kept && !stay && !sel && !hov) {
        const sp0 = spots[prev] || [gap, 0];
        FADE.set(f, { label, dx: sp0[0], dy: sp0[1], w, lx: x + sp0[0], ly: y + sp0[1], a: ALPHA.has(f) ? ALPHA.get(f) : 1, dim: !!dim(f) });
        NEXT_COOL.set(f, onDot ? COOL_DOT : COOL_FRAMES); waiting = true;
        HITS.push({ f, x, y, s, label: null }); return;
      }
      const free = stay || tryOrder.find(sp => !clash(boxAt(sp)) && (kept || !hits(boxAt(sp), fadeBoxes)));
      if (!free && !sel && !hov) { HITS.push({ f, x, y, s, label: null }); return; }
      if (!kept && !sel && !hov && COOL.has(f)) { waiting = true; HITS.push({ f, x, y, s, label: null }); return; }
      if (!SHOWN.has(f) && !sel && !hov) {
        const k = (PEND.get(f) || 0) + 1;
        if (k < 3) { NEXT_PEND.set(f, k); waiting = true; HITS.push({ f, x, y, s, label: null }); return; }
      }
      // Never over another name: a focused or pointed-at funder with no free place takes the first place clear of names. A
      // funder of the space in focus with none (MoMA's two dozen, all in New York) keeps its dot and line and waits for the
      // map to be zoomed in, as any other name does; only the one pointed at insists.
      const clear = free || tryOrder.find(sp => !off(boxAt(sp)) && !hits(boxAt(sp), names));
      if (!clear && !hov) { HITS.push({ f, x, y, s, label: null }); return; }
      const spot = clear || spots[0], b = boxAt(spot), lx = x + spot[0], ly = y + spot[1];
      NEXT.set(f, spots.indexOf(spot)); FADE.delete(f);
      names.push(b); inked.push(own);
      // A new name comes up over a few frames; the picked, focused or pointed-at one at once.
      const ink1 = sel || hov ? 1 : Math.min(1, (ALPHA.has(f) ? ALPHA.get(f) : kept ? 1 : 0) + FADE_STEP);
      NEXT_ALPHA.set(f, ink1); if (ink1 < 1) waiting = true;
      NEXT_LAST.set(f, { label, dx: spot[0], dy: spot[1], w, lx, ly, a: ink1, dim: !!dim(f) });
      // The halo keeps its full strength under a pale name, and is wider: at the name's own ink the dotted land showed
      // through it, and the land's dots are black beside a name at a third of its ink.
      ctx.globalAlpha = ink1;
      ctx.lineWidth = dim(f) ? 8 : 4; ctx.strokeStyle = paper; ctx.strokeText(label, lx, ly);
      ctx.globalAlpha = (dim(f) ? DIM : 1) * ink1;
      ctx.fillStyle = hov && !sel ? (isDark() ? '#8bbdf5' : '#1f5fbf') : ink; ctx.fillText(label, lx, ly);
      ctx.globalAlpha = 1;
      HITS.push({ f, x, y, s, label: b });
    });
    // Any other name set last frame and not now goes out too: its dot has left the map (over the globe's rim, past its
    // edge, or with no room left round its office), or the names it tried for ran out.
    LAST.forEach((q, f) => { if (!NEXT.has(f) && !FADE.has(f)) { FADE.set(f, Object.assign({}, q)); NEXT_COOL.set(f, COOL_FRAMES); } });
    // The names going out, drawn under nothing new, beside their dots as these move (or where they last stood, once the
    // dot is gone), until their ink is gone.
    FADE.forEach((q, f) => {
      const m = markOf.get(f); q.a -= FADE_STEP;
      if (q.a <= 0 || NEXT.has(f)) { FADE.delete(f); return; }
      const lx = m ? m.x + q.dx : q.lx, ly = m ? m.y + q.dy : q.ly; q.lx = lx; q.ly = ly;
      waiting = true;
      ctx.globalAlpha = q.a;
      ctx.lineWidth = q.dim ? 8 : 4; ctx.strokeStyle = paper; ctx.strokeText(q.label, lx, ly);
      ctx.globalAlpha = (q.dim ? DIM : 1) * q.a;
      ctx.fillStyle = ink; ctx.fillText(q.label, lx, ly);
      ctx.globalAlpha = 1;
    });
    SHOWN = NEXT; PEND = NEXT_PEND; ALPHA = NEXT_ALPHA; COOL = NEXT_COOL; LAST = NEXT_LAST;
    if (waiting && typeof window.scheduleRender === 'function') window.scheduleRender();
    // The picked funder's museums get their own dots, drawn last (user, 17 Nov 2026: "museums lost its dots"). The page's
    // own dot for a space is a 3.5px ring 0.8px thick in its grade's colour, drawn before this layer, so the lines and the
    // paper halos of the names covered it (Anchorage, Banff) and an Unverified ring, olive on paper, barely showed (MALBA).
    // Here each is an ink ring 8px across on paper, 1.5px thick: hollow, so it is told from a funder's solid 6px dot.
    // On 14 Dec 2026 each became the museum's sign (user: "this dot still has weird outline and it have to be a museum sign"),
    // first as the tile the museums map gives a space a filter keeps: its glyph in black on a square of its grade's colour.
    // On grey (no grade) and on the darker grades the black glyph could not be seen, so a museum read as a filled box that
    // looked like nothing on the museums map (user, the same day: "the museum tag need to be always the same, what are these
    // filled sqwares??"). Each is now the museum's own mark: the glyph in its grade's colour with an edge of the ground, as
    // on the museums map. The page drew that mark for the space before this layer and keeps its painter for the frame
    // (atlasRepaintSpaceMark, index.html); it is called again here, over the lines and the names' halos, so the mark is the
    // same one in every state. A space the page did not draw this frame (one folded into its city's count, or on the
    // globe's very rim) gets the same mark from the page's painter for a space at rest (atlasPaintSpaceMark).
    ctx.setLineDash([]);
    // A museum under the picked funder's own dot is marked too, over the dot: the funder's name beside it still says where
    // its office is. The space in focus is left to the page, which sets its larger mark over this layer (selMarkOnTop).
    const zoom = (g('currentRadius') || 1) / (g('baseRadius') || 1);
    const markR = typeof window.atlasMarkR === 'function' ? window.atlasMarkR(zoom) : Math.max(4, Math.min(5.5, 3.7 + zoom * 0.15));
    const selInst = g('selectedInstitution');
    museumDots.forEach(({ id, x, y, inst }) => {
      if (selInst && selInst.id === id) return;
      if (typeof window.atlasRepaintSpaceMark === 'function' && window.atlasRepaintSpaceMark(id)) return;
      if (typeof window.atlasPaintSpaceMark === 'function') window.atlasPaintSpaceMark(ctx, inst, x, y, markR, paper, !isDark());
    });
    ctx.restore();
  };
  // A picked funder's space named on the map, under the pointer.
  const spaceAt = (mx, my) => { const h = SPACE_HITS.find(q => mx >= q.box.x && mx <= q.box.x + q.box.w && my >= q.box.y && my <= q.box.y + q.box.h); return h ? h.id : null; };
  const hitAt = (mx, my) => {
    let best = null, bd = Infinity;
    HITS.forEach(h => {
      const d = Math.hypot(h.x - mx, h.y - my), inLabel = !!h.label && mx >= h.label.x && mx <= h.label.x + h.label.w && my >= h.label.y && my <= h.label.y + h.label.h;
      const dd = inLabel ? 0 : d;
      if ((inLabel || d <= h.s + 6) && dd < bd) { bd = dd; best = h.f; }
    });
    return best;
  };
  // A ZOOM ON A DOT HOLDS THE DOT. A dot is not drawn at its office: it stands wherever it found room beside it, up to
  // 96px off (above). The wheel and the pinch hold still the ground under the pointer (index.html, zoomAnchor), and the
  // ground under a dot is not its office, so as the map closed in the office ran away from the pointer by that distance
  // times the zoom and took the dot with it: 160 to 200px by the closest view, measured, often off the pane (user, 17 Dec
  // 2026: "its really hard to zoom in on funding dot it slipps of map"). The zoom now asks which dot is under the pointer
  // (atlasInfluenceDotAt, the nearest within `reach` px) and each frame where its office is and how far the dot stands
  // from it (atlasInfluenceDot), and turns the map so the dot itself stays put.
  window.atlasInfluenceDotAt = (mx, my, reach) => {
    if (!on) return null;
    let best = null, bd = reach;
    HITS.forEach(h => { const d = Math.hypot(h.x - mx, h.y - my); if (d <= bd && h.f.hq) { bd = d; best = h; } });
    return best ? { key: best.f.key, x: best.x, y: best.y } : null;
  };
  // The dot a zoom step holds when there is no pointer to say which (the + and - buttons and keys): the picked funder's,
  // if it is drawn, or else the dot within `reach` px of the given point (the map's middle).
  window.atlasInfluenceStepDot = (mx, my, reach) => {
    if (!on) return null;
    const h = picked && picked.hq ? HITS.find(q => q.f === picked) : null;
    return h ? { key: h.f.key, x: h.x, y: h.y } : window.atlasInfluenceDotAt(mx, my, reach);
  };
  window.atlasInfluenceDot = key => {
    if (!on) return null;
    const f = BY_FUNDER.get(key); if (!f || !f.hq) return null;
    const o = OFF.get(f); if (!o) return null;
    return { lon: f.hq.lon, lat: f.hq.lat, dx: o[0], dy: o[1] };
  };
  // The marks drawn last frame, for checking the layer from a test script.
  window.atlasInfluenceMarks = () => HITS.map(h => ({ key: h.f.key, name: h.f.name, x: h.x, y: h.y, s: h.s, label: h.label || null }));
  window.atlasInfluencePointer = {
    hover(mx, my) {
      if (!on) return false;
      const sp = spaceAt(mx, my), f = sp ? null : hitAt(mx, my);
      if (f !== hover || sp !== hoverSpace) { hover = f; hoverSpace = sp; if (window.scheduleRender) window.scheduleRender(); }
      return !!(f || sp);
    },
    // A funder opens its ledger and its spaces come onto the map; picking it again puts it away.
    click(mx, my) {
      if (!on) return false;
      // A space's name opens that space, as its name in the chat does (user, 17 Nov 2026: "make the museum names in chat
      // clickable on the map too").
      const sp = spaceAt(mx, my);
      if (sp) { if (typeof window.selectInstitution === 'function') window.selectInstitution(sp, false); return true; }
      const f = hitAt(mx, my); if (!f) return false;
      // A click goes to the funder's building, where that is known (assets/offices.js). A finger has no hover, so its first
      // tap shows the lines and the record and the second goes in.
      const touch = window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen', OF = window.atlasOffices;
      const goIn = () => !!(OF && OF.zoom({ key: f.key, keys: f.keys, name: f.name, hq: f.hq }));
      if (picked === f && goIn()) return true;
      if (picked === f) { pick(null); if (typeof window.atlasHqClose === 'function') window.atlasHqClose(); return true; }
      openFunder(f.key, true);
      if (!touch) goIn();
      return true;
    }
  };

  // ---- The toggle ----
  // The atlas opens on this map (user, 6 Dec 2026: "Switch influence map and museums", "So it lands on influence map"), so
  // its button is the way across to the other view and is named for it: Museums while the map shows the funders,
  // Influence map while it shows the museums. It is not a switch that is on or off, so it carries no pressed state, and
  // the museums' view is as it was before the change, button and all. Until then the button read Influence map in both
  // views and was pressed in this one, with an Exit influence map pill at the map's foot (assets/layers.js).
  const BTN_IDS = ['topInfluenceBtn', 'mobileInfluenceBtn', 'gmInfluenceBtn'];
  const btnLabel = () => (on ? 'Museums' : 'Influence map');
  function paintButtons() {
    BTN_IDS.forEach(id => {
      const b = document.getElementById(id); if (!b) return;
      b.removeAttribute('aria-pressed');
      if (b.textContent !== btnLabel()) b.textContent = btnLabel();
      b.title = on ? 'Show the museums on the map' : 'Show the funders on the map';
    });
  }
  // `landing` is the page's own first switch (init, below): the atlas opens on the map without a word in the chat, which
  // keeps its opening lines and questions, and without a count, which is for a visitor's own press. If the entries do not
  // load, the page stays on the museums.
  async function toggle(force, opts) {
    const want = typeof force === 'boolean' ? force : !on, landing = !!(opts && opts.landing);
    if (want === on) { paintButtons(); return; }
    on = want;
    document.body.classList.toggle('influence-mode-active', on);
    paintButtons();
    explain();
    if (on) {
      if (!landing && window.atlasCount) window.atlasCount('influence/on');
      // The spaces go at once (atlasModeKeep), not when the entries are in.
      const ready = load();
      if (typeof window.atlasRefilter === 'function') window.atlasRefilter();
      await ready;
      if (!on) return;   // switched off again while the data loaded
      if (!DATA && landing) { on = false; document.body.classList.remove('influence-mode-active'); paintButtons(); explain(); if (typeof window.atlasRefilter === 'function') window.atlasRefilter(); return; }
      if (window.atlasHq && window.atlasHq.ready) window.atlasHq.ready(mergeMoney);   // the funding maps: their funders join the map, and a funder's record can open
      measureButtons();
      if (!landing) greet();
    } else {
      picked = null; pickedSpaces = null; document.body.classList.remove('influence-picked'); LENS = 'reach'; lensIds = null; hover = null; hoverSpace = null; MEASURE = 'culture'; KIND = null; paintMeasureButtons();
      // `quiet`: a city opened from the list (assets/desktop-maps.js) has its own page to say what the map shows.
      if (!(opts && opts.quiet)) say('<p class="no-indent">The map now shows the museums. Pick one to see who funds it.</p>');
    }
    if (typeof window.atlasRefilter === 'function') window.atlasRefilter();
    decorate();
  }
  window.toggleInfluenceMode = toggle;

  // ---- One sentence over the map ----
  // (user, 6 Dec 2026: "A line that explains it".) The atlas opens on dots and names with nothing that says what they are:
  // the chat keeps its own opening lines, and on a phone it is closed. So one sentence stands over the map until the
  // visitor has picked a funder or pressed a filter, which is when it has been understood. That is remembered in this
  // browser, so it is said to a first visit and not to every one; without storage it is said on each visit until then.
  // Names keep clear of it (atlasInfluenceDraw), and its look is the "INFLUENCE MAP: THE LINE" block in assets/sheet.css.
  // It says what the number beside each name counts, since the names give the number alone (see `museums`, above); it
  // read "Each dot is a funder at its head office: pick one to see its museums and what it got." for its first hour.
  const LINE = 'Each dot is a funder with the number of museums it funds: pick one to see what it got.';
  const LINE_KEY = 'atlas-influence-line';
  let lineSeen = false;
  try { lineSeen = localStorage.getItem(LINE_KEY) === '1'; } catch (e) {}
  function explain() {
    let el = document.getElementById('influenceLine');
    const show = on && !lineSeen;
    if (!el) {
      const host = document.getElementById('globeViewport');
      if (!show || !host) return;
      el = document.createElement('p');
      el.id = 'influenceLine';
      el.textContent = LINE;
      host.appendChild(el);
    }
    el.hidden = !show;
    colourKey();
  }
  // The colour key that stood here (8 Dec 2026, a dot and its kind in four rows) became the kind filter buttons the same
  // day (measureButtons). A key left by an older copy of this file is taken away.
  function colourKey() { const el = document.getElementById('influenceKey'); if (el) el.remove(); }
  function understood() {
    if (lineSeen) return;
    lineSeen = true;
    try { localStorage.setItem(LINE_KEY, '1'); } catch (e) {}
    explain();
    if (window.scheduleRender) window.scheduleRender();
  }
  // A space's Money map button (assets/layers.js, atlasShowMoney): the mode opens on that space and the chat lists who pays it.
  window.atlasInfluenceFocusSpace = id => {
    pick(null);
    const go = () => {
      mergeMoney();
      if (!on || !DATA || !id) return;
      const list = DATA.funders.filter(f => spacesOf(f).has(id)).sort((a, b) => (b.ties.length - a.ties.length) || a.name.localeCompare(b.name));
      const inst = (g('ALL_INSTITUTIONS') || []).find(i => i.id === id);
      if (!list.length || !inst) return;
      const rows = list.map(f => `<li><a href="#" class="influence-funder-link" data-influence-funder="${esc(f.key)}">${esc(f.name)}</a></li>`).join('');
      say(`<div class="influence-chat"><p class="no-indent">${esc(inst.name)}: ${plural(list.length, 'funder')} with a head office on the map.</p><ul class="influence-funders">${rows}</ul></div>`);
      if (window.scheduleRender) window.scheduleRender();
    };
    if (window.atlasHq && window.atlasHq.ready && !window.atlasHq.loaded()) window.atlasHq.ready(go); else go();
  };
  window.isInfluenceModeActive = () => on;
  // The ledger for the chat (index.html, queryAI): asked what funders got in return, the chat prints it from here whether
  // the mode is on or off. Resolves to null when the file does not load. The labels are this file's words for each kind.
  window.atlasInfluenceLedger = () => load();
  window.atlasInfluenceLabels = () => Object.assign({}, CAME);

  // ---- The chat ----
  function say(html) {
    if (typeof appendCuratorMessage === 'function') appendCuratorMessage(html, [], null, null, false);
  }
  function greet() {
    if (!DATA) { say('<p class="no-indent">Influence map is on, but it could not load. Try again in a moment.</p>'); return; }
    // One short paragraph (user, 17 Nov 2026: "influence mode intro in chat is a slop, shorten it ... no need to list all
    // spaces"; then, of "351 entries on 25 private funders, read by hand from the spaces' records": "this is a slop, delete
    // all the jargon"). The funders are on the map and each record says what it got, so the chat does not list them again.
    // Its last sentence says what the field's ink means (user, 18 Nov 2026: "fading out where the money doesn't go"),
    // since nothing else on the page does. Since 6 Dec 2026 it is said when a visitor switches back to the map, not when
    // the page opens on it, and it names the public bodies, which are on the map from that day.
    say(`<div class="influence-chat">
<p class="no-indent">Influence map is on. The map now shows who funds museums, each funder at its head office: public bodies, companies, foundations and private donors. Pick one to see which museums it funds, what it got in return and what kinds of art it funds. A museum is drawn darker the more of these funders it has, and faint where the atlas records none.</p>
</div>`);
  }
  // A funder named in the chat or in a ledger opens its record, which then leads with what it got.
  document.addEventListener('click', ev => {
    const lens = ev.target.closest && ev.target.closest('[data-influence-lens]');
    if (lens) { ev.preventDefault(); setLens(lens.getAttribute('data-influence-lens-funder'), lens.getAttribute('data-influence-lens')); return; }
    const b = ev.target.closest && ev.target.closest('[data-influence-funder]');
    if (b) { ev.preventDefault(); openFunder(b.getAttribute('data-influence-funder')); return; }
    const s = ev.target.closest && ev.target.closest('[data-influence-space]');
    if (s) { ev.preventDefault(); if (typeof window.selectInstitution === 'function') window.selectInstitution(s.getAttribute('data-influence-space'), false); }
  });
  function openFunder(key, onMap) {
    const f = BY_FUNDER.get(key); if (!f) return;
    const go = () => {
      const hq = window.atlasHq;
      // A funder from the MoMA study has no record in the funding maps, whose lookup would answer with its key for a name.
      let e = (!f.study && hq && hq.funderRecord && hq.funderRecord(key)) || { key, kind: 'org', k: f.kind === 'corp' ? 'corp' : f.kind === 'fund' ? 'priv' : f.kind === 'gov' ? 'gov' : 'found', n: f.name, c: '', co: '', noOffice: true };
      // The mode places every pilot funder at an office (assets/influence.json, hq), so its record names that office too.
      if (f.kindLabel) e = Object.assign({}, e, { kindLabel: f.kindLabel });
      // A key with no office gets its name from the funding lines, which can be the bare key ("bajaj"); the ledger's name
      // is written by hand.
      if (e.noOffice && f.name) e = Object.assign({}, e, { n: f.name });
      if (e.noOffice && f.hq) e =Object.assign({}, e, { c: f.hq.c, co: f.hq.co, a: f.hq.a, lat: f.hq.lat, lon: f.hq.lon, noOffice: false });
      // Its own office layer stays off: the mode draws the funders itself (assets/hq-detail.js reads noLayer).
      if (typeof window.atlasHqOpen === 'function') window.atlasHqOpen(Object.assign({}, e, { noLayer: true }));
      openFor = f;
      frontKey = hqKey();
      pick(f);
      if (!onMap) frame(f);
      decorate();
      if (on) sayFunderSpaces(f);
    };
    if (window.atlasHq && window.atlasHq.ready && !window.atlasHq.loaded()) window.atlasHq.ready(go); else go();
  }
  // The picked funder's spaces in the chat as well as on the map (user, 17 Nov 2026: "show the museum names in the chat
  // too"): one line each, the name a link to its record, the city after it, and "ended" where every tie there ended.
  function sayFunderSpaces(f) {
    const city = new Map(f.ties.map(t => [t.space, t.city]));
    const list = [...mapSpaces(f, 'culture')].map(([id, x]) => ({ id, name: x.name, city: city.get(id) || '', open: x.open })).sort((a, b) => String(a.name).localeCompare(String(b.name)));
    if (!list.length) return;
    const rows = list.map(x => `<li><a href="#" class="influence-space-link" data-influence-space="${esc(x.id)}">${esc(x.name)}</a>${x.city || !x.open ? `<span class="influence-meta">${x.city ? ', ' + esc(x.city) : ''}${x.open ? '' : ', ended'}</span>` : ''}</li>`).join('');
    const L = lensesOf(f), r = L && L.reach;
    const where = r && r.countries.length ? ` in ${plural(r.cities, 'city', 'cities')} and ${plural(r.countries.length, 'country', 'countries')}` : '';
    const most = r && r.countries.length > 1 ? `Most in ${r.countries.slice(0, 3).map(([c, n]) => `${c} ${n}`).join(', ')}.` : '';
    say(`<div class="influence-chat">
<p class="no-indent">${esc(f.name)}: ${plural(list.length, 'museum')}${esc(where)}.${most ? ' ' + esc(most) : ''}</p>${lensButtons(f, L, 'reach')}
<ul class="influence-funders">${rows}</ul>
</div>`);
  }

  // ---- The five dimensions (assets/influence-lenses.js) ----
  // How many funders on the map reach each museum, the funding maps' as well as the ledger's, public and private: a museum
  // with one is one where the atlas records no other funder.
  let COUNTS = null;
  function funderCounts() {
    const key = DATA.funders.length + ':' + merged + ':' + studyMerged;
    if (COUNTS && COUNTS.key === key) return COUNTS.by;
    const by = new Map();
    DATA.funders.forEach(x => mapSpaces(x, 'culture').forEach((_, id) => by.set(id, (by.get(id) || 0) + 1)));
    COUNTS = { key, by };
    return by;
  }
  function lensesOf(f) {
    const Ls = window.AtlasLenses; if (!Ls) return null;
    const spaces = mapSpaces(f, 'culture');
    const insts = new Map((g('ALL_INSTITUTIONS') || []).map(i => [i.id, i]));
    const out = {
      reach: Ls.reachOf(spaces, insts),
      art: artGroups(f),
      dependence: Ls.dependenceOf(f.ties, spaces, funderCounts()),
      power: Ls.powerOf(f.ties),
      network: Ls.networkOf(f.ties)
    };
    out.list = Ls.available(out);
    return out;
  }
  // The lens buttons under a picked funder's first line. Only the lenses with something to show are offered, and none
  // at all when Reach is the only one.
  function lensButtons(f, L, current) {
    if (!L || L.list.length < 2) return '';
    return `
<div class="influence-lenses" role="group" aria-label="Read ${esc(f.name)} by">${L.list.map(l => `<button type="button" class="curator-followup-pill" data-influence-lens="${esc(l.key)}" data-influence-lens-funder="${esc(f.key)}" aria-pressed="${l.key === current}" title="${esc(l.title)}">${esc(l.label)}</button>`).join('')}</div>`;
  }
  const spaceLink = x => `<a href="#" class="influence-space-link" data-influence-space="${esc(x.id)}">${esc(x.name)}</a>`;
  const names = list => list.map(spaceLink).join(', ');
  function setLens(key, k) {
    const f = BY_FUNDER.get(key); if (!f) return;
    if (picked !== f) openFunder(key);
    const L = lensesOf(f); if (!L || !L.list.some(l => l.key === k)) return;
    LENS = k;
    lensIds = k === 'dependence' ? L.dependence.ids : k === 'power' ? L.power.ids : k === 'network' ? L.network.ids
      : k === 'selection' ? new Set([...L.art].filter(([a]) => a !== 'none').flatMap(([, l]) => l.map(x => x.id))) : null;
    pickedSpaces = lensIds ? new Set([...keptSpaces(f)].filter(id => lensIds.has(id))) : keptSpaces(f);
    if (typeof window.atlasRefilter === 'function') window.atlasRefilter(); else if (window.scheduleRender) window.scheduleRender();
    if (k === 'reach') { sayFunderSpaces(f); return; }
    sayLens(f, L, k);
  }
  function sayLens(f, L, k) {
    const title = window.AtlasLenses.LENSES.find(l => l.key === k).title;
    let body = '';
    if (k === 'selection') {
      const keys = [...ART_KEYS, ...NOT_ART].filter(a => L.art.has(a));
      body = `<ul class="influence-funders">${keys.map(a => `<li><span class="lead-in">${esc(artLabel(a))} ${L.art.get(a).length}.</span> ${names(L.art.get(a))}</li>`).join('')}</ul>`;
    } else if (k === 'dependence') {
      const d = L.dependence, parts = [];
      if (d.sole.length) parts.push(`<p class="no-indent">The only funder the atlas records at ${plural(d.sole.length, 'museum')}: ${names(d.sole)}.</p>`);
      if (d.repeat.length) parts.push(`<p class="no-indent">Gave in more than one year at ${plural(d.repeat.length, 'museum')}:</p><ul class="influence-funders">${d.repeat.map(x => `<li>${spaceLink(x)}<span class="influence-meta">, ${x.first} to ${x.last}</span></li>`).join('')}</ul>`);
      body = parts.join('');
    } else if (k === 'power') {
      body = `<ul class="influence-funders">${L.power.groups.map(gr => `<li><span class="lead-in">${esc(label(gr.kind))} ${gr.spaces.length}.</span> ${names(gr.spaces)}</li>`).join('')}</ul>`;
    } else if (k === 'network') {
      const lead = L.network.govs.length ? `<p class="no-indent">Governments reached through its museums: ${esc(L.network.govs.join(', '))}.</p>` : '';
      body = lead + `<ul class="influence-funders">${L.network.lines.map(x => `<li>${spaceLink(x)}: ${esc(x.text)}</li>`).join('')}</ul>`;
    }
    say(`<div class="influence-chat" data-repeat-ok>
<p class="no-indent">${esc(f.name)}, ${esc(title.toLowerCase())}.</p>${lensButtons(f, L, k)}
${body}
</div>`);
  }
  let openFor = null;   // the funder whose record the ledger was asked for, so the ledger finds it even under another spelling
  // A funder's record opened some other way than a click on its dot (the search, a link to it, its name in a museum's
  // record or in the chat) is picked on the map as well, so its museums come up and the rest fades (user, 14 Dec 2026: "if
  // i click on sponsor it need to show on map what it is sponsoring right now it doesnt do anything"). Until then only
  // openFunder picked, so those records opened beside a map that did not change. The record's key is looked up as it is,
  // then under the other keys the funding maps hold for the same funder, then by the record's exact name. When the visitor
  // closes the record (its close button or Escape, assets/hq-detail.js; on a phone the sheet's cross or a pull down,
  // assets/phone-maps.js) the funder is let go and the map is whole again: with the rest faded, a map left pale beside no
  // record read as broken. A record that gives way to a museum's keeps the funder picked, as before.
  function funderOfRecord() {
    const key = typeof window.atlasHqOpenKey === 'function' ? window.atlasHqOpenKey() : null;
    if (!key || !DATA) return null;
    if (BY_FUNDER.has(key)) return BY_FUNDER.get(key);
    const hq = window.atlasHq;
    for (const fn of hq ? [hq.moneyFunders, hq.publicFunders] : []) {
      const m = typeof fn === 'function' ? fn().find(q => q.key === key || (q.keys || []).includes(key)) : null;
      const k = m && [m.key].concat(m.keys || []).find(x => BY_FUNDER.has(x));
      if (k) return BY_FUNDER.get(k);
    }
    const ttl = document.getElementById('hqPanelTitle'), name = ttl ? norm(ttl.textContent) : '';
    return (name && DATA.funders.find(f => norm(f.name) === name)) || null;
  }
  // THE MAP SHOWS WHAT THE DETAILS TAB SHOWS (user, 15 Dec 2026, of Stonehage Fleming's record open beside a map of
  // Chisenhale Gallery and its funders: "looks like a map is not showing whats in details"). A museum stays selected under a
  // funder's record, so that closing the record gives the museum's back. While it did, the museum's own funders map
  // (assets/layers.js, the money map: the museum and its funders' names on a clean map) was set over the whole canvas,
  // picked funder and all, and the map was still close in on the museum. So, while the picked funder's record is the one
  // in front (frontKey is that record's key), the museum's funders map steps aside (layers.js asks
  // atlasInfluenceFunderInFront), the museum leaves the map unless the funder funds it (atlasModeKeep), and the map turns
  // to the funder (frame). Closing the record brings the museum's map back.
  let frontKey = null;
  const hqKey = () => (typeof window.atlasHqOpenKey === 'function' && window.atlasHqOpenKey()) || null;
  function funderInFront() { return !!(on && picked && frontKey && hqKey() === frontKey); }
  window.atlasInfluenceFunderInFront = funderInFront;
  // The map turns to a funder picked from its record: its office and its museums, in the world view. Nothing moves when
  // they are all in view already, or for a click on the funder's dot, which leaves the map where the visitor put it.
  function frame(f) {
    if (!on || typeof window.flyTo !== 'function' || !window.getView || !window.getBaseRadius) return;
    if (typeof window.getIsCityStreetViewActive === 'function' && window.getIsCityStreetViewActive()) return;   // the street map is in front, on the funder's building
    const byId = new Map((g('ALL_INSTITUTIONS') || []).map(i => [i.id, i])), pts = f.hq ? [f.hq] : [];
    keptSpaces(f).forEach(id => { const i = byId.get(id); if (i && typeof i.lat === 'number') pts.push(i); });
    if (!pts.length) return;
    const rad = Math.PI / 180, vec = p => { const a = p.lat * rad, b = p.lon * rad; return [Math.cos(a) * Math.cos(b), Math.cos(a) * Math.sin(b), Math.sin(a)]; };
    const view = window.getView(), base = window.getBaseRadius(), c = vec(view);
    const host = document.getElementById('globeViewport'), box = host ? host.getBoundingClientRect() : null;
    const half = box && box.width ? Math.min(box.width, box.height) * 0.45 : base;
    const r = Math.max(view.r || base, view.target || 0);
    // In view: on the near side, clear of the globe's rim and inside the map's frame.
    const seen = p => { const v = vec(p), d = v[0] * c[0] + v[1] * c[1] + v[2] * c[2]; return d > 0.2 && r * Math.sqrt(Math.max(0, 1 - d * d)) < half; };
    if (pts.every(seen)) return;
    // The middle of the office and the museums; a funder whose museums ring the globe has none, so its office is the middle.
    const m = pts.map(vec).reduce((a, v) => [a[0] + v[0], a[1] + v[1], a[2] + v[2]], [0, 0, 0]), len = Math.hypot(m[0], m[1], m[2]);
    const mid = len > 0.2 * pts.length ? { lat: Math.asin(m[2] / len) / rad, lon: Math.atan2(m[1], m[0]) / rad } : pts[0];
    if (typeof window.setTargetRadius === 'function') window.setTargetRadius(base);
    window.flyTo(mid.lon, mid.lat, base);
  }
  function followRecord() {
    if (!on || !DATA) return;
    const f = funderOfRecord();
    // No funder's record open and no museum either: the picked funder has nothing beside it, so it is let go. This is the
    // museum opened from a picked funder's name on the map and then closed; the funder's record had given way to the
    // museum's, and the map stayed pale round the funder's museums with nothing open (seen on a phone, 14 Dec 2026).
    if (!f) {
      const open = typeof window.atlasHqOpenKey === 'function' && window.atlasHqOpenKey();
      if (picked && !open && !g('selectedInstitution')) { hover = null; hoverSpace = null; pick(null); }
      return;
    }
    frontKey = hqKey();
    if (f === picked) { if (window.scheduleRender) window.scheduleRender(); return; }
    openFor = f;
    pick(f);
    frame(f);
  }
  document.addEventListener('atlas:record', ev => {
    if (ev.detail && ev.detail.closed) { if (on && picked) { hover = null; hoverSpace = null; pick(null); } return; }
    setTimeout(followRecord, 0);
  });
  // A phone's sheet closed on a museum leaves that museum selected on the map (its pin and name stay), so the check above
  // does not see it go: the sheet's cross, which a pull down and Escape press too (assets/phone-maps.js), lets the picked
  // funder go whatever the sheet held.
  document.addEventListener('click', ev => {
    if (on && picked && ev.target && ev.target.closest && ev.target.closest('#close-sheet-btn')) { hover = null; hoverSpace = null; pick(null); }
  });

  // ---- The records ----
  // Each line was checked against its source pages (user, 17 Nov 2026: "check the entries against their source pages"); the
  // result stays in the data (check, checked_source) and is not printed: "Source checked" and "Not found on its sources yet"
  // were notes on the research, not facts about the funder (user, 18 Nov 2026: "notes like founded not founded ... gone").
  // The link is the page that bears it out where there is one.
  const lineFor = (t, withSpace, withFunder) => {
    // No line of date, Ended/Protested and source under a tie (user, 7 Dec 2026: "remove the influence-meta lines with
    // sources too"): the sources stay in the data (sources, checked_source) and are not printed anywhere on the record.
    // No label opens the line (user, 19 Nov 2026: "keep it simple by saying what actually he put the name on, and skipping
    // the title"): the sentence says what the money paid for or what carries the name.
    const kinds = '';
    const who = withFunder ? `<a href="#" class="influence-funder-link" data-influence-funder="${esc(withFunder.key)}">${esc(withFunder.name)}</a>` : '';
    // A full stop ends the name and the city, so the sentence after them does not run on ("Mexico City Its logo is ...").
    const where = withSpace ? `<a href="#" class="influence-space-link" data-influence-space="${esc(t.space)}">${esc(t.space_name)}</a>${t.city ? `<span class="influence-meta">, ${esc(t.city)}.</span>` : '.'}` : '';
    return `<li class="influence-entry">
<p class="no-indent">${who || where ? `<span class="influence-who">${who ? who + '.' : where}</span> ` : ''}${kinds ? `<span class="lead-in">${esc(kinds)}.</span> ` : ''}${esc(t.summary)}</p>${grantMeta(t)}
</li>`;
  };
  // What a connection holds beyond its sentence (Ford audit, 6 Dec 2026: "When a user selects a connection, explain ... what
  // is documented ... what remains unknown ... where the evidence can be checked"). A grant from the funder's database
  // gives its kind of support and its channel. Nothing is printed where the data holds nothing, so a tie keeps its two
  // lines.
  const RESTRICT = { unrestricted: 'Unrestricted', restricted: 'Tied to the purpose stated' };
  const KIND_OF = { general: 'general support', exhibition: 'an exhibition', acquisition: 'acquisitions', capital: 'a building or space', education: 'education', institutional: 'the organisation itself', research: 'research', programme: 'a programme', festival: 'a festival or biennial', humanitarian: 'work outside culture' };
  function grantMeta(t) {
    const gr = t.grant;
    const bits = [];
    if (gr) {
      if (KIND_OF[gr.class]) bits.push('For ' + KIND_OF[gr.class]);
      if (RESTRICT[gr.restriction]) bits.push(RESTRICT[gr.restriction]);
      if (gr.amount_type === 'awarded') bits.push('amount awarded, not paid');
      if (gr.grantee_legal_name && t.space_name && gr.grantee_legal_name !== t.space_name && !gr.via) bits.push('grantee ' + gr.grantee_legal_name);
    }
    // No ", with no onward payment documented" after the body (user, 19 Dec 2026, slop check of the funder card).
    if (t.via) bits.push('through ' + t.via);
    // No "Not known: ..." line and no checker's note: what a source leaves out (unknown) and what the page checked does not
    // say (checked_missing) stay in the data and are not printed (user, 7 Dec 2026: "this is slop get rid of these";
    // "remove the Not known lines too").
    return bits.length ? `<p class="no-indent influence-meta">${esc(bits.join('; '))}.</p>` : '';
  }
  // The limits of a funder's records, and the totals its grant entries add up to (Ford audit): each grant once, money
  // that went through another body left out, unknown amounts counted apart and never as nought.
  function coverRow(f) {
    const gs = f.ties.filter(x => x.grant && x.grant.channel === 'direct' && x.grant.class !== 'humanitarian');
    if (!gs.length) return '';
    const known = gs.map(x => x.grant.amount).filter(a => typeof a === 'number').sort((a, b) => a - b);
    const sum = known.reduce((a, b) => a + b, 0);
    const mid = known.length ? (known.length % 2 ? known[(known.length - 1) / 2] : (known[known.length / 2 - 1] + known[known.length / 2]) / 2) : 0;
    const usd = n => '$' + Math.round(n).toLocaleString('en-US');
    const places = new Set(gs.map(x => x.space)).size;
    const lines = [
      // The grants with no amount are not counted out loud, and the line on older money that a museum "may still have"
      // received is gone (user, 19 Dec 2026, slop check: an absence and a hedge).
      `${plural(gs.length, 'grant')} to ${plural(places, 'museum')} in the foundation's own database, made since 2006${known.length ? `: ${usd(sum)} across the ${plural(known.length, 'grant')} with an amount${known.length > 1 ? `, a median of ${usd(mid)}` : ''}` : ''}.`
    ];
    if (f.ties.some(x => x.via)) lines.push('A dotted line on the map is money that went through another body before it reached the museum.');
    return row('What the records cover', '', lines.map(x => `<p class="no-indent">${esc(x)}</p>`).join(''));
  }
  // A long list shows its first few lines and folds the rest behind "N more" (user, 20 Nov 2026: "no toggle through
  // content and scroll gets stuck"): a funder like BP ran to sixty entries in one unbroken column on a phone.
  const LIST_KEEP = 3;
  const foldList = lines => {
    const shown = lines.slice(0, LIST_KEEP).join(''), rest = lines.slice(LIST_KEEP).join('');
    const fold = rest ? `<li class="d-row-fold"><details><summary><span class="fold-closed">${lines.length - LIST_KEEP} more</span><span class="fold-open">Fewer</span></summary><ul class="d-row-list influence-list">${rest}</ul></details></li>` : '';
    return `<ul class="d-row-list influence-list">${shown}${fold}</ul>`;
  };
  // A row with no title is drawn without a head: its words say what they are (19 Dec 2026). It takes no number in the
  // record's 01, 02 ... count (assets/sheet.css, .d-row-plain).
  const row = (title, sub, inner, titleHtml) => (title || titleHtml)
    ? `<section class="d-row" role="group"><div class="d-row-head"><h3 class="d-row-title">${titleHtml || esc(title)}</h3>${sub ? `<p class="d-row-sub no-indent">${esc(sub)}</p>` : ''}</div>${inner}</section>`
    : `<section class="d-row d-row-plain">${inner}</section>`;

  // What the MoMA Influence Map study says (user, 17 Nov 2026: "add moma money map to moma on our influence map ... just
  // add info ... skip visualisation"): its entries group by group, each with its role, money, note and first source, as the
  // study states them. A group shows three and folds the rest, as a record's long lists do.
  const STUDY_KEEP = 3;
  function studyRows(inst) {
    if (!STUDY || !inst || inst.id !== STUDY.space) return '';
    const line = x => {
      return `<li class="influence-entry"><p class="no-indent"><span class="influence-who">${esc(x.name)}.</span> ${x.role ? `<span class="lead-in">${esc(x.role)}.</span> ` : ''}${x.money ? esc(x.money) + '. ' : ''}${esc(x.note)}</p></li>`;
    };
    const head = row('From the MoMA Influence Map', 'who funds and governs MoMA',
      `${STUDY.museum && STUDY.museum.note ? `<p class="no-indent">${esc(STUDY.museum.role)} ${esc(STUDY.museum.note)}</p>` : ''}<p class="no-indent influence-more"><a href="${esc(STUDY.page)}">Open the study</a></p>`);
    return head + STUDY.groups.map(g => {
      const shown = g.entries.slice(0, STUDY_KEEP).map(line), rest = g.entries.slice(STUDY_KEEP).map(line);
      const fold = rest.length ? `<li class="d-row-fold"><details><summary><span class="fold-closed">${rest.length} more</span><span class="fold-open">Fewer</span></summary><ul class="d-row-list influence-list">${rest.join('')}</ul></details></li>` : '';
      return row(g.title, '', `<ul class="d-row-list influence-list">${shown.join('')}${fold}</ul>`);
    }).join('');
  }

  function spacePart(inst) {
    const list = (inst && BY_SPACE.get(inst.id)) || [];
    const study = studyRows(inst);
    if (!list.length && !study) return null;
    const byF = new Map();
    list.forEach(({ funder, tie }) => { if (!byF.has(funder)) byF.set(funder, []); byF.get(funder).push(tie); });
    // What was bought first, newest first; a protest or resignation with nothing bought stated comes after.
    byF.forEach(ties => ties.sort((a, b) => (!a.kinds.length - !b.kinds.length) || String(b.date || '0').localeCompare(String(a.date || '0'))));
    const el = document.createElement('div');
    el.className = 'prose-part d-rows influence-part';
    el.setAttribute('role', 'region');
    el.dataset.influenceSpace = inst.id;   // whose ledger this is, so decorate() can drop it when another space opens
    // One section, its funders inside it, so the title never stands alone (user, 27 Nov 2026). A funder whose gifts here are
    // money alone is listed after, not under "What influence the sponsorship buys". That list was titled "Money only" until
    // 19 Dec 2026 (user: the title is redundant, "do museums"): its lines say what the money was. Alone
    // it has no title; after the influence section it is "Other funders".
    const fLine = ([f, ties]) => `<p class="no-indent influence-kind"><a href="#" class="influence-funder-link" data-influence-funder="${esc(f.key)}">${esc(f.name)}</a></p><ul class="d-row-list influence-list">${ties.map(t => lineFor(t, false, null)).join('')}</ul>`;
    const all = [...byF.entries()];
    const came = all.filter(([, ties]) => ties.some(t => !(t.kinds.length === 1 && t.kinds[0] === 'money')));
    const money = all.filter(x => !came.includes(x));
    el.setAttribute('aria-label', came.length ? TITLE : 'Funders');
    el.innerHTML = (came.length ? row(TITLE, '', came.map(fLine).join('')) : '') +
      (money.length ? row(came.length ? 'Other funders' : '', '', money.map(fLine).join('')) : '') + study;
    return el;
  }

  // The sender's side, from data/influence_senders.json: what the money is made from, what else it pays for, and what the
  // sources say happened to the money after a space said no. Each fact carries its own source, read on its page.
  // Lobbying and politics facts are no longer drawn in the record (user, 17 Nov 2026: "only keep relevant info to cultural
  // spaces"); they stay in the data.
  const factLine = x => `<li class="influence-entry"><p class="no-indent">${esc(x.text)}</p></li>`;
  const MONEY_TITLE = 'Where the money comes from';
  // Words that say where the money comes from themselves need no title over them (user, 19 Dec 2026). A line such as "Car
  // sales: revenue of KRW 186.3 trillion ..." (a funder profile, assets/hq-detail.js) does not, and keeps it.
  const saysMoney = t => /\b(?:money|fortune|endowment|income|wealth|budget)\b(?: [\w’']+){0,2} (?:comes|came)(?: \w+)? from\b|\b(?:makes|made|draws|drew|earns|earned) (?:its|his|her|their) money\b/i.test(t);
  // What the money is made from, the harm the sources tie to that business, and the size of the business, as one block that
  // opens the record. The size had a row of its own, "Size of its business / in one year", whose sentence already gives
  // the year. The block is untitled; oneMoneyRow gives it its title if a profile line it takes in needs one.
  function moneyRow(f) {
    const s = f.sender; if (!s) return '';
    // The business, then its size, then the harm.
    const facts = ['scale', 'harm'].flatMap(k => (s.facts || []).filter(x => x.kind === k));
    const lead = s.made_from ? `<p class="no-indent">${esc(s.made_from)}</p>` : '';
    if (!facts.length && !lead) return '';
    // Sentences of one paragraph run, not a dashed list: they describe one business.
    const inner = lead + facts.map(x => `<p class="no-indent">${esc(x.text)}</p>`).join('');
    return (s.made_from && saysMoney(s.made_from) ? row('', '', inner) : row(MONEY_TITLE, '', inner)).replace('<section ', '<section data-influence-row="money" ');
  }
  // The section is drawn only when the records hold something on what came after a refusal: a tie dated after it, or what a
  // source says happened next (user, 17 Nov 2026: "do not publish sections that lack the info, only add section if there is
  // an info"). A refusal alone is not enough: the ended ties are already in the ledger, marked Ended, and a section that could
  // only say the records do not say where the money went (Chevron) is not drawn.
  function afterRows(f) {
    const a = afterNo(f), told = ((f.sender && f.sender.facts) || []).filter(x => x.kind === 'after');
    if (!a.kept.length && !told.length) return '';
    // The ties themselves are in the ledger above, each with its sentence and source, so here they are named, not printed
    // again (user, 20 Nov 2026: "content repetition"): the museum, and the year the record gives.
    const names = (ties, yr) => {
      const seen = new Set();
      return ties.filter(x => !seen.has(x.space) && seen.add(x.space)).map(x => `<a href="#" class="influence-space-link" data-influence-space="${esc(x.space)}">${esc(x.space_name)}</a>${yr(x) ? `<span class="influence-meta"> ${esc(yr(x))}</span>` : ''}`).join(', ');
    };
    let inner = '';
    if (a.ended.length) inner += `<p class="no-indent"><span class="lead-in">Museums that ended it.</span> ${names(a.ended, endYearOf)}</p>`;
    if (a.kept.length) inner += `<p class="no-indent"><span class="lead-in">Gifts since ${esc(a.first)}.</span> ${names(a.kept, yearOf)}</p>`;
    if (told.length) inner += `<p class="no-indent"><span class="lead-in">Afterwards.</span></p><ul class="d-row-list influence-list">${told.map(factLine).join('')}</ul>`;
    return row('When a museum said no', '', inner);
  }

  // What it gives culture, with the largest gift the atlas entries state. The lobbying and political
  // giving lines that stood beside it were taken out of the record (user, 17 Nov 2026: "delete these, only keep relevant
  // info to cultural spaces"); the figures stay in data/influence_senders.json for the map's measures.
  // One untitled line (user, 19 Dec 2026: "Giving to museums / Gives to 1 museum" is redundant): the count where there is
  // more than one museum, which the lines below do not add up for the reader. A funder of one museum gets no line: its one
  // gift is printed below, and its largest gift is that gift.
  function givingRow(f) {
    const c = fig(f).culture || {};
    const n = cultureSpaces(f);
    if (n < 2) return '';
    return row('', '', `<p class="no-indent">${esc(`Gives to ${n} museums.${c.largest_gift ? ` The largest gift is ${c.largest_gift.text}.` : ''}`)}</p>`);
  }

  // Lobbying done through a space or a show the funder paid for, each with its source (the Lobbying filter's links).
  // Hospitality, openings and board seats stay in the ledger as access, not here; political giving is not shown.
  function linkRows(f) {
    const items = f.ties.flatMap(t => (t.links || []).filter(l => l.measure !== 'politics').map(l => ({ t, l })));
    if (!items.length) return '';
    const what = { us: 'Lobbying, United States', eu: 'Lobbying, EU', politics: 'Political giving', other: 'Lobbying' };
    const lis = items.map(({ t, l }) => `<li class="influence-entry"><p class="no-indent"><span class="influence-who"><a href="#" class="influence-space-link" data-influence-space="${esc(t.space)}">${esc(t.space_name)}</a></span> <span class="lead-in">${esc(what[l.measure] || l.measure)}${l.gov ? `, ${esc(l.gov)}` : ''}.</span> ${esc(l.text)}</p></li>`);
    return row('Lobbying through a museum', '', foldList(lis));
  }
  // ---- What art the money pays for ----
  // Reader feedback (user, 19 Nov 2026): "see what kind of influence they're buying. I.e. are they funding modern art,
  // contemporary, or old masters?" assets/art-periods.json, from tools/build_art_periods.py, reads each space from its own
  // description in the atlas and keeps the sentence that decided it; where a tie's own line names the art the gift paid for
  // ("Major partner of the contemporary galleries"), that wins for that space. A space whose words name no period is
  // counted as not stated, never guessed: the Louvre's and the Prado's descriptions name none, so they are not old masters
  // here until a record says so. The spaces are the ones the map joins to the funder, so the counts add up to "Gives to N".
  const ART_KEYS = ['ancient', 'old', 'c19', 'modern', 'contemporary', 'all', 'art'];
  const NOT_ART = ['mixed', 'performing', 'design', 'photo', 'books', 'history', 'science'];
  function artGroups(f) {
    if (!ART) return null;
    const gift = new Map();
    f.ties.forEach(t => { const x = t.cid && ART.ties[t.cid]; if (x) gift.set(t.space, [...new Set([...(gift.get(t.space) || []), ...x.p])]); });
    const groups = new Map();
    for (const [id, x] of mapSpaces(f, 'culture')) {
      const s = ART.spaces[id];
      let keys = gift.get(id);
      const fromGift = !!keys;
      if (keys) keys = keys.length >= 4 ? ['all'] : keys;
      else keys = !s ? ['none'] : s.f === 'all' ? ['all'] : (s.p || [s.f]);
      keys.forEach(k => { if (!groups.has(k)) groups.set(k, []); groups.get(k).push({ id, name: x.name, gift: fromGift }); });
    }
    groups.forEach(l => l.sort((a, b) => String(a.name).localeCompare(String(b.name))));
    return groups;
  }
  const artLabel = k => {
    if (k === 'none') return 'Not stated';
    const x = ART && [...ART.periods, ...ART.fields].find(q => q.key === k);
    return x ? x.label : k;
  };
  const artSpan = k => { const x = ART && ART.periods.find(q => q.key === k); return x ? x.span : ''; };
  // One line for the chat: the periods first, then each other art by its name (user, 28 Nov 2026: "why it called not visual
  // art?? name art instead").
  function artLine(f) {
    const g = artGroups(f); if (!g || !g.size) return '';
    const parts = ART_KEYS.filter(k => g.has(k)).map(k => `${artLabel(k).toLowerCase()} ${g.get(k).length}`);
    NOT_ART.filter(k => g.has(k)).forEach(k => parts.push(`${artLabel(k).toLowerCase()} ${g.get(k).length}`));
    return parts.length ? `What art it backs: ${parts.join(', ')}.` : '';
  }
  const ART_SHOWN = 8;
  function artNames(list) {
    const one = x => `<a href="#" class="influence-space-link" data-influence-space="${esc(x.id)}">${esc(x.name)}</a>${x.gift ? '<span class="influence-meta"> (named in the gift)</span>' : ''}`;
    const shown = list.slice(0, ART_SHOWN).map(one).join(', '), rest = list.slice(ART_SHOWN).map(one).join(', ');
    return shown + (rest ? `<details class="influence-art-more"><summary><span class="fold-closed">${list.length - ART_SHOWN} more</span><span class="fold-open">Fewer</span></summary>${rest}</details>` : '');
  }
  function artRow(f) {
    const g = artGroups(f);
    // Not drawn when no museum of the funder's says what it shows.
    if (!g || !g.size || (g.size === 1 && g.has('none'))) return '';
    // Every art under its own name: books, music, design and the rest each get a line, as the periods do. A museum the
    // atlas has not read for its art gets no line (user, 7 Dec 2026, on "Not stated. 1 museum: ACMI / the atlas does not
    // yet say what these show": "looks like slop or undeveloped feature"). tools/art_periods_by_hand.py reads the ones the
    // rules could not, so four spaces of 2,116 are left out here.
    const keys = [...ART_KEYS, ...NOT_ART].filter(k => g.has(k));
    if (!keys.length) return '';
    // The years follow a period's name in brackets, except where the name says them ("The 1800s", 1800 to 1900). A line
    // gives no count ("1 museum:"): the names and the "N more" under them say it (user, 19 Dec 2026, "delete repetition").
    const span = k => { const s = k === 'c19' ? '' : artSpan(k); return s ? ` (${s})` : ''; };
    const ids = new Set(keys.flatMap(k => g.get(k).map(x => x.id)));
    // One museum is named once, in a sentence of all it shows ("Museo Nacional de Arte shows art of the 1800s and modern
    // art"), not on a line of each period. A label lowercased into that sentence does not always name an art ("the 1800s",
    // "every period", "period not stated": user, 19 Dec 2026, slop check), so those three are worded for it.
    if (ids.size === 1) {
      const inLine = { c19: 'art of the 1800s', all: 'art of every period', art: 'art' };
      const what = keys.map(k => (inLine[k] || artLabel(k).toLowerCase()) + span(k));
      const list = what.length > 1 ? `${what.slice(0, -1).join(', ')} and ${what[what.length - 1]}` : what[0];
      return row('What art it backs', '', `<p class="no-indent">${artNames([g.get(keys[0])[0]])} shows ${esc(list)}.</p>`);
    }
    const line = k => `<li class="influence-entry"><p class="no-indent"><span class="lead-in">${esc(artLabel(k) + span(k))}.</span> ${artNames(g.get(k))}</p></li>`;
    return row('What art it backs', '', `<ul class="d-row-list influence-list">${keys.map(line).join('')}</ul>`);
  }
  // Cancelled art (user, 21 Dec 2026: "add the cancelled art section to the funder page"): each museum the funder gives to
  // where a show was cancelled or a work taken down or changed (a record's `changed_works`, the Cancelled art filter's
  // list), with the work, what was done to it and the decision in one sentence. The steps, the documents and the sources
  // are on the museum's own record, which the name opens; the funder's record prints no sources (7 Dec 2026).
  const CW_OUT = { altered: 'Altered', removed: 'Taken off display', cancelled: 'Cancelled before opening' };
  function cancelledRow(f) {
    const C = changedSpaces(); if (!C) return '';
    const lis = [...mapSpaces(f, 'culture').keys()].filter(id => C.has(id)).flatMap(id => {
      const i = C.get(id);
      return i.changed_works.map(c => {
        const d = (c.steps || []).find(st => st.stage === 'decision');
        const what = `${c.work}${c.artist ? `, ${c.artist}` : ''}${c.year ? ` (${c.year})` : ''}.`;
        return `<li class="influence-entry"><p class="no-indent"><span class="influence-who"><a href="#" class="influence-space-link" data-influence-space="${esc(i.id)}">${esc(i.name)}</a>.</span> ${esc(what)}${CW_OUT[c.outcome] ? ` <span class="lead-in">${esc(CW_OUT[c.outcome])}.</span>` : ''}${d && d.text ? ` ${esc(d.text)}` : ''}</p></li>`;
      });
    });
    return lis.length ? row('Cancelled art', '', foldList(lis)) : '';
  }
  // A funder from the funding maps alone has no ledger, but its museums still say what they show.
  function artPart(f) {
    const cw = cancelledRow(f), art = artRow(f), html = cw + art; if (!html) return null;
    const el = document.createElement('div');
    el.className = 'prose-part d-rows influence-part';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', cw && art ? 'Cancelled art, and what art it backs' : cw ? 'Cancelled art' : 'What art it backs');
    el.innerHTML = html;
    return el;
  }
  // What came with the money is one section whose kinds sit inside it (user, 27 Nov 2026: "what came with the money
  // question do not have content under ... if there is none keep title out"). The title used to be a row of its own with
  // nothing under it, its kinds drawn as separate rows after the giving and art rows. A gift with money alone is not
  // something that came with the money: it gets a row of its own after, and a funder with only those has no such section.
  function cameRows(f) {
    // Each gift once, under the first thing it bought in ORDER (user, 20 Nov 2026: "content repetition"): a gift that paid
    // for a programme and a building (Lentos, Raiffeisen) was printed in full under both, and BP's 64 lines held 46 gifts.
    // Its own sentence says the rest of what it bought.
    const firstKind = x => ORDER.find(k => x.kinds.includes(k));
    const block = k => {
      const ties = f.ties.filter(x => x.kinds.length && firstKind(x) === k);
      return ties.length ? { k, ties } : null;
    };
    const came = ORDER.filter(k => k !== 'money').map(block).filter(Boolean);
    const money = block('money');
    // The money-only gifts had the title "Money only" (user, 19 Dec 2026: redundant). With nothing else on the record they
    // need none: they are the funder's gifts, listed under the lines that open it. After the influence section they are
    // "Other gifts", the gifts that bought nothing the records state.
    return {
      came: came.length ? row(TITLE, '', came.map(({ k, ties }) => `<p class="no-indent influence-kind"><span class="lead-in">${esc(label(k))}.</span></p>${foldList(ties.map(x => lineFor(x, true, null)))}`).join('')) : '',
      money: money ? row(came.length ? 'Other gifts' : '', '', foldList(money.ties.map(x => lineFor(x, true, null)))) : ''
    };
  }
  // The record reads from the funder to its gifts: where its money comes from and how many museums it gives to, then what
  // the gifts bought, then what art they back (user, 19 Dec 2026: "organise the text for each entry"). Untitled rows come
  // first, as a titled row's head would otherwise seem to hold the untitled row after it.
  function funderPart(f) {
    const el = document.createElement('div');
    el.className = 'prose-part d-rows influence-part';
    el.setAttribute('role', 'region');
    const c = cameRows(f);
    el.setAttribute('aria-label', c.came ? TITLE : 'Gifts to museums');
    const money = moneyRow(f), moneyPlain = money.includes('d-row-plain');
    let html = moneyPlain ? money : '';
    html += givingRow(f);
    if (!c.came) html += c.money;
    if (!moneyPlain) html += money;
    html += c.came;
    if (c.came) html += c.money;
    html += cancelledRow(f);
    html += artRow(f);
    // No lobbying or political giving totals and no lobbying around a museum (user, 6 Dec 2026: "fix this ... the records
    // keep each funder's lobbying and political giving totals"; "funders need to directly lobby through sponsoring art pieces
    // that do lobbying"): the record keeps only lobbying done through a space or a show it paid for (linkRows).
    html += linkRows(f);
    html += coverRow(f);
    html += afterRows(f);
    const pushback = f.ties.filter(x => !x.kinds.length);
    if (pushback.length) html += row('Protests and resignations', '', foldList(pushback.map(x => lineFor(x, true, null))));
    // No "1 deal ended; 1 deal drew protest." under the protests (user, 7 Dec 2026: "this is slop get rid of these"): the
    // lines above already say which deals ended and which drew protest.
    el.innerHTML = html;
    return el;
  }

  const g = n => { try { return (0, eval)(n); } catch (_) { return undefined; } };
  const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
  function funderForPanel(panel) {
    const h = panel.querySelector('#hqPanelTitle'); if (!h) return null;
    const name = norm(h.textContent);
    if (openFor && (norm(openFor.name) === name || name.includes(norm(openFor.name).slice(0, 6)))) return openFor;
    // Opened another way (a mark on the map, a funding line): match the record's name to a ledger funder.
    return DATA.funders.filter(f => !f.moneyOnly).find(f => norm(f.name) === name || norm(f.name.split(/[ /]/)[0]) === name || name.startsWith(norm(f.name.split(/[ /]/)[0]))) || null;
  }

  let busy = false;
  // A MoMA-study funder's record: what the study says about it at MoMA, entry by entry, each with its source (user, 17 Nov
  // 2026: "show moma funders as dots on the influence map"; "show government funders too").
  function studyFunderPart(f) {
    if (!STUDY) return null;
    // In the order the funder's list gives them, so its own entry leads.
    const all = STUDY.groups.flatMap(gr => gr.entries);
    const entries = (f.study || []).map(n => all.find(x => x.name === n)).filter(Boolean);
    if (!entries.length) return null;
    const lis = entries.map(x => {
      return `<li class="influence-entry"><p class="no-indent">${entries.length > 1 || x.name !== f.name ? `<span class="influence-who">${esc(x.name)}.</span> ` : ''}${x.role ? `<span class="lead-in">${esc(x.role)}.</span> ` : ''}${x.money ? esc(x.money) + '. ' : ''}${esc(x.note)}</p></li>`;
    }).join('');
    const el = document.createElement('div');
    el.className = 'prose-part d-rows influence-part';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', 'At MoMA');
    el.innerHTML = row('At MoMA', 'from the MoMA Influence Map', `<ul class="d-row-list influence-list">${lis}</ul><p class="no-indent influence-more"><a href="#" class="influence-space-link" data-influence-space="${esc(STUDY.space)}">MoMA</a>. <a href="${esc(STUDY.page)}">Open the study</a>.</p>`);
    return el;
  }
  // The funder's own record (assets/hq-detail.js) has a "Where the money comes from" of its own, from its profile; the
  // ledger's row of that name says it from the sender facts. Two sections of one title (user, 20 Nov 2026: "content
  // repetition"): the record's words join the ledger's row, unless they say the same, and its own section goes.
  // Since 19 Dec 2026 either row may be untitled (saysMoney), so the two are found by their marks, not by their titles.
  function oneMoneyRow(panel, part) {
    const sec = panel.querySelector('section.hq-money');
    if (!sec || part.contains(sec)) return;
    let inner = part.querySelector('[data-influence-row="money"]');
    // Compared letter by letter, spaces aside: the typesetter may already have tied the record's last two words with a
    // no-break space when the ledger's row, just built, still has a plain one.
    const have = inner ? norm(inner.textContent) : '';
    // A profile line whose words are nearly all in the row already says nothing new: Ford's "An endowment built on Ford
    // Motor Company shares, sold from the 1956 public offering to 1974 ..." under the ledger's "endowed with Ford Motor
    // Company shares, which it sold from the 1956 public offering to 1974".
    const words = t => String(t).toLowerCase().match(/[\p{L}\p{N}]{4,}/gu) || [];
    const known = new Set(inner ? words(inner.textContent) : []);
    const repeats = p => { const w = words(p.textContent); return !w.length || w.filter(x => known.has(x)).length / w.length >= 0.7; };
    const add = [...sec.querySelectorAll('.hq-prose p')].filter(p => !have.includes(norm(p.textContent)) && !repeats(p));
    sec.remove();
    if (!add.length) return;
    const plain = !inner || inner.classList.contains('d-row-plain');
    if (!inner) {
      inner = document.createElement('section');
      inner.className = 'd-row d-row-plain';
      inner.dataset.influenceRow = 'money';
      part.prepend(inner);
    }
    // The profile's words go after the ledger's first sentence, which names the business they add figures to.
    let at = inner.querySelector(':scope > p') || inner.querySelector(':scope > .d-row-head');
    add.forEach(p => { if (at) at.after(p); else inner.prepend(p); at = p; });
    // A profile line that does not say where the money comes from ("Car sales: revenue of ...") needs the title, and the
    // row then goes after the untitled ones.
    if (plain && add.some(p => !saysMoney(p.textContent))) {
      inner.classList.remove('d-row-plain');
      inner.setAttribute('role', 'group');
      inner.insertAdjacentHTML('afterbegin', `<div class="d-row-head"><h3 class="d-row-title">${esc(MONEY_TITLE)}</h3></div>`);
      const next = [...part.children].find(s => s !== inner && !s.classList.contains('d-row-plain'));
      if (next) part.insertBefore(inner, next); else part.append(inner);
    }
  }
  // The record's "Funds" list (assets/hq-detail.js) names every museum whose funding line names the funder, with that line;
  // the ledger above already gives most of them with a sentence of its own (user, 19 Dec 2026: "delete repetition"). A
  // museum the ledger has a gift at leaves the list, which keeps the ones the ledger does not have, as "Also funds", and
  // goes when none is left.
  function oneFundsRow(panel, part, f) {
    const own = panel.querySelector('#hqConnSpaces'), sec = own && own.closest('section');
    if (!sec || !f || !f.ties) return;
    const listed = new Set(f.ties.map(t => t.space));
    const lis = [...sec.querySelectorAll('li[data-space]')];
    const gone = lis.filter(li => listed.has(li.dataset.space));
    if (!gone.length) return;
    gone.forEach(li => li.remove());
    const left = lis.length - gone.length;
    if (!left) { sec.remove(); return; }
    // A person's record titles the list "Named on" (assets/hq-detail.js).
    own.textContent = norm(own.textContent) === 'funds' ? 'Also funds' : 'Also named on';
    // "Show all N" counted the list before the cut: what is left is shown whole, as oneFactsRow does.
    sec.querySelectorAll('li[data-space]').forEach(li => { li.hidden = false; });
    const more = sec.querySelector('.hq-more'); if (more) more.remove();
  }
  // The profile's "What it is" (or "Who this is") came after every ledger row, below the protests. It opens the record
  // instead, and the untitled lines on the money and the museums read under it (user, 19 Dec 2026: "organise the text").
  function oneWhatRow(panel, part) {
    const own = panel.querySelector('#hqWhatT'), sec = own && own.closest('section');
    if (sec && !part.contains(sec)) part.prepend(sec);
  }
  // The record's "On record" list (assets/hq-detail.js) holds every dated fact of the sender; the ledger's rows print some of
  // them first. A fact the ledger already says leaves that list, and a list left empty takes its section with it (user,
  // 28 Nov 2026: "repetition").
  function oneFactsRow(panel, part) {
    const own = panel.querySelector('#hqFactsT'), sec = own && own.closest('section');
    if (!sec) return;
    const have = norm(part.textContent);
    sec.querySelectorAll('.hq-fact').forEach(li => { const t = norm(li.firstElementChild && li.firstElementChild.textContent); if (t && have.includes(t)) li.remove(); });
    const left = sec.querySelectorAll('.hq-fact');
    if (!left.length) { sec.remove(); return; }
    // "Show all N" counted the list before the cut: what is left is shown whole.
    const more = sec.querySelector('.hq-more');
    if (more) { left.forEach(li => { li.hidden = false; }); more.remove(); }
  }
  function decorate() {
    if (busy) return;
    busy = true;
    try {
      document.querySelectorAll('.influence-part').forEach(el => { if (!on) el.remove(); });
      if (!on || !DATA) return;
      // A funder's record in the Details tab.
      const panel = document.getElementById('hqPanel');
      if (panel && !panel.hidden && !panel.querySelector('.influence-part')) {
        const f = funderForPanel(panel), head = panel.querySelector('.record-head');
        // A record titled with its bare key ("bajaj") takes the ledger's name.
        const ttl = panel.querySelector('#hqPanelTitle');
        if (f && ttl && f.name && norm(ttl.textContent) === norm(f.key)) ttl.textContent = f.name;
        if (f && !f.moneyOnly && head) { const part = funderPart(f); head.after(part); oneMoneyRow(panel, part); oneFactsRow(panel, part); oneFundsRow(panel, part, f); oneWhatRow(panel, part); }
        else if (f && f.study && head) { const part = studyFunderPart(f); if (part) head.after(part); }
        else if (f && f.moneyOnly && head) { const part = artPart(f); if (part) head.after(part); }
      }
      // A space's record: the desktop Details page, the phone's record page and its sheet.
      const inst = g('dossierInst') || g('selectedInstitution');
      // A part left from the space opened before goes (6 Dec 2026: Neue Galerie's sheet kept MoMA's Rockefeller ledger, because
      // the sheet's part sits beside the summary, outside what a new record rebuilds, so the check below found it and stopped).
      const drop = (root, id) => root && root.querySelectorAll('.influence-part[data-influence-space]').forEach(el => { if (el.dataset.influenceSpace !== id) el.remove(); });
      ['desktopDossierRecordBody', 'detailBody'].forEach(id => drop(document.getElementById(id), inst && inst.id));
      { const sel = g('selectedInstitution'), sm = document.getElementById('dossier-sheet-summary');
        drop(document.getElementById('dossier-sheet-verified-pane'), sel && sel.id); drop(sm && sm.parentElement, sel && sel.id); }
      ['desktopDossierRecordBody', 'detailBody'].forEach(id => {
        const box = document.getElementById(id);
        if (!box || !box.firstElementChild || box.querySelector('.influence-part')) return;
        const part = spacePart(inst); if (!part) return;
        const head = box.querySelector('.record-head');
        if (head && head.parentElement) head.after(part); else box.prepend(part);
      });
      const pane = document.getElementById('dossier-sheet-verified-pane');
      // The part goes after the summary, which stands outside the pane in the sheet's title block, so both are looked in:
      // looking in the pane alone added the part again on every rebuild (28 Nov 2026, two Money only lists on Bishop Museum).
      const summary = document.getElementById('dossier-sheet-summary');
      const sumBox = summary && summary.parentElement;
      if (pane && !pane.querySelector('.influence-part') && !(sumBox && sumBox.querySelector(':scope > .influence-part'))) {
        const part = spacePart(g('selectedInstitution'));
        if (part) { if (summary) summary.after(part); else pane.prepend(part); }
      }
    } finally { busy = false; }
  }
  // The records are rebuilt whenever a space or funder is opened; the ledger goes back in after each rebuild.
  let queued = false;
  const later = () => { if (queued) return; queued = true; requestAnimationFrame(() => { queued = false; decorate(); }); };
  function watch() {
    ['desktopDossierRecordBody', 'detailBody', 'dossier-sheet-verified-pane', 'dossier-sheet-scrollable-body', 'desktopDossierBody'].forEach(id => {
      const el = document.getElementById(id);
      if (el && !el.dataset.influenceWatched) { el.dataset.influenceWatched = '1'; new MutationObserver(() => { if (on) later(); }).observe(el, { childList: true, subtree: true }); }
    });
  }

  // ---- The phone's row of top buttons (assets/phone-maps.js builds it): Influence mode sits after Gossip mode ----
  function phoneButton() {
    const gossip = document.getElementById('gmGossipBtn');
    if (!gossip || document.getElementById('gmInfluenceBtn')) return !!gossip;
    const b = document.createElement('button');
    b.type = 'button'; b.id = 'gmInfluenceBtn'; b.textContent = btnLabel();
    b.addEventListener('click', () => toggle());
    gossip.after(b);
    paintButtons();
    const bar = gossip.parentElement;
    if (bar && bar.getAttribute('aria-label')) bar.setAttribute('aria-label', 'Chat, dark mode, gossip mode, and the museums or the influence map');
    return true;
  }

  // assets/layers.js repaints every chip in the row after a filter change, and would mark these as "All": they are painted after it.
  document.addEventListener('atlas:filter', () => setTimeout(() => { measureButtons(); paintMeasureButtons(); }));
  function init() {
    watch();
    let n = 0;
    const t = setInterval(() => { watch(); measureButtons(); if ((phoneButton() && document.querySelector('[data-influence-measure]')) || ++n > 50) clearInterval(t); }, 200);
    // The atlas opens on this map (user, 6 Dec 2026: "So it lands on influence map") unless the address names something
    // of the museums': a museum's record, the museums by name, Gossip mode or the Share information form
    // (assets/landing.js). The mode is entered at once, before the entries are in, so the museums' map is not drawn first
    // and then taken away. On the museums the entries are still loaded early, so the first switch is instant.
    const view = window.AtlasLanding ? window.AtlasLanding.landingView(location.search) : 'museums';
    if (view === 'influence') toggle(true, { landing: true }); else { paintButtons(); load(); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
