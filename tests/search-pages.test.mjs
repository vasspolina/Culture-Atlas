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
const FOLDERS = ['spaces', 'funders', 'countries', 'cities', 'topics', 'studies'];
const pages = (d) => readdirSync(join(out, d)).filter((f) => f.endsWith('.html')).map((f) => `${d}/${f}`);

test('every link between the pages leads to a page', () => {
  const broken = new Set();
  for (const p of FOLDERS.flatMap(pages)) {
    for (const [, href] of readFileSync(join(out, p), 'utf8').matchAll(/<a href="((?:\.\.\/(?:spaces|funders|countries|cities|topics|studies)\/)?[\w-]+\.html)"/g)) {
      if (!existsSync(join(out, p, '..', href))) broken.add(`${p} -> ${href}`);
    }
  }
  assert.deepEqual([...broken].slice(0, 10), []);
});

test('the sitemap lists each page once, and every structured-data block parses', () => {
  const locs = [...readFileSync(join(out, 'sitemap.xml'), 'utf8').matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  assert.equal(new Set(locs).size, locs.length);
  for (const p of FOLDERS.flatMap(pages)) {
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

test('a topic page gives each space it lists a sentence from that space\'s own record', () => {
  const text = (s) => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#x27;/g, "'");
  const records = new Map();
  for (const x of JSON.parse(readFileSync(join(root, 'institutions.json'), 'utf8'))) {
    records.set(x.name, (records.get(x.name) || '') + JSON.stringify([x.why_flagged, x.watch, x.funding, x.details?.red_flags]).replace(/\\"/g, '"').replace(/\s+/g, ' '));
  }
  let n = 0;
  for (const p of pages('topics').filter((f) => !f.endsWith('/index.html'))) {
    for (const [, name, rest] of readFileSync(join(out, p), 'utf8').matchAll(/<li><a href="\.\.\/spaces\/[^"]+">([^<]+)<\/a>([^<]*)<\/li>/g)) {
      // ", Singapore, Singapore. Casino operator.": the line follows the first full stop after the place.
      const last = text(rest).replace(/^, .*?\. /, '').trim().slice(-40);
      assert.ok(last.length > 5 && records.get(text(name))?.includes(last), `${p}: ${name}: ${last}`);
      n += 1;
    }
  }
  assert.ok(n > 500, `${n} lines`);
});

test('no topic page is made for flags that say too little on their own', () => {
  const all = pages('topics').join(' ');
  assert.ok(!/epstein|campaign/i.test(all), all);
});

test('every page has its own title and a description', () => {
  const seen = new Map();
  for (const p of ['countries', 'cities', 'topics'].flatMap(pages)) {
    const html = readFileSync(join(out, p), 'utf8');
    const title = /<title>([^<]+)<\/title>/.exec(html)[1];
    assert.ok(!seen.has(title), `${p} and ${seen.get(title)}: ${title}`);
    seen.set(title, p);
    assert.ok(/<meta name="description" content="[^"]{40,}"/.test(html), p);
  }
});

test('the page hashes cover the sitemap\'s generated pages', () => {
  const hashes = JSON.parse(readFileSync(join(out, 'page-hashes.json'), 'utf8'));
  for (const u of ['spaces/', 'cities/london-uk.html', 'topics/tobacco.html']) assert.match(hashes[`https://leavingitonthetable.com/${u}`], /^[0-9a-f]{12}$/);
});

test('every study can be read without JavaScript, on its own page and from the list', () => {
  const list = readFileSync(join(out, 'studies.html'), 'utf8');
  for (const s of JSON.parse(readFileSync(join(root, 'assets/studies.json'), 'utf8'))) {
    const href = new RegExp(`<a href="([^"]+)" data-study="${s.key}"`).exec(list)?.[1];
    assert.ok(href, `studies.html lists ${s.key}`);
    if (href === 'moma-money-map.html') continue;
    const html = readFileSync(join(out, href), 'utf8');
    const rows = s.tables.reduce((n, t) => n + t.rows.length, 0);
    assert.equal((html.match(/<tr><td data-h/g) || []).length, rows, `${s.key} has all its rows`);
    assert.ok(!/\[&#x27;|\[<a|\['/.test(html), `${s.key} shows its sources as links, not as code`);
  }
});

test('only records with the Epstein flag point to the Epstein study', () => {
  const flagged = new Set(JSON.parse(readFileSync(join(root, 'institutions.json'), 'utf8'))
    .filter((x) => (x.flags || []).includes('Epstein-linked')).map((x) => x.name.replace(/&/g, '&amp;').replace(/'/g, '&#x27;')));
  let n = 0;
  for (const p of pages('spaces')) {
    const html = readFileSync(join(out, p), 'utf8');
    if (!html.includes('href="../studies/epstein.html"')) continue;
    n++;
    assert.ok(flagged.has(/<h1>Who funds (?:the )?(.+)\?<\/h1>/.exec(html)[1]), p);
  }
  assert.ok(n > 20, `${n} pages`);
});

test('the head of a space page reads as a sentence, and a flag says why it is there', () => {
  const html = readFileSync(join(out, 'spaces/national-museum-of-denmark.html'), 'utf8');
  assert.ok(html.includes('<h1>Who funds the National Museum of Denmark?</h1>'));
  assert.ok(html.includes('<p class="lead">Half public: '), 'the verdict does not repeat the name');
  assert.match(html, /aria-label="Flags">.*<\/ul>\n    <p>Augustinus Fonden/);
  for (const p of pages('spaces')) assert.ok(!/<h1>Who funds the (?:The |[A-Z]{2})/.test(readFileSync(join(out, p), 'utf8')), p);
});
