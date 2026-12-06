// Where the atlas opens (assets/landing.js; user, 6 Dec 2026: "Switch influence map and museums", "So it lands on
// influence map"). A plain address opens on the Influence map. These tests hold the other half of the rule: an address
// that names something of the museums' still opens on the museums, so no link made before the change lands elsewhere.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
createRequire(import.meta.url)('../assets/landing.js');
// The file registers itself on globalThis in Node (package.json is type: module, so module.exports is not set there).
const { landingView } = globalThis.AtlasLanding;

const read = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');

test('a plain address opens on the Influence map', () => {
  for (const s of ['', '?', undefined, null, '?debug', '?lines', '?utm_source=newsletter']) assert.equal(landingView(s), 'influence', String(s));
});

test('a museum’s record opens on the museums, by its id or by its old name link', () => {
  assert.equal(landingView('?space=british-museum-london'), 'museums');
  assert.equal(landingView('?inst=Tate%20Modern'), 'museums');
  assert.equal(landingView('?inst=MoMA&building=1'), 'museums');
  // An empty value names nothing.
  assert.equal(landingView('?space='), 'influence');
});

test('the museums asked for by name open on the museums', () => {
  assert.equal(landingView('?mode=museums'), 'museums');
  assert.equal(landingView('?mode=Museums'), 'museums');
  assert.equal(landingView('?museums'), 'museums');
});

test('Gossip mode and the Share information form open on the museums, as they did', () => {
  for (const s of ['?mode=gossip', '?gossip=1', '?gossip=true', '?mode=whistleblower', '?whistleblower=1', '?intake=1']) assert.equal(landingView(s), 'museums', s);
  // The page turns Gossip mode on only for 1 or true, so nothing else is a reason to leave the Influence map.
  assert.equal(landingView('?gossip=0'), 'influence');
});

test('the Influence map asked for by name wins over the rest', () => {
  for (const s of ['?mode=influence', '?influence', '?money', '?influence=1']) assert.equal(landingView(s), 'influence', s);
  // A funding relationship opened from the map keeps ?money beside its space (assets/permalinks.js).
  assert.equal(landingView('?money&space=tate-modern&funder=bp'), 'influence');
  assert.equal(landingView('?mode=influence&space=tate-modern'), 'influence');
});

test('a funder’s record alone opens on the Influence map, and a funding relationship on the museums', () => {
  assert.equal(landingView('?funder=sackler'), 'influence');
  assert.equal(landingView('?space=tate-modern&funder=sackler'), 'museums');
});

// The pages that link into the atlas: each link lands where its words say.
test('the front page’s links land where they say', () => {
  const intro = read('intro.html');
  const href = (label) => { const m = new RegExp('<a class="act" href="([^"]+)"[^>]*>' + label + '</a>').exec(intro); assert.ok(m, 'no link: ' + label); return m[1].replace(/^\.\//, ''); };
  assert.equal(landingView(href('The globe')), 'museums');
  assert.equal(landingView(href('Influence map')), 'influence');
  assert.equal(landingView(href('Gossip mode')), 'museums');
});

test('the page loads the rule before the script that acts on it, and nothing else switches the map at load', () => {
  const page = read('index.html');
  const rule = page.indexOf('assets/landing.js'), mode = page.indexOf('assets/influence-mode.js');
  assert.ok(rule > 0 && mode > rule, 'landing.js is loaded before influence-mode.js');
  // The old ?mode=influence handler called the switch with no argument, which would now turn the map off again.
  assert.doesNotMatch(page, /targetMode === 'influence'/);
  assert.match(read('assets/influence-mode.js'), /AtlasLanding\.landingView\(location\.search\)/);
  assert.match(read('sw.js'), /'\.\/assets\/landing\.js'/);
});
