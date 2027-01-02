// The record rules as contracts: each rule for record text is stated once here and checked against every record, in both
// places a record is shown, the Details rows of the atlas (index.html) and the static page of each space
// (tools/build_space_pages.py). A second renderer that drifts from the page's rules fails here.
//
//   1. No "Unverified:" label in record text.
//   2. A row or line with no information is left out.
//   3. The Bureaucracy chapter reports bureaucratic issues only, and is left out where none is reported.
//   4. The left column of a Details row holds its title and nothing else.
//
// A label that repeats its own line is the fifth rule of this kind; tools/unlabel_repeats.py and tests/repeats.test.mjs hold it.
import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const ALL = JSON.parse(readFileSync(join(ROOT, 'institutions.json'), 'utf8'));
const html = readFileSync(join(ROOT, 'index.html'), 'utf8');

// The page's own row code, lifted out of index.html and run as it is.
const lift = (name, re) => {
  const m = html.match(re);
  if (!m) throw new Error('not found in index.html: ' + name);
  return m[0];
};
const src = [
  lift('proseUnlabel', /const proseUnlabel = .*\n/),
  lift('proseEnd', /const proseEnd = .*\n/),
  lift('proseCap', /const proseCap = .*\n/),
  lift('proseLead', /const proseLead = .*\n/),
  lift('proseLinkList', /function proseLinkList\(urls, max = 3\) \{[\s\S]*?\n    \}\n/),
  lift('proseLinks', /const proseLinks = .*\n/),
  lift('leadUnsaid', /function leadUnsaid\(lead, html, surname\) \{[\s\S]*?\n    \}\n/),
  lift('proseLi', /const proseLi = .*\n/),
  lift('FOLD_WORDS', /const FOLD_WORDS = .*\n/),
  lift('SRC_TAIL', /const SRC_TAIL = .*\n/),
  lift('oneSourcePerRun', /function oneSourcePerRun\(lis\) \{[\s\S]*?\n    \}\n/),
  lift('proseRow', /function proseRow\(title, _sub, lis, opts\) \{[\s\S]*?\n    \}\n/),
  lift('BUREAUCRACY', /const BUREAUCRACY = \{.*\n/),
  lift('proseBureaucracyRow', /function proseBureaucracyRow\(inst\) \{[\s\S]*?\n    \}\n/),
].join('\n');
const ctx = {
  escapeHtml: (t) => String(t == null ? '' : t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;'),
  hostOf: (u) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return ''; } },
};
vm.createContext(ctx);
vm.runInContext(src + '\nthis.api = { proseEnd, proseLi, proseRow, proseBureaucracyRow };', ctx);
const { proseEnd, proseLi, proseRow, proseBureaucracyRow } = ctx.api;

function* strings(v, path = '') {
  if (typeof v === 'string') yield [path, v];
  else if (Array.isArray(v)) for (const [i, x] of v.entries()) yield* strings(x, `${path}[${i}]`);
  else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) yield* strings(x, path ? `${path}.${k}` : k);
}
const LABEL = /Unverified\s*:/;

// The static pages (spaces, funders, countries), built once into a temporary folder as the deploy builds them.
let pages = null;
function staticPages() {
  if (pages) return pages;
  const out = mkdtempSync(join(tmpdir(), 'atlas-pages-'));
  try {
    execFileSync('python3', [join(ROOT, 'tools', 'build_space_pages.py'), out], { stdio: 'pipe' });
    pages = [];
    for (const kind of readdirSync(out, { withFileTypes: true })) {
      if (!kind.isDirectory()) continue;
      for (const f of readdirSync(join(out, kind.name))) {
        if (f.endsWith('.html')) pages.push([`${kind.name}/${f}`, readFileSync(join(out, kind.name, f), 'utf8')]);
      }
    }
  } finally {
    rmSync(out, { recursive: true, force: true });
  }
  return pages;
}

// 1. No "Unverified:" label.
test('rule 1: the atlas sets no record text with an "Unverified:" label', () => {
  const stored = [], shown = [];
  for (const r of ALL) for (const [p, s] of strings(r)) {
    if (!LABEL.test(s)) continue;
    stored.push(p);
    if (LABEL.test(proseEnd(s))) shown.push(`${r.id} ${p}: ${proseEnd(s).slice(0, 120)}`);
  }
  // The label is still stored on the research's lines; were it ever cleaned out of the data this check would pass on nothing.
  assert.deepEqual(shown, []);
  assert.equal(proseEnd('Unverified: a trustee paid for the wing'), 'A trustee paid for the wing.');
  assert.equal(proseEnd('The wing opened in 2019. Unverified: a trustee paid for it.'), 'The wing opened in 2019. A trustee paid for it.');
  assert.equal(proseEnd('Loans: Unverified: a journalist says the museum has a loan.'), 'Loans: A journalist says the museum has a loan.');
  // A sentence about the word is not a label.
  assert.equal(proseEnd('The register lists the gift as unverified.'), 'The register lists the gift as unverified.');
});

test('rule 1: no static page shows an "Unverified:" label', () => {
  assert.ok(staticPages().length > ALL.length / 2, 'the static pages were built');
  const bad = staticPages().filter(([, t]) => LABEL.test(t)).map(([f]) => f);
  assert.deepEqual(bad, []);
});

// 2. No empty rows or lines.
test('rule 2: a Details row with nothing to say is not drawn, and neither is a point with no text', () => {
  assert.equal(proseRow('Accounts', '', []), '');
  assert.equal(proseRow('Accounts', '', ['', null, undefined]), '');
  assert.equal(proseRow('Accounts', 'A line under the title', []), '', 'a title and a subtitle alone are not a row');
  assert.equal(proseLi('Staff:', ''), '');
  assert.equal(proseLi('', ''), '');
  assert.match(proseRow('Accounts', '', [proseLi('', 'Filed in 2025.')]), /<h3 class="d-row-title">Accounts<\/h3>/);
});

test('rule 2: no stored point is only a placeholder', () => {
  // "N/A", "Unknown", "None" and the like, standing where a fact would be. Addresses are checked by the page before they are linked.
  const PLACEHOLDER = /^\s*(n\/?a|none|unknown|not available|not applicable|tbd|tba|null|undefined|no (data|information|info)( available| found)?|\?+)\s*\.?\s*$/i;
  const bad = [];
  for (const r of ALL) for (const [p, s] of strings(r)) if (PLACEHOLDER.test(s)) bad.push(`${r.id} ${p}: ${s}`);
  assert.deepEqual(bad, []);
});

test('rule 2: no static page has an empty element or a heading with nothing under it', () => {
  // A table cell is not in the list: a study's table keeps its cell where a figure cannot be worked out.
  const EMPTY = /<(li|p|dd|dt|h1|h2|h3|ul|ol|dl|section)\b[^>]*>\s*<\/\1>/;
  const BARE = /<\/h2>\s*(<h2\b|<a class="open"|<\/main>)|<\/h3>\s*(<h[23]\b|<a class="open"|<\/main>)/;
  const bad = staticPages().filter(([, t]) => EMPTY.test(t) || BARE.test(t)).map(([f]) => f);
  assert.deepEqual(bad, []);
});

// 3. Bureaucracy only where an issue is reported.
test('rule 3: the Bureaucracy row is drawn only for a record with a reported issue', () => {
  const wrong = [];
  let drawn = 0, facts = 0;
  for (const r of ALL) {
    const reported = !!(r.red_tape && r.red_tape.note);
    const row = proseBureaucracyRow(r);
    if (r.bureaucracy && !reported) facts++;
    if (!!row !== reported) wrong.push(r.id);
    if (row) { drawn++; assert.match(row, /Red tape:/, r.id); }
  }
  assert.deepEqual(wrong, []);
  // Both sides of the rule are met by real records: some with an issue, and far more with administration facts alone.
  assert.ok(drawn > 0 && facts > drawn, `${drawn} rows drawn, ${facts} records with facts and no issue`);
  assert.equal(proseBureaucracyRow({ bureaucracy: { legal_form: 'statutory public body', level: 4, level_basis: '', controls: ['state audit office'] } }), '');
});

test('rule 3: every reported issue says what was reported and where', () => {
  const bad = ALL.filter(r => r.red_tape).filter(r => {
    const t = r.red_tape;
    return !(typeof t.note === 'string' && t.note.trim().split(/\s+/).length >= 8 && /^https?:\/\/\S+$/.test(t.url || ''));
  }).map(r => r.id);
  assert.deepEqual(bad, []);
});

// 4. The left column holds a title only.
test('rule 4: a Details row draws its title and nothing under it', () => {
  const SUB = 'Mixed: state grants and private gifts, a sentence that belongs with the points.';
  const row = proseRow('Funding', SUB, [proseLi('', 'Public grants were DKK 50.3 million.')]);
  assert.ok(!row.includes('Mixed: state grants'), 'the second argument is never drawn');
  const head = row.match(/<div class="d-row-head">([\s\S]*?)<\/div>/);
  assert.ok(head, 'the row has a head');
  assert.equal(head[1], '<h3 class="d-row-title">Funding</h3>');
});

test('rule 4: a heading stored on a record is a title, not a sentence', () => {
  // The headings of the flagged rows are the only titles that come from the data. A title has no closing full stop
  // and stays short; the longest on record runs to 19 words.
  const bad = [];
  for (const r of ALL) for (const f of (r.details && r.details.red_flags) || []) {
    if (!f || typeof f !== 'object') continue;
    const h = String(f.heading || '').trim();
    if (!h || /[.:…]$/.test(h) || h.split(/\s+/).length > 20) bad.push(`${r.id}: ${h}`);
    if (!(f.points || []).some(p => typeof p === 'string' && p.trim())) bad.push(`${r.id}: "${h}" has no point under it`);
  }
  assert.deepEqual(bad, []);
});
