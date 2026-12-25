// A permanent link for every record (user, 30 Nov 2026: "Give every space and funding relationship a permanent link"; the
// address bar had stayed on the homepage whatever was open, so a record could not be cited).
//
//   ?space=<id>                 a space's record            ?space=british-museum-london
//   ?funder=<key>               a funder's record           ?funder=sackler
//   ?space=<id>&funder=<key>    a funding relationship: the funder's record, opened from that space, which it lists first
//
// The address follows what is open (a new history entry each time, so Back goes to the record before), and a link opens
// what it names. The old ?inst=<name> links still open (index.html reads them) and are rewritten to ?space=. Other
// parameters (?gossip, ?money …) are left as they are. Only keys in the data are written, never words from the page.
(function () {
  const g = n => { try { return (0, eval)(n); } catch (_) { return undefined; } };
  const HOME_TITLE = document.title;
  const OURS = ['space', 'funder', 'inst'];
  let applying = 0, queued = false, first = true;

  const hq = () => window.atlasHq;
  const funderName = key => { const r = hq() && hq().funderRecord && hq().funderRecord(key); return r && r.n ? r.n : ''; };
  // A funder's link keeps the space only when the funder is named on that space: one opened from the map while some other
  // space happens to be selected is not a funding relationship.
  const funds = (key, id) => { const h = hq(); return !!(h && h.spacesOfKey && h.spacesOfKey(key).some(s => s.id === id)); };

  function current() {
    const inst = g('selectedInstitution');
    const space = inst && inst.id ? inst.id : null;
    const funder = typeof window.atlasHqOpenKey === 'function' ? window.atlasHqOpenKey() : null;
    if (funder) return { space: space && funds(funder, space) ? space : null, funder, inst };
    return { space, funder: null, inst };
  }
  function urlFor(s) {
    const p = new URLSearchParams(location.search);
    OURS.forEach(k => p.delete(k));
    if (s.space) p.set('space', s.space);
    if (s.funder) p.set('funder', s.funder);
    const q = p.toString();
    return location.pathname + (q ? '?' + q : '') + location.hash;
  }
  function titleFor(s) {
    const fn = s.funder ? funderName(s.funder) : '';
    const sn = s.inst && s.space ? s.inst.name : '';
    const what = fn && sn ? `${fn} and ${sn}` : fn || sn;
    return what ? `${what} · ${HOME_TITLE}` : HOME_TITLE;
  }
  function sync() {
    queued = false;
    if (applying) return;
    const s = current(), url = urlFor(s);
    const here = location.pathname + location.search + location.hash;
    document.title = titleFor(s);
    if (url === here) { first = false; return; }
    const state = { space: s.space, funder: s.funder };
    if (first) history.replaceState(state, '', url); else history.pushState(state, '', url);
    first = false;
  }
  // A space's record opening closes a funder's first, so the two changes are taken as one.
  function later() { if (!queued) { queued = true; setTimeout(sync, 0); } }
  document.addEventListener('atlas:record', later);

  // Opens what a link names. The funder waits for the funding maps, which its record is built from.
  function open(space, funder) {
    applying++;
    const done = () => setTimeout(() => { applying--; later(); }, 0);
    const all = g('ALL_INSTITUTIONS') || [];
    // An id a record had before it was folded into another (data/duplicates.json) opens the one that stays.
    const inst = space ? all.find(i => i.id === space) || all.find(i => (i.former_ids || []).includes(space)) || null : null;
    const select = g('selectInstitution'), deselect = g('deselectInstitution');
    if (inst && typeof select === 'function') { const cur = g('selectedInstitution'); if (!cur || cur.id !== inst.id) select(inst, true); }
    else if (!space && typeof deselect === 'function' && g('selectedInstitution')) deselect();
    if (!funder) {
      if (typeof window.atlasHqClose === 'function') window.atlasHqClose();
      done();
      return;
    }
    const go = () => {
      const r = hq().funderRecord(funder);
      if (r && typeof window.atlasHqOpen === 'function') window.atlasHqOpen(r);
      done();
    };
    if (hq() && hq().ready && !hq().loaded()) hq().ready(go); else if (hq()) go(); else done();
  }
  window.addEventListener('popstate', () => {
    const p = new URLSearchParams(location.search);
    open(p.get('space'), p.get('funder'));
  });
  const p = new URLSearchParams(location.search);
  if (p.get('space') || p.get('funder')) open(p.get('space'), p.get('funder'));
  else later();   // an ?inst= link index.html has already opened is rewritten to ?space=
})();
