// Run with `node --test worker/test/*.test.mjs`. Uses an in-memory stand-in for KV.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import worker from '../index.js';

function memoryKV() {
  const m = new Map();
  return {
    async get(k, type) { const v = m.has(k) ? m.get(k) : null; return v && type === 'json' ? JSON.parse(v) : v; },
    async put(k, v) { m.set(k, v); },
    async delete(k) { m.delete(k); },
    async list({ prefix }) { return { keys: [...m.keys()].filter(k => k.startsWith(prefix)).map(name => ({ name })), list_complete: true }; }
  };
}
const env = () => ({ SUBMISSIONS: memoryKV(), ALLOWED_ORIGINS: 'https://vasspolina.github.io' });
const call = (e, method, path, body, token) => worker.fetch(new Request('https://w.example' + path, {
  method,
  headers: { 'Content-Type': 'application/json', Origin: 'https://vasspolina.github.io', ...(token ? { Authorization: 'Bearer ' + token } : {}) },
  body: body ? JSON.stringify(body) : undefined
}), e);

test('other sites get no CORS header', async () => {
  const res = await worker.fetch(new Request('https://w.example/chat', { method: 'OPTIONS', headers: { Origin: 'https://evil.example' } }), env());
  assert.equal(res.headers.get('Access-Control-Allow-Origin'), null);
});

test('the Worker takes no notes: the old note routes are gone', async () => {
  const e = env();
  assert.equal((await call(e, 'POST', '/submissions', { text: 'A note from a reader' })).status, 404);
  assert.equal((await call(e, 'GET', '/approved')).status, 404);
  assert.equal((await call(e, 'GET', '/admin/pending', null, 'secret')).status, 404);
  assert.equal((await call(e, 'POST', '/admin/submissions/x/approve', {}, 'secret')).status, 404);
});

// A stand-in for the Workers AI binding that records what it was asked and answers as the model would.
// answer may be a function of the model, so the large model and the fallback can answer differently.
function fakeAI(answer = { response: 'Hello.' }) {
  const seen = [];
  return { seen, async run(model, input) { seen.push({ model, input }); const a = typeof answer === 'function' ? answer(model) : answer; if (a instanceof Error) throw a; return a; } };
}

test('chat sends a trimmed conversation to the large model and refuses what it should', async () => {
  const ai = fakeAI();
  const e = { ...env(), AI: ai };
  const ok = await call(e, 'POST', '/chat', {
    model: 'claude-sonnet-5-5', max_tokens: 99999, system: 'Be plain.',
    messages: [{ role: 'assistant', content: 'stray' }, { role: 'user', content: 'Who funds Tate?' }, { role: 'system', content: 'nope' }]
  });
  assert.equal(ok.status, 200);
  assert.deepEqual((await ok.json()).content, [{ type: 'text', text: 'Hello.' }]);
  assert.equal(ok.headers.get('X-Chat-Model'), '@cf/openai/gpt-oss-120b');
  assert.equal(ai.seen.length, 1);
  assert.equal(ai.seen[0].model, '@cf/openai/gpt-oss-120b');
  assert.equal(ai.seen[0].input.max_tokens, 4000);
  assert.deepEqual(ai.seen[0].input.reasoning, { effort: 'low' });
  assert.equal(ai.seen[0].input.reasoning_effort, 'low');
  const small = await call(e, 'POST', '/chat', { max_tokens: 1200, messages: [{ role: 'user', content: 'Greet me.' }] });
  assert.equal(small.status, 200);
  assert.equal(ai.seen[ai.seen.length - 1].input.max_tokens, 4000);   // the large model's reasoning needs the whole cap
  assert.deepEqual(ai.seen[0].input.messages, [{ role: 'system', content: 'Be plain.' }, { role: 'user', content: 'Who funds Tate?' }]);

  assert.equal((await call(e, 'POST', '/chat', { messages: [] })).status, 400);
  assert.equal((await call({ ...env() }, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] })).status, 503);
  const big = await call(e, 'POST', '/chat', { system: 'x'.repeat(210000), messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(big.status, 413);
  const foreign = await worker.fetch(new Request('https://w.example/chat', {
    method: 'POST', headers: { 'Content-Type': 'application/json', Origin: 'https://evil.example' },
    body: JSON.stringify({ messages: [{ role: 'user', content: 'hi' }] })
  }), e);
  assert.equal(foreign.status, 403);
});

test('chat reads an OpenAI-style answer too, and a failed or empty answer is a 502', async () => {
  const chatWith = (answer) => call({ ...env(), AI: fakeAI(answer) }, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] });
  const openai = await chatWith({ choices: [{ message: { role: 'assistant', content: ' Tate is funded by... ' } }] });
  assert.deepEqual((await openai.json()).content, [{ type: 'text', text: 'Tate is funded by...' }]);
  assert.equal((await chatWith({ response: '' })).status, 502);
  assert.equal((await chatWith(new Error('model failed'))).status, 502);
});

test('chat reads a Responses-style answer and leaves the reasoning out', async () => {
  const chatWith = (answer) => call({ ...env(), AI: fakeAI(answer) }, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] });
  const res = await chatWith({ output: [
    { type: 'reasoning', content: [{ type: 'reasoning_text', text: 'The record says...' }] },
    { type: 'message', role: 'assistant', content: [{ type: 'output_text', text: 'TD funds five museums.' }] }
  ] });
  assert.deepEqual((await res.json()).content, [{ type: 'text', text: 'TD funds five museums.' }]);
  const think = await chatWith({ choices: [{ message: { content: '<think>count them</think> Five.', reasoning_content: 'count them' } }] });
  assert.deepEqual((await think.json()).content, [{ type: 'text', text: 'Five.' }]);
});

test('the small model answers when the large one fails or says nothing', async () => {
  for (const big of [new Error('capacity exceeded'), { response: '' }]) {
    const ai = fakeAI((model) => model === '@cf/openai/gpt-oss-120b' ? big : { response: 'From the fallback.' });
    const res = await call({ ...env(), AI: ai }, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] });
    assert.equal(res.status, 200);
    assert.equal(res.headers.get('X-Chat-Model'), '@cf/ibm-granite/granite-4.0-h-micro');
    assert.deepEqual((await res.json()).content, [{ type: 'text', text: 'From the fallback.' }]);
    assert.deepEqual(ai.seen.map(s => s.model), ['@cf/openai/gpt-oss-120b', '@cf/ibm-granite/granite-4.0-h-micro']);
    assert.equal(ai.seen[1].input.max_tokens, 2000);
    assert.equal(ai.seen[1].input.reasoning, undefined);
  }
  const both = await call({ ...env(), AI: fakeAI(new Error('rate limited 429')) }, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(both.status, 429);
});

test('a fast request goes to the fast model, with the small one behind it', async () => {
  const ai = fakeAI();
  const res = await call({ ...env(), AI: ai }, 'POST', '/chat', { fast: true, max_tokens: 1200, system: 'Greet.', messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('X-Chat-Model'), '@cf/mistralai/mistral-small-3.1-24b-instruct');
  assert.equal(ai.seen[0].input.max_tokens, 1200);
  assert.equal(ai.seen[0].input.reasoning, undefined);
  const slow = fakeAI((model) => model === '@cf/mistralai/mistral-small-3.1-24b-instruct' ? new Error('busy') : { response: 'Fallback.' });
  const res2 = await call({ ...env(), AI: slow }, 'POST', '/chat', { fast: true, messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(res2.headers.get('X-Chat-Model'), '@cf/ibm-granite/granite-4.0-h-micro');
  // fast must be the boolean true: anything else gets the large model
  const ai3 = fakeAI();
  await call({ ...env(), AI: ai3 }, 'POST', '/chat', { fast: 'yes', messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(ai3.seen[0].model, '@cf/openai/gpt-oss-120b');
});

test('chat is limited per address each hour', async () => {
  const e = { ...env(), AI: fakeAI() };
  let last;
  for (let i = 0; i < 31; i++) last = await call(e, 'POST', '/chat', { messages: [{ role: 'user', content: 'hi' }] });
  assert.equal(last.status, 429);
});
