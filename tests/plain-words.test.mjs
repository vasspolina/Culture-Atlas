import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const ctx = {};
vm.runInNewContext(readFileSync(new URL('../assets/plain-words.js', import.meta.url), 'utf8'), ctx);
const { plainText, found } = ctx.AtlasPlainWords;

test('a sentence that is the chatbot talking is dropped', () => {
  assert.equal(plainText('Certainly! Tate is Grade F. BP left in 2016.\n\nI hope this helps! Let me know if you want more.'), 'Tate is Grade F. BP left in 2016.');
  assert.equal(plainText('Great question. The museum is run by the city.'), 'The museum is run by the city.');
});

test('a staged opener goes and the sentence starts at its next word', () => {
  assert.equal(plainText('The state pays 44%. Overall, the rest comes from tickets.'), 'The state pays 44%. The rest comes from tickets.');
  assert.equal(plainText('It is worth noting that BP left in 2016.'), 'BP left in 2016.');
  assert.equal(plainText('- Notably, Leon Black chaired the board.\n- Additionally, he gave $40 million.'), '- Leon Black chaired the board.\n- He gave $40 million.');
});

test('stock verbs and words are put plainly', () => {
  assert.equal(plainText('Critics have highlighted the museum’s role in gentrification.'), 'Critics have pointed to the museum’s role in gentrification.');
  assert.equal(plainText('The report underscores the gap, and the hall serves as a store.'), 'The report shows the gap, and the hall is a store.');
  assert.equal(plainText('A protest over its board members, notably trustee Leon Black.'), 'A protest over its board members, in particular trustee Leon Black.');
  assert.equal(plainText('The Arts Council is the key funder and plays a crucial role in its budget.'), 'The Arts Council is the main funder and has a role in its budget.');
  assert.equal(plainText('MoMA is funded primarily by private gifts.'), 'MoMA is funded mainly by private gifts.');
  assert.equal(plainText('It is not only funded by BP but also governed by its former chair.'), 'It is funded by BP and governed by its former chair.');
});

test('praise before a noun goes, and the article follows', () => {
  assert.equal(plainText('It is an iconic museum in a renowned old quarter.'), 'It is a museum in an old quarter.');
  assert.equal(plainText('The prestigious prize went to the most prestigious school.'), 'The prize went to the most prestigious school.');
});

test('quoted words, names and figures are left alone', () => {
  const q = 'Birnbaum said the gallery “serves as a showcase” and that it “highlights the loss”.';
  assert.equal(plainText(q), q);
  const single = 'The review calls it ‘an iconic failure of the museum’s board’.';
  assert.equal(plainText(single), single);
  const plain = 'The HBCU Art Showcase is paid for by The Links. Financial highlights are in the 2024 report: £120M, 44% from the state.';
  assert.equal(plainText(plain), plain);
  assert.equal(found(plain).length, 0);
});

test('an answer with nothing to change comes back as it was', () => {
  const t = 'MoMA is Grade C: the record holds a tie to Jeffrey Epstein and a public protest.\n\nLeon Black paid Epstein at least $158 million (Dechert, 2021).\n\n- Form 990, year to June 2025: revenue $362 million.';
  assert.equal(plainText(t), t);
});
