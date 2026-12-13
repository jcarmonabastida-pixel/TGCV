import { expect, test } from 'vitest';
import catalog from './catalog.json';
import { comparison, membership, structure, direction, resolve, verify } from './model';
const valid = { alternative: false, interference: false, d2: false, s3: true };
test('A1–2 structural veto, unknown and malformed input', () => {
  expect(structure(1)).toEqual({ before: [], after: ['TAU-FOCAL'], delta: 1 });
  expect(structure(0).delta).toBe(0);
  expect(structure(2).after).toBeNull();
  expect(membership([1, 1, 1, 1, 1, 0, 2])).toBe(0);
  for (const x of [null, [], Array(7), [1, 1, 1, 1, 1, 0, 9]]) expect(membership(x)).toBe(2);
});
test('A3–5 locked reference and ordered contrasts', async () => {
  expect(await verify()).toBe(true);
  expect(catalog.rows.map((r) => direction(r.lower, r.upper))).toEqual([
    1, 0, -1, 0, 1, 0, -1, 1, 0, 1, 1, 1, 1, 1, 0,
  ]);
  expect(direction(0, 1) + Math.abs(direction(-1, 0))).toBe(0);
  expect(catalog.profiles[3].temporalFeasibility).toBe(0);
  for (const p of catalog.profiles.slice(4, 7)) expect(p.routes).toHaveLength(2);
  for (const p of catalog.profiles.slice(7)) expect(p.installation).toBe(p.activation);
  expect(catalog.rows.slice(9).map((r) => [r.lhs, r.rhs].join('/'))).toEqual([
    'P1-F/P1-L',
    'P1-F/P1-A',
    'P1-F/P2-L',
    'P3-F/P3-L',
    'P3-F/P3-A',
    'P4-F/P4-L',
  ]);
});
test('A6 integrity and stale selection', async () => {
  for (const patch of [
    { schemaVersion: 2 },
    { rows: [...catalog.rows, catalog.rows[0]] },
    { rows: catalog.rows.map((r) => ({ ...r, lower: r.upper, upper: r.lower })) },
    { scienceSHA: 'unknown' },
  ]) {
    const source = { ...catalog, ...patch };
    expect(await verify(source)).toBe(false);
    expect(resolve('P1-F', false, 1, 1, valid, source)).toBe('integrity');
  }
  expect(resolve('P4-A', false, 1, 1, valid)).toBe('coverage');
  expect(resolve('P1-F', false, 1, 2, valid)).toBe('coverage');
  for (const r of catalog.rows) expect(resolve(r.id, true, 1, 1, valid)).toBe('coverage');
});
test('A7 H3', () => {
  for (const key of ['alternative', 'd2', 'interference'])
    expect(resolve('P1-F', false, 1, 1, { ...valid, [key]: true })).toBe('attribution');
  expect(resolve('P1-F', false, 1, 1, { ...valid, s3: false })).toBe('measurement');
});
test('OBS-01: independent structural admission and recovery', () => {
  const source = structuredClone(catalog);
  source.rows[0].upper = -1;
  expect(comparison(1, source)?.state).toBe(1);
  expect(resolve('P1-F', false, 2, 2, valid, source)).toBe('integrity');
  source.structure.arms[1][6] = 0;
  expect(comparison(1, source)).toBeNull();
  source.structure.arms[1][6] = 1;
  expect(comparison(1, source)?.state).toBe(1);
});
test('OBS-01: reject inconsistent calculations, distinguish unavailable calculator', () => {
  expect(comparison(1, catalog, () => structure(0))).toBeNull();
  expect(comparison(1, catalog, () => ({ ...structure(1), after: [] }))).toBeNull();
  expect(
    comparison(1, catalog, () => {
      throw Error();
    }),
  ).toEqual({ state: 1, precomputed: true });
});
