// The funders' head offices as places on the map.
// assets/offices/index.json (tools/office_buildings.py) lists the offices whose building is known, found from the address on
// record; assets/offices/<slug>.json draws one. An office with no such address is not here, and its funder's dot goes
// to the streets of its city (goIn). Private people's and families' offices are never here.
//   on the globe    pointing at a funder shows its lines to its museums; a click opens its record and goes to its building
//   on the streets  every office in view stands as a building with its name; pointing at it shows its lines, a click opens it
//   on a phone      one tap opens the record and goes to the building
//   by touch        the first tap shows the lines and the record, the second goes to the building; so does the record's button
(function () {
  let LIST = [], byKey = new Map(), byIdMap = new Map(), byName = new Map(), asked = null;
  const norm = s => String(s || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const release = () => { const m = /offices\.js\?v=(\d+)/.exec((document.querySelector('script[src*="assets/offices.js"]') || {}).src || ''); return m ? '?v=' + m[1] : ''; };
  function load() {
    if (!asked) asked = fetch('assets/offices/index.json' + release()).then(r => (r.ok ? r.json() : [])).catch(() => []).then(list => {
      LIST = (Array.isArray(list) ? list : []).map(o => ({ id: 'office:' + o.s, office: o.s, drawn: !!o.m, name: o.n, kind: o.k, city: o.c, address: o.a, lat: o.lat, lon: o.lon, keys: o.keys || [] }));
      LIST.forEach(o => {
        byIdMap.set(o.id, o);
        o.keys.forEach(k => { if (!byKey.has(k)) byKey.set(k, o); });
        const n = norm(o.name) + '|' + norm(o.city); if (!byName.has(n)) byName.set(n, o);
      });
      if (window.atlasOfficePins) window.atlasOfficePins();
      document.dispatchEvent(new CustomEvent('atlas:offices'));
      return LIST;
    });
    return asked;
  }
  // The office of a funder, by any of its funding keys, else by its exact name in the same city.
  function of(e) {
    if (!e || e.kind === 'person') return null;
    for (const k of [e.key, ...(e.keys || []), ...(e.also || [])]) if (byKey.has(k)) return byKey.get(k);
    const c = e.c || (e.hq && e.hq.c);
    return (c && byName.get(norm(e.n || e.name) + '|' + norm(c))) || null;
  }
  function zoom(e) {
    const o = e && e.office ? e : of(e);
    return !!(o && typeof window.zoomToOffice === 'function' && window.zoomToOffice(o));
  }
  // A click on any funder ends among buildings: its own where that is known, else its city's streets (index.html,
  // zoomToFunderCity). `spaces`: the ids of the museums it funds. The list is waited for, so an early click finds the office too.
  function goIn(e, spaces) {
    if (!e || e.kind === 'person') return false;
    const at = e.hq || e, city = at.c && Number.isFinite(at.lat) && Number.isFinite(at.lon) ? at : null;
    const go = () => zoom(e) || !!(city && typeof window.zoomToFunderCity === 'function' && window.zoomToFunderCity(city, spaces));
    if (LIST.length) return go();
    if (!city) return false;
    load().then(go);
    return true;
  }
  // The funder's own record, as a click on its dot opens it.
  function openRecord(o) {
    const hq = window.atlasHq; if (!hq || typeof window.atlasHqOpen !== 'function') return;
    const go = () => { const e = o.keys.map(k => hq.funderRecord(k)).find(Boolean); if (e) window.atlasHqOpen(Object.assign({}, e, { noLayer: true })); };
    if (hq.loaded()) go(); else hq.ready(go);
  }
  // Pointing at an office shows its lines; the one gone to keeps them until another place is opened (hold, called by index.html).
  let held = null;
  const reach = o => { if (window.atlasHq && window.atlasHq.reachOffice) window.atlasHq.reachOffice(o || held); };
  const hold = o => { if (held === o) return; held = o; reach(null); };
  // An office's pin on the street map: built as a museum's is (index.html, addStreetPin), so its name is placed by the same
  // rules; nothing before its name, and a small square on the place itself where the building is not drawn.
  function pin(o) {
    const el = document.createElement('div'), label = document.createElement('div'), name = document.createElement('span'), dot = document.createElement('div');
    el.className = 'custom-inst-pin office-pin';
    el.dataset.entityId = o.id; el.dataset.name = o.name; el.dataset.kind = o.kind;
    el.style.cssText = 'position:absolute;width:32px;height:32px';
    label.className = 'inst-pin-label'; label.dataset.entityId = o.id; label.dataset.name = o.name;
    label.setAttribute('role', 'button'); label.setAttribute('tabindex', '0'); label.setAttribute('aria-label', o.name + ', funder\u2019s office');
    name.className = 'inst-pin-label-name'; name.textContent = o.name; name.setAttribute('aria-hidden', 'true');
    dot.className = 'office-pin-dot';
    label.append(name); el.append(label, dot);
    const open = ev => { ev.stopPropagation(); openRecord(o); zoom(o); };
    el.addEventListener('click', open);
    label.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); open(ev); } });
    el.addEventListener('pointerenter', () => reach(o));
    el.addEventListener('pointerleave', () => reach(null));
    label.addEventListener('focus', () => reach(o));
    label.addEventListener('blur', () => reach(null));
    return el;
  }
  window.atlasOffices = {
    load, of, zoom, goIn, pin, hold,
    byId: id => byIdMap.get(String(id)) || null,
    within: (w, s, e, n) => LIST.filter(o => o.lat >= s && o.lat <= n && (w <= e ? o.lon >= w && o.lon <= e : o.lon >= w || o.lon <= e)),
    all: () => LIST
  };
  // After the first screen: nothing on it needs the offices.
  const later = () => setTimeout(load, 1500);
  if (document.readyState === 'complete') later(); else window.addEventListener('load', later, { once: true });
})();
