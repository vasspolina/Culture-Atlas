import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const ctx = {};
vm.runInNewContext(readFileSync(new URL('../assets/critic-answer.js', import.meta.url), 'utf8'), ctx);
const { has, parts, asksOnly } = ctx.AtlasCritics;
const records = JSON.parse(readFileSync(new URL('../institutions.json', import.meta.url), 'utf8'));
const byId = (id) => records.find(r => r.id === id);

test('a question about critics alone is the page\'s; one that also asks about money is the model\'s', () => {
  assert.equal(asksOnly('What do critics say about the Guggenheim Bilbao?'), true);
  assert.equal(asksOnly('any reviews of this museum?'), true);
  assert.equal(asksOnly('Who funds it and what do critics say?'), false);
  assert.equal(asksOnly('what critical theory applies here'), false);
  assert.equal(asksOnly('Who funds MoMA?'), false);
});

test('the answer is the record\'s own pieces: outlet, title, link and points', () => {
  const p = parts(byId('guggenheim-bilbao-bilbao'));
  assert.ok(p.overall.length > 10);
  assert.ok(p.items.length >= 1);
  const first = p.items[0];
  assert.equal(first.outlet, 'The Art Newspaper');
  assert.match(first.url, /^https:\/\/www\.theartnewspaper\.com\//);
  assert.ok(first.title && first.points.length);
});

test('a long list is cut and says how many are left; the critics note comes with it', () => {
  const moma = byId('moma-the-museum-of-modern-art');
  const p = parts(moma, 2);
  assert.equal(p.items.length, 2);
  assert.equal(p.more, moma.details.press.items.length - 2);
  assert.match(p.note, /Kukuljevic/);
});

test('a record with no piece and no critic has nothing to print', () => {
  assert.equal(has({ name: 'X', details: { press: { items: [] } } }), false);
  assert.equal(has({ name: 'X' }), false);
  assert.equal(has({ critique_note: 'A. Critic, Title (e-flux, 2024): argues the point.' }), true);
  assert.equal(has({ details: { press: { items: [{ outlet: 'Frieze', title: '', points: [] }] } } }), false);
});

test('every record with press pieces yields at least one printable piece', () => {
  const withPress = records.filter(r => ((r.details || {}).press || {}).items?.length);
  assert.ok(withPress.length > 600);
  const empty = withPress.filter(r => !parts(r).items.length).map(r => r.id);
  assert.deepEqual(empty, []);
});
