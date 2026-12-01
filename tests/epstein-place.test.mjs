import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

// An Epstein record sits on the space it is about. VISUAL in Carlow once held Leon Black's $48 million gift to Dartmouth's
// Black Family Visual Arts Center and David Ross's record from New York's School of Visual Arts, matched on the word
// "visual"; M+ held 24 records about MIT, Harvard, the Met Opera, SFMOMA and others. The chat's Epstein answer and every
// person's card read these records, so a record on the wrong space puts that space under an allegation about another.
// Each record must name its own space somewhere in its text or its source links: the full name, an alias, or a word of
// the name that is not a generic one.
const raw = JSON.parse(readFileSync(new URL('../institutions.json', import.meta.url)));
const ALL = Array.isArray(raw) ? raw : raw.institutions;
const GENERIC = new Set(['museum', 'museums', 'the', 'arts', 'art', 'gallery', 'center', 'centre', 'foundation', 'institute',
  'national', 'contemporary', 'modern', 'visual', 'university', 'school', 'collection', 'house', 'hall', 'theatre', 'theater']);
const fold = s => (s || '').normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase();
const words = s => fold(s).match(/[a-z0-9]+/g) || [];

test('every Epstein record names the space it sits on', () => {
  const wrong = [];
  for (const i of ALL) {
    for (const r of i.epstein_records || []) {
      const text = fold([r.summary, r.tie, r.consequence, ...(r.sources || [])].join(' '));
      const names = [i.name, ...(i.aliases || [])].map(fold);
      const own = [...new Set(names.flatMap(words))].filter(w => w.length > 3 && !GENERIC.has(w));
      if (names.some(n => text.includes(n)) || own.some(w => text.includes(w))) continue;
      wrong.push(`${i.id}: ${r.person}`);
    }
  }
  assert.deepEqual(wrong, []);
});

test('VISUAL and M+ carry no Epstein records or flag', () => {
  for (const id of ['visual', 'm-hong-kong']) {
    const i = ALL.find(x => x.id === id);
    assert.equal((i.epstein_records || []).length, 0, id);
    assert.ok(!(i.flags || []).includes('Epstein-linked'), id);
  }
});
