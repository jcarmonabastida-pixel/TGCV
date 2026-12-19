// Replay-only semantics from 8978258645836082f1eaebe41c18824f7c2221c5.
import { assert, canonical } from './identity.mjs';
function validateCanonicalDomain(value, path) {
  if (value === null || typeof value === 'boolean') return;
  if (typeof value === 'number') {
    assert(Number.isSafeInteger(value), path + ' contiene un número que no es un entero seguro.');
    return;
  }
  if (typeof value === 'string') {
    for (var i = 0; i < value.length; i++) {
      var c = value.charCodeAt(i);
      if (c >= 0xd800 && c <= 0xdbff) {
        assert(
          i + 1 < value.length &&
            value.charCodeAt(i + 1) >= 0xdc00 &&
            value.charCodeAt(i + 1) <= 0xdfff,
          path + ' contiene un sustituto Unicode no emparejado.',
        );
        i++;
      } else {
        assert(c < 0xdc00 || c > 0xdfff, path + ' contiene un sustituto Unicode no emparejado.');
      }
    }
    return;
  }
  if (Array.isArray(value)) {
    value.forEach(function (item, i) {
      validateCanonicalDomain(item, path + '[' + i + ']');
    });
    return;
  }
  assert(
    value && typeof value === 'object',
    'La entrada contiene un valor que no es JSON en ' + path + '.',
  );
  Object.keys(value).forEach(function (k) {
    validateCanonicalDomain(k, path + '.<clave>');
    validateCanonicalDomain(value[k], path + '.' + k);
  });
}
function validate(m) {
  validateCanonicalDomain(m, '$');
  function knownKeys(value, allowed, context) {
    assert(
      Object.keys(value).every(function (k) {
        return allowed.indexOf(k) >= 0;
      }),
      context + ' contiene campos desconocidos.',
    );
  }
  assert(m && typeof m === 'object' && !Array.isArray(m), 'La entrada debe ser un objeto JSON.');
  knownKeys(
    m,
    [
      'schema_version',
      'model_id',
      'initial_state',
      'states',
      'transitions',
      'relations',
      'rule_profile',
      'scenarios',
      'exploration',
    ],
    'El modelo',
  );
  assert(m.schema_version === 'collective-toy-input-001', 'schema_version no compatible.');
  assert(typeof m.model_id === 'string' && m.model_id.trim(), 'model_id debe ser texto no vacío.');
  assert(Array.isArray(m.states) && m.states.length > 0, 'states debe ser una lista no vacía.');
  assert(m.states.length <= 500, 'El modelo no puede superar 500 estados.');
  assert(
    m.states.every(function (s) {
      return typeof s === 'string' && s.length > 0;
    }),
    'Cada estado debe tener un ID no vacío.',
  );
  assert(new Set(m.states).size === m.states.length, 'Hay IDs de estado duplicados.');
  assert(
    typeof m.initial_state === 'string' && m.states.indexOf(m.initial_state) >= 0,
    'initial_state debe ser un ID de estado declarado.',
  );
  var profile1 = { type: 'finite_deterministic_graph', version: '1' },
    profile2 = { type: 'relation_guarded_graph', version: '1' },
    profile3 = { type: 'temporal_prerequisite_graph', version: '1' };
  assert(
    m.rule_profile && typeof m.rule_profile === 'object' && !Array.isArray(m.rule_profile),
    'rule_profile debe ser un objeto.',
  );
  knownKeys(m.rule_profile, ['type', 'version'], 'rule_profile');
  assert(
    canonical(m.rule_profile) === canonical(profile1) ||
      canonical(m.rule_profile) === canonical(profile2) ||
      canonical(m.rule_profile) === canonical(profile3),
    'rule_profile no compatible.',
  );
  assert(Array.isArray(m.transitions), 'transitions debe ser una lista.');
  assert(m.transitions.length <= 2000, 'El modelo no puede superar 2000 transiciones.');
  assert(
    m.exploration && typeof m.exploration === 'object' && !Array.isArray(m.exploration),
    'exploration debe ser un objeto.',
  );
  knownKeys(m.exploration, ['max_depth', 'max_trajectories'], 'exploration');
  assert(
    Number.isInteger(m.exploration.max_depth) &&
      m.exploration.max_depth >= 0 &&
      m.exploration.max_depth <= 100,
    'max_depth debe ser un entero entre 0 y 100.',
  );
  assert(
    Number.isInteger(m.exploration.max_trajectories) &&
      m.exploration.max_trajectories >= 1 &&
      m.exploration.max_trajectories <= 10000,
    'max_trajectories debe ser un entero entre 1 y 10000.',
  );
  var tids = new Set();
  m.transitions.forEach(function (t) {
    assert(t && typeof t === 'object' && !Array.isArray(t), 'Cada transición debe ser un objeto.');
    knownKeys(t, ['id', 'source', 'target'], 'Transición');
    assert(
      [t.id, t.source, t.target].every(function (v) {
        return typeof v === 'string' && v.length > 0;
      }),
      'ID, origen y destino deben ser textos no vacíos.',
    );
    assert(!tids.has(t.id), 'ID de transición duplicado: ' + t.id);
    tids.add(t.id);
    assert(
      m.states.indexOf(t.source) >= 0 && m.states.indexOf(t.target) >= 0,
      'Transición ' + t.id + ' referencia estado desconocido.',
    );
  });
  assert(m.relations === undefined || Array.isArray(m.relations), 'relations debe ser una lista.');
  if (
    canonical(m.rule_profile) === canonical(profile2) ||
    canonical(m.rule_profile) === canonical(profile3)
  ) {
    var rids = new Set();
    (m.relations || []).forEach(function (r) {
      assert(r && typeof r === 'object' && !Array.isArray(r), 'Cada relación debe ser un objeto.');
      knownKeys(r, ['id', 'type', 'transition_id', 'requires_transition_id'], 'Relación');
      assert(typeof r.id === 'string' && r.id.length > 0, 'Cada relación necesita ID no vacío.');
      assert(!rids.has(r.id), 'ID de relación duplicado: ' + r.id);
      rids.add(r.id);
      assert(
        r.type ===
          (canonical(m.rule_profile) === canonical(profile2)
            ? 'requires_transition_enabled'
            : 'requires_prior_execution'),
        'Tipo de relación no compatible: ' + r.type,
      );
      assert(
        typeof r.transition_id === 'string' &&
          r.transition_id.length > 0 &&
          typeof r.requires_transition_id === 'string' &&
          r.requires_transition_id.length > 0,
        'La relación requiere transition_id y requires_transition_id.',
      );
      assert(tids.has(r.transition_id), 'Transición guardada desconocida: ' + r.transition_id);
      assert(
        tids.has(r.requires_transition_id),
        'Transición prerrequisito desconocida: ' + r.requires_transition_id,
      );
      assert(
        r.transition_id !== r.requires_transition_id,
        'Una relación no puede habilitarse a sí misma.',
      );
    });
  }
  assert(
    Array.isArray(m.scenarios) && m.scenarios.length > 0,
    'scenarios debe ser una lista no vacía.',
  );
  var sids = new Set();
  m.scenarios.forEach(function (s) {
    assert(s && typeof s === 'object' && !Array.isArray(s), 'Cada escenario debe ser un objeto.');
    knownKeys(s, ['id', 'disabled_transitions'], 'Escenario');
    assert(typeof s.id === 'string' && s.id.length > 0, 'Cada escenario necesita ID.');
    assert(!sids.has(s.id), 'ID de escenario duplicado: ' + s.id);
    sids.add(s.id);
    var ds = s.disabled_transitions === undefined ? [] : s.disabled_transitions;
    assert(Array.isArray(ds), 'disabled_transitions debe ser una lista.');
    assert(
      ds.every(function (t) {
        return typeof t === 'string' && t.length > 0;
      }),
      'IDs deshabilitados deben ser textos no vacíos.',
    );
    assert(new Set(ds).size === ds.length, 'El escenario ' + s.id + ' repite un ID.');
    ds.forEach(function (id) {
      assert(tids.has(id), 'Transición desconocida: ' + id);
    });
  });
  assert(sids.has('baseline'), 'Debe existir baseline.');
  assert(m.exploration && typeof m.exploration === 'object', 'exploration debe ser un objeto.');
  assert(
    Number.isInteger(m.exploration.max_depth) && m.exploration.max_depth >= 0,
    'max_depth debe ser entero no negativo.',
  );
  assert(
    Number.isInteger(m.exploration.max_trajectories) && m.exploration.max_trajectories >= 1,
    'max_trajectories debe ser entero positivo.',
  );
  assert(
    m.states.length <= 500 && m.transitions.length <= 2000,
    'Límite: 500 estados y 2000 transiciones.',
  );
  assert(
    m.exploration.max_depth <= 100 && m.exploration.max_trajectories <= 10000,
    'Límite: profundidad ≤100 y trayectorias ≤10000.',
  );
}
function runScenario(m, s) {
  var explicitDisabled = new Set(s.disabled_transitions || []),
    disabled = new Set(explicitDisabled),
    relationEffects = [];
  if (canonical(m.rule_profile) === canonical({ type: 'relation_guarded_graph', version: '1' })) {
    (m.relations || [])
      .slice()
      .sort(function (a, b) {
        return a.id.localeCompare(b.id);
      })
      .forEach(function (r) {
        var blocked = explicitDisabled.has(r.requires_transition_id);
        relationEffects.push({
          relation_id: r.id,
          type: r.type,
          transition_id: r.transition_id,
          requires_transition_id: r.requires_transition_id,
          status: blocked ? 'BLOCKED' : 'APPLIED',
          reason: blocked
            ? 'prerequisite_transition_disabled'
            : 'prerequisite_transition_not_disabled',
        });
        if (blocked) disabled.add(r.transition_id);
      });
  }
  var adj = Object.create(null);
  m.states.forEach(function (x) {
    adj[x] = [];
  });
  m.transitions.forEach(function (t) {
    if (!disabled.has(t.id)) adj[t.source].push(t);
  });
  Object.keys(adj).forEach(function (k) {
    adj[k].sort(function (a, b) {
      return a.id.localeCompare(b.id);
    });
  });
  var reached = new Set([m.initial_state]),
    q = [m.initial_state];
  for (var i = 0; i < q.length; i++)
    adj[q[i]].forEach(function (t) {
      if (!reached.has(t.target)) {
        reached.add(t.target);
        q.push(t.target);
      }
    });
  var paths = [],
    truncated = false,
    stack = [{ state: m.initial_state, path: [{ state: m.initial_state }], depth: 0 }],
    cap = m.exploration.max_trajectories,
    depthMax = m.exploration.max_depth;
  while (stack.length) {
    var cur = stack.pop(),
      out = adj[cur.state];
    if (cur.depth >= depthMax) {
      if (out.length) truncated = true;
      if (paths.length < cap) paths.push(cur.path);
      else {
        truncated = true;
        break;
      }
      continue;
    }
    if (!out.length) {
      if (paths.length < cap) paths.push(cur.path);
      else {
        truncated = true;
        break;
      }
      continue;
    }
    for (var j = out.length - 1; j >= 0; j--) {
      var t = out[j];
      stack.push({
        state: t.target,
        path: cur.path.concat([{ transition: t.id, state: t.target }]),
        depth: cur.depth + 1,
      });
    }
    if (paths.length >= cap && stack.length) {
      truncated = true;
      break;
    }
  }
  var result = {
    scenario_id: s.id,
    disabled_transitions: Array.from(explicitDisabled).sort(),
    enabled_transitions_at_initial_state: adj[m.initial_state]
      .map(function (t) {
        return t.id;
      })
      .sort(),
    reachable_states: Array.from(reached).sort(),
    trajectories: paths,
    truncated: truncated,
    exploration_bounds: { max_depth: depthMax, max_trajectories: cap },
  };
  if (canonical(m.rule_profile) === canonical({ type: 'relation_guarded_graph', version: '1' })) {
    result.relation_effects = relationEffects;
    result.effective_disabled_transitions = Array.from(disabled).sort();
  }
  return result;
}
function execute(m) {
  validate(m);
  var ss = m.scenarios.slice().sort(function (a, b) {
      return a.id.localeCompare(b.id);
    }),
    results = Object.create(null);
  ss.forEach(function (s) {
    results[s.id] = runScenario(m, s);
  });
  var base = results.baseline,
    comparisons = Object.create(null);
  Object.keys(results).forEach(function (id) {
    if (id === 'baseline') return;
    var r = results[id],
      bp = new Set(base.trajectories.map(canonical)),
      rp = new Set(r.trajectories.map(canonical));
    comparisons[id] = {
      intervention: { disabled_transitions: r.disabled_transitions },
      enabled_at_initial_added: r.enabled_transitions_at_initial_state.filter(function (x) {
        return !base.enabled_transitions_at_initial_state.includes(x);
      }),
      enabled_at_initial_removed: base.enabled_transitions_at_initial_state.filter(function (x) {
        return !r.enabled_transitions_at_initial_state.includes(x);
      }),
      reachable_states_added: r.reachable_states.filter(function (x) {
        return !base.reachable_states.includes(x);
      }),
      reachable_states_removed: base.reachable_states.filter(function (x) {
        return !r.reachable_states.includes(x);
      }),
      trajectories_added: r.trajectories.filter(function (p) {
        return !bp.has(canonical(p));
      }),
      trajectories_removed: base.trajectories.filter(function (p) {
        return !rp.has(canonical(p));
      }),
      truncated: base.truncated || r.truncated,
    };
  });
  return {
    engine_version: 'collective-toy-engine-001',
    schema_version: m.schema_version,
    model_id: m.model_id,
    rule_profile: m.rule_profile,
    validation: 'PASS',
    scenario_results: results,
    comparisons_to_baseline: comparisons,
    scientific_interpretation:
      'NONE: synthetic model execution only; no empirical or TGCV validity claim.',
  };
}
export { execute as replayLegacyGraph };
