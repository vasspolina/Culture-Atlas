// Where the atlas opens (user, 6 Dec 2026: "Switch influence map and museums", then "So it lands on influence map").
// A plain address opens on the Influence map, the funders at their head offices, and the museums are the view a visitor
// switches to. An address that names something of the museums' still opens on them, so no link made before the change
// lands somewhere else than it did:
//
//   ?space=<id>, ?inst=<name>          a museum's record (assets/permalinks.js; studies.html and the static pages link so)
//   ?mode=museums, ?museums            the museums, asked for by name (the front page's "The globe")
//   ?mode=gossip, ?gossip=1            Gossip mode, which tells the museums' stories
//   ?mode=whistleblower, ?whistleblower=1, ?intake=1    the Share information form
//
// ?mode=influence, ?influence and ?money ask for the Influence map and win over the rest, as they did: a funding
// relationship opened from the map keeps ?money beside its ?space=. ?funder=<key> alone is a funder's record and opens on
// the Influence map, where a funder is the subject.
//
// A pure function, no DOM: assets/influence-mode.js asks it once when the page loads, and tests/landing.test.mjs loads
// this file in Node.
(function (root) {
  'use strict';

  function landingView(search) {
    var p;
    try { p = new URLSearchParams(String(search || '')); } catch (e) { return 'influence'; }
    var mode = String(p.get('mode') || '').toLowerCase();
    var yes = function (k) { var v = String(p.get(k) || '').toLowerCase(); return v === '1' || v === 'true'; };
    if (mode === 'influence' || p.has('influence') || p.has('money')) return 'influence';
    if (mode === 'museums' || p.has('museums')) return 'museums';
    if (p.get('space') || p.get('inst')) return 'museums';
    if (mode === 'gossip' || yes('gossip')) return 'museums';
    if (mode === 'whistleblower' || yes('whistleblower') || yes('intake')) return 'museums';
    return 'influence';
  }

  var api = { landingView: landingView };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.AtlasLanding = api;
})(typeof window !== 'undefined' ? window : globalThis);
