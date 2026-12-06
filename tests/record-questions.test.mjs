// A record's open questions (assets/record-questions.js): two or three small questions chosen from what the record
// leaves open, asked on the record, under a chat answer and by Clio. These tests hold them to three rules: a question is
// never asked of a record that already answers it, every record of the atlas is asked something it can be asked, and the
// words keep the atlas's text rules (no rule of three, no gerunds).
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
createRequire(import.meta.url)('../assets/record-questions.js');
// The file registers itself on globalThis in Node (package.json is type: module, so module.exports is not set there).
const { questions, one, note, MAX } = globalThis.AtlasRecordQuestions;

const raw = JSON.parse(readFileSync(new URL('../institutions.json', import.meta.url)));
const ALL = Array.isArray(raw) ? raw : raw.institutions;
const ids = (inst) => questions(inst).map((q) => q.id);

const thin = { id: 'the-back-room', name: 'The Back Room', funding: 'The collective pays for itself.', details: { overview: ['An artist-run room above a shop.'] } };

test('a thin record is asked its year, its sponsors and what staff know', () => {
  assert.deepEqual(ids(thin), ['year', 'sponsors', 'worked']);
});

test('the year is not asked where the record states it, in its field or in its prose', () => {
  assert.ok(!ids({ ...thin, year_founded: 2011 }).includes('year'));
  for (const said of ['Founded in 1973 by the city.', 'It opened on 6 January 2023 in New Chamba Valley.', 'On Mansu Hill since April 1972.', 'In 1927 the governorate established it.']) {
    assert.ok(!ids({ ...thin, details: { overview: [said] } }).includes('year'), said);
  }
  // A year that is not a start is not an answer.
  assert.ok(ids({ ...thin, details: { overview: ['The 2019 show drew 4,000 visitors.'] } }).includes('year'));
});

test('sponsors are asked only where the record has no grade, which is where its funders rest on no outside source', () => {
  assert.ok(ids(thin).includes('sponsors'));
  for (const grade of [1, 2, 3, 4, 5]) assert.ok(!ids({ ...thin, grade }).includes('sponsors'), 'grade ' + grade);
});

test('a well-documented record is still asked what only people know', () => {
  assert.deepEqual(ids({ ...thin, year_founded: 1929, grade: 5, records_note: 'Posts its annual report.' }), ['worked', 'unwritten']);
});

test('the accounts are asked for only where the record points at none', () => {
  const graded = { ...thin, year_founded: 1929, grade: 2 };
  assert.deepEqual(ids(graded), ['accounts', 'worked', 'unwritten']);
  for (const field of ['finance', 'finances_note', 'records_note', 'statutory_filings_url', 'audit_dossier_url']) {
    assert.ok(!ids({ ...graded, [field]: field === 'finance' ? { fy: '2024' } : 'x' }).includes('accounts'), field);
  }
  for (const said of ['FY2023 income ISK 704M (annual report 2023, p. 11).', 'It files with Companies House.', 'Its budget is set by the city.']) {
    assert.ok(!ids({ ...graded, funding: said }).includes('accounts'), said);
  }
  assert.ok(!ids({ ...graded, year_closed: 2020 }).includes('accounts'));
});

test('at most two gaps are asked, so what staff know is always asked', () => {
  // No year, no grade and no accounts: three gaps, of which the first two are asked.
  const bare = { id: 'bare', name: 'Bare Room', funding: 'Paid for by its members.' };
  assert.deepEqual(ids(bare), ['year', 'sponsors', 'worked']);
  for (const inst of ALL) assert.ok(ids(inst).includes('worked'), inst.name);
});

test('a closed space is asked what is remembered of it, never whether it names sponsors now', () => {
  const closed = ids({ ...thin, year_closed: 2019 });
  assert.equal(closed[0], 'remember');
  assert.ok(!closed.includes('sponsors') && !closed.includes('unwritten') && !closed.includes('open'));
  assert.ok(closed.includes('worked'));
});

test('a space the atlas last found in a past year is asked first whether it is still open', () => {
  assert.equal(ids({ ...thin, year_last_seen: 2021 })[0], 'open');
  assert.ok(!ids({ ...thin, year_last_seen: 2021, year_closed: 2022 }).includes('open'));
});

test('a place a note cannot be filed under is asked nothing', () => {
  assert.deepEqual(questions(null), []);
  assert.deepEqual(questions({ name: 'No id' }), []);
  assert.deepEqual(questions({ id: 'no-name' }), []);
  assert.deepEqual(questions({ ...thin, tier: 'COMMUNITY' }), []);
  assert.deepEqual(questions({ ...thin, isCommunityLayer: true }), []);
});

test('one() gives a record only a question it is asked', () => {
  assert.equal(one(thin, 'year').full, 'What year was The Back Room founded?');
  assert.equal(one({ ...thin, year_founded: 2011 }, 'year'), null);
  assert.equal(one(thin, 'no-such-question'), null);
  assert.equal(one(null, 'year'), null);
});

test('the wording on the record says "it" and the wording elsewhere names the space', () => {
  for (const q of questions(thin).concat(questions({ ...thin, year_closed: 2019 }), questions({ ...thin, year_last_seen: 2021, grade: 2, year_founded: 2000 }))) {
    assert.ok(!q.ask.includes(thin.name), q.ask);
    assert.ok(q.full.includes(thin.name), q.full);
    assert.match(q.ask, /\?$/);
    assert.match(q.full, /\?$/);
    assert.match(q.hint, /\.$/);
  }
});

test('the note that is sent opens with the question and keeps the answer as written', () => {
  const q = one(thin, 'year');
  assert.equal(note(q, '  2011, it is painted over the door.  '), 'What year was The Back Room founded?\n2011, it is painted over the door.');
});

// The atlas's text rules (docs/data.md): no gerund or other -ing verb form, and no list of three.
test('the questions and their hints keep the text rules', () => {
  const every = [thin, { ...thin, year_closed: 2019 }, { ...thin, year_last_seen: 2021 }, { ...thin, grade: 3, year_founded: 1990 }].flatMap(questions);
  const seen = new Set(every.map((q) => q.id));
  for (const id of ['open', 'remember', 'year', 'sponsors', 'accounts', 'worked', 'unwritten']) assert.ok(seen.has(id), 'not covered: ' + id);
  for (const q of every) {
    for (const text of [q.ask, q.full.replace(thin.name, 'X'), q.hint]) {
      assert.doesNotMatch(text, /\b\w+ing\b/i, text);
      assert.doesNotMatch(text, /\w+, [^,.?]+,? (?:and|or) \w+/, text);
    }
  }
});

test('every record of the atlas is asked two or three questions, each one it can be asked', () => {
  for (const inst of ALL) {
    const qs = questions(inst);
    assert.ok(qs.length >= 2 && qs.length <= MAX, `${inst.name}: ${qs.length}`);
    assert.equal(new Set(qs.map((q) => q.id)).size, qs.length, inst.name);
    const got = qs.map((q) => q.id);
    if (inst.year_founded) assert.ok(!got.includes('year'), inst.name);
    if (inst.grade) assert.ok(!got.includes('sponsors'), inst.name);
    if (inst.finance || inst.records_note || inst.finances_note) assert.ok(!got.includes('accounts'), inst.name);
    if (inst.year_closed) assert.ok(!got.includes('sponsors') && !got.includes('open') && !got.includes('unwritten') && !got.includes('accounts'), inst.name);
    else assert.ok(!got.includes('remember'), inst.name);
    for (const q of qs) assert.ok(q.full.includes(inst.name), inst.name);
  }
});
