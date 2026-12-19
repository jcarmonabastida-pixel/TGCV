// Operational temporal engine adapted from Full Chain at d717c368.
// Exhaustive reachability follows the independent Python reference from that revision.
import { assert, canonical, compareCodePoints, hash } from './identity.mjs';
const ENGINE_VERSION = 'tgcv-integrated-temporal-001';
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
function validateModel(m) {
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
      'tgcv_mapping',
    ],
    'El modelo',
  );
  assert(
    ['collective-toy-input-001', 'collective-toy-input-002'].includes(m.schema_version),
    'schema_version no compatible.',
  );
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
  var profile3 = { type: 'temporal_prerequisite_graph', version: '1' };
  assert(
    m.rule_profile && typeof m.rule_profile === 'object' && !Array.isArray(m.rule_profile),
    'rule_profile debe ser un objeto.',
  );
  knownKeys(m.rule_profile, ['type', 'version'], 'rule_profile');
  assert(
    canonical(m.rule_profile) === canonical(profile3),
    'Perfil retirado o no compatible: solo temporal_prerequisite_graph v1 está soportado.',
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
  var tids = new Set(),
    rids = new Set();
  m.transitions.forEach(function (t) {
    assert(t && typeof t === 'object' && !Array.isArray(t), 'Cada transición debe ser un objeto.');
    knownKeys(t, ['id', 'source', 'target', 'condition'], 'Transición');
    assert(
      [t.id, t.source, t.target].every(function (v) {
        return typeof v === 'string' && v.length > 0;
      }),
      'ID, origen y destino deben ser textos no vacíos.',
    );
    assert(
      m.schema_version !== 'collective-toy-input-001' ||
        !Object.prototype.hasOwnProperty.call(t, 'condition'),
      'El campo condition requiere schema_version collective-toy-input-002.',
    );
    assert(
      t.condition === undefined ||
        (typeof t.condition === 'string' && t.condition.trim().length > 0),
      'La condición debe ser texto no vacío.',
    );
    assert(!tids.has(t.id), 'ID de transición duplicado: ' + t.id);
    tids.add(t.id);
    assert(
      m.states.indexOf(t.source) >= 0 && m.states.indexOf(t.target) >= 0,
      'Transición ' + t.id + ' referencia estado desconocido.',
    );
  });
  assert(m.relations === undefined || Array.isArray(m.relations), 'relations debe ser una lista.');
  (m.relations || []).forEach(function (r) {
    assert(r && typeof r === 'object' && !Array.isArray(r), 'Cada relación debe ser un objeto.');
    knownKeys(r, ['id', 'type', 'transition_id', 'requires_transition_id'], 'Relación');
    assert(typeof r.id === 'string' && r.id.length > 0, 'Cada relación necesita ID no vacío.');
    assert(!rids.has(r.id), 'ID de relación duplicado: ' + r.id);
    rids.add(r.id);
    assert(r.type === 'requires_prior_execution', 'Tipo de relación no compatible: ' + r.type);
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
  assert(
    Array.isArray(m.scenarios) && m.scenarios.length > 0,
    'scenarios debe ser una lista no vacía.',
  );
  var sids = new Set();
  m.scenarios.forEach(function (s) {
    assert(s && typeof s === 'object' && !Array.isArray(s), 'Cada escenario debe ser un objeto.');
    knownKeys(s, ['id', 'disabled_transitions', 'condition_evaluations'], 'Escenario');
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
    var ce = s.condition_evaluations === undefined ? {} : s.condition_evaluations;
    assert(
      ce && typeof ce === 'object' && !Array.isArray(ce),
      'condition_evaluations debe ser un objeto.',
    );
    Object.keys(ce).forEach(function (id) {
      assert(tids.has(id), 'Evaluación de condición para transición desconocida: ' + id);
      var t = m.transitions.find(function (item) {
        return item.id === id;
      });
      var e = ce[id];
      assert(t && t.condition, 'No se puede evaluar una transición sin condición: ' + id);
      assert(
        e && typeof e === 'object' && !Array.isArray(e),
        'La evaluación de condición debe ser un objeto.',
      );
      knownKeys(e, ['condition', 'result'], 'Evaluación de condición');
      assert(
        typeof e.condition === 'string' && e.condition.length > 0,
        'La evaluación debe conservar el texto de condición.',
      );
      assert(
        e.condition === t.condition,
        'La evaluación de condición está obsoleta: el texto ya cambió.',
      );
      assert(['TRUE', 'FALSE', 'UNKNOWN'].includes(e.result), 'Resultado de condición no válido.');
    });
  });
  assert(sids.has('baseline'), 'Debe existir baseline.');
}
function runTemporalScenario(m, s) {
  const explicitDisabled = new Set(s.disabled_transitions || []),
    byTransition = Object.create(null),
    adj = Object.create(null);
  (m.relations || []).forEach(function (r) {
    (byTransition[r.transition_id] || (byTransition[r.transition_id] = [])).push(
      r.requires_transition_id,
    );
  });
  m.states.forEach(function (state) {
    adj[state] = [];
  });
  m.transitions.forEach(function (t) {
    var e = (s.condition_evaluations || {})[t.id],
      resolved = !!(t.condition && e && e.condition === t.condition && e.result === 'TRUE');
    if (!explicitDisabled.has(t.id) && (!t.condition || resolved)) adj[t.source].push(t);
  });
  Object.keys(adj).forEach(function (state) {
    adj[state].sort(function (a, b) {
      return compareCodePoints(a.id, b.id);
    });
  });
  var paths = [],
    truncated = false,
    cap = m.exploration.max_trajectories,
    depthMax = m.exploration.max_depth;
  var stack = [
    { state: m.initial_state, path: [{ state: m.initial_state }], history: [], depth: 0 },
  ];
  while (stack.length) {
    var cur = stack.pop(),
      out = adj[cur.state];

    var eligible = [];

    out.forEach(function (t) {
      if ((byTransition[t.id] || []).every((req) => cur.history.includes(req))) eligible.push(t);
    });
    if (cur.depth >= depthMax || !eligible.length) {
      if (eligible.length) truncated = true;
      if (paths.length >= cap) {
        truncated = true;
        break;
      }
      paths.push(cur.path);
      continue;
    }
    for (var j = eligible.length - 1; j >= 0; j--) {
      var t = eligible[j];
      stack.push({
        state: t.target,
        path: cur.path.concat([{ transition: t.id, state: t.target }]),
        history: cur.history.concat([t.id]),
        depth: cur.depth + 1,
      });
    }
    if (paths.length >= cap && stack.length) {
      truncated = true;
      break;
    }
  }

  const initialEnabled = adj[m.initial_state]
    .filter((t) => !byTransition[t.id]?.length)
    .map((t) => t.id)
    .sort(compareCodePoints);
  // An execution can affect future applicability only if another transition requires it.
  const relevantHistory = new Set(Object.values(byTransition).flat());
  const reached = new Set([m.initial_state]);
  const pending = [{ state: m.initial_state, prerequisites: [] }];
  const visited = new Set();
  while (pending.length) {
    const current = pending.pop();
    const key = canonical([current.state, current.prerequisites]);
    if (visited.has(key)) continue;
    visited.add(key);
    for (const transition of adj[current.state]) {
      if ((byTransition[transition.id] || []).some((req) => !current.prerequisites.includes(req)))
        continue;
      reached.add(transition.target);
      const prerequisites =
        relevantHistory.has(transition.id) && !current.prerequisites.includes(transition.id)
          ? [...current.prerequisites, transition.id].sort(compareCodePoints)
          : current.prerequisites;
      pending.push({ state: transition.target, prerequisites });
    }
  }
  return {
    scenario_id: s.id,
    disabled_transitions: Array.from(explicitDisabled).sort(compareCodePoints),
    enabled_transitions_at_initial_state: initialEnabled,
    reachable_states: Array.from(reached).sort(compareCodePoints),
    trajectories: paths,
    truncated: truncated,
    exploration_bounds: { max_depth: depthMax, max_trajectories: cap },
    temporal_prerequisites: (function () {
      const grouped = Object.create(null);
      (m.relations || []).forEach(function (r) {
        (grouped[r.transition_id] || (grouped[r.transition_id] = new Set())).add(
          r.requires_transition_id,
        );
      });
      return Object.keys(grouped)
        .sort(compareCodePoints)
        .map(function (id) {
          return {
            transition_id: id,
            requires_transition_ids: Array.from(grouped[id]).sort(compareCodePoints),
          };
        });
    })(),
  };
}
function runScenario(m, s) {
  return runTemporalScenario(m, s);
}
function execute(m) {
  validateModel(m);
  var ss = m.scenarios.slice().sort(function (a, b) {
      return compareCodePoints(a.id, b.id);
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
    engine_version: ENGINE_VERSION,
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
async function addDeltaReach(m, result) {
  var base = result.scenario_results && result.scenario_results.baseline;
  if (!base) throw new Error('No se puede calcular delta_reach sin escenario baseline.');
  const deltas = Object.create(null);
  var common = {
    schema_version: m.schema_version,
    model_id: m.model_id,
    initial_state: m.initial_state,
    states: m.states,
    transitions: m.transitions,
    relations: m.relations || [],
    rule_profile: m.rule_profile,
    exploration: m.exploration || {},
  };
  var baseScenario = (m.scenarios || []).find(function (s) {
    return s.id === 'baseline';
  });
  if (!baseScenario) throw new Error('No se puede identificar la fuente del escenario baseline.');
  var baselineHash = await hash(
    Object.assign({}, common, { scenario: baseScenario }),
    'delta_reach_baseline_source',
  );
  for (var id of Object.keys(result.scenario_results).sort(compareCodePoints)) {
    if (id === 'baseline') continue;
    var scenario = (m.scenarios || []).find(function (s) {
      return s.id === id;
    });
    if (!scenario) throw new Error('No se puede identificar la fuente de intervención ' + id + '.');
    var interventionHash = await hash(
      Object.assign({}, common, { scenario: scenario }),
      'delta_reach_intervention_source',
    );
    var r = result.scenario_results[id],
      cmp = result.comparisons_to_baseline[id];
    deltas[id] = {
      baseline_source_sha256: baselineHash,
      intervention_source_sha256: interventionHash,
      reachable_states_added: cmp.reachable_states_added.slice().sort(compareCodePoints),
      reachable_states_removed: cmp.reachable_states_removed.slice().sort(compareCodePoints),
      enabled_at_initial_added: cmp.enabled_at_initial_added.slice().sort(compareCodePoints),
      enabled_at_initial_removed: cmp.enabled_at_initial_removed.slice().sort(compareCodePoints),
      trajectories_added: cmp.trajectories_added,
      trajectories_removed: cmp.trajectories_removed,
      truncated: Boolean(base.truncated || r.truncated),
      baseline_truncated: Boolean(base.truncated),
      intervention_truncated: Boolean(r.truncated),
    };
  }
  if (Object.keys(deltas).length) result.delta_reach = deltas;
  else delete result.delta_reach;
  return result;
}

export { ENGINE_VERSION, validateModel, execute as runModel, addDeltaReach };
