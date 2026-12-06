// The five dimensions of a funder's influence (assets/influence-lenses.js; user, 6 Dec 2026: "then five dimensions"):
// each lens counts only what the ledger and the funding maps hold, and a lens with nothing to show is not offered.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';

createRequire(import.meta.url)('../assets/influence-lenses.js');
const L = globalThis.AtlasLenses;
const read = (p) => JSON.parse(readFileSync(new URL('../' + p, import.meta.url), 'utf8'));

const ties = [
  { space: 'a', space_name: 'Alpha', kinds: ['seat', 'money'], date: '2015' },
  { space: 'a', space_name: 'Alpha', kinds: ['name'], date: '2021-03' },
  { space: 'b', space_name: 'Beta', kinds: ['money'], date: '2019', links: [{ measure: 'other', gov: 'Mexico', text: 'The president opened the show.', source: 'https://example.org' }] },
  { space: 'c', space_name: 'Gamma', kinds: [], protest: true, date: '' }
];
const spaces = new Map([['a', { name: 'Alpha' }], ['b', { name: 'Beta' }], ['c', { name: 'Gamma' }]]);
const insts = new Map([['a', { city: 'Paris', country: 'France' }], ['b', { city: 'Lyon', country: 'France' }], ['c', { city: 'Madrid', country: 'Spain' }]]);

test('reach counts museums, cities and countries, the largest country first', () => {
  const r = L.reachOf(spaces, insts);
  assert.equal(r.museums, 3); assert.equal(r.cities, 3);
  assert.deepEqual(r.countries, [['France', 2], ['Spain', 1]]);
});

test('dependence: the only funder on record, and gifts in more than one year', () => {
  const d = L.dependenceOf(ties, spaces, new Map([['a', 3], ['b', 1], ['c', 2]]));
  assert.deepEqual(d.sole.map(x => x.id), ['b']);
  assert.deepEqual(d.repeat.map(x => [x.id, x.first, x.last]), [['a', 2015, 2021]]);
  assert.deepEqual([...d.ids].sort(), ['a', 'b']);
});

test('power keeps what came with the money, never money alone', () => {
  const p = L.powerOf(ties);
  assert.deepEqual(p.groups.map(g => g.kind), ['seat', 'name']);
  assert.ok(!p.groups.some(g => g.kind === 'money'));
});

test('network lists the governments reached through a museum', () => {
  const n = L.networkOf(ties);
  assert.deepEqual(n.govs, ['Mexico']);
  assert.equal(n.lines.length, 1);
});

test('a lens with nothing to show is not offered; Reach comes first', () => {
  const none = L.available({ reach: L.reachOf(spaces, insts), art: null, dependence: L.dependenceOf([], spaces, new Map([['a', 2], ['b', 2], ['c', 2]])), power: L.powerOf([]), network: L.networkOf([]) });
  assert.deepEqual(none.map(l => l.key), ['reach']);
  const all = L.available({ reach: L.reachOf(spaces, insts), art: new Map([['modern', [{ id: 'a' }]]]), dependence: L.dependenceOf(ties, spaces, new Map([['b', 1]])), power: L.powerOf(ties), network: L.networkOf(ties) });
  assert.deepEqual(all.map(l => l.key), ['reach', 'selection', 'dependence', 'power', 'network']);
});

test('every kind Power reads is a kind the ledger knows', () => {
  const kinds = new Set(read('assets/influence.json').kinds.map(k => k.key));
  L.POWER_KINDS.forEach(k => assert.ok(kinds.has(k), k));
});
