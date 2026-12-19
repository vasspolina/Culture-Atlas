// The five dimensions of a funder's influence (user, 6 Dec 2026: "Project text first and then five dimensions"), read from
// the data the Influence map already holds. A funder gets no single influence score: picked on the map, it can be read
// through five lenses, each a different question about the same money.
//
//   reach       Financial reach            how much money goes where: its museums, their cities and countries
//   selection   Cultural selection         what kinds of culture it supports: the art its museums show
//   dependence  Institutional dependence   how much recipients rely on it: museums where it is the only funder on
//                                          record, and museums it gave to in more than one year
//   power       Decision-making power      who decides how the money is used: a board seat, its name, a building,
//                                          a show it paid for, and the other things the ledger says came with the money
//   network     Network formation          who becomes connected through it: the governments and officials the
//                                          records say it reached through a museum
//
// A lens is offered only where the records hold something for it (user, Nov 2026: no rows that carry no information).
// Nothing here is inferred: every count is of ledger ties or funding-map links, each with its record and source.
//
// Pure functions, no DOM: assets/influence-mode.js draws the lenses, and tests/influence-lenses.test.mjs loads this file
// in Node.
(function (root) {
  'use strict';

  var LENSES = [
    { key: 'reach', label: 'Reach', title: 'Financial reach' },
    { key: 'selection', label: 'Selection', title: 'Cultural selection' },
    { key: 'dependence', label: 'Dependence', title: 'Institutional dependence' },
    { key: 'power', label: 'Power', title: 'Decision-making power' },
    { key: 'network', label: 'Network', title: 'Network formation' }
  ];

  // What came with the money that gives a funder a say, in the ledger's own order. Money alone gives none.
  var POWER_KINDS = ['seat', 'name', 'status', 'programme', 'building', 'access', 'silence', 'licence', 'tax'];

  function yearOf(t) { var m = String((t && t.date) || '').match(/\b(1[89]|20)\d\d\b/); return m ? +m[0] : null; }
  function byName(a, b) { return String(a.name).localeCompare(String(b.name)); }

  // spaces: Map id -> { name } (the funder's museums on the map); insts: Map id -> record with city and country.
  function reachOf(spaces, insts) {
    var cities = new Set(), countries = new Map();
    spaces.forEach(function (x, id) {
      var i = insts.get(id); if (!i) return;
      if (i.city) cities.add(i.city + '|' + (i.country || ''));
      if (i.country) countries.set(i.country, (countries.get(i.country) || 0) + 1);
    });
    var top = Array.from(countries.entries()).sort(function (a, b) { return b[1] - a[1] || a[0].localeCompare(b[0]); });
    return { museums: spaces.size, cities: cities.size, countries: top };
  }

  // funderCount: Map id -> how many funders on the map reach that museum. A museum where this funder is the only one on
  // record, and a museum its ledger dates gifts to in two or more different years.
  function dependenceOf(ties, spaces, funderCount) {
    var sole = [], years = new Map();
    spaces.forEach(function (x, id) { if ((funderCount.get(id) || 0) === 1) sole.push({ id: id, name: x.name }); });
    (ties || []).forEach(function (t) {
      var y = yearOf(t); if (y == null || !spaces.has(t.space)) return;
      if (!years.has(t.space)) years.set(t.space, { id: t.space, name: t.space_name, years: new Set() });
      years.get(t.space).years.add(y);
    });
    var repeat = Array.from(years.values()).filter(function (r) { return r.years.size > 1; })
      .map(function (r) { var ys = Array.from(r.years).sort(); return { id: r.id, name: r.name, first: ys[0], last: ys[ys.length - 1], count: ys.length }; });
    sole.sort(byName); repeat.sort(byName);
    return { sole: sole, repeat: repeat, ids: new Set(sole.map(function (x) { return x.id; }).concat(repeat.map(function (x) { return x.id; }))) };
  }

  // Each kind of say the ledger records, with the museums that gave it.
  function powerOf(ties) {
    var by = new Map();
    (ties || []).forEach(function (t) {
      (t.kinds || []).forEach(function (k) {
        if (POWER_KINDS.indexOf(k) < 0) return;
        if (!by.has(k)) by.set(k, new Map());
        by.get(k).set(t.space, { id: t.space, name: t.space_name });
      });
    });
    var groups = POWER_KINDS.filter(function (k) { return by.has(k); })
      .map(function (k) { return { kind: k, spaces: Array.from(by.get(k).values()).sort(byName) }; });
    var ids = new Set();
    groups.forEach(function (g) { g.spaces.forEach(function (s) { ids.add(s.id); }); });
    return { groups: groups, ids: ids };
  }

  // The governments and officials the records say the funder reached through a museum (a tie's links), one line each.
  function networkOf(ties) {
    var lines = [], seen = new Set();
    (ties || []).forEach(function (t) {
      (t.links || []).forEach(function (l) {
        var k = t.space + '|' + l.text; if (!l.text || seen.has(k)) return; seen.add(k);
        lines.push({ id: t.space, name: t.space_name, measure: l.measure, gov: l.gov || '', text: l.text, source: l.source || '' });
      });
    });
    var govs = Array.from(new Set(lines.map(function (x) { return x.gov; }).filter(Boolean))).sort();
    return { lines: lines, govs: govs, ids: new Set(lines.map(function (x) { return x.id; })) };
  }

  // The lenses that have something to show for this funder, Reach always first.
  // art: the funder's art groups (Map key -> list), or null.
  function available(r) {
    var has = {
      reach: r.reach && r.reach.museums > 0,
      selection: !!(r.art && Array.from(r.art.keys()).some(function (k) { return k !== 'none'; })),
      dependence: !!(r.dependence && r.dependence.ids.size),
      power: !!(r.power && r.power.groups.length),
      network: !!(r.network && r.network.lines.length)
    };
    return LENSES.filter(function (l) { return has[l.key]; });
  }

  var api = { LENSES: LENSES, POWER_KINDS: POWER_KINDS, reachOf: reachOf, dependenceOf: dependenceOf, powerOf: powerOf, networkOf: networkOf, available: available };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.AtlasLenses = api;
})(typeof window !== 'undefined' ? window : globalThis);
