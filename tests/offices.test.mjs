// A click on a funder ends among buildings (assets/offices.js, goIn), also when it comes before the list of offices has.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const code = readFileSync(new URL('../assets/offices.js', import.meta.url), 'utf8');
const LIST = [{ s: 'acme-paris', n: 'Acme', k: 'corp', c: 'Paris', a: '1 Rue', lat: 48.8, lon: 2.3, keys: ['acme'] }];

function page() {
  const went = [];
  const window = { addEventListener() {}, zoomToOffice: o => { went.push(o.id); return true; }, zoomToFunderCity: at => { went.push(at.c); return true; } };
  const document = { readyState: 'loading', querySelector: () => null, dispatchEvent() {} };
  vm.runInNewContext(code, { window, document, CustomEvent: class {}, setTimeout, fetch: async () => ({ ok: true, json: async () => LIST }) });
  return { went, offices: window.atlasOffices };
}

test('an early click waits for the list and finds the office, with or without a city', async () => {
  for (const e of [{ key: 'acme' }, { key: 'acme', hq: { c: 'Paris', lat: 48.85, lon: 2.35 } }]) {
    const { went, offices } = page();
    offices.goIn(e);
    await offices.load();
    await null;
    assert.deepEqual(went, ['office:acme-paris']);
  }
});

test('a funder with no known office goes to its city; a person goes nowhere', async () => {
  const { went, offices } = page();
  await offices.load();
  assert.equal(offices.goIn({ key: 'other', hq: { c: 'Madrid', lat: 40.4, lon: -3.7 } }), true);
  assert.equal(offices.goIn({ key: 'acme', kind: 'person' }), false);
  assert.deepEqual(went, ['Madrid']);
});
