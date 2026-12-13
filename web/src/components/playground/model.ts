import catalog from './catalog.json';
import { digest } from './digest';

export function membership(values: unknown) {
  if (
    !Array.isArray(values) ||
    values.length !== 7 ||
    Array.from(values).some((x) => ![0, 1, 2].includes(x))
  )
    return 2;
  return values.includes(0) ? 0 : values.includes(2) ? 2 : 1;
}
export function structure(permission: number) {
  const after = membership([...catalog.structure.arms[0].slice(0, 6), permission]);
  return {
    before: [],
    after: after === 2 ? null : after ? catalog.structure.universe : [],
    delta: after === 2 ? null : after,
  };
}
export function direction(lower: number, upper: number) {
  return lower > 0 ? 1 : upper < 0 ? -1 : 0;
}
export type Assessment = { alternative: boolean; d2: boolean; interference: boolean; s3: boolean };
export function resolve(
  id: string,
  free: boolean,
  revision: number,
  current: number,
  h: Assessment,
  source = catalog,
) {
  if (free || revision !== current) return 'coverage';
  if (JSON.stringify(source) !== JSON.stringify(catalog)) return 'integrity';
  const row = source.rows.find((r) => r.id === id);
  if (!row) return 'coverage';
  if (!row.identified || h.alternative || h.d2 || h.interference) return 'attribution';
  if (!row.measurementComplete || !h.s3) return 'measurement';
  return row;
}
export async function verify(source = catalog) {
  const bytes = new TextEncoder().encode(JSON.stringify(source));
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return (
    Array.from(new Uint8Array(hash), (b) => b.toString(16).padStart(2, '0')).join('') === digest
  );
}

// Structural admission is independent of the experimental rows.
const approvedStructure = JSON.stringify({
  catalogId: 'DIRECT-ZT-CATALOG-001',
  boundaryId: 'BOUNDARY-B1',
  contextId: 'CONTEXT-FOCAL',
  horizon: 5,
  universe: ['TAU-FOCAL'],
  fixedOpportunity: true,
  arms: [
    [1, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1],
  ],
});
export function comparison(permission: number, source: typeof catalog, calculate = structure) {
  if (
    JSON.stringify(source?.structure) !== approvedStructure ||
    JSON.stringify(catalog.structure) !== approvedStructure ||
    ![0, 1, 2].includes(permission)
  )
    return null;
  const expected = permission === 2 ? null : permission;
  let result: ReturnType<typeof structure>;
  try {
    result = calculate(permission);
  } catch {
    // Only the two documented arms have verified precomputed cards.
    return { state: permission, precomputed: true };
  }
  if (
    !result ||
    result.delta !== expected ||
    JSON.stringify(result.before) !== '[]' ||
    JSON.stringify(result.after) !==
      JSON.stringify(permission === 2 ? null : permission ? ['TAU-FOCAL'] : [])
  )
    return null;
  return { state: permission, precomputed: false };
}
