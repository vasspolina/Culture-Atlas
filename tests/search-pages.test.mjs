// The static pages search engines read (tools/build_space_pages.py): built once into a temporary folder, then checked for
// links that lead nowhere, addresses missing from the sitemap, and people who should have no funder page.
import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdtempSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('..', import.meta.url));
let out;
before(() => {
  out = mkdtempSync(join(tmpdir(), 'atlas-pages-'));
  for (const f of ['index.html', 'studies.html']) copyFileSync(join(root, f), join(out, f));
  execFileSync('python3', [join(root, 'tools/build_space_pages.py'), out]);
});
after(() => rmSync(out, { recursive: true, force: true }));
const pages = (d) => readdirSync(join(out, d)).filter((f) => f.endsWith('.html')).map((f) => `${d}/${f}`);

test('every link between the pages leads to a page', () => {
  const broken = new Set();
  for (const p of [...pages('spaces'), ...pages('funders'), ...pages('countries')]) {
    for (const [, href] of readFileSync(join(out, p), 'utf8').matchAll(/<a href="((?:\.\.\/(?:spaces|funders|countries)\/)?[\w-]+\.html)"/g)) {
      if (!existsSync(join(out, p, '..', href))) broken.add(`${p} -> ${href}`);
    }
  }
  assert.deepEqual([...broken].slice(0, 10), []);
});

test('the sitemap lists each page once, and every structured-data block parses', () => {
  const locs = [...readFileSync(join(out, 'sitemap.xml'), 'utf8').matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  assert.equal(new Set(locs).size, locs.length);
  for (const p of [...pages('funders'), ...pages('countries'), ...pages('spaces')]) {
    const html = readFileSync(join(out, p), 'utf8');
    if (html.includes('http-equiv="refresh"')) continue;
    if (!p.endsWith('/index.html')) assert.ok(locs.includes(`https://leavingitonthetable.com/${p}`), `${p} is in the sitemap`);
    JSON.parse(/<script type="application\/ld\+json">(.+?)<\/script>/.exec(html)[1]);
  }
});

test('organisations get a funder page and people do not', () => {
  const have = new Set(readdirSync(join(out, 'funders')));
  for (const f of ['ford-foundation.html', 'bank-of-america-corporation.html', 'government-of-canada.html']) assert.ok(have.has(f), f);
  for (const f of ['jeff-bezos.html', 'michael-audain.html', 'warren-kanders.html']) assert.ok(!have.has(f), f);
});

test('the front page states the number of records there are', () => {
  const n = JSON.parse(readFileSync(join(root, 'institutions.json'), 'utf8')).length.toLocaleString('en-US');
  assert.ok(readFileSync(join(out, 'index.html'), 'utf8').includes(`Who funds ${n} museums, galleries and art spaces`));
});
