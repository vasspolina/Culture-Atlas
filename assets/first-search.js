// A search on the first screen for a museum, a space or a funder by name (user, 30 Nov 2026: "Let visitors search by
// institution or funder from the first screen"). The chat's box asks a question; this one opens a record. It sits under the
// greeting's opening lines (assets/intro-narration.js), in the desktop column and in the phone's chat drawer, and goes
// with the greeting when the first question is asked.
//
// Spaces come from ALL_INSTITUTIONS (name and aliases). Funders come from the funding maps (assets/layers.js,
// atlasHq.funderList), which are fetched when the box first takes focus, so the first screen loads nothing more.
// A choice opens the record, and the address bar then carries its permanent link (assets/permalinks.js).
(function () {
  'use strict';
  var g = function (n) { try { return (0, eval)(n); } catch (_) { return undefined; } };
  var hq = function () { return window.atlasHq; };
  var MAX = 8;
  var norm = function (s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };

  var spaces = null, funders = null, funderWait = [];
  function spaceIndex() {
    if (spaces) return spaces;
    var all = g('ALL_INSTITUTIONS') || [];
    spaces = all.filter(function (i) { return i && i.name && i.id; }).map(function (i) {
      return { i: i, n: norm(i.name), a: norm([].concat(i.aliases || []).join(' | ')) };
    });
    return spaces;
  }
  function loadFunders() {
    if (funders || !hq() || !hq().ready) return;
    if (funderWait.loading) return;
    funderWait.loading = true;
    hq().ready(function () {
      funders = hq().funderList().map(function (f) { return { f: f, n: norm(f.name) }; });
      funderWait.splice(0).forEach(function (cb) { cb(); });
    });
  }
  // Lower is better: the whole name, the start of it, the start of a word in it or an alias, anywhere in it.
  function score(n, a, q) {
    if (n === q) return 0;
    if (n.indexOf(q) === 0) return 1;
    if (n.indexOf(' ' + q) >= 0 || (a && a.indexOf(q) >= 0)) return 2;
    if (q.length > 2 && n.indexOf(q) >= 0) return 3;
    return -1;
  }
  function find(text) {
    var q = norm(text).trim();
    if (!q) return [];
    var out = [];
    spaceIndex().forEach(function (x) {
      var s = score(x.n, x.a, q);
      if (s >= 0) out.push({ kind: 'space', s: s, x: x.i, label: x.i.name, sub: [x.i.city, x.i.country].filter(Boolean).join(', '), w: 0 });
    });
    (funders || []).forEach(function (x) {
      var s = score(x.n, '', q);
      if (s < 0) return;
      var kind = hq().kindLabel({ kind: 'org', k: x.f.k }) || 'Funder';
      out.push({ kind: 'funder', s: s, x: x.f, label: x.f.name, sub: kind + ', ' + x.f.n + (x.f.n === 1 ? ' museum' : ' museums'), w: x.f.n });
    });
    out.sort(function (a, b) { return a.s - b.s || b.w - a.w || a.label.localeCompare(b.label); });
    return out.slice(0, MAX);
  }

  function choose(it) {
    if (it.kind === 'space') {
      var sel = g('selectInstitution');
      if (typeof sel === 'function') sel(it.x, true);
    } else {
      var go = function () { var r = hq().funderRecord(it.x.key); if (r && typeof window.atlasHqOpen === 'function') window.atlasHqOpen(r); };
      if (!hq().loaded()) hq().ready(go); else go();
    }
  }

  var made = 0;
  function build() {
    var k = ++made;
    var box = document.createElement('div');
    box.className = 'first-search';
    box.setAttribute('role', 'search');
    box.innerHTML =
      '<label class="sr-only" for="firstSearch' + k + '">Search museums, spaces and funders by name</label>' +
      '<input id="firstSearch' + k + '" type="search" autocomplete="off" spellcheck="false" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="firstSearchList' + k + '" placeholder="Search a museum, space or funder">' +
      '<ul id="firstSearchList' + k + '" class="first-search-list" role="listbox" aria-label="Museums, spaces and funders" hidden></ul>' +
      '<p class="first-search-none" aria-live="polite"></p>';
    var input = box.querySelector('input'), list = box.querySelector('ul'), none = box.querySelector('.first-search-none');
    var items = [], active = -1;

    function mark(n) {
      active = n;
      Array.prototype.forEach.call(list.children, function (li, j) { li.setAttribute('aria-selected', String(j === n)); });
      if (n >= 0) input.setAttribute('aria-activedescendant', list.children[n].id); else input.removeAttribute('aria-activedescendant');
    }
    function show(on) { list.hidden = !on; input.setAttribute('aria-expanded', String(on)); }
    function render() {
      var q = input.value.trim();
      items = find(q);
      list.innerHTML = '';
      items.forEach(function (it, j) {
        var li = document.createElement('li');
        li.id = 'firstSearch' + k + 'o' + j;
        li.setAttribute('role', 'option');
        li.className = 'first-search-opt is-' + it.kind;
        li.innerHTML = '<span class="fs-kind"></span><span class="fs-label"></span><span class="fs-sub"></span>';
        li.querySelector('.fs-kind').textContent = it.kind === 'space' ? 'Space' : 'Funder';
        li.querySelector('.fs-label').textContent = it.label;
        li.querySelector('.fs-sub').textContent = it.sub;
        li.addEventListener('mousedown', function (e) { e.preventDefault(); });
        li.addEventListener('click', function () { pick(it); });
        li.addEventListener('mousemove', function () { mark(j); });
        list.appendChild(li);
      });
      mark(items.length ? 0 : -1);
      show(items.length > 0);
      var waiting = q && !funders;
      none.textContent = q && !items.length ? (waiting ? 'Looking through the funders…' : 'No museum, space or funder by that name.') : '';
    }
    function pick(it) {
      show(false);
      input.value = '';
      none.textContent = '';
      input.blur();
      choose(it);
    }
    input.addEventListener('focus', function () { loadFunders(); if (input.value.trim()) render(); });
    input.addEventListener('input', function () {
      if (!funders) { loadFunders(); funderWait.push(function () { if (box.isConnected && input.value.trim()) render(); }); }
      render();
    });
    input.addEventListener('blur', function () { setTimeout(function () { show(false); }, 120); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' && items.length) { e.preventDefault(); show(true); mark((active + 1) % items.length); }
      else if (e.key === 'ArrowUp' && items.length) { e.preventDefault(); mark((active - 1 + items.length) % items.length); }
      else if (e.key === 'Enter') { e.preventDefault(); if (active >= 0 && items[active]) pick(items[active]); }
      else if (e.key === 'Escape') { if (!list.hidden) { e.stopPropagation(); show(false); } }
    });
    return box;
  }

  // For the phone's first screen, the map's box (assets/phone-maps.js): a funder's whole name typed there opens its record,
  // as a space's does. atlasFindFunder answers once the funding maps are in, and null before.
  window.atlasLoadFunders = loadFunders;
  window.atlasFindFunder = function (text) {
    var hit = funders ? find(text).filter(function (x) { return x.kind === 'funder' && x.s === 0; })[0] : null;
    return hit ? { key: hit.x.key, open: function () { choose(hit); } } : null;
  };

  // Called by index.html's initCuratorConversation after the opening lines go in.
  window.atlasFirstSearch = function () {
    ['curatorHeroGreeting', 'curatorDrawerGreeting'].forEach(function (id) {
      var host = document.getElementById(id);
      if (!host || host.querySelector('.first-search')) return;
      var after = host.querySelector('.intro-narration') || host.querySelector('h1');
      var box = build();
      if (after && after.nextSibling) host.insertBefore(box, after.nextSibling); else host.appendChild(box);
    });
  };
})();
