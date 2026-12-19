function compareCodePoints(a, b) {
  var aa = Array.from(a, function (c) {
      return c.codePointAt(0);
    }),
    bb = Array.from(b, function (c) {
      return c.codePointAt(0);
    }),
    n = Math.min(aa.length, bb.length);
  for (var i = 0; i < n; i++) {
    if (aa[i] !== bb[i]) return aa[i] - bb[i];
  }
  return aa.length - bb.length;
}
function canonical(v) {
  if (Array.isArray(v)) return '[' + v.map(canonical).join(',') + ']';
  if (v && typeof v === 'object')
    return (
      '{' +
      Object.keys(v)
        .sort(compareCodePoints)
        .map(function (k) {
          return JSON.stringify(k) + ':' + canonical(v[k]);
        })
        .join(',') +
      '}'
    );
  return JSON.stringify(v);
}
function semanticResultProjection(output) {
  var projected = JSON.parse(canonical(output));
  delete projected.delta_reach;
  delete projected.engine_version;
  delete projected.input_sha256;
  delete projected.result_sha256;
  delete projected.semantic_sha256;
  delete projected.semantic_identity_version;
  Object.keys(projected.scenario_results || {}).forEach(function (id) {
    var scenario = projected.scenario_results[id];
    if (Array.isArray(scenario.disabled_transitions))
      scenario.disabled_transitions.sort(compareCodePoints);
  });
  Object.keys(projected.comparisons_to_baseline || {}).forEach(function (id) {
    var intervention = projected.comparisons_to_baseline[id].intervention || {};
    if (Array.isArray(intervention.disabled_transitions))
      intervention.disabled_transitions.sort(compareCodePoints);
  });
  return projected;
}

async function hash(value) {
  const digest = await globalThis.crypto.subtle.digest(
    'SHA-256',
    new globalThis.TextEncoder().encode(canonical(value)),
  );
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, '0')).join('');
}
function assert(ok, message) {
  if (!ok) throw new Error(message);
}
function freezeDeep(value) {
  if (value && typeof value === 'object' && !Object.isFrozen(value)) {
    Object.values(value).forEach(freezeDeep);
    Object.freeze(value);
  }
  return value;
}
export { assert, canonical, compareCodePoints, freezeDeep, hash, semanticResultProjection };
