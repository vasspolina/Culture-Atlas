// tools/check_repetition.py moves a source from a repeated sentence onto the copy it keeps. The cleaner runs it on
// every build, so a copy that already carries the source must stay as it is.
import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';

const SAID = 'Yellin said: "We made a mistake, and we are not going to keep the money."';
const run = rec => JSON.parse(execFileSync('python3', ['-c', `
import json, sys
sys.path.insert(0, 'tools')
import check_repetition
rec = json.loads(sys.argv[1])
check_repetition.check_record(rec, fix=True)
print(json.dumps(rec))`, JSON.stringify(rec)], { encoding: 'utf8' }));
const record = point => ({
  id: 'x', name: 'X', details: { red_flags: [{ title: 'Rental', points: [point] }] },
  gossip_data: { gossip: [{ headline: 'H', said: 'A party was held.', response: `${SAID.slice(0, -2)}" (quoted in The Art Newspaper).` }] },
});
const credits = rec => JSON.stringify(rec.details).split('(quoted in The Art Newspaper)').length - 1;

test('a credit that is already there is not added again', () => {
  const point = `${SAID} (quoted in The Art Newspaper). The centre promised a policy.`;
  let rec = record(point);
  for (let i = 0; i < 3; i++) rec = run({ ...rec, gossip_data: record(point).gossip_data });
  assert.equal(credits(rec), 1);
});
