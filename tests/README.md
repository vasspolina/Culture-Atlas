# tests/

Node's built-in test runner, no extra dependencies. From the repository root: `npm test` (this folder plus
`server/test/`), or `node --test tests/*.test.mjs`. The page scripts in `assets/` are plain browser
scripts, so most tests load them into a `vm` context and call what they set on the global.

| Test | Checks |
|---|---|
| `art-periods.test.mjs` | Every art period rests on a sentence of its record, and every tie is a ledger tie. |
| `analytics.test.mjs` | `assets/analytics.js` is off without an address when the browser says not to track, or after `?count=off` in that browser. |
| `data-noise.test.mjs` | The records carry no broken links or empty points. |
| `editor.test.mjs`, `editor-structure.test.mjs` | The data editor (`tools/editor.py`, `editor/`): a save writes only the edited record. |
| `gossip-ahead.test.mjs` | In Gossip mode a money question is answered with the space's gossip first; gossip is upright; the 10% on the line height. |
| `gossip-kind.test.mjs` | A question about a kind of story is answered from the gossip data. |
| `gossip-place.test.mjs` | Gossip mode tells the stories of the place in view first: the space, its city, its country. |
| `gossip-told.test.mjs` | The retellings shown in Gossip mode (`told`) add no figure or quotation to their items, and show only while the mode is on. |
| `gossip-voice.test.mjs` | Gossip mode's voice: a journalist who claims no source of its own, read aloud in a woman's voice from the device. |
| `grounding.test.mjs` | The chat's grounding in the records. |
| `influence.test.mjs` | Influence mode shows only what `data/influence_review.json` keeps, plus the kept verdicts parked in `data/influence_review_unmatched.json`. |
| `landing.test.mjs` | Where the atlas opens (`assets/landing.js`): the Influence map for a plain address, the museums for a museum's record, `?mode=museums`, Gossip mode and the Share information form. |
| `live-feed.test.mjs` | `assets/live.json`: dated, sourced items only. |
| `name-request.test.mjs`, `names.test.mjs` | Matching a typed space or city name to a record. |
| `record-rules.test.mjs` | The record rules as contracts, on the atlas rows and on the static space pages: no "Unverified:" label, no empty row or placeholder, Bureaucracy only where an issue is reported, a title alone in the left column. Also run by the deploy workflow. |
| `record-questions.test.mjs` | A record's open questions (`assets/record-questions.js`): none the record already answers, two or three for every record, worded by the text rules. |
| `release.test.mjs` | The page reloads itself when its release differs from the live one. |
| `critic-answer.test.mjs` | A question about critics is answered from the record's own press pieces (`assets/critic-answer.js`). |
| `plain-words.test.mjs` | Stock phrases are taken out of a chat answer (`assets/plain-words.js`); quoted words, names and figures stay. |
| `repeats.test.mjs` | A sentence is never shown twice. Also run by the deploy workflow. |
| `typeset.test.mjs` | `assets/typeset.js`: a quotation inside a quotation takes the inner marks, and setting a text twice changes nothing. |
| `subtopic.test.mjs`, `tab-suggest.test.mjs` | Question topics and the Tab suggestion in the chat box. |
