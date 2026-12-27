// Map layers drawn over the globe. The panel has five boxes: Funding connections (one box for the funding ties, flagged and
// right-wing funders, the funder network around a space and the funders' head offices), Epstein connections (mentions in the
// files and the offices of the people named), Propaganda, Independent and Artist-run.
// Funder types: a filter on all the funder layers.
// Hovering a funder around a space draws everywhere else it funds. Each layer shows something at every zoom. Ties: the web of funders shared between spaces, the selected space's own
// ties on top. Flags: flagged spaces marked. Money: a space's funders around
// its dot when it is selected, hovered or the view is close enough. Right and Epstein: a square on each space the
// funding map names, with the sponsor's or the person's name when the space is in focus or the view is close.
(function () {
  const L = window.atlasLayers = { ties: false, flags: false, money: false, right: false, epstein: false, hq: false, people: false, propaganda: false, independent: false, artist: false, openbooks: false, bundle: false, flows: false, hulls: false, choro: false, glyphs: false, halos: false, lifted: false, flagged: false, years: null, choroMode: 'abroad', kinds: { gov: true, corp: true, found: true, priv: true }, pkinds: { today: true, historical: true } };
  // No two layers share a colour, and none repeats a tier colour of the pins (menthol clean, magenta flagged, yellow unverified)
  // (user, 6 Nov 2026). Open books was the clean tier's cyan and propaganda sat beside the flagged magenta. Every pair below,
  // and every layer against each tier colour and the person grey, is 21 or more apart in CIELAB (dE76) on both grounds.
  const COL = { gov: '#7c9bff', corp: '#63c4fd', found: '#ffa3c8', priv: '#ffe14d', flag: '#f9ab30', right: '#ff7b6e', epstein: '#d39bff', person: '#e5e7eb', prop: '#ff5fa0', indep: '#3fe05a', artist: '#b7d40c', open: '#0af0b0' };
  // Open books: the clean grade (tier A) — filings linked, no flagged funder or funding protest on record.
  const isOpenBooks = i => i.tier === 'A';
  // Independent and artist-run: the records carry no field for either, so the two layers read the record's own words
  // (its summary, watch note, funding note, focus and name). "Independently verified/audited" is not the space being independent.
  const KIND_TEXT = i => ['highlight', 'watch', 'curatorial_focus', 'funding', 'affiliations_note', 'records_note', 'tier_note', 'name'].map(k => i[k] || '').join(' \n ');
  const INDEP_RE = /\bindependent(?:,? (?:non-?profit|not-for-profit|voluntary-led|non-collecting|artist-run|artist-led))*,? (?:art(?:s)?|contemporary|cultural|exhibition|artist|gallery|institution|cent(?:er|re)|space|museum|charity|organi[sz]ation|non-?profit|not-for-profit|foundation|trust|platform|project space|kunsthalle|art room)\b|\bremains independent\b|\bindependent since\b|\bbecame independent\b/i;
  const ARTIST_RE = /artist[- ](?:run|led|founded|managed|organi[sz]ed|initiated|operated)|run by artists|by artists,? for artists|founded (?:in \d{4} )?by (?:a (?:group|collective) of |\w+ )?artists\b|artists.? collective|artist collective|artist cooperative|self-organi[sz]ed/i;
  const kindCache = new WeakMap();
  function selfKinds(i) {
    let k = kindCache.get(i);
    if (!k) { const t = KIND_TEXT(i); k = { independent: INDEP_RE.test(t), artist: ARTIST_RE.test(t) }; kindCache.set(i, k); }
    return k;
  }
  window.atlasSelfKinds = selfKinds;
  // Self-funded (moved here from the Influence map, user, 6 Dec 2026: "It shows cultural space rather sponsors"): a space
  // pays its own way when either
  //   - its accounts (the record's `finance`, read from a filed annual report) show at least half its income earned:
  //     tickets, shop, hire, sales, the money a place makes itself rather than is given; or
  //   - its record says in its own words that sales, visitors or artists pay for it, and names no private funder: the
  //     three below, read by hand on 18 Nov 2026 from the records' funding lines.
  // "Artist-run" alone is not enough (Khoj names the Ford Foundation, Urban Shaman runs on the Canada Council), nor is
  // "self-funded by its founder": a founder's own fortune is private money too. tests/influence.test.mjs checks these ids.
  const SELF_RECORDS = ['the-factory-contemporary-arts-centre-ho-chi-minh-city', 'taipei-contemporary-art-center-taipei', 'le-cube-independent-art-room-rabat'];
  const isSelfFunded = i => { const f = i && i.finance; return !!(i && ((f && f.income > 0 && f.earned != null && f.earned / f.income >= 0.5) || SELF_RECORDS.includes(i.id))); };
  // The pale colours above are the fills of the name blocks (black text on them is 7:1 or better) and read on the black
  // ground of dark mode. On the white ground of light mode they measure 1.2 to 3:1, so the lines, rings and dots that carry
  // the data are drawn in a deeper step of the same hue there: 3.05:1 or better against white at the 0.8 alpha they are drawn at.
  const LINE_LIGHT = { '#7c9bff': '#2f5de0', '#63c4fd': '#026caa', '#ffa3c8': '#b04f95', '#f9ab30': '#a36504', '#ff7b6e': '#d0160a', '#d39bff': '#9b30e8', '#e5e7eb': '#6e798f', '#22d3ee': '#0c889b', '#b7d40c': '#557f00', '#3fe05a': '#0a8a1f', '#0af0b0': '#0a7a48', '#2dd4bf': '#0d9488', '#ff5fa0': '#df0050', '#ffe14d': '#8a6d00' };
  const lineCol = c => (document.documentElement.getAttribute('data-theme') === 'dark' ? c : (LINE_LIGHT[c] || c));
  // A hex colour with an alpha, for the halos.
  const hexA = (h, a) => `rgba(${parseInt(h.slice(1, 3), 16)}, ${parseInt(h.slice(3, 5), 16)}, ${parseInt(h.slice(5, 7), 16)}, ${Math.max(0, Math.min(1, a)).toFixed(3)})`;
  // The propaganda marks' glow breathes on a 3.2 second cycle between 0.8 and 1.15 of its resting size. With reduced motion it
  // holds at 1. While any such mark is on screen the globe (and the street map) is asked for another frame every 80ms, which
  // is enough for a slow fade and far below the draw rate of a drag.
  const REDUCE = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const propGlow = () => (REDUCE() ? 1 : 0.975 + 0.175 * Math.sin(performance.now() / 3200 * Math.PI * 2));
  let propTimer = 0;
  // Every flagged layer glows (user, 6 Nov 2026): flagged spaces, right-wing funders, the Epstein files and propaganda.
  // No dot glows any more (user, 16 Nov 2026: "make dots do not glow"): the halos are gone, so nothing asks for frames.
  const GLOWING = () => false;
  function propPulse() {
    if (!GLOWING() || REDUCE() || propTimer) return;
    propTimer = setTimeout(() => { propTimer = 0; if (!GLOWING()) return; if (window.scheduleRender) window.scheduleRender(); svSchedule(); }, 80);
  }
  // The flagged layers' halo: a radial fade from the mark's colour to nothing, breathing with propGlow. The deeper step of the
  // colour on the light ground, where the pale one would vanish into white.
  // The funder marks (right-wing, Epstein) stack in big cities, so theirs is softer than a lone flagged space's.
  function flagHalo(ctx, x, y, col, R0, a0) {
    if (!GLOWING()) return;
    const dark = document.documentElement.getAttribute('data-theme') === 'dark', halo = dark ? col : lineCol(col), glow = propGlow();
    const R = R0 * glow, g = ctx.createRadialGradient(x, y, 2, x, y, R);
    g.addColorStop(0, hexA(halo, a0 * glow));
    g.addColorStop(0.5, hexA(halo, a0 * 0.4 * glow));
    g.addColorStop(1, hexA(halo, 0));
    ctx.beginPath(); ctx.arc(x, y, R, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill();
  }
  // Colour is never the only cue (WCAG 1.4.1): each kind of mark has its own outline, the same ones the key in the layers panel shows.
  const SHAPES = {
    square: null,
    hexagon: [[.25, 0], [.75, 0], [1, .5], [.75, 1], [.25, 1], [0, .5]],
    triangle: [[.5, 0], [1, 1], [0, 1]],
    pentagon: [[.5, 0], [1, .38], [.81, 1], [.19, 1], [0, .38]],
    shield: [[.5, 0], [1, .18], [.9, .72], [.5, 1], [.1, .72], [0, .18]],
    star: [[.5, 0], [.62, .35], [1, .35], [.69, .57], [.81, .95], [.5, .72], [.19, .95], [.31, .57], [0, .35], [.38, .35]]
  };
  const KIND_SHAPE = { gov: 'circle', corp: 'circle', found: 'circle', priv: 'circle' };
  // Every mark is a dot; the colour says the kind, and the names on the map say it in words too.
  const KIND_WORD = { gov: 'Public funding', corp: 'Company', found: 'Foundation', priv: 'Hedge fund or investor' };
  function shapePath(ctx, shape, x, y, s) {
    ctx.beginPath();
    const pts = SHAPES[shape];
    if (shape === 'circle' || (!pts && shape !== 'square')) { ctx.arc(x, y, s, 0, Math.PI * 2); return; }
    if (!pts) { ctx.rect(x - s, y - s, 2 * s, 2 * s); return; }
    pts.forEach((q, i) => { const px = x + (q[0] - .5) * 2 * s, py = y + (q[1] - .5) * 2 * s; if (i) ctx.lineTo(px, py); else ctx.moveTo(px, py); });
    ctx.closePath();
  }
  window.atlasShapePath = shapePath;
  // A space a filter keeps: its own pixel glyph (the mark index.html draws, atlasPixelGlyph) in ink on a square tile of the
  // filter's colour, set over the space's own mark (user, 1 Dec 2026: "its still showing dots when filter is on instead of
  // museum icon with background color coded"). The street map's glyph is 20px (r 9); the globe's follows its mark's size.
  // `hollow` keeps the tile in the ground with an edge and glyph in the colour (a past propaganda use).
  function spaceTile(ctx, d, col, hollow) {
    const i = d.inst; if (!i) return;
    const r = STREET ? 9 : (d.markR || 5);
    const c = Math.max(2, Math.round(2.3 * r / 5)), half = 3.5 * c;
    const x0 = Math.round(d.x - half), y0 = Math.round(d.y - half), w = 7 * c;
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    const ground = dark ? '#000' : '#fff';
    ctx.beginPath(); ctx.rect(x0 + 0.5, y0 + 0.5, w - 1, w - 1);
    ctx.fillStyle = hollow ? ground : col; ctx.fill();
    ctx.lineWidth = 1; ctx.strokeStyle = hollow ? col : '#000'; ctx.stroke();
    const shape = i.tier === 'A' ? 'circle' : i.tier === 'B' ? 'square' : 'triangle';
    if (typeof window.atlasPaintPixelMark === 'function') window.atlasPaintPixelMark(ctx, i.name, shape, x0 + w / 2, y0 + w / 2, r, hollow ? col : '#000', null);
    else { shapePath(ctx, 'circle', d.x, d.y, r * 0.6); ctx.fillStyle = hollow ? col : '#000'; ctx.fill(); }
  }
  const RIGHT = n => typeof n[5] === 'string' && n[5].indexOf('right:') === 0;
  // The people who tie a space to the Epstein files; a flagged space with no named person is labelled with its own name,
  // since a tag that says only "Jeffrey Epstein" tells nothing about the pin it sits on.
  const epsteinOf = rec => (rec.ep || []).map(e => e.p).filter(Boolean).concat((rec.fl || []).indexOf('Epstein-linked') >= 0 && !(rec.ep || []).length ? [rec.n] : []);
  const FUNDER = n => n[1] === 'gov' || n[1] === 'corp' || n[1] === 'found' || n[1] === 'priv';
  const rad = Math.PI / 180;
  const kindOn = k => L.kinds[k] !== false;
  const PKINDS = ['today', 'historical'];
  const pkindOn = k => L.pkinds[k] !== false;
  // How many spaces name a funder, and in how many countries (the key is the same across spaces; local bodies such as a city
  // government have a key of their own per space and so reach one).
  const reachCache = new Map();
  function reachOf(key) {
    if (!key || !keyIndex) return { n: 1, countries: 1 };
    let o = reachCache.get(key); if (o) return o;
    const ids = keyIndex.get(key) || [], cs = new Set();
    ids.forEach(id => { const q = recById.get(id); if (q && q.co) cs.add(q.co); });
    o = { n: Math.max(1, ids.length), countries: Math.max(1, cs.size) }; reachCache.set(key, o); return o;
  }
  const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  // The funder under the pointer: where else it appears is drawn until the pointer has been off it a moment.
  // One picked from the list of widest-reaching funders can be pinned, and then stays until it is picked again or Esc is pressed.
  let STREET = false;   // true while the layers are being drawn over the street map
  let REACH = null, reachTimer = 0;
  // The widest-reaching funders switched on in the Layers panel: each stays drawn until its switch is turned off or Reset all.
  const FILTERS = new Set();
  const repaint = () => { if (typeof scheduleRender === 'function') scheduleRender(); svSchedule(); };
  function clearReach() { clearTimeout(reachTimer); reachTimer = 0; if (!REACH) return; REACH = null; if (typeof renderTop === 'function') renderTop(); repaint(); }
  function setReach(m) {
    if (REACH && (REACH.pinned || REACH.tapped || REACH.office)) return;
    if (m && m.key) {
      clearTimeout(reachTimer); reachTimer = 0;
      if (!REACH || REACH.key !== m.key || REACH.space !== m.space) { REACH = { key: m.key, keys: [m.key], kind: m.kind, space: m.space, name: m.name }; repaint(); }
    } else if (!m) {
      if (REACH && !reachTimer) reachTimer = setTimeout(clearReach, 1500);
    } else if (REACH) clearReach();
  }
  let recById = null, keyIndex = null, keyKind = null, web = null, loading = false;

  // ---- The filters narrow the spaces on the map ----
  // A map layer about spaces (the six under "Filters") is also a filter: with one on, the map draws only the spaces it is
  // about, over every grade, since the grade switch alone would hide most of them (a propaganda space is rarely graded
  // clean). A widest-reaching funder switched on narrows that further, to the spaces it funds. With nothing on, the map is
  // as it was.
  // One at a time (user, 7 Nov 2026: "make filters above instead of layers, so if clicked it only shows what clicked"): the
  // six are a row of filters over the map, and picking one shows only what it is about. Picking the one that is on, or
  // All spaces, shows every space again. The boxes in the Layers menu are the same six, so they follow the same rule.
  const SPACE_TEST = {
    funding: i => { const rec = recById && recById.get(i.id); return !!(rec && rec.nodes.some(FUNDER)); },
    epstein: i => { const rec = recById && recById.get(i.id); return !!(rec && epsteinOf(rec).length); },
    // Independent before Propaganda: this order is the chips' order over the map (user, 1 Dec 2026: "put independent first").
    independent: i => selfKinds(i).independent,
    propaganda: i => !!(i.propaganda && i.propaganda.length),
    // Spaces where a work was altered, taken off display or cancelled before opening (a record's `changed_works`).
    changed: i => !!(i.changed_works && i.changed_works.length),
    openbooks: i => isOpenBooks(i),
    artist: i => selfKinds(i).artist,
    self: i => isSelfFunded(i),
    // Spaces with artists' images (user, 13 Nov 2026: "add filter that has places with images by artists"): the spaces the
    // cultural space critique collection names, from assets/critique-gallery-data.js.
    images: i => !!(i && window.CRITIQUE_GALLERY && window.CRITIQUE_GALLERY.spaces[i.id])
  };
  // Filters that may not be on together: a space filter and the grade it rules out (a state-promoting space is not graded clean).
  const CLASH = { propaganda: 'A' };
  const spaceLayersOn = () => Object.keys(SPACE_TEST).filter(k => { const inp = document.querySelector(`#layersPanel input[data-layer="${k}"]`); return !!(inp && inp.checked); });
  const spaceBoxes = () => Object.keys(SPACE_TEST).map(k => document.querySelector(`#layersPanel input[data-layer="${k}"]`)).filter(Boolean);
  // The filter on, or null for every space.
  window.atlasSpaceFilter = () => spaceLayersOn()[0] || null;
  // Make `key` the one filter on (null: none), and redraw.
  function applySpaceFilter(key) {
    // Propaganda and Clean cannot be on together (user, 13 Nov 2026): the newer pick wins, so the grade goes off here.
    if (key && CLASH[key] && GRADE === CLASH[key]) { GRADE = null; syncKey(); }
    spaceBoxes().forEach(inp => setBox(inp, inp.dataset.layer === key));
    refilter();
  }
  // A filter switched on tells the chat, which says what it shows and what can be learnt from it (index.html,
  // atlasExplainFilter; user, 12 Nov 2026: "clicking filters need to pull info into chat").
  const explain = (kind, key) => { if (key) document.dispatchEvent(new CustomEvent('atlas:filter-explain', { detail: { kind, key } })); };
  window.atlasLayerDesc = key => {
    const inp = document.querySelector(`#layersPanel input[data-layer="${key}"]`), label = inp && inp.closest('label');
    const nm = label && label.querySelector('.layer-name'), ds = label && label.querySelector('.layer-desc');
    return { name: nm ? nm.textContent.trim() : key, desc: ds ? ds.textContent.trim() : '' };
  };
  // The colour a space is coded in (user, 13 Nov 2026: "when filter clicked, make violet color a color of filter or actually
  // always color code it"): the colour of the first chip over the map whose filter keeps it, in the chips' order (Epstein
  // connections, Independent, Propaganda, Artist-run), else the colour of its grade (Clean, Flagged, Unverified). Epstein
  // connections reads the funding maps, which load on first use; until then a space is coded by the other filters, and
  // atlas:money tells the lists to code again once they are in. { key, color } for a filter, { grade } for a grade.
  const layerColor = key => { const inp = document.querySelector(`#layersPanel input[data-layer="${key}"]`), l = inp && inp.closest('label'); return l ? l.style.getPropertyValue('--layer-color').trim() : ''; };
  window.atlasLayerColor = layerColor;
  window.atlasSpaceCode = i => {
    if (!i) return null;
    for (const inp of spaceBoxes()) {
      const k = inp.dataset.layer;
      if (!inp.hasAttribute('data-chip') || !SPACE_TEST[k]) continue;
      try { if (SPACE_TEST[k](i)) return { key: k, color: layerColor(k) }; } catch (_) {}
    }
    return { grade: gradeOf(i) };
  };
  window.atlasMoneyReady = () => !!recById;
  window.atlasSetSpaceFilter = function (key) { if (window.atlasSpaceFilter() !== key) { applySpaceFilter(key); explain('space', key); } };
  // The row of filters over the map, built by the phone and desktop layouts into their own strip: one chip per marked
  // filter in its colour from the Layers menu. The pressed chip is the filter on; none is pressed when no filter is on.
  // Returns false until the Layers menu is in the page.
  window.atlasFilterChips = function (host, cls) {
    const list = spaceBoxes(); if (!list.length) return false;
    host.setAttribute('role', 'toolbar'); host.setAttribute('aria-label', 'Show only');
    host.replaceChildren();
    const mk = (key, name, col, title) => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = cls; b.textContent = name; b.title = title;
      if (key) b.dataset.layer = key; else b.dataset.all = '';
      if (col) { b.style.setProperty('--layer-color', col); b.classList.add('has-color'); }
      b.addEventListener('click', () => window.atlasSetSpaceFilter(key && window.atlasSpaceFilter() === key ? null : key));
      host.appendChild(b);
    };
    // Only a box marked data-chip gets a chip, and there is no All spaces chip (the four in index.html; user, 7 Nov 2026:
    // "only keep these 4 on top"): pressing the chip that is on shows every space again, and the row fits beside the box.
    list.filter(inp => inp.hasAttribute('data-chip')).forEach(inp => {
      const label = inp.closest('label'), nm = label && label.querySelector('.layer-name');
      const name = (nm ? nm.textContent : inp.dataset.layer).trim();
      mk(inp.dataset.layer, name, label ? label.style.getPropertyValue('--layer-color') : '', `Show only ${name}; press again to show every museum`);
    });
    // The phone adds its grade chips to the same row (assets/phone-maps.js) and keeps their state itself, so they are left out:
    // painted here they all showed pressed whenever the Images chip was pressed.
    // The influence map's own chips (assets/influence-mode.js) are left to it: marked pressed here, every one of them filled
    // for a frame on each repaint until it put them back, a blink on every reload (user, 14 Dec 2026: "this is blinking
    // when page reload, fix").
    const paint = () => { const on = window.atlasSpaceFilter(); host.querySelectorAll('button:not([data-grade]):not([data-years]):not([data-influence-measure]):not([data-influence-kind]):not([data-influence-clear])').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.layer ? b.dataset.layer === on : !on))); };
    paint(); document.addEventListener('atlas:filter', paint);
    // The row wraps rather than scrolls (user, 7 Nov 2026: "make the filters row not scroll, fit all on screen"), so its
    // height varies with the width. It is published as --<id>-h on the root, and what sits under the row (the page's name
    // on the desktop, the Layers button and the colour key on a phone) is placed from it in assets/atlas.css.
    if (host.id && 'ResizeObserver' in window) {
      const tell = () => document.documentElement.style.setProperty(`--${host.id}-h`, `${host.offsetHeight}px`);
      new ResizeObserver(tell).observe(host); tell();
    }
    return true;
  };
  // How many spaces the filters on leave on the map, said at the end of each row of chips (a review of the page, 5 Dec
  // 2026: "A filter on doesn't say how many spaces it shows"). One number for the row, since a space filter, a grade and
  // the years narrow together. Nothing is said while no chip is pressed.
  function shownCount() {
    const n = typeof filteredList !== 'undefined' && Array.isArray(filteredList) ? filteredList.length : null;
    document.querySelectorAll('[role="toolbar"][aria-label="Show only"]').forEach(host => {
      let out = host.querySelector('.sh-shown-count');
      const on = n != null && !!host.querySelector('button:is([data-layer],[data-grade],[data-years])[aria-pressed="true"]');   // the filters' own chips, not Influence mode's
      if (!out) { if (!on) return; out = document.createElement('span'); out.className = 'sh-shown-count'; out.setAttribute('role', 'status'); }
      if (out !== host.lastElementChild) host.appendChild(out);
      const text = on ? `${n.toLocaleString('en-GB')} ${n === 1 ? 'space' : 'spaces'} shown` : '';
      if (out.textContent !== text) out.textContent = text;
      out.hidden = !on;
    });
  }
  ['atlas:filter', 'atlas:letter-grade', 'atlas:list'].forEach(ev => document.addEventListener(ev, () => setTimeout(shownCount, 60)));
  // The grade as a filter (user, 10 Nov 2026: "color key needs to be a filter as well"): the colour key's three rows are
  // buttons, one on at a time, pressed again to show every grade. It narrows with whatever other filter is on.
  let GRADE = null;
  const gradeOf = i => (i.tier === 'A' || i.tier === 'B') ? i.tier : 'U';
  const keyRows = () => document.querySelectorAll('#mapColourKey .mck-row[data-grade]');
  const syncKey = () => keyRows().forEach(b => b.setAttribute('aria-pressed', String(GRADE === b.dataset.grade)));
  window.atlasGradeFilter = () => GRADE;
  window.atlasSetGradeFilter = function (g) { g = (g === 'A' || g === 'B' || g === 'U') ? g : null; if (g === GRADE) return;
    // Clean and Propaganda cannot be on together: the newer pick wins, so the space filter goes off (see CLASH).
    const on = window.atlasSpaceFilter(); if (g && on && CLASH[on] === g) applySpaceFilter(null);
    GRADE = g; syncKey(); refilter(); explain('grade', g); };
  keyRows().forEach(b => b.addEventListener('click', () => window.atlasSetGradeFilter(GRADE === b.dataset.grade ? null : b.dataset.grade)));
  syncKey();
  // The funding grade, A to F, as a filter (user, 15 Nov 2026, of the list of the five grades: "make these into color coded
  // clickable filters"). 1 to 5 as a record stores it (A, B, C, D, F); one on at a time, and it narrows with whatever other
  // filter is on, as the key's Clean and Flagged do. The buttons are in index.html ("GRADE FILTERS"), which listens for
  // atlas:letter-grade to show which one is on.
  let LETTER = null;
  window.atlasLetterGrade = () => LETTER;
  window.atlasSetLetterGrade = function (n) { n = Number(n); n = (n >= 1 && n <= 5) ? n : null; if (n === LETTER) return;
    LETTER = n; refilter(); document.dispatchEvent(new CustomEvent('atlas:letter-grade', { detail: { grade: n } })); };
  // `forList`: the column's cities and reports are read beside the map, not drawn on it. The Influence map hides every museum
  // pin while no funder is picked, and the lists read that as a filter that kept nothing, so the atlas opened on an empty
  // column. For a list the mode counts only once a funder is picked (atlasModeListKeep, assets/influence-mode.js).
  window.atlasLayerKeep = function (forList) {
    const on = spaceLayersOn();
    let funded = null;
    if (FILTERS.size && keyIndex) { funded = new Set(); FILTERS.forEach(t => t.keys.forEach(k => (keyIndex.get(k) || []).forEach(id => funded.add(id)))); }
    // A mode over the whole page (Influence mode, assets/influence-mode.js) narrows the map as a filter does, under any filter on.
    const modeKeep = forList === true ? window.atlasModeListKeep : window.atlasModeKeep;
    const mode = typeof modeKeep === 'function' ? modeKeep() : null;
    // The years (assets/years.js): only the spaces closed in the last twenty years, or the ones opened by the year shown.
    const years = typeof window.atlasYearsKeep === 'function' ? window.atlasYearsKeep() : null;
    if (!on.length && !funded && !GRADE && !LETTER && !mode && !years) return null;
    // Funding and Epstein read the funding maps; until they are in, those two keep nothing, and the map fills in once they load.
    if (on.some(k => k === 'funding' || k === 'epstein') && !recById) loadMoney();
    return i => (!on.length || on.some(k => SPACE_TEST[k](i))) && (!funded || funded.has(i.id)) && (!GRADE || gradeOf(i) === GRADE) && (!LETTER || Number(i.grade) === LETTER) && (!mode || mode(i)) && (!years || years(i));
  };
  let pinIndex = null;
  function refilter() {
    if (typeof applyFilters === 'function') { try { applyFilters(); } catch (e) { /* the page's own filter state is not ready yet */ } }
    // The street map's pins are built once per city, so a filter changed while a city is open shows or hides them in place.
    // index.html's atlasStreetPinsShow does it there, keeping the open space's pin under any filter.
    const keep = window.atlasLayerKeep();
    const pins = document.querySelectorAll('.custom-inst-pin[data-entity-id]');
    if (typeof window.atlasStreetPinsShow === 'function') window.atlasStreetPinsShow();
    else if (pins.length && typeof ALL_INSTITUTIONS !== 'undefined') {
      if (!pinIndex) { pinIndex = new Map(); ALL_INSTITUTIONS.forEach(i => pinIndex.set(i.id || i.name, i)); }
      pins.forEach(el => { const i = pinIndex.get(el.dataset.entityId); el.style.display = !keep || !i || keep(i) ? '' : 'none'; });
    }
    if (typeof window.atlasLayersFiltered === 'function') window.atlasLayersFiltered();
    repaint();
    // The filter rows over the map repaint from this, whichever way the filter was changed.
    document.dispatchEvent(new CustomEvent('atlas:filter'));
  }
  window.atlasRefilter = refilter;
  // Label type is regular on the light theme and light on the dark one.
  const LW = () => document.documentElement.getAttribute('data-theme') !== 'dark' ? 400 : 300;
  // Headquarters of the funders and offices of the people the funding map names (assets/hq.json, built by tools/build_hq.py).
  const KIND = { gov: COL.gov, corp: COL.corp, found: COL.found, priv: COL.priv };
  let HQ = null, hqLoading = false;
  // The mark drawn for each office last frame (x, y on the canvas) so a click, a hover and the keyboard buttons can find it;
  // the one picked in the detail panel (assets/hq-detail.js) and the one under the pointer or keyboard focus.
  let HQ_HITS = [], HQ_LABELS = [], HQ_SEL = null, HQ_HOV = null;
  // Every other mark the layers draw (the dots at the ends of tie lines, funder rings, right-wing and Epstein marks, flag,
  // independent and artist-run marks,) can be found by the pointer too. LM holds the ones drawn last frame, LM_HOV the one under
  // the pointer. A mark that sits on a space's own dot (flag) is "pass": its hover goes to the space, and a click asks
  // the chat.
  let LM = [], LM_HOV = null;
  // Ask the chat: show its tab (on a desktop the Details tab may be in front) and put the question to it.
  function askChat(q) {
    // atlasAskQuestion sends it as a question and brings the chat forward; atlasAskCurator would turn any question that names a space
    // into "Tell me about" that space.
    if (typeof window.atlasAskQuestion === 'function') { window.atlasAskQuestion(q); return; }
    if (typeof window.setWorkspaceTab === 'function') { try { window.setWorkspaceTab('chat'); } catch (e) {} }
    if (typeof window.atlasAskCurator === 'function') window.atlasAskCurator(q);
  }
  window.atlasAskInChat = askChat;
  // The name blocks drawn last frame, so a click on a name can ask the chat about it.
  function loadHq() {
    if (HQ || hqLoading) return;
    hqLoading = true;
    fetch('assets/hq.json').then(r => r.json()).then(d => {
      const orgs = Object.entries(d.org).map(([key, o]) => Object.assign({ key, kind: 'org' }, o));
      const people = Object.entries(d.people).map(([name, o]) => Object.assign({ key: 'person:' + name, kind: 'person' }, o));
      // Pins are city-level, so entries in one city fan out around it instead of stacking.
      const byCity = new Map();
      // Grouped by place, not by the city's spelling: "Düsseldorf" and "Dusseldorf" are one spot and must not sit on each other.
      orgs.concat(people).forEach(e => { const k = e.lat.toFixed(2) + ',' + e.lon.toFixed(2); if (!byCity.has(k)) byCity.set(k, []); byCity.get(k).push(e); });
      byCity.forEach(list => list.forEach((e, i) => { const a = i * 2.39996, rr = i === 0 ? 0 : 8 + 5 * Math.sqrt(i); e.dx = Math.cos(a) * rr; e.dy = Math.sin(a) * rr; }));
      HQ = { orgs, people, byKey: new Map(orgs.map(o => [o.key, o])), byName: new Map(people.map(p => [p.n, p])) };
      // `also`: the funding keys that name this office today when its own key is an older spelling (tools/hq_aliases.json).
      orgs.forEach(o => (o.also || []).forEach(k => { if (!HQ.byKey.has(k)) HQ.byKey.set(k, o); }));
      hqLoading = false; updateCounts();
      repaint();
    }).catch(() => { hqLoading = false; });
  }

  // COMPANY LOGOS (user, 16 Nov 2026: "add logos in color code next to companies title on money map"). One sheet of
  // one-colour masks, built by tools/build_funder_logos.py from each company's logo on Wikidata (assets/funder-logos.png,
  // and assets/funder-logos.json: office key -> [x, y, w, h] in the sheet). On the map a mask is filled with the colour
  // its name is set in, so a logo is the company's colour code, not its own brand colours. A company with no logo on
  // record, or before the sheet has loaded, is its name alone, as before.
  let LOGOS = null, logosLoading = false;
  const LOGO_H = 14, LOGO_GAP = 5, logoTint = new Map();
  function loadLogos() {
    if (LOGOS || logosLoading) return;
    logosLoading = true;
    fetch('assets/funder-logos.json').then(r => r.json()).then(idx => {
      const img = new Image();
      img.onload = () => { LOGOS = { idx, img }; repaint(); };
      img.onerror = () => { logosLoading = false; };
      img.src = 'assets/funder-logos.png?v=3';
    }).catch(() => { logosLoading = false; });
  }
  // The logo of a funder node: only a company's, by its office key (a funder's spelling key leads to its office).
  function logoOf(n) {
    if (!LOGOS || (n[1] !== 'corp' && n[1] !== 'priv') || !n[5] || !HQ) return null;
    const o = HQ.byKey.get(n[5]), rc = o && (LOGOS.idx[o.key] || LOGOS.idx[n[5]]);
    if (!rc) return null;
    const k = LOGO_H / 48;
    return { rc, w: rc[2] * k, h: rc[3] * k };
  }
  // The mask filled with one colour, made once per logo and colour.
  function tintedLogo(rc, col) {
    const id = rc.join(',') + col;
    let c = logoTint.get(id);
    if (!c) {
      c = document.createElement('canvas'); c.width = rc[2]; c.height = rc[3];
      const x = c.getContext('2d');
      x.drawImage(LOGOS.img, rc[0], rc[1], rc[2], rc[3], 0, 0, rc[2], rc[3]);
      x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, rc[2], rc[3]);
      logoTint.set(id, c);
    }
    return c;
  }

  const moneyWaits = [];
  function loadMoney(cb) {
    if (recById) return cb && cb();
    if (cb) moneyWaits.push(cb);
    if (loading) return;
    loading = true;
    fetch('assets/money-maps.json').then(r => r.json()).then(D => {
      recById = new Map(); keyIndex = new Map(); keyKind = new Map();
      D.forEach(rec => {
        // 0, 0 is the data's "no coordinates". Draw such a space at its city (or not at all), not in the ocean at 0°, 0°.
        if (rec.lat === 0 && rec.lon === 0) {
          const pin = typeof window.atlasPinOf === 'function' ? window.atlasPinOf(rec) : null;
          if (pin) { rec.lat = pin.lat; rec.lon = pin.lon; } else { delete rec.lat; delete rec.lon; }
        }
        recById.set(rec.id, rec);
        rec.nodes.forEach(n => {
          if (!FUNDER(n) || !n[5]) return;
          if (!keyIndex.has(n[5])) { keyIndex.set(n[5], []); keyKind.set(n[5], n[1]); }
          if (!keyIndex.get(n[5]).includes(rec.id)) keyIndex.get(n[5]).push(rec.id);
        });
      });
      // The web: one chain per funder named on two or more spaces, west to east, so every space is joined to its neighbour.
      web = [];
      keyIndex.forEach((ids, key) => {
        const recs = ids.map(id => recById.get(id)).filter(o => o && typeof o.lat === 'number').sort((a, b) => a.lon - b.lon);
        for (let i = 1; i < recs.length; i++) web.push([recs[i - 1], recs[i], keyKind.get(key), key]);
      });
      loading = false;
      updateCounts();
      document.dispatchEvent(new CustomEvent('atlas:money'));
      moneyWaits.splice(0).forEach(f => f());
      if (window.atlasLayerKeep()) refilter(); else repaint();
    }).catch(() => { loading = false; });
  }

  function vec(lat, lon) { const p = lat * rad, l = lon * rad; return [Math.cos(p) * Math.sin(l), Math.sin(p), Math.cos(p) * Math.cos(l)]; }
  // The lines drawn last frame, each with the funder it stands for (tag: key, kind, the two spaces it joins), so the pointer
  // can find a line: LINES holds runs of points on the canvas, LINE_HOV the funder whose line is under the pointer.
  let LINES = [], LINE_HOV = null;
  function arc(project, a, b, r, cx, cy, ctx, tag) {
    const va = vec(a.lat, a.lon), vb = vec(b.lat, b.lon);
    const dot = Math.max(-1, Math.min(1, va[0] * vb[0] + va[1] * vb[1] + va[2] * vb[2])), om = Math.acos(dot);
    if (om < 1e-5) return false;
    const so = Math.sin(om), N = Math.max(8, Math.ceil(om * 36));
    ctx.beginPath(); let pen = false, drawn = false, run = null;
    for (let i = 0; i <= N; i++) {
      const t = i / N, k1 = Math.sin((1 - t) * om) / so, k2 = Math.sin(t * om) / so;
      const x = k1 * va[0] + k2 * vb[0], y = k1 * va[1] + k2 * vb[1], z = k1 * va[2] + k2 * vb[2];
      const lat = Math.atan2(y, Math.hypot(x, z)) / rad, lon = Math.atan2(x, z) / rad;
      const pt = project(lon, lat, r * (1 + 0.12 * Math.sin(Math.PI * t) * Math.min(1, om)), cx, cy);
      if (!pt.front) { pen = false; run = null; continue; }
      if (pen) { ctx.lineTo(pt.x, pt.y); drawn = true; } else { ctx.moveTo(pt.x, pt.y); pen = true; }
      if (tag) { if (!run) { run = { tag, pts: [] }; LINES.push(run); } run.pts.push(pt.x, pt.y); }
    }
    if (drawn) ctx.stroke();
    return drawn;
  }
  // The funder a key stands for: its name (the office's, else the longest spelling the records use), kind, every key the
  // map groups with it, the office if it has one, and its entry in the widest-reaching list if it is there.
  function funderOf(key) {
    if (!key || !keyIndex) return null;
    const t = TOP && TOP.find(x => x.keys.includes(key));
    const office = HQ && HQ.byKey.get(key);
    let name = office ? office.n : (t && t.name);
    if (!name) {
      const names = new Map();
      (keyIndex.get(key) || []).forEach(id => { const q = recById.get(id); if (q) q.nodes.forEach(n => { if (n[5] === key) names.set(n[0], (names.get(n[0]) || 0) + 1); }); });
      name = [...names.entries()].sort((a, b) => b[1] - a[1] || b[0].length - a[0].length).map(e => e[0])[0] || key;
    }
    const keys = t ? t.keys : [key];
    return { key, keys, kind: keyKind.get(key), name, office: office || null, top: t || null, space: t ? hubOf(t) : recById.get((keyIndex.get(key) || [])[0]) };
  }
  // The spaces a funder is named on, and how many countries they sit in.
  function reachOfKeys(keys) {
    const ids = new Set(), cs = new Set();
    keys.forEach(k => (keyIndex.get(k) || []).forEach(id => { ids.add(id); const q = recById.get(id); if (q && q.co) cs.add(q.co); }));
    return { n: ids.size, countries: cs.size };
  }
  // The line under the point, if any: the nearest run within a few pixels (more for a finger), unless a name block sits there.
  function lineAt(mx, my, dots) {
    if (!LINES.length) return null;
    const touch = window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen', reach = touch ? 10 : 5;
    const inBox = b => mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h;
    if (labelBoxesOnScreen(dots || []).some(inBox)) return null;
    // A space's own dot under the point takes the pointer; the line gives way.
    if ((dots || []).some(d => Math.hypot((d.renderX ?? d.x) - mx, (d.renderY ?? d.y) - my) <= (touch ? 16 : 9))) return null;
    let best = null, bd = reach;
    for (let i = 0; i < LINES.length; i++) {
      const p = LINES[i].pts;
      for (let k = 2; k < p.length; k += 2) {
        const ax = p[k - 2], ay = p[k - 1], bx = p[k], by = p[k + 1];
        if (Math.min(ax, bx) > mx + bd || Math.max(ax, bx) < mx - bd || Math.min(ay, by) > my + bd || Math.max(ay, by) < my - bd) continue;
        const dx = bx - ax, dy = by - ay, l2 = dx * dx + dy * dy;
        const t = l2 ? Math.max(0, Math.min(1, ((mx - ax) * dx + (my - ay) * dy) / l2)) : 0;
        const d = Math.hypot(mx - (ax + t * dx), my - (ay + t * dy));
        if (d < bd) { bd = d; best = LINES[i].tag; }
      }
    }
    return best;
  }

  const fvOn = () => !!(window.atlasFundingViews && window.atlasFundingViews.any(L));
  const sameInst = (a, b) => !!a && !!b && (a.id ? a.id === b.id : a.name === b.name);

  // Under the dots: the funding ties.
  const streetUp = () => !STREET && typeof window.getIsCityStreetViewActive === 'function' && window.getIsCityStreetViewActive();
  // The funder names round the space in focus (the money map's lists). On the street map they also show whenever the Influence
  // map is on (user, 7 Dec 2026: "make the Influence map button turn on the funder names"): the mode draws its funders on the
  // globe only (index.html skips it under the street map), so a space opened from its record's Influence map button and seen
  // close in had a bare pin. On the globe the mode's own names stand, and this stays the money map's alone.
  const influenceUp = () => !!(window.isInfluenceModeActive && window.isInfluenceModeActive());
  const moneyNames = () => L.money || (STREET && influenceUp());
  window.atlasLayersDraw = function (ctx, project, r, cx, cy, list, sel, hov, baseRadius) {
    if (streetUp()) return;   // the street map is in front: its own frame draws the layers
    LM = []; LINES = [];
    // Money mode needs the map as it is now, land and country names only, before any space, label or layer is on it.
    snapMap(ctx, L.money && !!moneyRec(sel));
    // The funding views (assets/funding-views.js): bundles, flows, territories, flagged money and funders above the globe.
    if (window.atlasFundingViews) window.atlasFundingViews.under(ctx, project, r, cx, cy, sel, hov, baseRadius);
    // The money map is a map mode, not a web: its funders are set on the map as names, and no tie is drawn, with a space in
    // focus or without one (user, 16 Nov 2026: "i dont think lines are needed"; then, of the whole web drawn over the globe
    // once the space was let go: "this view still shows lines").
    if (L.money) return;
    if (!L.ties) { drawReach(ctx, project, r, cx, cy); return; }
    if (!recById) { loadMoney(); return; }
    const focus = hov || sel, rec = focus && recById.get(focus.id);
    ctx.save();
    ctx.lineCap = 'round';
    // The whole web, faint when a space is in focus.
    ctx.lineWidth = 0.8;
    // The whole web is a world-view picture: with a space in focus, or zoomed in, only that space's own ties are drawn.
    // With the bundled lines on, the bundles stand for the web.
    const showWeb = !rec && !HQ_HOV && r < baseRadius * 8 && !L.bundle;
    const inYears = window.atlasFundingViews ? window.atlasFundingViews.recInWindow : () => true;
    ctx.globalAlpha = 0.35;
    const W = ctx.canvas.clientWidth || 1e9, H = ctx.canvas.clientHeight || 1e9;
    // The funder under the pointer, or pinned: its whole chain is drawn bright, on top of the rest of the web.
    const hotKeys = REACH ? new Set(REACH.keys || [REACH.key]) : null, hot = [];
    if (showWeb) web.forEach(([a, b, kind, key]) => {
      if (!kindOn(kind) || !inYears(a) || !inYears(b)) return;
      const pa = project(a.lon, a.lat, r, cx, cy), pb = project(b.lon, b.lat, r, cx, cy);
      if (!pa.front && !pb.front) return;
      if ((pa.x < -W || pa.x > 2 * W) && (pb.x < -W || pb.x > 2 * W)) return;
      if ((pa.y < -H || pa.y > 2 * H) && (pb.y < -H || pb.y > 2 * H)) return;
      if (hotKeys && hotKeys.has(key)) { hot.push([a, b, kind, key]); return; }
      ctx.strokeStyle = COL[kind];
      arc(project, a, b, r, cx, cy, ctx, { key, kind, a, b });
    });
    if (hot.length) {
      ctx.globalAlpha = 0.95; ctx.lineWidth = 2;
      hot.forEach(([a, b, kind, key]) => { ctx.strokeStyle = lineCol(COL[kind]); arc(project, a, b, r, cx, cy, ctx, { key, kind, a, b }); });
      ctx.globalAlpha = 0.35; ctx.lineWidth = 0.8;
    }
    // The funder under the pointer or pinned: a line from its office (or, with no office, the hovered line's west end) to every other space that names it.
    ctx.restore(); drawReach(ctx, project, r, cx, cy); ctx.save(); ctx.lineCap = 'round';
    // The focused space's own ties, bright, with a dot at each far end.
    if (rec && typeof rec.lat === 'number') {
      ctx.lineWidth = 0.8; ctx.globalAlpha = 0.8;
      const seen = new Set([rec.id]), ends = [];
      rec.nodes.forEach(n => {
        if (!FUNDER(n) || !n[5] || !kindOn(n[1])) return;
        (keyIndex.get(n[5]) || []).forEach(id => {
          if (seen.has(id) || seen.size > 400) return; seen.add(id);
          const o = recById.get(id); if (!o || typeof o.lat !== 'number') return;
          ctx.strokeStyle = lineCol(COL[n[1]]);
          arc(project, rec, o, r, cx, cy, ctx, { key: n[5], kind: n[1], a: rec, b: o }); ends.push([o, lineCol(COL[n[1]]), COL[n[1]]]);
        });
      });
      ctx.globalAlpha = 1;
      ends.forEach(([o, col, raw]) => {
        const pt = project(o.lon, o.lat, r, cx, cy); if (!pt.front) return;
        const hot = LM_HOV && LM_HOV.rec === o;
        ctx.beginPath(); ctx.arc(pt.x, pt.y, hot ? 6 : 3.5, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill();
        if (hot) { ctx.lineWidth = 0.8; ctx.strokeStyle = '#000'; ctx.stroke(); }
        LM.push({ x: pt.x, y: pt.y, r: 9, rec: o, col: raw, label: o.n, sub: `Shares a funder with ${rec.n}`, ask: `Who funds ${o.n}?` });
      });
    }
    ctx.restore();
  };

  // The funder under the pointer: a line from its space to every other space that names it, an end dot on each.
  function drawReach(ctx, project, r, cx, cy) {
    if (!recById) return;
    FILTERS.forEach(t => { if (!(REACH && REACH.top === t)) drawOneReach(ctx, project, r, cx, cy, { key: t.keys[0], keys: t.keys, kind: t.kind, space: hubOf(t), name: t.name, top: t }); });
    if (REACH && !(STREET && REACH.office)) drawOneReach(ctx, project, r, cx, cy, REACH);
  }
  function drawOneReach(ctx, project, r, cx, cy, R) {
    if (!kindOn(R.kind)) return;
    const home = R.space, ends = [], lc = lineCol(COL[R.kind]), dark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (!home || typeof home.lat !== 'number') return;
    ctx.save(); ctx.lineCap = 'round'; ctx.lineWidth = 0.8; ctx.globalAlpha = 0.9; ctx.strokeStyle = lc;
    const ids = new Set(); (R.keys || [R.key]).forEach(k => (keyIndex.get(k) || []).forEach(id => ids.add(id)));
    ids.forEach(id => {
      const o = recById.get(id); if (!o || o === home || typeof o.lat !== 'number') return;
      arc(project, home, o, r, cx, cy, ctx, { key: R.key, kind: R.kind, a: home, b: o }); ends.push(o);
    });
    ctx.globalAlpha = 1;
    ends.forEach(o => {
      const pt = project(o.lon, o.lat, r, cx, cy); if (!pt.front) return;
      const hot = LM_HOV && LM_HOV.rec === o;
      ctx.beginPath(); ctx.arc(pt.x, pt.y, hot ? 6.5 : 4.5, 0, Math.PI * 2); ctx.fillStyle = lc; ctx.fill();
      ctx.lineWidth = 0.8; ctx.strokeStyle = dark ? '#000' : '#fff'; ctx.stroke();
      LM.push({ x: pt.x, y: pt.y, r: 9, rec: o, col: COL[R.kind], key: R.key, kind: R.kind, space: home, name: R.name, label: o.n, sub: `Funded by ${R.name}`, ask: `Who funds ${o.n}?` });
    });
    ctx.restore();
  }

  // A funder's or company's name on the map: plain text in the deeper step of its kind's colour, with a halo of ground round
  // the letters as a printed map sets a name over a coastline, as the money mode sets its names. No filled block behind it
  // (user, 16 Nov 2026: "no need of background for companies title").
  function haloName(ctx, text, x, y, col) {
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    ctx.save(); ctx.lineJoin = 'round'; ctx.lineWidth = 4; ctx.strokeStyle = dark ? '#151412' : '#ffffff';
    ctx.strokeText(text, x, y); ctx.fillStyle = lineCol(col); ctx.fillText(text, x, y); ctx.restore();
  }
  // A box collides with any of the label boxes already on screen (city pills, museum pills, our own labels).
  function collides(box, boxes) {
    return boxes.some(o => !(box.x + box.w < o.x || box.x > o.x + o.w || box.y + box.h < o.y || box.y > o.y + o.h));
  }
  function labelBoxesOnScreen(dots) {
    const out = [];
    if (!STREET && typeof cityBadgeHitboxes !== 'undefined' && Array.isArray(cityBadgeHitboxes)) cityBadgeHitboxes.forEach(b => out.push({ x: b.x, y: b.y, w: b.w, h: b.h }));
    dots.forEach(d => { if (d.labelBox) out.push(d.labelBox); });
    return out;
  }

  // Over the dots and labels: flag marks and the money network.
  // A square on each space the funding map names for this highlight, and its names on blocks when in focus or close.
  function drawHighlight(ctx, project, r, baseRadius, cx, cy, sel, hov, boxes, col, namesOf, dx, shape, what, askOf, glows) {
    const close = r >= baseRadius * 22;
    const marks = [];
    recById.forEach(rec => {
      const names = namesOf(rec); if (!names.length || typeof rec.lat !== 'number') return;
      const pt = project(rec.lon, rec.lat, r, cx, cy); if (!pt.front) return;
      const focus = (sel && sel.id === rec.id) || (hov && hov.id === rec.id);
      const mk = { x: pt.x + dx, y: pt.y, r: 9, rec, col, label: names.slice(0, 3).join(', '), sub: `${what}: ${rec.n}`, ask: askOf(rec) };
      marks.push([pt, names, focus, mk]); LM.push(mk);
    });
    ctx.lineWidth = 0.8;
    if (glows && marks.length) { marks.forEach(([pt]) => flagHalo(ctx, pt.x + dx, pt.y, col, 20, 0.5)); propPulse(); }
    marks.forEach(([pt]) => { shapePath(ctx, shape, pt.x + dx, pt.y, 6.5); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = '#000'; ctx.stroke(); });
    ctx.textAlign = 'left';
    marks.forEach(([pt, names, focus, mk]) => {
      if (!(focus || close)) return;
      let y = pt.y - 10 - (names.length - 1) * 11;
      names.slice(0, 4).forEach(name => {
        const text = name, tw = ctx.measureText(text).width, w = tw + 8, h = 22;
        const box = { x: pt.x + 10 + dx, y: y - h / 2, w, h };
        if (!collides(box, boxes)) { boxes.push(box); (mk.lboxes = mk.lboxes || []).push(box); haloName(ctx, text, box.x + 4, y + 0.5, col); }
        y += 22;
      });
    });
  }


  // Headquarters and offices: a diamond for each funder's head office, a circle for each person's office; the focused
  // space is joined to the head offices of its funders, and to the people the Epstein files tie to it.
  // Marks nearer than a diamond's width are nudged apart, so every one has a spot of its own under the pointer: before, a
  // mark with a neighbour a few pixels away could not be hovered, because the neighbour was always the nearer. Nothing moves
  // more than MAX_SHIFT pixels from its place, and marks that already have room stay put. The relaxation is costly, so it is
  // worked out once the view has settled and the offsets are reused while it pans or turns; it is not redone during a zoom.
  const MIN_GAP = 12, MAX_SHIFT = 70, PASSES = 40, CLUSTER_AT = 10;
  let spreadCache = null, spreadAt = 0;
  function relax(pts) {
    const n = pts.length, ox = pts.map(p => p[1]), oy = pts.map(p => p[2]), x = ox.slice(), y = oy.slice();
    for (let it = 0; it < PASSES; it++) {
      const grid = new Map();
      for (let i = 0; i < n; i++) { const k = Math.floor(x[i] / MIN_GAP) + ',' + Math.floor(y[i] / MIN_GAP); const c = grid.get(k); if (c) c.push(i); else grid.set(k, [i]); }
      let moved = false;
      for (let i = 0; i < n; i++) {
        const gx = Math.floor(x[i] / MIN_GAP), gy = Math.floor(y[i] / MIN_GAP);
        for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) {
          const cell = grid.get((gx + a) + ',' + (gy + b)); if (!cell) continue;
          for (const j of cell) {
            if (j <= i) continue;
            let dx = x[j] - x[i], dy = y[j] - y[i], d = Math.hypot(dx, dy);
            if (d >= MIN_GAP) continue;
            if (d < 0.01) { const t = i * 2.39996 + j; dx = Math.cos(t); dy = Math.sin(t); d = 1; }
            const push = (MIN_GAP - d) / 2, ux = dx / d, uy = dy / d;
            x[i] -= ux * push; y[i] -= uy * push; x[j] += ux * push; y[j] += uy * push;
            moved = true;
          }
        }
      }
      if (!moved) break;
    }
    const off = new Map();
    for (let i = 0; i < n; i++) {
      let dx = x[i] - ox[i], dy = y[i] - oy[i]; const d = Math.hypot(dx, dy);
      if (d > MAX_SHIFT) { dx *= MAX_SHIFT / d; dy *= MAX_SHIFT / d; }
      off.set(pts[i][0], [dx, dy]);
    }
    return off;
  }
  function spreadMarks(pts, r, baseRadius) {
    // With the whole globe in view there is no room to spread into; the crowd is picked from the list a click opens.
    if (pts.length < 2 || r < baseRadius * 1.5) return;
    const v = typeof window.getView === 'function' ? window.getView() : null;
    const settled = !v || Math.abs(v.r - v.target) < 0.5;
    const fresh = spreadCache && Math.abs(r - spreadCache.r) / spreadCache.r < 0.02 && spreadCache.hq === L.hq && spreadCache.people === L.people;
    const now = performance.now();
    if (settled && (!fresh || (now - spreadAt > 400 && pts.some(p => !spreadCache.off.has(p[0]))))) {
      spreadCache = { r, hq: L.hq, people: L.people, off: relax(pts) };
      spreadAt = now;
    } else if (!fresh) return;
    pts.forEach(p => { const o = spreadCache.off.get(p[0]); if (o) { p[1] += o[0]; p[2] += o[1]; } });
  }

  // How many spaces name an office's funder: the bigger the diamond, the wider its reach.
  const orgReach = e => { if (e._reach === undefined) e._reach = keysOf(e).reduce((a, k) => a + (keyIndex.get(k) || []).length, 0); return e._reach; };
  // A business's office mark is never drawn on a space's own icon (user, 7 Dec 2026, of the grey dots over Ian Potter in
  // Melbourne: "dont put dots for bisiness on topp of museum icons"): a mark nearer an icon than SPACE_CLEAR pixels is moved
  // straight out from it to that distance. Two passes, so a mark pushed off one icon onto the next is moved again.
  const SPACE_CLEAR = 16;
  function clearOfSpaces(pts, dots) {
    if (!pts.length || !dots || !dots.length) return;
    const grid = new Map(), key = (gx, gy) => gx + ',' + gy;
    dots.forEach(d => { const x = d.renderX ?? d.x, y = d.renderY ?? d.y, k = key(Math.floor(x / SPACE_CLEAR), Math.floor(y / SPACE_CLEAR));
      const c = grid.get(k); if (c) c.push([x, y]); else grid.set(k, [[x, y]]); });
    for (let pass = 0; pass < 2; pass++) pts.forEach(p => {
      const gx = Math.floor(p[1] / SPACE_CLEAR), gy = Math.floor(p[2] / SPACE_CLEAR);
      for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) (grid.get(key(gx + a, gy + b)) || []).forEach(([x, y]) => {
        let dx = p[1] - x, dy = p[2] - y, d = Math.hypot(dx, dy);
        if (d >= SPACE_CLEAR) return;
        if (d < 0.01) { dx = 0; dy = -1; d = 1; }
        p[1] = x + dx / d * SPACE_CLEAR; p[2] = y + dy / d * SPACE_CLEAR;
      });
    });
  }
  function drawHq(ctx, project, r, baseRadius, cx, cy, sel, hov, boxes, dots) {
    if (!HQ) return;
    const focus = hov || sel, rec = focus && recById && recById.get(focus.id);
    const linkedOrgs = new Set(), linkedPeople = new Set();
    if (rec) {
      rec.nodes.forEach(n => { if (n[5] && HQ.byKey.has(n[5])) linkedOrgs.add(n[5]); });
      (rec.ep || []).forEach(e => { if (e.p && HQ.byName.has(e.p)) linkedPeople.add(e.p); });
    }
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    let pts = [];
    const place = (e, show) => {
      if (!show || (e.kind === 'org' && !kindOn(e.k))) return;
      const pt = project(e.lon, e.lat, r, cx, cy); if (!pt.front) return;
      pts.push([e, pt.x + e.dx, pt.y + e.dy]);
    };
    const picked = e => e === HQ_SEL || e === HQ_HOV;
    if (L.hq) HQ.orgs.forEach(e => place(e, true));
    if (L.people) HQ.people.forEach(e => place(e, true));
    // Offices are pinned to their city, and a city holds up to 45 of them. Spread across the map they settle into a lattice that
    // spills over the sea and the next country, so until the view is close enough to give each its own room a city with several
    // offices is one numbered mark at the city's true place. The ones in play (the focused space's funders, the picked office)
    // stay out of it and are drawn singly.
    const clusters = [];
    if (r < baseRadius * CLUSTER_AT) {
      const groups = new Map();
      pts.forEach(p => {
        const e = p[0]; if (e.kind !== 'org' || picked(e) || (rec && linkedOrgs.has(e.key))) return;
        const k = e.lat.toFixed(1) + ',' + e.lon.toFixed(1); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(p);
      });
      const drop = new Set();
      groups.forEach(list => { if (list.length < 2) return; list.forEach(p => drop.add(p)); clusters.push(list.map(p => p[0])); });
      if (drop.size) pts = pts.filter(p => !drop.has(p));
    }
    spreadMarks(pts, r, baseRadius);
    clearOfSpaces(pts, dots);
    // joins from the focused space
    if (rec && typeof rec.lat === 'number') {
      ctx.lineWidth = 0.8; ctx.globalAlpha = 0.85;
      if (L.hq) linkedOrgs.forEach(k => { const o = HQ.byKey.get(k); ctx.strokeStyle = lineCol(KIND[o.k]); arc(project, rec, o, r, cx, cy, ctx); });
      if (L.people) linkedPeople.forEach(n => { const o = HQ.byName.get(n); ctx.strokeStyle = lineCol(COL.person); arc(project, rec, o, r, cx, cy, ctx); });
      ctx.globalAlpha = 1;
    }
    // The picked office's own joins, and the one under the pointer or keyboard focus: an arc to each space it is named on.
    if (recById) [HQ_SEL, HQ_HOV].filter((o, i, a) => o && a.indexOf(o) === i).forEach(o => {
      if (!pts.some(p => p[0] === o)) return;
      ctx.lineWidth = o === HQ_HOV ? 0.8 : 0.8; ctx.globalAlpha = o === HQ_HOV ? 0.9 : 0.8;
      ctx.strokeStyle = lineCol(o.kind === 'org' ? KIND[o.k] : COL.person);
      hq.spaces(o).slice(0, 80).forEach(sp => { if (typeof sp.rec.lat === 'number') arc(project, o, sp.rec, r, cx, cy, ctx); });
      ctx.globalAlpha = 1;
    });
    // marks
    ctx.lineWidth = 0.8;
    pts.forEach(([e, x, y]) => {
      const on = (e.kind === 'org' ? linkedOrgs.has(e.key) : linkedPeople.has(e.n)) || picked(e);
      const s = on ? 7 : (rec ? 3.5 : (e.kind === 'org' && recById ? 4 + Math.min(2.5, Math.sqrt(orgReach(e)) * 0.7) : 5));
      HQ_HITS.push({ e, x, y });
      ctx.globalAlpha = rec && !on ? 0.35 : 1;
      ctx.fillStyle = e.kind === 'org' ? KIND[e.k] : COL.person; ctx.strokeStyle = '#000';
      ctx.beginPath();
      ctx.arc(x, y, s - 0.5, 0, Math.PI * 2);
      ctx.fill(); ctx.stroke();
      if (e === HQ_SEL) {
        // A ring in two colours, so one of them always shows against the ground.
        ctx.globalAlpha = 1; ctx.beginPath(); ctx.arc(x, y, s + 5, 0, Math.PI * 2);
        ctx.lineWidth = 3; ctx.strokeStyle = dark ? '#000' : '#fff'; ctx.stroke();
        ctx.lineWidth = 0.8; ctx.strokeStyle = dark ? '#fff' : '#000'; ctx.stroke(); ctx.lineWidth = 0.8;
      }
    });
    ctx.globalAlpha = 1;
    // City labels are already on the canvas: a diamond that would sit on another city's label shrinks to a small one without its
    // number (the tooltip still gives the count), so the labels stay readable where cities are close.
    const labelBoxes = !STREET && typeof cityBadgeHitboxes !== 'undefined' && Array.isArray(cityBadgeHitboxes) ? cityBadgeHitboxes : [];
    clusters.forEach(list => {
      // The metro area (0.1 degree, about 11 km) is one place: the mark sits at the mean of its pins and takes the commonest city name.
      const n = list.length, mlat = list.reduce((a, e) => a + e.lat, 0) / n, mlon = list.reduce((a, e) => a + e.lon, 0) / n;
      const cn = {}; list.forEach(e => { cn[e.c] = (cn[e.c] || 0) + 1; });
      const e0 = list.find(e => e.c === Object.keys(cn).sort((a, b) => cn[b] - cn[a])[0]), pt = project(mlon, mlat, r, cx, cy); if (!pt.front) return;
      const full = 7 + Math.min(7, Math.sqrt(n) * 1.5), counts = {};
      // A city's label sits right above its pin, so the diamond hangs from the pin (its top tip on it) instead of being centred on it.
      const hits = sz => labelBoxes.some(b => px0 + sz > b.x && px0 - sz < b.x + b.w && pt.y + sz * 2 - 2 > b.y && pt.y - 2 < b.y + b.h);
      const px0 = pt.x, small = !STREET && hits(full), s = small ? 4 : full;
      const px = pt.x, py = pt.y + (STREET ? 0 : s - 2);
      list.forEach(e => { counts[e.k] = (counts[e.k] || 0) + 1; });
      const k = Object.keys(counts).sort((a, b) => counts[b] - counts[a])[0], col = KIND[k] || COL.corp;
      ctx.globalAlpha = rec ? 0.55 : 1; ctx.lineWidth = 0.8; ctx.fillStyle = col; ctx.strokeStyle = '#000';
      ctx.beginPath(); ctx.arc(px, py, s, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.globalAlpha = 1;
      // No number in the circle (user, 16 Nov 2026: "what is this mess of numbers, simplify"); a click still names the offices.
      const names = list.slice(0, 3).map(e => e.n).join(', ') + (n > 3 ? ` and ${n - 3} more` : '');
      LM.push({ x: px, y: py, r: s + 3, col, label: `${e0.c}, ${e0.co}`, sub: `${n} funder offices`, sub2: names, ask: `Which funders are headquartered in ${e0.c}?`,
        go() { if (typeof window.flyTo === 'function') window.flyTo(mlon, mlat, baseRadius * (CLUSTER_AT + 1.5)); } });
    });
    ctx.font = '400 15px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
    // Names: on blocks for the focused space's own funders and people. With nothing in focus, only a very close view names them,
    // as plain text on a halo, so the map is not covered in blocks.
    // With the money map on, the offices are its companies and funders, so each dot carries its name at any zoom
    // (user, 16 Nov 2026: "money map doesn't show ... companys names"), widest-reaching first, so where two names would
    // collide the bigger funder keeps its name; the one left out still names itself under a click.
    const veryClose = !rec && (L.money || r >= baseRadius * 30);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    const order = L.money && recById ? pts.slice().sort((a, b) => (b[0].kind === 'org' ? orgReach(b[0]) : 0) - (a[0].kind === 'org' ? orgReach(a[0]) : 0)) : pts;
    order.forEach(([e, x, y]) => {
      const on = (e.kind === 'org' ? linkedOrgs.has(e.key) : linkedPeople.has(e.n)) || picked(e);
      if (!(on || veryClose)) return;
      const t = e.kind === 'org' ? (on ? `${e.n}, ${e.c}` : e.n) : `${e.n}, ${e.w}`;
      const tw = ctx.measureText(t).width, w = tw + 8, h = 20, box = { x: x + 10, y: y - h / 2, w, h };
      if (collides(box, boxes)) return;
      boxes.push(box); HQ_LABELS.push({ e, x: box.x, y: box.y, w, h });
      if (on) haloName(ctx, t, box.x + 4, y + 0.5, e.kind === 'org' ? KIND[e.k] : COL.person);
      else { ctx.lineJoin = 'round'; ctx.lineWidth = 3; ctx.strokeStyle = document.documentElement.getAttribute('data-theme') === 'dark' ? '#000' : '#fff'; ctx.strokeText(t, box.x + 6, y + 0.5); ctx.fillStyle = document.documentElement.getAttribute('data-theme') === 'dark' ? '#fff' : '#161616'; ctx.fillText(t, box.x + 6, y + 0.5); }
    });
  }

  function drawNodes(ctx, dots, r, baseRadius, sel, hov, gossip, project, cx, cy) {
    if (!REACH && !L.flags && !moneyNames() && !L.right && !L.epstein && !L.hq && !L.people && !L.propaganda && !L.ties && !L.independent && !L.artist && !L.openbooks && !fvOn()) return;
    if ((moneyNames() || L.right || L.epstein || L.hq || L.people) && !recById) loadMoney();
    if ((L.hq || L.people) && !HQ) loadHq();
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    const font = '400 15px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
    const boxes = labelBoxesOnScreen(dots);
    ctx.save();
    ctx.font = font; ctx.textBaseline = 'middle';

    if (L.openbooks) {
      // Open-books spaces: the space's glyph on a mint tile (no longer the clean tier's cyan, so the two never read as one).
      const openCol = lineCol(COL.open);
      ctx.lineWidth = 0.8;
      dots.forEach(d => {
        const i = d.inst; if (!i || !isOpenBooks(i)) return;
        LM.push({ x: d.x, y: d.y, r: 9, rec: i, col: openCol, label: 'Open about money', sub: i.name, ask: `What do the accounts show for ${i.name}?` });
        spaceTile(ctx, d, openCol);
      });
    }
    if (L.independent || L.artist) {
      // Independent spaces: the space's glyph on a green tile. Artist-run spaces: the glyph on a lime tile.
      const indepCol = lineCol(COL.indep);
      ctx.lineWidth = 0.8;
      dots.forEach(d => {
        const i = d.inst; if (!i) return;
        const k = selfKinds(i);
        // Both on and both true: the independent tile, with the artist-run label still under the pointer.
        if (L.artist && k.artist) {
          LM.push({ x: d.x, y: d.y, r: 9, rec: i, col: COL.artist, label: 'Artist-run museum', sub: i.name, ask: `Who runs ${i.name}?` });
          if (!(L.independent && k.independent)) spaceTile(ctx, d, COL.artist);
        }
        if (L.independent && k.independent) {
          LM.push({ x: d.x, y: d.y, r: 9, rec: i, col: indepCol, label: 'Independent museum', sub: i.name, ask: `How is ${i.name} independent?` });
          spaceTile(ctx, d, indepCol);
        }
      });
    }
    if (L.flags) {
      // Each flagged space: its glyph on an orange tile, glowing like the other flagged layers.
      ctx.lineWidth = 0.8;
      let flagged = 0;
      dots.forEach(d => {
        const i = d.inst; if (!i || !i.flags || !i.flags.length) return;
        LM.push({ x: d.x, y: d.y, r: 8, pass: true, rec: i, ask: `What is reported about ${i.name}?` });
        flagHalo(ctx, d.x, d.y, COL.flag, 22, 0.75); flagged++;
        spaceTile(ctx, d, COL.flag);
      });
      if (flagged) propPulse();
      // No flagged count beside the city's label (user, 16 Nov 2026: "what are these orange numbers, delete"): the city's
      // label already gives its count, and the flagged spaces show as orange dots.
    }

    if (L.propaganda) {
      // Each space a state or regime has used as an instrument of propaganda: its glyph on a pink tile when it is used that way
      // now, on a tile of the ground with a pink edge and glyph when it was in a past period (now wins when it is both). The
      // glow is a soft halo under the tile that breathes slowly; it holds still when the system asks for reduced motion.
      const glow = propGlow(), halo = dark ? COL.prop : lineCol(COL.prop);
      let drawn = 0;
      dots.forEach(d => {
        const i = d.inst; if (!i || !i.propaganda || !i.propaganda.length) return;
        const marks = PKINDS.filter(k => pkindOn(k) && i.propaganda.some(p => p.kind === k));
        if (!marks.length) return;
        const k = marks[0], p = i.propaganda.find(q => q.kind === k), x = d.x, y = d.y;
        LM.push({ x, y, r: 9, rec: i, col: COL.prop, label: k === 'today' ? 'Used for propaganda now' : 'Used for propaganda in the past', sub: `${i.name}, ${p.period}`, sub2: p.mechanism ? p.mechanism[0].toUpperCase() + p.mechanism.slice(1) : '', ask: `How is ${i.name} used for propaganda?` + (k === 'today' ? '' : ` (${p.period})`) });
        drawn++;
        // The halo: a radial fade from the mark's colour to nothing, wider and brighter for a space used that way now.
        const R = (k === 'today' ? 24 : 19) * glow;
        const g = ctx.createRadialGradient(x, y, 2, x, y, R);
        g.addColorStop(0, hexA(halo, (k === 'today' ? 0.55 : 0.38) * glow));
        g.addColorStop(0.5, hexA(halo, (k === 'today' ? 0.22 : 0.14) * glow));
        g.addColorStop(1, hexA(halo, 0));
        if (GLOWING()) { ctx.beginPath(); ctx.arc(x, y, R, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill(); }
        spaceTile(ctx, d, k === 'today' ? COL.prop : lineCol(COL.prop), k !== 'today');
      });
      if (drawn) propPulse();
    }

    // Both highlights on: the Epstein square sits to the right of the right-wing one, so a space in both shows both.
    // Neither is drawn under the Influence map, which shows funders and hides the spaces: the Funding connections box it
    // turns on (turnOn('money')) carries `right`, so every museum with a right-wing funder came up as a salmon disc ringed
    // in paper over the funders' dots (user, 8 Dec 2026: "why do the dots have these white fills and outlines??").
    const spacesHidden = influenceUp() && !STREET;
    if (L.right && recById && !spacesHidden) drawHighlight(ctx, project, r, baseRadius, cx, cy, sel, hov, boxes, COL.right, rec => rec.nodes.filter(RIGHT).map(n => n[0]), L.epstein ? -7 : 0, 'circle', 'Right-wing funder', rec => `Who funds ${rec.n}?`, true);
    if (L.epstein && recById && !spacesHidden) drawHighlight(ctx, project, r, baseRadius, cx, cy, sel, hov, boxes, COL.epstein, epsteinOf, L.right ? 7 : 0, 'circle', 'Named in the Epstein files', rec => `What is ${rec.n}'s Epstein link?`, true);

    // The offices step aside under Influence mode (assets/influence-mode.js), which draws the private funders at their
    // offices itself and places their names round each other. Left on, this layer drew a second set: coloured dots for every
    // office, public bodies too, and names that knew nothing of the mode's, so the two printed over each other across
    // Europe (user, 17 Nov 2026: "Banca Transilvania" over "Komerční banka", "Puig" under the exit button).
    const influenceOn = !!(window.isInfluenceModeActive && window.isInfluenceModeActive());
    if ((L.hq || L.people) && !influenceOn) drawHq(ctx, project, r, baseRadius, cx, cy, sel, hov, boxes, dots);
    if (window.atlasFundingViews && recById) window.atlasFundingViews.over(ctx, dots, r, baseRadius, sel, hov, project, cx, cy, boxes);

    if (moneyNames()) {
      if (!recById) { ctx.restore(); return; }
      if (!HQ) loadHq();
      if (!LOGOS) loadLogos();
      MONEY_MODE = null;
      // A funder's record in front of the selected space's (assets/influence-mode.js, funderInFront): the Influence map
      // shows that funder and its museums, so this space's own funders map is not set over it.
      const funderUp = !STREET && typeof window.atlasInfluenceFunderInFront === 'function' && window.atlasInfluenceFunderInFront();
      const rec = funderUp ? null : moneyRec(sel);
      if (rec) {
        // The selected space, even with no dot of its own (folded into a cluster).
        let d = dots.find(q => sameInst(q.inst, sel));
        const selPin = !d && typeof window.atlasPinOf === 'function' ? window.atlasPinOf(sel) : null;
        if (selPin) { const pt = project(selPin.lon, selPin.lat, r, cx, cy); if (pt.front) d = { inst: sel, x: pt.x, y: pt.y }; }
        if (d) MONEY_MODE = layMoney(ctx, d, rec, project, r, cx, cy);
      }
    }
    TIP_BOXES = boxes;
    ctx.restore();
  }
  // The block naming the mark or line under the pointer is drawn last of all, over the city names (index.html calls this
  // after them; the street map calls it after the nodes), so nothing covers it.
  let TIP_BOXES = [];
  // MONEY MODE (user, 16 Nov 2026: "make money map layer to look not papped on globe but like changing a map mode"; then,
  // of a wash at 0.82 that left every other label, dot and glow showing through: "its very messy"). With the money map on
  // and a space in focus, the map changes over. atlasLayersDraw keeps a copy of the canvas as it is before any space is
  // drawn (the land, the lines and the country names); here, after everything else, that copy goes back over the whole
  // canvas, so the other spaces, city names, glows and layers are gone rather than faded. On that clean map go the space in
  // focus (its dot and its name in plain ink) and its funders' names, in the deeper step of their kind's colour, each with
  // a halo of ground round the letters as a printed map sets a name over a coastline. No boxes and no lines. The alert
  // rings, which are buttons over the canvas, step aside too (html.atlas-money-mode in assets/atlas.css).
  // WHERE THE NAMES GO (user, 16 Nov 2026: "put each funder at its real head office on the map, so the money visibly
  // comes from New York, Zurich, Riyadh"). A funder with a head office on record (assets/hq.json) is set at that office:
  // a small dot, the city's name in ink and under it the funders based there, in their kind's colour. Offices that
  // land within 24 px of each other share one list. A funder with no office on record is listed at the space itself,
  // under its name, so nothing is dropped; the space's list is the only one with no city above it. The country names
  // and city marks are not drawn in this mode (index.html asks atlasMoneyMode), so no name sits under another.
  let MONEY_MODE = null, SNAP = null, SNAP_OK = false;
  const MONEY_FONT = '400 16px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
  const SPACE_FONT = '400 24px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
  const MONEY_LINE = 20, MONEY_MAX = 8;
  // The money record of a space, if it names a funder of a kind that is switched on.
  function moneyRec(inst) {
    const rec = inst && recById && recById.get(inst.id);
    return rec && rec.nodes.some(n => FUNDER(n) && kindOn(n[1])) ? rec : null;
  }
  window.atlasMoneyMode = inst => L.money && !!moneyRec(inst);
  function layMoney(ctx, d, rec, project, r, cx, cy) {
    const W = ctx.canvas.clientWidth || 1e9, H = ctx.canvas.clientHeight || 1e9;
    const nodes = rec.nodes.filter(n => FUNDER(n) && kindOn(n[1]));
    const home = { x: d.x, y: d.y, home: true, nodes: [] }, groups = [];
    nodes.forEach(n => {
      const o = HQ && n[5] ? HQ.byKey.get(n[5]) : null;
      if (!o) { home.nodes.push(n); return; }
      const pt = project(o.lon, o.lat, r, cx, cy); if (!pt.front) return;
      // An office in the space's own city is listed at the space: a second list on the same spot only ran into the first.
      if (Math.hypot(pt.x - d.x, pt.y - d.y) < 24) { if (!home.nodes.some(m => m[5] === n[5])) home.nodes.push(n); return; }
      let g = groups.find(q => Math.hypot(q.x - pt.x, q.y - pt.y) < 24);
      if (!g) { g = { x: pt.x, y: pt.y, city: o.c || o.co || '', nodes: [] }; groups.push(g); }
      if (!g.nodes.some(m => m[5] === n[5])) g.nodes.push(n);
    });
    // The space's own name, where its label block was, is the first thing the lists keep clear of.
    const name = (d.inst && d.inst.name) || rec.n;
    ctx.save();
    ctx.font = SPACE_FONT;
    // Over the head of the drop pin, which stands 34 px above the space's point (the name ran through it at the label's height).
    const nw = ctx.measureText(name).width, ny = d.y - 54;
    // The street map's pin is a 20px glyph with a 1px halo, so the lists keep 12px clear of the point there.
    const pinR = STREET ? 12 : 8;
    const placed = [{ x: d.x - nw / 2 - 4, y: ny - 15, w: nw + 8, h: 30 }, { x: d.x - pinR, y: d.y - pinR, w: 2 * pinR, h: 2 * pinR }];
    ctx.font = MONEY_FONT;
    const hit = b => placed.some(o => !(b.x + b.w < o.x || b.x > o.x + o.w || b.y + b.h < o.y || b.y > o.y + o.h));
    const inView = b => b.x >= 2 && b.y >= 2 && b.x + b.w <= W - 2 && b.y + b.h <= H - 2;
    // Nearest the space first, so the lists that matter most get the first choice of side.
    groups.sort((a, b) => Math.hypot(a.x - d.x, a.y - d.y) - Math.hypot(b.x - d.x, b.y - d.y));
    const out = [];
    [home].concat(groups).forEach(g => {
      if (!g.nodes.length) return;
      const shown = g.nodes.slice(0, MONEY_MAX), more = g.nodes.length - shown.length;
      const lines = [];
      if (!g.home && g.city) lines.push({ text: g.city, head: true });
      shown.forEach(n => lines.push({ text: fitWords(n[0], 40), n, logo: logoOf(n) }));
      if (more > 0) lines.push({ text: `and ${more} more`, head: true });
      // A company's logo stands before its name, in the name's colour; the line is that much wider.
      lines.forEach(l => { l.tw = ctx.measureText(l.text).width; l.w = l.tw + (l.logo ? l.logo.w + LOGO_GAP : 0); });
      const w = Math.max(...lines.map(l => l.w)), h = lines.length * MONEY_LINE;
      // A list sits beside its dot, or under or over it: the first side that is on the canvas and clear of the others.
      const sides = {
        right: { x: g.x + 9, y: g.y - MONEY_LINE / 2, align: 'left' }, left: { x: g.x - 9 - w, y: g.y - MONEY_LINE / 2, align: 'right' },
        below: { x: g.x - w / 2, y: g.y + 14, align: 'center' }, above: { x: g.x - w / 2, y: g.y - 10 - h, align: 'center' }
      };
      const order = g.home ? ['below', 'right', 'left'] : (g.x < d.x ? ['left', 'right', 'below', 'above'] : ['right', 'left', 'below', 'above']);
      // Where every side is taken, the list slides up or down its dot's side, a line at a time, until it is clear.
      for (let i = 1; i <= 12; i++) for (const k of ['right', 'left']) for (const sg of [1, -1]) {
        const key = k + sg * i; sides[key] = { x: sides[k].x, y: sides[k].y + sg * i * MONEY_LINE, align: sides[k].align }; order.push(key);
      }
      const boxOf = k => ({ x: sides[k].x - 3, y: sides[k].y - 2, w: w + 6, h: h + 4 });
      const side = order.find(k => inView(boxOf(k)) && !hit(boxOf(k))) || order.find(k => !hit(boxOf(k))) || order[0];
      const s0 = sides[side];
      lines.forEach((l, i) => {
        l.x = s0.align === 'left' ? s0.x : s0.align === 'right' ? s0.x + w - l.w : s0.x + (w - l.w) / 2;
        l.y = s0.y + i * MONEY_LINE + MONEY_LINE / 2;
        l.box = { x: l.x - 2, y: l.y - MONEY_LINE / 2, w: l.w + 4, h: MONEY_LINE };
        if (!l.n) return;
        const n = l.n, reach = reachOf(n[5]), shared = reach.n > 1;
        LM.push({ x: l.x + l.w / 2, y: l.y, r: MONEY_LINE / 2, col: COL[n[1]], key: n[5], kind: n[1], space: rec, name: n[0], ox: d.x, oy: d.y, label: n[0], sub: `${KIND_WORD[n[1]] || 'Funder'}, funder of ${rec.n}`, lbox: l.box,
          sub2: shared ? `Also funds ${plural(reach.n - 1, 'other museum')} in ${plural(reach.countries, 'country').replace('countrys', 'countries')}` : 'Funds no other museum here',
          ask: shared ? `Which institutions does ${n[0]} fund?` : `How does ${n[0]} fund ${rec.n}?` });
      });
      placed.push(boxOf(side), { x: g.x - 6, y: g.y - 6, w: 12, h: 12 });
      out.push({ g, lines });
    });
    ctx.restore();
    return { d, name, ny, lists: out };
  }
  function snapMap(ctx, want) {
    SNAP_OK = false;
    if (!want) return;
    const c = ctx.canvas;
    if (!SNAP) SNAP = document.createElement('canvas');
    if (SNAP.width !== c.width || SNAP.height !== c.height) { SNAP.width = c.width; SNAP.height = c.height; }
    const s = SNAP.getContext('2d');
    s.setTransform(1, 0, 0, 1, 0, 0); s.clearRect(0, 0, SNAP.width, SNAP.height); s.drawImage(c, 0, 0);
    SNAP_OK = true;
  }
  function setModeClass(on) {
    const el = document.documentElement;
    if (el.classList.contains('atlas-money-mode') !== on) el.classList.toggle('atlas-money-mode', on);
    if (on) moneyExitBtn();
  }
  // THE WAY OUT (user, 16 Nov 2026: "money map missing exit mode"). The mode is entered from a record's Money map button,
  // and the Layers menu that used to turn it off is gone, so nothing on screen left it. A pill at the map's foot, shown
  // only while the mode is on (html.atlas-money-mode in assets/atlas.css), turns the money map and its ties off and gives
  // back the full map. Escape does the same.
  function exitMoney() {
    ['money', 'ties'].forEach(k => {
      const inp = boxes().find(i => keysOfBox(i).includes(k));
      if (inp) setBox(inp, false); else L[k] = false;
    });
    MONEY_MODE = null; setModeClass(false); document.documentElement.classList.remove('atlas-money-on');
    // The money map is Influence mode now: the pill leaves the mode.
    if (window.isInfluenceModeActive && window.isInfluenceModeActive()) window.toggleInfluenceMode(false);
    refilter();
  }
  window.atlasExitMoney = exitMoney;
  // The way out shows for the old layer only. It also showed for Influence mode until the atlas began to open on the
  // Influence map (user, 6 Dec 2026: "Switch influence map and museums", "So it lands on influence map"): the view a
  // visitor lands on has nothing to exit, and its button in the top bar, which reads Museums there, is the way across.
  // Escape no longer leaves it either, or closing a record with the key twice would change the map.
  const moneyOn = () => !!L.money;
  let moneyExitPlace = null;
  function moneyExitBtn() {
    if (document.getElementById('moneyExitBtn')) { if (moneyExitPlace) moneyExitPlace(); return; }
    const host = document.getElementById('globeViewport'); if (!host) return;
    const b = document.createElement('button');
    b.type = 'button'; b.id = 'moneyExitBtn';
    b.innerHTML = '<svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M1 1l8 8M9 1l-8 8" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>Exit influence map';
    b.title = 'Leave the influence map and show every museum again (Esc)';
    b.addEventListener('click', exitMoney);
    host.appendChild(b);
    // On a phone the map runs on under the chat dock, so a fixed distance from the map's foot put the pill on top of
    // Share information (user, 28 Nov 2026: "The button on bottom overlaps fix"). The pill stands 12px over whatever part
    // of the dock covers the map's foot, and keeps the CSS distance where nothing does.
    const place = () => {
      // The phone's map dock (#mobileStickyInputBar, with its own Share information) and the desktop's chat dock.
      const gv = host.getBoundingClientRect();
      let lift = 0;
      ['mobileStickyInputBar', 'workBottomDock'].forEach(id => {
        const dock = document.getElementById(id); if (!dock) return;
        const d = dock.getBoundingClientRect();
        if (d.height > 0 && d.width > 0 && d.left < gv.right - 1 && d.right > gv.left + 1 && d.top < gv.bottom && d.bottom > gv.top + 1) lift = Math.max(lift, Math.round(gv.bottom - d.top + 12));
      });
      // Where the filter pills sit at the map's foot, the pill stands 12px under their last row (29 Nov 2026).
      const chips = document.getElementById('gmdChips');
      if (!lift && chips && b.offsetHeight) {
        const c = chips.getBoundingClientRect();
        if (c.height > 0 && c.bottom > gv.bottom - 160 && c.bottom <= gv.bottom) lift = Math.max(8, Math.round(gv.bottom - c.bottom - 12 - b.offsetHeight));
      }
      const v = lift ? lift + 'px' : '';
      if (b.style.getPropertyValue('--money-exit-lift') !== v) {
        if (v) b.style.setProperty('--money-exit-lift', v); else b.style.removeProperty('--money-exit-lift');
      }
    };
    place();
    window.addEventListener('resize', place);
    if (window.visualViewport) window.visualViewport.addEventListener('resize', place);
    if (window.ResizeObserver) {
      const ro = new ResizeObserver(place);
      ['mobileStickyInputBar', 'workBottomDock'].forEach(id => { const el = document.getElementById(id); if (el) ro.observe(el); });
    }
    moneyExitPlace = place;
    document.addEventListener('keydown', e => {
      if (e.key !== 'Escape' || !moneyOn()) return;
      const t = e.target; if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
      exitMoney();
    });
  }
  // MONEY MODE (user, 16 Nov 2026: "make money map layer to look not papped on globe but like changing a map mode"; then,
  // of a wash at 0.82 that left every other label, dot and glow showing through: "its very messy"). With the money map on
  // and a space selected, the map changes over. atlasLayersDraw keeps a copy of the canvas as it is before any space is
  // drawn (the land, the lines and the country names); here, after everything else, that copy goes back over the whole
  // canvas, so the other spaces, city names, glows and layers are gone rather than faded. On that clean map go the
  // selected space (a dot and its name in plain ink) and the funders' names, each with a halo of ground round the
  // letters as a printed map sets a name over a coastline. No boxes and no lines. The alert rings, which are buttons over
  // the canvas, step aside too (html.atlas-money-mode in assets/atlas.css). Hovering a space does not start the mode.
  window.atlasLayersDrawLate = function (ctx, ground) {
    // The exit shows whenever the money map is on, a space in focus or not (html.atlas-money-on in assets/atlas.css).
    if (!STREET) { const el = document.documentElement, mo = moneyOn(); if (el.classList.contains('atlas-money-on') !== mo) el.classList.toggle('atlas-money-on', mo); if (mo) moneyExitBtn(); }
    const m = moneyNames() && (STREET || !streetUp()) ? MONEY_MODE : null;
    if (!m) { if (!STREET) setModeClass(false); return; }
    if (!STREET) setModeClass(true);
    const dark = document.documentElement.getAttribute('data-theme') === 'dark';
    const halo = ground || (dark ? '#151412' : '#ffffff'), ink = dark ? '#e6e1d7' : '#000';
    ctx.save();
    // The clean map back over everything. Without a copy (the street map's overlay), the overlay is simply cleared.
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    if (SNAP_OK) { ctx.globalCompositeOperation = 'copy'; ctx.drawImage(SNAP, 0, 0); }
    else ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
    ctx.restore();
    ctx.lineJoin = 'round'; ctx.strokeStyle = halo; ctx.textBaseline = 'middle';
    const dot = (x, y, rad) => { ctx.beginPath(); ctx.arc(x, y, rad, 0, Math.PI * 2); ctx.fillStyle = ink; ctx.fill(); ctx.lineWidth = 2; ctx.stroke(); };
    m.lists.forEach(({ g }) => { if (!g.home) dot(g.x, g.y, 3); });
    // The space's own dot and name, on the globe only. On the street map its pin (the pixel glyph) and its name's bubble are
    // already there, under this overlay, and the two were drawn again over them: a grey disc on The Bass's yellow glyph and a
    // second "The Bass" over its bubble (user, 7 Dec 2026: "whats this? fix").
    if (!STREET) {
      dot(m.d.x, m.d.y, 5);
      ctx.textAlign = 'center'; ctx.font = SPACE_FONT; ctx.lineWidth = 5;
      ctx.strokeText(m.name, m.d.x, m.ny); ctx.fillStyle = ink; ctx.fillText(m.name, m.d.x, m.ny);
    }
    ctx.textAlign = 'left'; ctx.font = MONEY_FONT; ctx.lineWidth = 4;
    m.lists.forEach(({ lines }) => lines.forEach(l => {
      const col = l.head ? ink : lineCol(COL[l.n[1]]);
      let tx = l.x;
      if (l.logo && LOGOS) {
        // The logo on a halo of its own shape (the mask in the ground's colour, a pixel out each way), then in colour.
        const lx = l.x, ly = Math.round(l.y + 0.5 - l.logo.h / 2), halo2 = tintedLogo(l.logo.rc, halo);
        for (const [ox, oy] of [[-1.5, 0], [1.5, 0], [0, -1.5], [0, 1.5]]) ctx.drawImage(halo2, lx + ox, ly + oy, l.logo.w, l.logo.h);
        ctx.drawImage(tintedLogo(l.logo.rc, col), lx, ly, l.logo.w, l.logo.h);
        tx = l.x + l.logo.w + LOGO_GAP;
      }
      ctx.strokeText(l.text, tx, l.y + 0.5);
      ctx.fillStyle = col; ctx.fillText(l.text, tx, l.y + 0.5);
    }));
    ctx.restore();
  };
  // No longer drawn (user, 11 Nov 2026: "delete hovers"): the map shows no card under the pointer, on the globe or the street
  // map. A click on a mark still does what it did (asks the chat, or opens the funder's record in the sheet).
  window.atlasLayersDrawTip = function () {};
  void drawMarkTip; void TIP_BOXES;
  // The funder badges take the form of a pill (fully rounded ends), a 1px edge in the colour of
  // its text, 10px of air either side of the words. The name pill is filled in the kind's colour with black text (the pale
  // fills measure 7:1 or better against black); the kind pill is an outline on the map's own ground, so it reads as a tag
  // to the name and not a second name. The box the layout placed (it.box) holds both, with a 4px gap between them.
  const PILL_PAD = 10;
  // A name too long for its pill is cut at the last whole word that fits, never inside a word ("Federal Culture Incentive ..."
  // read as a different law); the hover block then gives the name in full.
  function fitWords(t, n) {
    if (t.length <= n) return t;
    const cut = t.slice(0, n - 1), sp = cut.lastIndexOf(' ');
    return (sp > n / 2 ? cut.slice(0, sp) : cut).replace(/[\s,;:.\-–]+$/, '') + '…';
  }
  function pill(ctx, x, y, w, h, fill, edge) {
    ctx.beginPath(); ctx.roundRect(x + 0.5, y + 0.5, w - 1, h - 1, (h - 1) / 2);
    ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 1; ctx.strokeStyle = edge; ctx.stroke();
  }
  // The mark under the pointer: its name on a block in its colour, and that a click asks the chat.
  function drawMarkTip(ctx, boxes) {
    if (!LM_HOV) return;
    // A bundle, flow or flagged tie that is no longer drawn (its view turned off, or the globe turned it away) has no block.
    if (LM_HOV.agg && !LINES.some(run => run.tag && run.tag.id === LM_HOV.aggId)) return;
    const m = LM_HOV.line ? LM_HOV : (LM.find(q => q.ask === LM_HOV.ask && q.rec === LM_HOV.rec && !q.pass) || null); if (!m) return;
    const W = ctx.canvas.clientWidth || 1e9;
    const clip = t => t.length > 64 ? t.slice(0, 62) + '…' : t;
    const act = m.tip || (m.go ? 'Click to zoom in' : (REACH && REACH.tapped && m.key && !m.rec ? 'Tap again to ask the chat' : 'Click to ask the chat'));
    // A funder in a ring already has its name and kind on the map in its own pills, and its spoke says whose funder it is,
    // so the block does not say them again: it adds only what the pills do not (the full name when the pill cut it, how far
    // the funder reaches) and hangs from the pill, as one more line of it, not as a second label piled beside the mark.
    const pinned = !!m.lbox;
    const named = !pinned || fitWords(m.label, 40) !== m.label;
    const lines = [named ? clip(m.label) : null, !pinned && m.sub ? clip(m.sub) : null, m.sub2 ? clip(m.sub2) : null, act].filter(Boolean);
    ctx.save(); ctx.font = '400 15px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    // A stack of pills, as the funder names are: the name filled in the mark's colour, what it is in
    // outlined pills under it, and what a click does as a solid ink pill. Each pill is as
    // wide as its own words; the stack hangs from the side nearest the mark.
    const dark = document.documentElement.getAttribute('data-theme') === 'dark', ink = dark ? '#fff' : '#000', paper = dark ? '#000' : '#fff';
    const h = 24, gap = 4, ws = lines.map(t => ctx.measureText(t).width + 2 * PILL_PAD), w = Math.max(...ws);
    // The block goes where it covers the fewest labels: beside the mark, or above or below it; away from the space a funder
    // ring belongs to first, so the ring's other names stay readable.
    const H = ctx.canvas.clientHeight || 1e9, th = h * lines.length + gap * (lines.length - 1), away = m.ox !== undefined ? Math.sign(m.x - m.ox) || 1 : 1;
    const lb = m.lbox, lbLeft = lb && lb.x + lb.w / 2 < m.x;
    const cand = (pinned
      // Under the pill, then over it, lined up on the pill's outer end.
      ? [[lbLeft ? lb.x + lb.w - w : lb.x, lb.y + lb.h + gap], [lbLeft ? lb.x + lb.w - w : lb.x, lb.y - gap - th], [lbLeft ? lb.x - 12 - w : lb.x + lb.w + 12, lb.y]]
      : [[away > 0 ? m.x + 12 : m.x - 12 - w, m.y - th / 2], [away > 0 ? m.x - 12 - w : m.x + 12, m.y - th / 2], [m.x - w / 2, m.y - 12 - th], [m.x - w / 2, m.y + 12]])
      .map(([x, y]) => ({ x: Math.max(4, Math.min(x, W - w - 4)), y: Math.max(4, Math.min(y, H - th - 4)), w, h: th }));
    // Where every spot covers something, the one that covers least, not simply the first: the first was what put the block
    // over the space's own name.
    const others = (boxes || []).filter(o => o !== lb);
    const cover = c => others.reduce((t, o) => t + Math.max(0, Math.min(c.x + c.w, o.x + o.w) - Math.max(c.x, o.x)) * Math.max(0, Math.min(c.y + c.h, o.y + o.h) - Math.max(c.y, o.y)), 0);
    const spot = cand.find(c => !collides(c, others)) || cand.slice().sort((a, b) => cover(a) - cover(b))[0], bx = spot.x, by = spot.y;
    const right = pinned ? lbLeft : bx + w / 2 < m.x;   // the stack sits left of the mark, so its pills line up on their right ends
    // A halo of the map's ground under each pill closes the gaps between them, so no label under the stack shows through.
    const at = k => ({ pw: ws[k], px: right ? bx + w - ws[k] : bx, py: by + k * (h + gap) });
    ctx.fillStyle = paper;
    lines.forEach((t, k) => { const { pw, px, py } = at(k), e = gap / 2 + 1; ctx.beginPath(); ctx.roundRect(px - e, py - e, pw + 2 * e, h + 2 * e, h / 2 + e); ctx.fill(); });
    lines.forEach((t, k) => {
      const { pw, px, py } = at(k);
      const first = k === 0 && named, act = k === lines.length - 1 && (lines.length > 1 || pinned);
      const fill = first ? (m.col || '#fff') : act ? ink : paper, text = first ? '#000' : act ? paper : ink;
      pill(ctx, px, py, pw, h, fill, first ? '#000' : ink);
      ctx.fillStyle = text; ctx.fillText(t, px + PILL_PAD, py + h / 2 + 0.5);
    });
    ctx.restore();
  }
  window.atlasLayersDrawNodes = function (ctx, dots, r, baseRadius, sel, hov, gossip, project, cx, cy) {
    if (streetUp()) return;
    HQ_HITS = []; HQ_LABELS = [];
    try { drawNodes(ctx, dots, r, baseRadius, sel, hov, gossip, project, cx, cy); }
    finally { if (window.atlasHqFrame) window.atlasHqFrame(HQ_HITS); }
  };

  // ---- Offices as things you can pick: hit-testing, the connections in the data, and the selection ----
  const KIND_LABEL = { gov: 'Public funder', corp: 'Company', found: 'Foundation or individual donor', priv: 'Hedge fund or investor', person: 'Individual\u2019s office' };
  // A record can name its own kind: a public body the MoMA study ties to MoMA without paying it is not a "Public funder"
  // (assets/influence-mode.js, user, 17 Nov 2026: "add the other public bodies too").
  const kindLabel = e => e.kindLabel || KIND_LABEL[e.kind === 'org' ? e.k : 'person'];
  // An office is keyed by funder key, and the same body can sit under two keys ('artscouncilengland|UK' and '|United Kingdom').
  const keysOf = e => { const ks = [e.key, ...(e.also || [])]; HQ.orgs.forEach(o => { if (o !== e && o.n === e.n && o.co === e.co) ks.push(o.key); }); return ks; };
  const byName = (a, b) => a.n.localeCompare(b.n);
  const hq = {
    kindLabel,
    ready(cb) { loadMoney(); loadHq(); let n = 0; const t = setInterval(() => { if ((HQ && recById) || ++n > 300) { clearInterval(t); if (HQ && recById) cb(); } }, 40); },
    loaded: () => !!(HQ && recById),
    // Every name the records give this office: the one the map uses, then each spelling a space's funding line uses for the same key.
    names(e) {
      const out = [e.n];
      if (e.kind === 'org' && recById) {
        const ks = new Set(keysOf(e)), seen = new Set([e.n.toLowerCase()]);
        recById.forEach(rec => rec.nodes.forEach(n => { if (FUNDER(n) && ks.has(n[5]) && !seen.has(n[0].toLowerCase())) { seen.add(n[0].toLowerCase()); out.push(n[0]); } }));
      }
      return out;
    },
    // The spaces an office is named on: a funder through the funding lines, a person through the Epstein-files records.
    spaces(e) {
      const out = [];
      if (!recById) return out;
      if (e.kind === 'org') {
        const seen = new Set();
        keysOf(e).forEach(k => (keyIndex.get(k) || []).forEach(id => { if (!seen.has(id) && recById.get(id)) { seen.add(id); out.push({ rec: recById.get(id) }); } }));
      } else {
        recById.forEach(rec => (rec.ep || []).forEach(x => { if (x.p === e.n) out.push({ rec, label: x.l, status: x.s, text: x.t }); }));
      }
      return out.sort((a, b) => a.rec.n.localeCompare(b.rec.n));
    },
    // Other offices tied through the same spaces: funders that sit beside this one on a space, and people the files tie to those spaces.
    related(e) {
      const funders = new Map(), people = new Map();
      if (!HQ || !recById) return { funders: [], people: [] };
      const own = e.kind === 'org' ? new Set(keysOf(e)) : null;
      hq.spaces(e).forEach(({ rec }) => {
        if (e.kind === 'org') (rec.ep || []).forEach(x => { const p = x.p && HQ.byName.get(x.p); if (p) people.set(p, (people.get(p) || 0) + 1); });
        rec.nodes.forEach(n => {
          if (!FUNDER(n) || !n[5] || (own && own.has(n[5]))) return;
          const o = HQ.byKey.get(n[5]); if (!o || (o.n === e.n && o.co === e.co)) return;
          funders.set(o, (funders.get(o) || 0) + 1);
        });
      });
      const rank = m => [...m.entries()].sort((a, b) => b[1] - a[1] || byName(a[0], b[0])).map(([o, c]) => ({ e: o, shared: c }));
      return { funders: rank(funders), people: rank(people) };
    },
    // Marks under a point, nearest first; the spaces' own dots under it too, so a crowded spot can still offer each one.
    at(mx, my, reach, dots) {
      const marks = HQ_HITS.map(h => ({ e: h.e, d: Math.hypot(h.x - mx, h.y - my) })).filter(h => h.d <= reach).sort((a, b) => a.d - b.d);
      const spaces = (dots || []).map(d => ({ inst: d.inst, d: Math.hypot(d.x - mx, d.y - my) })).filter(d => d.d <= reach).sort((a, b) => a.d - b.d);
      return { marks, spaces };
    },
    // The office whose drawn name is under the point, if any.
    labelAt(mx, my) { const l = HQ_LABELS.find(b => mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h); return l ? l.e : null; },
    reach: () => (window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen') ? 22 : 12,
    hover(e) { if (HQ_HOV === e) return; HQ_HOV = e; repaint(); },
    select(e) { HQ_SEL = e; repaint(); },
    // The lines from a funder's building to the museums it funds, while the building is pointed at (assets/offices.js).
    reachOffice(o) {
      if (!o) { if (REACH && REACH.office) clearReach(); return; }
      if (REACH && REACH.pinned) return;
      if (REACH && REACH.office === o) return;
      clearTimeout(reachTimer); reachTimer = 0;
      REACH = { key: o.keys[0], keys: o.keys, kind: o.kind, space: { lat: o.lat, lon: o.lon }, name: o.name, office: o };
      loadMoney(() => { if (REACH && REACH.office) repaint(); });
      repaint();
    },
    selected: () => HQ_SEL,
    screenPos(e) { const m = HQ_HITS.find(x => x.e === e); return m ? { x: m.x, y: m.y } : null; },
    // Turn on the layer an office belongs to, so the mark being named is on the map.
    showLayer(e) {
      const k = e.kind === 'org' ? 'hq' : 'people';
      if (L[k]) return;
      turnOn(k);
    },
    // Centre the map on an office, keeping the zoom unless the view is too wide to tell offices apart.
    flyToOffice(e) {
      hq.showLayer(e);
      if (typeof window.flyTo !== 'function') return;
      const base = window.getBaseRadius ? window.getBaseRadius() : 276, cur = window.getView ? window.getView().r : 0;
      window.flyTo(e.lon, e.lat, Math.max(cur, base * 8));
    },
    flyToSpace(rec) {
      if (typeof window.selectInstitution === 'function') window.selectInstitution(rec.id, false);
      if (typeof window.flyTo !== 'function' || typeof rec.lat !== 'number') return;
      const base = window.getBaseRadius ? window.getBaseRadius() : 276, cur = window.getView ? window.getView().r : 0;
      window.flyTo(rec.lon, rec.lat, Math.max(cur, base * 8));
    }
  };
  // The record a funder key opens (Influence mode's ledger opens its funders this way): the office if one is mapped, else the
  // same stand-in a click on a funding line makes. Null until the funding maps are in, or for a key the maps do not hold.
  hq.funderRecord = key => {
    const f = funderOf(key); if (!f) return null;
    return f.office || { key: f.key, kind: 'org', k: f.kind, n: f.name, c: '', co: '', noOffice: true, spaces: reachOfKeys(f.keys).n };
  };
  // Every funder the funding lines name, once each, for the first screen's search (assets/first-search.js): the key its
  // record opens by, its name, its kind and how many spaces name it. Keys the map groups together are one funder.
  // Built once, after the funding maps are in; empty before.
  let FUNDER_LIST = null;
  hq.funderList = () => {
    if (FUNDER_LIST) return FUNDER_LIST;
    if (!keyIndex) return [];
    const byKey = new Map();
    keyIndex.forEach((_, key) => {
      const f = funderOf(key); if (!f) return;
      const head = (f.office && f.office.key) || (f.top && f.top.keys[0]) || key;
      let x = byKey.get(head);
      if (!x) { x = { key: head, name: f.office ? f.office.n : f.name, k: f.office ? f.office.k : f.kind, ids: new Set() }; byKey.set(head, x); }
      (keyIndex.get(key) || []).forEach(id => x.ids.add(id));
    });
    FUNDER_LIST = [...byKey.values()].filter(x => x.name).map(x => ({ key: x.key, name: x.name, k: x.k, n: x.ids.size }));
    return FUNDER_LIST;
  };
  // THE MONEY MAP IS INFLUENCE MODE (user, 17 Nov 2026: "Influence mode is now money map. Combine the research. Make money map
  // go into influence mode"). The mode (assets/influence-mode.js) draws every private funder with a head office on record,
  // not only the ones whose ledgers are read by hand. These two give it the funding maps' side: the spaces a funder key is
  // named on (every key the map groups with it), and every non-public office with the spaces its keys reach.
  const spacesOfKeys = keys => {
    const ids = new Set(); keys.forEach(k => (keyIndex.get(k) || []).forEach(id => ids.add(id)));
    return [...ids].map(id => recById.get(id)).filter(Boolean).map(q => ({ id: q.id, name: q.n }));
  };
  hq.spacesOfKey = key => {
    if (!keyIndex) return [];
    const f = funderOf(key), o = HQ && HQ.byKey.get(key);
    return spacesOfKeys([...new Set([key, ...(f ? f.keys : []), ...(o ? [o.key, ...(o.also || [])] : [])])]);
  };
  hq.moneyFunders = () => (HQ && keyIndex ? HQ.orgs.filter(o => o.k !== 'gov').map(o => {
    const keys = [o.key, ...(o.also || [])];
    return { key: o.key, keys, name: o.n, k: o.k, hq: { n: o.n, c: o.c, co: o.co, lat: o.lat, lon: o.lon, a: o.a }, spaces: spacesOfKeys(keys) };
  }).filter(f => f.spaces.length) : []);
  // Public funders join the Influence map too (user, 6 Dec 2026: "Add more information to influence map", and of the four
  // things offered, "Public funders too"): governments, ministries, arts councils and cities, each at its office, with
  // the spaces its keys reach. One entry per body: the same body can sit under two keys ('artscouncilengland|UK' and
  // '|United Kingdom'), so offices of one name in one country are one funder, under the first key, with every key's spaces.
  hq.publicFunders = () => {
    if (!HQ || !keyIndex) return [];
    // The offices spell one country two ways ('UK' and 'United Kingdom', 'USA' and 'United States'): Creative Scotland and
    // the British Council were two dots each (8 Dec 2026). An office that shares a funding key with a body already set is
    // that body too.
    const CO = { UK: 'United Kingdom', USA: 'United States', US: 'United States', Czechia: 'Czech Republic' };
    const byBody = new Map(), byKey = new Map();
    HQ.orgs.filter(o => o.k === 'gov').forEach(o => {
      const ks = [o.key, ...(o.also || [])], same = ks.map(k => byKey.get(k)).find(Boolean);
      const id = same || (o.n + '|' + (CO[o.co] || o.co));
      let x = byBody.get(id);
      if (!x) { x = { key: o.key, keys: [], name: o.n, k: 'gov', hq: { n: o.n, c: o.c, co: o.co, lat: o.lat, lon: o.lon, a: o.a } }; byBody.set(id, x); }
      ks.forEach(k => { if (!x.keys.includes(k)) x.keys.push(k); if (!byKey.has(k)) byKey.set(k, id); });
    });
    return [...byBody.values()].map(x => Object.assign(x, { spaces: spacesOfKeys(x.keys) })).filter(f => f.spaces.length);
  };
  // A record's Money map button now opens the mode on that space (see atlasShowMoney below).
  window.atlasHq = hq;

  // ---- The other marks as things you can point at and click ----
  function markAt(mx, my) {
    const touch = window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen';
    let best = null, bd = Infinity;
    LM.forEach(m => {
      let d;
      const inBox = b => mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h;
      if (m.box) { if (!inBox(m.box)) return; d = 0; }
      else {
        d = Math.hypot(m.x - mx, m.y - my);
        // The name drawn beside a mark is part of it: pointing at the name is pointing at the mark.
        if (d > m.r * (touch ? 1.6 : 1)) { if ((m.lbox && inBox(m.lbox)) || (m.lboxes && m.lboxes.some(inBox))) d = m.r; else return; }
      }
      if (m.pass) d += 100;   // a mark on a space's own dot gives way to one that stands alone
      if (d < bd) { bd = d; best = m; }
    });
    return best;
  }
  window.atlasLayerMarks = {
    // The marks drawn last frame (position, name, count line), for checking the layers from a test script.
    marks: () => LM.map(m => ({ x: m.x, y: m.y, r: m.r, label: m.label, sub: m.sub, go: !!m.go })),
    // The line hover and the funder whose web is lit, for checking from a test script.
    lineHover: () => (LM_HOV && LM_HOV.line ? { key: LM_HOV.key, label: LM_HOV.label, sub: LM_HOV.sub, sub2: LM_HOV.sub2, tip: LM_HOV.tip } : null),
    reach: () => (REACH ? { key: REACH.key, keys: REACH.keys, name: REACH.name, pinned: !!REACH.pinned } : null),
    // The widest-reaching funders switched on as filters in the Layers panel.
    filters: () => [...FILTERS].map(t => ({ name: t.name, keys: t.keys, n: t.n })),
    lines: () => LINES.length,
    // Pointer moved: a mark that stands alone takes the hover (true, so the page shows a pointer); a mark on a space's dot does not.
    hover(mx, my, dots) {
      const m = markAt(mx, my), alone = m && !m.pass ? m : null;
      // No mark under the pointer: a funding line may be. Its funder's whole web lights up, and a block names the funder.
      const tag = !m ? lineAt(mx, my, dots) : null, f = tag && !tag.agg && funderOf(tag.key);
      // A bundle, a flow or a flagged tie stands for many funders or one tie: its block says what it carries, and a click asks the chat.
      if (tag && tag.agg) {
        if (!(LM_HOV && LM_HOV.aggId === tag.id)) { LM_HOV = { line: true, agg: true, aggId: tag.id, x: mx, y: my, col: tag.col, label: tag.label, sub: tag.sub, sub2: tag.sub2, tip: 'Click to ask the chat' }; repaint(); }
        return true;
      }
      if (f) {
        const same = LM_HOV && LM_HOV.line && LM_HOV.key === f.key;
        if (!same) {
          const n = reachOfKeys(f.keys), st = tag.a && tag.b ? `${tag.a.n} – ${tag.b.n}` : null;
          LM_HOV = { line: true, key: f.key, x: mx, y: my, col: COL[f.kind], label: f.name, sub: `${KIND_WORD[f.kind] || 'Funder'} – funds ${plural(n.n, 'museum')} in ${n.countries} ${n.countries === 1 ? 'country' : 'countries'}`, sub2: st, tip: REACH && REACH.pinned && REACH.key === f.key ? 'Pinned: click to open its page' : 'Click for details' };
        } else { LM_HOV.x = mx; LM_HOV.y = my; }
        if (!(REACH && (REACH.pinned || REACH.tapped || REACH.office)) && (!REACH || REACH.key !== f.key)) { clearTimeout(reachTimer); reachTimer = 0; REACH = { key: f.key, keys: f.keys, kind: f.kind, space: f.office || tag.a || f.space, name: f.name, top: f.top, line: true }; }
        else { clearTimeout(reachTimer); reachTimer = 0; }
        repaint();
        return true;
      }
      if ((alone && alone.ask) !== (LM_HOV && LM_HOV.ask) || (alone && alone.rec) !== (LM_HOV && LM_HOV.rec) || (LM_HOV && LM_HOV.line)) { LM_HOV = alone; repaint(); }
      setReach(alone);
      return !!alone;
    },
    // A click on a mark asks the chat about it, and that is all the click does. The chat answers a question about a space
    // with the space selected on the map and stays in front, so a flag mark loses nothing by not opening the record.
    click(mx, my, dots) {
      const m = markAt(mx, my);
      if (!m) {
        // A finger on a space or a city is a tap on it, not on a funding line running through it: every funded space has
        // lines ending at its dot, and the line used to take the tap and open the funder instead. Touch only: a mouse's
        // hover names the line before the click.
        if ((window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen') && typeof window.resolveGlobeTarget === 'function' && window.resolveGlobeTarget(mx, my)) {
          if (REACH && REACH.tapped) clearReach(); return false;
        }
        // A click on a funding line pins its funder's web on the map and opens the funder's record in the Details tab.
        const tag = lineAt(mx, my, dots), f = tag && !tag.agg && funderOf(tag.key);
        if (tag && tag.agg) { askChat(tag.ask); return true; }
        if (f) {
          clearTimeout(reachTimer); reachTimer = 0;
          REACH = { key: f.key, keys: f.keys, kind: f.kind, space: f.office || tag.a || f.space, name: f.name, top: f.top, pinned: true, line: true };
          if (typeof renderTop === 'function') renderTop();
          if (LM_HOV && LM_HOV.line) LM_HOV.tip = 'Pinned: click to open its page';
          const e = f.office || { key: f.key, kind: 'org', k: f.kind, n: f.name, c: '', co: '', noOffice: true, spaces: reachOfKeys(f.keys).n };
          if (typeof window.atlasHqOpen === 'function') window.atlasHqOpen(e);
          repaint();
          return true;
        }
        if (REACH && REACH.tapped) clearReach(); return false;
      }
      if (m.go) { m.go(); return true; }
      // A finger has no hover: the first tap on a funder around a space shows where else it appears (and its tooltip), a second asks the chat.
      if ((window.__lastPointerType === 'touch' || window.__lastPointerType === 'pen') && m.key && !m.rec && !(REACH && REACH.tapped && REACH.key === m.key && REACH.space === m.space)) {
        clearTimeout(reachTimer);
        REACH = { key: m.key, keys: [m.key], kind: m.kind, space: m.space, name: m.name, tapped: true };
        reachTimer = setTimeout(clearReach, 8000); LM_HOV = m; repaint();
        return true;
      }
      askChat(m.ask);
      return true;
    }
  };

  // "Money map" on a record: turn the layers on and show that space's funders on the globe.
  window.atlasShowMoney = function (id) {
    // The money map is Influence mode now: the button opens the mode with this space picked, its funders joined to it.
    if (typeof window.toggleInfluenceMode === 'function') {
      if (typeof window.exitCityStreetView === 'function') { try { window.exitCityStreetView(); } catch (e) {} }
      const go = () => { if (id && typeof window.selectInstitution === 'function') window.selectInstitution(id, false); if (typeof window.atlasInfluenceFocusSpace === 'function') window.atlasInfluenceFocusSpace(id); };
      const p = window.isInfluenceModeActive && window.isInfluenceModeActive() ? null : window.toggleInfluenceMode(true);
      if (p && p.then) p.then(go); else go();
      if (window.innerWidth < 768) { const sheet = document.getElementById('dossier-bottom-sheet'); if (sheet) sheet.classList.add('hidden'); if (typeof window.setActiveMobileTab === 'function') window.setActiveMobileTab('atlas'); }
      return;
    }
    // Not the ties: the money map draws no lines (see atlasLayersDraw).
    turnOn('money'); loadMoney();
    if (typeof window.exitCityStreetView === 'function') { try { window.exitCityStreetView(); } catch (e) {} }
    const inst = id && typeof window.resolveInstitutionByIdOrName === 'function' ? window.resolveInstitutionByIdOrName(id) : null;
    if (id && typeof window.selectInstitution === 'function') window.selectInstitution(id, false);
    // On a phone the record sheet would cover the funders; it steps aside, and a tap on the space brings it back.
    if (window.innerWidth < 768) { const sheet = document.getElementById('dossier-bottom-sheet'); if (sheet) sheet.classList.add('hidden'); if (typeof window.setActiveMobileTab === 'function') window.setActiveMobileTab('atlas'); }
    // Close in on the space, so its funders sit around it in its own city rather than across the continent.
    // A space with no coordinates (stored as 0, 0) closes in on its city instead; flying to 0, 0 showed an empty ocean.
    const pin = inst && typeof window.atlasPinOf === 'function' ? window.atlasPinOf(inst) : null;
    // The view takes in the space and the head offices of its funders, so the money is seen coming from where it does:
    // as close as keeps the farthest office on the map, the whole world for a funder on another continent, and right
    // in on the space when every funder is local or has no office on record. It waits for the two files it reads.
    const fit = () => {
      if (!(pin && typeof window.flyTo === 'function' && typeof window.getMaxRadius === 'function')) return;
      const rec = recById && inst ? recById.get(inst.id) : null, rad = Math.PI / 180;
      let far = 0;
      if (rec && HQ) rec.nodes.forEach(n => {
        const o = FUNDER(n) && n[5] ? HQ.byKey.get(n[5]) : null; if (!o) return;
        const c = Math.sin(pin.lat * rad) * Math.sin(o.lat * rad) + Math.cos(pin.lat * rad) * Math.cos(o.lat * rad) * Math.cos((o.lon - pin.lon) * rad);
        far = Math.max(far, Math.acos(Math.max(-1, Math.min(1, c))) / rad);
      });
      const base = window.getBaseRadius ? window.getBaseRadius() : 276, max = window.getMaxRadius();
      // At the base zoom the map is 360 degrees wide; the farthest office is kept at about a third of the way to the edge.
      const z = far < 0.2 ? max : Math.max(base, Math.min(max, base * 60 / far));
      if (typeof window.setTargetRadius === 'function') window.setTargetRadius(z);
      window.flyTo(pin.lon, pin.lat, z);
    };
    loadHq();
    let tries = 0;
    (function wait() { if ((recById && HQ) || ++tries > 150) { fit(); repaint(); } else setTimeout(wait, 40); })();
    repaint();
  };

  // What assets/funding-views.js draws with.
  window.atlasLayersAPI = {
    L, COL, lineCol, hexA, haloName, kindOn, FUNDER, RIGHT, collides, repaint, loadMoney, loadHq,
    // The layer boxes and the keys each one holds, for the record's Money map toggle (assets/phone-maps.js).
    boxes: () => boxes(), keysOfBox: (inp) => keysOfBox(inp),
    data: () => ({ recById, keyIndex, keyKind, HQ, web }),
    top: () => TOP,
    reach: () => REACH,
    pushRun: run => LINES.push(run),
    pushMark: m => LM.push(m),
    spaceTile: (ctx, d, col, hollow) => spaceTile(ctx, d, col, hollow),
    funderName: key => { const f = funderOf(key); return f ? f.name : null; }
  };

  // What each layer holds, as a count after its name.
  function updateCounts() {
    const set = (k, text) => { const el = document.querySelector(`#layersPanel [data-count="${k}"]`); if (el) el.textContent = text; };
    const formatCount = count => new Intl.NumberFormat('en-US').format(count);
    if (typeof ALL_INSTITUTIONS !== 'undefined') {
      set('flags', `${formatCount(ALL_INSTITUTIONS.filter(i => i.flags && i.flags.length).length)}`);
      set('propaganda', `${formatCount(ALL_INSTITUTIONS.filter(i => (i.propaganda || []).length).length)}\u00a0museums`);
      set('changed', `${formatCount(ALL_INSTITUTIONS.filter(i => (i.changed_works || []).length).length)}\u00a0museums`);
      set('independent', `${formatCount(ALL_INSTITUTIONS.filter(i => selfKinds(i).independent).length)}\u00a0museums`);
      set('artist', `${formatCount(ALL_INSTITUTIONS.filter(i => selfKinds(i).artist).length)}\u00a0museums`);
      set('self', `${formatCount(ALL_INSTITUTIONS.filter(isSelfFunded).length)}\u00a0museums`);
      if (window.CRITIQUE_GALLERY) set('images', `${formatCount(ALL_INSTITUTIONS.filter(SPACE_TEST.images).length)}\u00a0museums`);
      set('openbooks', `${formatCount(ALL_INSTITUTIONS.filter(isOpenBooks).length)}\u00a0museums`);
    }
    if (HQ) {
      set('hq', `${formatCount(HQ.orgs.length)}\u00a0offices`);
      set('people', `${formatCount(HQ.people.length)}\u00a0offices`);
    }
    if (recById && HQ) buildTop();
    if (web) {
      set('ties', `${formatCount(web.length)}\u00a0links`);
      const funded = [...recById.values()].filter(rec => rec.nodes.some(FUNDER)).length;
      set('money', `${formatCount(funded)}\u00a0museums`);
      set('funding', `${formatCount(funded)}\u00a0museums`);
      const rightRecs = [...recById.values()].filter(rec => rec.nodes.some(RIGHT));
      set('right', `${formatCount(rightRecs.length)}\u00a0museums`);
      set('epstein', `${formatCount([...recById.values()].filter(rec => epsteinOf(rec).length).length)}\u00a0museums`);
      if (window.atlasFundingViews) window.atlasFundingViews.counts(set);
    }
  }

  // ---- Street view ----
  // Opening a city puts a MapLibre map over the globe, so the globe canvas, where the layers draw, is out of sight. A canvas of
  // the same size is laid over the street map instead, and the same drawing code runs on it with the map's own projection, at a
  // scale that grows with the map's zoom (so a layer that waits for a close view shows at street zoom). The marks answer the pointer
  // as they do on the globe.
  const SV = { map: null, el: null, canvas: null, raf: 0, dots: [], on: false, bound: null };
  function svSchedule() { if (SV.on && !SV.raf) SV.raf = requestAnimationFrame(svRender); }
  // From a funder's building to the museums it funds, over the streets. Most of them are in other cities, so each line is
  // followed from the building until it reaches its museum or leaves the clear part of the map, and there the museum is named
  // with its city: the nearest first, as many as fit. How many there are in all stands under the building.
  const OFFICE_LIGHT = { gov: '#8250ff', corp: '#ff351a', found: '#3b9291', priv: '#a2124c' }, OFFICE_DARK = { gov: '#a26bff', corp: '#ff351a', found: '#b8fbff', priv: '#ffa0ff' };   // as .office-pin in assets/sheet.css
  let instById = null;
  function drawOfficeReach(ctx, map, W, H, R) {
    if (!keyIndex || !recById) return;
    const merc = (lon, lat) => [lon / 360, -Math.log(Math.tan(Math.PI / 4 + lat * Math.PI / 360)) / (2 * Math.PI)];
    const back = (x, y) => [x * 360, (Math.atan(Math.exp(-y * 2 * Math.PI)) - Math.PI / 4) * 360 / Math.PI];
    const h = R.space, a = merc(h.lon, h.lat), from = map.project([h.lon, h.lat]);
    const pad = map.getPadding ? map.getPadding() : {}, m = 14;
    const box = { l: (pad.left || 0) + m, r: W - (pad.right || 0) - m, t: (pad.top || 0) + m, b: H - (pad.bottom || 0) - m };
    const inside = p => p.x >= box.l && p.x <= box.r && p.y >= box.t && p.y <= box.b;
    const px = 1 / (512 * Math.pow(2, map.getZoom())), dark = document.documentElement.getAttribute('data-theme') === 'dark';
    const col = (dark ? OFFICE_DARK : OFFICE_LIGHT)[R.kind] || (dark ? OFFICE_DARK : OFFICE_LIGHT).priv, ink = dark ? '#fff' : '#161616';
    // The same museums the funder's dot counts on the globe, where the funders' map has it; else those its keys name.
    let ids = typeof window.atlasInfluenceSpaces === 'function' ? window.atlasInfluenceSpaces(R.keys) : null;
    if (!ids) { ids = new Set(); R.keys.forEach(k => (keyIndex.get(k) || []).forEach(id => ids.add(id))); }
    if (!instById) { instById = new Map(); ALL_INSTITUTIONS.forEach(i => instById.set(i.id, i)); }
    const lands = new Set();
    const ends = [];
    ids.forEach(id => {
      const o = instById.get(id), rec = recById.get(id); if (rec && rec.co) lands.add(rec.co);
      if (!o || typeof o.lat !== 'number' || (!o.lat && !o.lon)) return;
      const b = merc(o.lon, o.lat); let dx = b[0] - a[0]; const dy = b[1] - a[1];
      if (dx > 0.5) dx -= 1; else if (dx < -0.5) dx += 1;   // the short way round the world
      const len = Math.hypot(dx, dy); if (len < px) return;
      ends.push({ o, len, dx: dx / len, dy: dy / len });
    });
    ends.sort((p, q) => p.len - q.len);
    ctx.save(); ctx.lineCap = 'round'; ctx.lineWidth = 1; ctx.strokeStyle = col; ctx.globalAlpha = 0.9;
    if (inside(from)) ends.forEach(e => {
      const step = 24 * px; let last = from;
      e.way = [];
      ctx.beginPath(); ctx.moveTo(from.x, from.y);
      for (let d = step; ; d += step) {
        const at = Math.min(d, e.len), p = map.project(back(a[0] + e.dx * at, a[1] + e.dy * at));
        // Off the map's own edge the line runs on; the last place still clear is where its museum is named.
        if (p.x < 0 || p.x > W || p.y < 0 || p.y > H || Math.hypot(p.x - last.x, p.y - last.y) > W) break;
        ctx.lineTo(p.x, p.y); last = p; if (inside(p)) e.way.push(p);
        if (at === e.len) { e.here = p; break; }
        if (d > 300 * step) break;
      }
      ctx.stroke();
    });
    // The building stands in front of its own lines, and no name is set on it.
    const boxes = [], shape = typeof window.atlasOfficeShape === 'function' ? window.atlasOfficeShape(R.office) : [];
    ctx.save(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'destination-out';
    shape.forEach(h => { ctx.beginPath(); h.forEach((q, i) => (i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]))); ctx.closePath(); ctx.fill(); });
    ctx.restore();
    if (shape.length) { const xs = shape.flatMap(h => h.map(q => q[0])), ys = shape.flatMap(h => h.map(q => q[1])), x0 = Math.min(...xs), y0 = Math.min(...ys); boxes.push({ x: x0, y: y0, w: Math.max(...xs) - x0, h: Math.max(...ys) - y0 }); }
    ctx.globalAlpha = 1; ctx.textBaseline = 'middle';
    ctx.font = '400 15px "Atlas Serif", "Times New Roman", Times, "EB Garamond", serif';
    const halo = (t, x, y) => { ctx.lineJoin = 'round'; ctx.lineWidth = 4; ctx.strokeStyle = dark ? '#151412' : '#ffffff'; ctx.strokeText(t, x, y); ctx.fillStyle = ink; ctx.fillText(t, x, y); };
    // The names already on the map (the pins' own) and the page's buttons over it keep their place.
    const mr = SV.el.getBoundingClientRect();
    const taken = el => { if (el.checkVisibility && !el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return; const q = el.getBoundingClientRect(); if (q.width) boxes.push({ x: q.left - mr.left - 4, y: q.top - mr.top - 4, w: q.width + 8, h: q.height + 8 }); };
    SV.el.querySelectorAll('.inst-pin-label:not(.collision-occluded)').forEach(el => { const k = boxes.length; taken(el); const b = boxes[k]; if (b) ctx.clearRect(b.x + 4, b.y + 4, b.w - 8, b.h - 8); });   // no line runs through a name tag
    document.querySelectorAll('.maplibregl-ctrl-scale, #gmdChips .gmd-chip, #gmdMapCtl, #gmdTitle, #cityViewControlBanner').forEach(taken);
    const put = (t, x, y) => {
      const w = ctx.measureText(t).width; if (w > box.r - box.l) return false;
      x = Math.max(box.l, Math.min(box.r - w, x - w / 2)); y = Math.max(box.t + 10, Math.min(box.b - 10, y));
      const b = { x: x - 6, y: y - 12, w: w + 12, h: 24 }; if (collides(b, boxes)) return false;
      boxes.push(b); halo(t, x, y); return true;
    };
    if (ids.size && inside(from)) {
      const total = `Funds ${plural(ids.size, 'museum')}` + (lands.size > 1 ? ` in ${lands.size} countries` : '');
      const foot = shape.length ? Math.max(...shape.flatMap(h => h.map(q => q[1]))) : from.y; [22, 46, 70, 94].some(dy => [0, 0.35, -0.35, 0.7, -0.7].some(k => put(total, from.x + k * ctx.measureText(total).width, foot + dy)));
    }
    ends.forEach(e => {
      if (e.here) { ctx.beginPath(); ctx.arc(e.here.x, e.here.y, 4.5, 0, Math.PI * 2); ctx.fillStyle = col; ctx.fill(); return; }   // its own pin names it
      if (!e.way || !e.way.length) return;
      const city = e.o.city || '', t = city && !e.o.name.includes(city) ? `${e.o.name}, ${city}` : e.o.name, last = e.way.length - 1;
      [1, 0.92, 0.84, 0.76, 0.68, 0.6, 0.52].some(k => { const p = e.way[Math.round(last * k)]; return put(t, p.x, p.y); });
    });
    ctx.restore();
  }
  function svRender() {
    SV.raf = 0; if (!SV.on || !SV.map || typeof ALL_INSTITUTIONS === 'undefined') return;
    const map = SV.map, W = SV.el.clientWidth, H = SV.el.clientHeight, dpr = window.devicePixelRatio || 1, cv = SV.canvas;
    if (!W || !H) return;
    if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + 'px'; cv.style.height = H + 'px'; }
    const ctx = cv.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    if (!(REACH || L.flags || L.money || influenceUp() || L.right || L.epstein || L.hq || L.people || L.propaganda || L.ties || L.independent || L.artist || L.openbooks || fvOn())) { SV.dots = []; LM = []; return; }
    const base = 240, r = base * Math.pow(2, map.getZoom() - 7);
    // Points behind the camera on a tilted map project to nonsense; anything far off the canvas is treated as not in front.
    const project = (lon, lat) => { const p = map.project([lon, lat]); return { x: p.x, y: p.y, front: Math.abs(p.x - W / 2) < 6 * W && Math.abs(p.y - H / 2) < 6 * H, depth: 1 }; };
    const dots = [], list = [], pad = 40, keep = window.atlasLayerKeep();
    ALL_INSTITUTIONS.forEach(i => {
      if (typeof i.lat !== 'number' || typeof i.lon !== 'number') return;
      if (keep && !keep(i)) return;
      const p = project(i.lon, i.lat); if (!p.front) return;
      list.push(i);
      if (p.x > -pad && p.x < W + pad && p.y > -pad && p.y < H + pad) dots.push({ inst: i, x: p.x, y: p.y });
    });
    SV.dots = dots;
    const sel = typeof window.getSelectedInstitution === 'function' ? window.getSelectedInstitution() : null;
    STREET = true;
    try {
      window.atlasLayersDraw(ctx, project, r, W / 2, H / 2, list, sel, null, base);
      window.atlasLayersDrawNodes(ctx, dots, r, base, sel, null, false, project, W / 2, H / 2);
      window.atlasLayersDrawTip(ctx);
      window.atlasLayersDrawLate(ctx, null);
      if (REACH && REACH.office) drawOfficeReach(ctx, map, W, H, REACH);
    } finally { STREET = false; }
  }
  window.atlasStreetLayers = {
    redraw: () => svSchedule(),
    start(map, el) {
      if (SV.map !== map) {
        if (SV.map && SV.bound) { SV.map.off('render', SV.bound.render); SV.map.off('mousemove', SV.bound.move); SV.map.off('click', SV.bound.click); }
        SV.map = map; SV.el = el;
        const render = () => svSchedule();
        const move = e => {
          if (!SV.on) return;
          const hit = (window.atlasHqPointer && window.atlasHqPointer.hover(e.point.x, e.point.y, SV.dots)) || (window.atlasLayerMarks && window.atlasLayerMarks.hover(e.point.x, e.point.y));
          map.getCanvas().style.cursor = hit ? 'pointer' : '';
        };
        const click = e => {
          if (!SV.on) return;
          const oe = e.originalEvent || {};
          if (window.atlasHqPointer && window.atlasHqPointer.click(e.point.x, e.point.y, oe.clientX, oe.clientY, SV.dots)) return;
          if (window.atlasLayerMarks) window.atlasLayerMarks.click(e.point.x, e.point.y);
        };
        SV.bound = { render, move, click };
        map.on('render', render); map.on('mousemove', move); map.on('click', click);
      }
      if (!SV.canvas || !SV.canvas.isConnected) {
        SV.canvas = document.createElement('canvas'); SV.canvas.id = 'streetLayersCanvas'; SV.canvas.setAttribute('aria-hidden', 'true');
        SV.canvas.style.cssText = 'position:absolute;left:0;top:0;pointer-events:none;z-index:1';
        el.appendChild(SV.canvas);
      }
      SV.on = true; if (REACH || L.hq || L.people) { loadMoney(); loadHq(); }
      svSchedule();
    },
    stop() {
      SV.on = false; if (SV.canvas) SV.canvas.getContext('2d').clearRect(0, 0, SV.canvas.width, SV.canvas.height);
      LM = []; LM_HOV = null; HQ_HITS = []; if (SV.map) SV.map.getCanvas().style.cursor = '';
      repaint();
    },
    // The marks and dots drawn last frame, for checking from a script.
    marks: () => ({ n: LM.length, dots: SV.dots.length, on: SV.on })
  };

  // ---- The widest-reaching funders, as a list in the panel ----
  // Offices the map already groups as one body (same name and country) are one funder here, whatever keys the records use.
  let TOP = null;
  function buildTop() {
    if (!recById || !HQ || TOP) return;
    const groups = new Map();
    keyIndex.forEach((ids, key) => {
      const o = HQ.byKey.get(key), g = o ? `${o.n}|${o.co}` : key;
      let e = groups.get(g); if (!e) groups.set(g, e = { keys: [], ids: new Set(), names: new Map(), kinds: new Map(), hub: o || null });
      e.keys.push(key); ids.forEach(id => e.ids.add(id));
    });
    recById.forEach(rec => rec.nodes.forEach(n => {
      if (!FUNDER(n) || !n[5]) return;
      const o = HQ.byKey.get(n[5]), e = groups.get(o ? `${o.n}|${o.co}` : n[5]); if (!e) return;
      e.names.set(n[0], (e.names.get(n[0]) || 0) + 1); e.kinds.set(n[1], (e.kinds.get(n[1]) || 0) + 1);
    }));
    const top = (m, tie) => [...m.entries()].sort((a, b) => b[1] - a[1] || tie(a[0], b[0]))[0][0];
    TOP = [...groups.values()].filter(e => e.names.size).map(e => ({
      keys: e.keys, n: e.ids.size, hub: e.hub, kind: top(e.kinds, () => 0),
      name: e.hub ? e.hub.n : top(e.names, (a, b) => b.length - a.length)
    })).filter(t => t.n >= 2).sort((a, b) => b.n - a.n || a.name.localeCompare(b.name));
    renderTop();
  }
  function hubOf(t) { return t.hub || recById.get([...(keyIndex.get(t.keys[0]) || [])][0]); }
  // Pointing at a funder in the list previews its web; its switch turns it on as a filter, and several can be on at once.
  function previewTop(t) {
    if (REACH && (REACH.pinned || REACH.tapped)) return;
    clearTimeout(reachTimer); reachTimer = 0;
    REACH = { key: t.keys[0], keys: t.keys, kind: t.kind, space: hubOf(t), name: t.name, top: t };
    repaint();
  }
  function toggleTop(t) {
    const on = !FILTERS.has(t);
    if (on) FILTERS.add(t); else FILTERS.delete(t);
    if (on && FILTERS.size === 1 && typeof window.flyTo === 'function') {
      const home = hubOf(t);
      if (home && typeof home.lat === 'number') window.flyTo(home.lon, home.lat, (window.getBaseRadius ? window.getBaseRadius() : 276) * 1.6);
    }
    renderTop(); refilter();
  }
  // The rows are built again only when the list changes (a funder type switched off); a switch changing only updates its row,
  // so the row under the pointer or with focus stays where it is.
  let topShown = [];
  function renderTop() {
    const box = document.getElementById('topFunders'); if (!box || !TOP) return;
    const list = TOP.filter(t => kindOn(t.kind)).slice(0, 10);
    if (list.length !== topShown.length || list.some((t, i) => t !== topShown[i]) || box.children.length !== list.length) {
      topShown = list;
      box.textContent = '';
      list.forEach(t => {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'top-funder filter-row';
        b.style.setProperty('--marker-color', COL[t.kind]);
        b.setAttribute('role', 'switch');
        b.innerHTML = `<i class="shape-${KIND_SHAPE[t.kind]}" style="--marker-color:${COL[t.kind]}"></i><span class="tf-name"></span><span class="tf-n"></span><span class="filter-switch" aria-hidden="true"></span>`;
        b.querySelector('.tf-name').textContent = t.name;
        b.querySelector('.tf-n').textContent = plural(t.n, 'museum');
        b.addEventListener('mouseenter', () => previewTop(t));
        b.addEventListener('focus', () => previewTop(t));
        const leave = () => { if (REACH && !REACH.pinned && REACH.top === t) clearReach(); };
        b.addEventListener('mouseleave', leave);
        b.addEventListener('blur', leave);
        b.addEventListener('click', () => toggleTop(t));
        box.appendChild(b);
      });
    }
    [...box.children].forEach((b, i) => {
      const t = list[i], on = FILTERS.has(t);
      b.setAttribute('aria-checked', String(on));
      b.title = `${t.name}: named on ${t.n} museums. ${on ? 'Switch off to hide' : 'Switch on to keep'} its connections on the map.`;
    });
  }

  // ---- Boxes in the panel ----
  // A box turns on the layers its data-layers attribute names (or the one its data-layer names). Turning a layer on from
  // elsewhere (a record's "Money map", an office being named) turns on the whole box it sits in, so what the map shows and
  // what the panel says agree.
  const boxes = () => [...document.querySelectorAll('#layersPanel input[data-layer]')];
  const keysOfBox = inp => (inp.dataset.layers || inp.dataset.layer).split(/\s+/).filter(Boolean);
  function setBox(inp, on) {
    inp.checked = on;
    keysOfBox(inp).forEach(k => { L[k] = on; });
    if (!on) return;
    const ks = keysOfBox(inp);
    if (ks.some(k => k !== 'flags' && k !== 'propaganda' && k !== 'independent' && k !== 'artist' && k !== 'openbooks')) loadMoney();
    if (ks.some(k => k === 'hq' || k === 'people' || k === 'flows' || k === 'choro' || k === 'lifted' || k === 'flagged' || k === 'hulls')) loadHq();
  }
  function turnOn(k) {
    const inp = boxes().find(i => keysOfBox(i).includes(k));
    if (!inp) { L[k] = true; return; }
    // A filter box (funding, epstein) becomes the one filter on, so the others go off with it.
    if (SPACE_TEST[inp.dataset.layer]) { window.atlasSetSpaceFilter(inp.dataset.layer); return; }
    const was = inp.checked; setBox(inp, true); if (!was) refilter();
  }

  function init() {
    const box = document.getElementById('layersControl'); if (!box) return;
    const btn = box.querySelector('#layersBtn'), panel = box.querySelector('#layersPanel');
    const placePanel = () => {
      panel.classList.remove('is-above');
      const buttonRect = btn.getBoundingClientRect();
      // The room is the globe's, not the window's: the page header above and the phone's tab bar below are not free space.
      const host = box.offsetParent ? box.offsetParent.getBoundingClientRect() : { top: 0, bottom: window.innerHeight };
      const spaceBelow = host.bottom - buttonRect.bottom - 12;
      const spaceAbove = buttonRect.top - host.top - 12;
      const placeAbove = panel.scrollHeight > spaceBelow && spaceAbove > spaceBelow;
      panel.classList.toggle('is-above', placeAbove);
      panel.style.maxHeight = `${Math.max(120, placeAbove ? spaceAbove : spaceBelow)}px`;
    };
    const setOpen = open => {
      panel.hidden = !open;
      btn.setAttribute('aria-expanded', String(open));
      if (open) { placePanel(); loadMoney(); loadHq(); }
    };
    btn.addEventListener('click', () => setOpen(panel.hidden));
    box.querySelector('.layers-close').addEventListener('click', () => { setOpen(false); btn.focus(); });
    box.querySelector('.layers-reset').addEventListener('click', () => {
      box.querySelectorAll('input[data-layer]').forEach(input => setBox(input, false));
      box.querySelectorAll('input[data-kind]').forEach(input => { input.checked = true; L.kinds[input.dataset.kind] = true; });
      box.querySelectorAll('input[data-pkind]').forEach(input => { input.checked = true; L.pkinds[input.dataset.pkind] = true; });
      const yOn = box.querySelector('input[data-years-on]'); if (yOn) { yOn.checked = false; L.years = null; }
      const cDef = box.querySelector('input[data-choro="abroad"]'); if (cDef) { cDef.checked = true; L.choroMode = 'abroad'; }
      FILTERS.clear(); GRADE = null; syncKey(); renderTop();
      clearReach();
      refilter();
    });
    document.addEventListener('click', e => { if (!panel.hidden && !box.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') { clearReach(); if (!panel.hidden) setOpen(false); } });
    window.addEventListener('resize', () => { if (!panel.hidden) placePanel(); });
    box.querySelectorAll('input[data-layer]').forEach(inp => inp.addEventListener('change', () => {
      // The six filters are one at a time: ticking one unticks the others; unticking the one on shows every space.
      if (SPACE_TEST[inp.dataset.layer]) { applySpaceFilter(inp.checked ? inp.dataset.layer : null); return; }
      setBox(inp, inp.checked);
      refilter();
    }));
    box.querySelectorAll('input[data-kind]').forEach(inp => inp.addEventListener('change', () => {
      L.kinds[inp.dataset.kind] = inp.checked;
      renderTop();
      repaint();
    }));
    box.querySelectorAll('input[data-pkind]').forEach(inp => inp.addEventListener('change', () => {
      L.pkinds[inp.dataset.pkind] = inp.checked;
      repaint();
    }));
    // Countries shaded: by the share of funding from abroad, or by the main funder type.
    box.querySelectorAll('input[data-choro]').forEach(inp => inp.addEventListener('change', () => {
      if (!inp.checked) return;
      L.choroMode = inp.dataset.choro;
      const legend = box.querySelector('[data-choro-legend]'); if (legend) legend.hidden = L.choroMode !== 'abroad';
      repaint();
    }));
    // Years: a decade, over the years the funding lines name.
    const yOn = box.querySelector('input[data-years-on]'), ySl = box.querySelector('input[data-years]'), yOut = box.querySelector('[data-years-out]');
    if (yOn && ySl) {
      const setYears = () => {
        const y0 = Number(ySl.value);
        if (yOut) yOut.textContent = `${y0}s`;
        ySl.setAttribute('aria-valuetext', `${y0}s`);
        L.years = yOn.checked ? [y0, y0 + 9] : null;
        if (yOn.checked) loadMoney();
        updateCounts(); repaint();
      };
      yOn.addEventListener('change', setYears);
      ySl.addEventListener('input', () => { if (!yOn.checked) yOn.checked = true; setYears(); });
    }
    updateCounts();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
