// The detail a building shows close in (assets/building-detail.js), over every building the atlas has a drawing of.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { createRequire } from 'node:module';
createRequire(import.meta.url)('../assets/building-detail.js');
const { of, crowd, people, inside } = globalThis.AtlasBuildingDetail;

const dir = new URL('../assets/buildings/', import.meta.url);
const partsOf = m => m.p.map(([rings, base, top, roof, shape, d, across]) => {
  const roofed = rings.length === 1 && roof > 0 && shape && shape !== 'flat';
  return { rings, base, top, eave: roofed ? Math.max(base, top - roof) : top, shape: roofed ? shape : '', dir: d, across: !!across };
});
const read = id => partsOf(JSON.parse(readFileSync(new URL(id + '.json', dir), 'utf8')));

test('every building gives finite lines, within its own height, and not too many', () => {
  for (const f of readdirSync(dir)) {
    const m = JSON.parse(readFileSync(new URL(f, dir), 'utf8'));
    if (!m || !Array.isArray(m.p)) continue;
    const parts = partsOf(m), top = Math.max(...parts.map(q => q.top)), { grid, hatch } = of(parts);
    for (const [a, b] of grid.concat(hatch)) for (const p of [a, b]) assert.ok(p.every(Number.isFinite) && p[2] >= 0 && p[2] <= top + 0.1, `${f}: ${p}`);
    assert.ok(grid.length + hatch.length < 60000, `${f}: ${grid.length} and ${hatch.length} lines`);
  }
});

test('a plain box: a parapet, a grid and a hatch on its roof, all inside its outline', () => {
  const k = 1 / 111320, ring = [[0, 0], [30 * k, 0], [30 * k, 20 * k], [0, 20 * k], [0, 0]];
  const { grid, hatch } = of([{ rings: [ring], base: 0, eave: 9, top: 9, shape: '' }]);
  const roof = grid.concat(hatch).filter(([a, b]) => a[2] > 9 && b[2] > 9);
  assert.ok(roof.length > 50);
  for (const sg of roof) for (const p of sg) assert.ok(inside([ring], p[0], p[1]));
});

test('people stand outside the building and off blocked ground, the same ones each time', () => {
  const parts = read('tate-britain'), free = () => false, spots = crowd(parts, 0, free);
  assert.ok(spots.length > 8);
  for (const s of spots) assert.ok(!parts.some(q => q.base < 2 && inside(q.rings, s.at[0], s.at[1])));
  assert.ok(crowd(read('british-museum-london'), 0, free).length > 8, 'a museum whose largest block is shut in by the others');
  assert.deepEqual(crowd(parts, 0, free), spots);
  assert.equal(crowd(parts, 0, () => true).length, 0);
  assert.ok(people(spots, 30, 55).every(sg => sg.flat().every(Number.isFinite)));
});
