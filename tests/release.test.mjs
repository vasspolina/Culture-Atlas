// The page reloads itself when the release it was built as (ATLAS_RELEASE in index.html) differs from the live one
// (CACHE_NAME in sw.js). If the two drift apart, every new tab loads, paints, and loads again, so they must match.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const read = (p) => readFileSync(new URL('../' + p, import.meta.url), 'utf8');

test('index.html and sw.js name the same release', () => {
  const page = /const ATLAS_RELEASE = '([^']+)'/.exec(read('index.html'));
  const worker = /CACHE_NAME\s*=\s*'([^']+)'/.exec(read('sw.js'));
  assert.ok(page && worker, 'both release names are found');
  assert.equal(page[1], worker[1]);
});

// The third number of a release (docs/design.md): the ?v= on the sw.js registration. Release v900 left it at 899.
test('the service worker is registered under the same release', () => {
  const page = /const ATLAS_RELEASE = 'culture-atlas-v(\d+)'/.exec(read('index.html'));
  const registered = /register\('sw\.js\?v=(\d+)'\)/.exec(read('index.html'));
  assert.ok(page && registered, 'both numbers are found');
  assert.equal(registered[1], page[1]);
});

// The service worker keeps the records until their address changes (tools/embed_data.py writes it). An address that does not
// match the file would leave returning readers on old records.
test('the records are addressed by the hash of their contents', () => {
  const hash = createHash('sha256').update(readFileSync(new URL('../assets/institutions.js', import.meta.url))).digest('hex').slice(0, 16);
  for (const file of ['index.html', 'sw.js']) {
    const found = [...read(file).matchAll(/assets\/institutions\.js\?h=([0-9a-f]+)/g)].map((m) => m[1]);
    assert.deepEqual(found, [hash], `${file}: run python3 tools/embed_data.py`);
  }
});
