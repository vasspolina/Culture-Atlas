// assets/typeset.js: the pass meets its own output again when a node is split or redrawn, so setting a text twice
// must give what setting it once gives. A quotation inside a quotation used to lose its level on the second pass.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

// The file holds other page passes after the typesetter (title sizes, weights) that measure a drawn page; only the
// first one, which sets window.typeset, is loaded here.
const FILE = fs.readFileSync(new URL('../assets/typeset.js', import.meta.url), 'utf8');
const END = FILE.indexOf('})();', FILE.indexOf('window.typeset = typeset;'));
assert.ok(END > 0, 'the typesetter section of assets/typeset.js was not found');
const SRC = FILE.slice(0, END + 5);

function load() {
  const window = { addEventListener() {} };
  const document = {
    readyState: 'loading', addEventListener() {}, documentElement: { lang: 'en' }, body: {},
    getElementById() { return null; }, querySelectorAll() { return []; },
  };
  const ctx = { window, document, setTimeout() { return 0; }, clearTimeout() {}, MutationObserver: function () { this.observe = () => {}; }, NodeFilter: {}, getComputedStyle() { return {}; } };
  vm.runInNewContext(SRC, ctx);
  return window.typeset;
}
const typeset = load();

const NESTED = [
  'Knock LA, "\'Affordable\' Artist Living: The Plight of the Hollywood Arts Collective" (23 June 2025): tenants were told.',
  'She wrote "the board called it \'a gift\' and moved on" in the minutes.',
  'The paper said "it\'s what the artists\' union called \'a sham\'" on Monday.',
];

test('a quotation inside a quotation takes the inner marks', () => {
  assert.equal(typeset(NESTED[0]).slice(10, 37), '‘“Affordable” Artist Living');
  assert.match(typeset(NESTED[1]), /‘the board called it “a gift” and moved on’/);
});

test('setting a text twice changes nothing', () => {
  const plain = [
    'He called it "a record" of the scene.',
    'The 1965-70 files, 10:00-18:00, e.g. the \'90s and the artists\' rooms.',
    'It said "not stated," and no more.',
  ];
  for (const s of NESTED.concat(plain)) {
    const once = typeset(s);
    assert.equal(typeset(once), once, s);
  }
});

test('German keeps its inner marks on a second pass', () => {
  const once = '„Er sagte ‚Nein‘ und ging“.';
  assert.equal(typeset(once, 'de'), once);
});
