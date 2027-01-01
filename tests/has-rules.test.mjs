// A :has() rule whose last part is * or a bare tag makes the browser style the whole page again at every small change
// (about 100 ms with the two long lists on the page). The last part carries a class, an id or an attribute.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

// Split at the top level only: not inside brackets.
const split = (s, at) => {
  const out = []; let depth = 0, cur = '';
  for (const c of s) {
    if (c === '(' || c === '[') depth++; else if (c === ')' || c === ']') depth--;
    if (depth === 0 && at.includes(c)) { out.push(cur); cur = ''; } else cur += c;
  }
  return out.concat(cur).map(x => x.trim()).filter(Boolean);
};

// Measured on 1 Jan 2027 and found to cost nothing: few such elements, or only a neighbour is looked at.
const CHEAP = ['div:has(>.curator-followup-pill)>*', 'li:has(>strong:first-child)+li', '[aria-checked="true"])>i', 'li:has(>ul)+li'];

test('no :has() rule ends in * or a bare tag', () => {
  const bad = [];
  for (const file of ['assets/atlas.css', 'assets/sheet.css']) {
    const css = readFileSync(new URL('../' + file, import.meta.url), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
    for (const m of css.matchAll(/([^{};]+)\{/g)) {
      if (!m[1].includes(':has(') || m[1].trim().startsWith('@')) continue;
      for (const sel of split(m[1], ',')) {
        const parts = split(sel, ' >+~\n'), end = parts.at(-1), last = /^[a-z*]/i.test(end) ? end.replace(/:where\(.*\)/, '') : end;   // a tag with :where(.name) is still looked for by its tag
        if (parts.slice(0, -1).some(p => p.includes(':has(')) && !/[.#[]/.test(last) && !CHEAP.some(c => sel.endsWith(c))) bad.push(file + ': ' + sel);
      }
    }
  }
  assert.deepEqual(bad, []);
});
