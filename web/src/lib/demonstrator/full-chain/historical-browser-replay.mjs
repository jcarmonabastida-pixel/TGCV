// Replay-only browser package semantics from d717c368. Reachability is historically bounded here.
import { assert, canonical, hash, semanticResultProjection } from './identity.mjs';
import { validateModel as validate } from './engine.mjs';
function runTemporalScenario(m, s) {
  var explicitDisabled = new Set(s.disabled_transitions || []),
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
      return a.id.localeCompare(b.id);
    });
  });
  var paths = [],
    blockedSteps = [],
    reached = new Set([m.initial_state]),
    truncated = false,
    cap = m.exploration.max_trajectories,
    depthMax = m.exploration.max_depth;
  var stack = [
    { state: m.initial_state, path: [{ state: m.initial_state }], history: [], depth: 0 },
  ];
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
    var eligible = [],
      blocked = [];
    out.forEach(function (t) {
      var missing = (byTransition[t.id] || []).filter(function (req) {
        return cur.history.indexOf(req) < 0;
      });
      if (missing.length) {
        blocked.push({
          at_state: cur.state,
          transition_id: t.id,
          missing_prerequisites: missing.slice().sort(),
          prior_transitions: cur.history.slice(),
        });
      } else eligible.push(t);
    });
    blockedSteps = blockedSteps.concat(blocked);
    if (!eligible.length) {
      if (paths.length < cap) paths.push(cur.path);
      else {
        truncated = true;
        break;
      }
      continue;
    }
    for (var j = eligible.length - 1; j >= 0; j--) {
      var t = eligible[j];
      reached.add(t.target);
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
  var uniqueBlocked = {},
    normalizedBlocked = [];
  blockedSteps.forEach(function (b) {
    var k = canonical(b);
    if (!uniqueBlocked[k]) {
      uniqueBlocked[k] = true;
      normalizedBlocked.push(b);
    }
  });
  var initialHistory = [],
    initialEnabled = (adj[m.initial_state] || [])
      .filter(function (t) {
        return (byTransition[t.id] || []).every(function (req) {
          return initialHistory.indexOf(req) >= 0;
        });
      })
      .map(function (t) {
        return t.id;
      })
      .sort();
  return {
    scenario_id: s.id,
    disabled_transitions: Array.from(explicitDisabled).sort(),
    enabled_transitions_at_initial_state: initialEnabled,
    reachable_states: Array.from(reached).sort(),
    trajectories: paths,
    truncated: truncated,
    exploration_bounds: { max_depth: depthMax, max_trajectories: cap },
    temporal_prerequisites: (function () {
      var grouped = Object.create(null);
      (m.relations || []).forEach(function (r) {
        (grouped[r.transition_id] || (grouped[r.transition_id] = new Set())).add(
          r.requires_transition_id,
        );
      });
      return Object.keys(grouped)
        .sort()
        .map(function (id) {
          return { transition_id: id, requires_transition_ids: Array.from(grouped[id]).sort() };
        });
    })(),
  };
}
function runScenario(m, s) {
  return runTemporalScenario(m, s);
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
async function addDeltaReach(m, result) {
  var base = result.scenario_results && result.scenario_results.baseline;
  if (!base) throw new Error('No se puede calcular delta_reach sin escenario baseline.');
  var deltas = Object.create(null);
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
  for (var id of Object.keys(result.scenario_results).sort()) {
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
      reachable_states_added: cmp.reachable_states_added.slice().sort(),
      reachable_states_removed: cmp.reachable_states_removed.slice().sort(),
      enabled_at_initial_added: cmp.enabled_at_initial_added.slice().sort(),
      enabled_at_initial_removed: cmp.enabled_at_initial_removed.slice().sort(),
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
async function assessImportedBrowserPackage(pkg) {
  assert(
    pkg && typeof pkg === 'object' && !Array.isArray(pkg),
    'El paquete debe ser un objeto JSON.',
  );
  assert(
    Object.keys(pkg).every(function (k) {
      return [
        'package_version',
        'package_stage',
        'input',
        'result',
        'package_sha256',
        'concrete_execution_trace',
        'outcome_record',
        'value_assessment',
        'value_assessment_status',
        'tgcv_correspondence_review',
      ].includes(k);
    }),
    'El paquete contiene campos desconocidos.',
  );
  var packageV2 = pkg.package_version === 'collective-toy-browser-run-002';
  assert(
    packageV2 || pkg.package_version === 'collective-toy-browser-run-001',
    'Esquema de paquete desconocido o no compatible.',
  );
  if (packageV2)
    assert(
      ['EXPLORATION', 'EXECUTION', 'OUTCOME', 'ASSESSMENT'].includes(pkg.package_stage),
      'package_stage ausente o no compatible.',
    );
  else assert(pkg.package_stage === undefined, 'El esquema histórico no admite package_stage.');
  assert(
    pkg.input && typeof pkg.input === 'object' && !Array.isArray(pkg.input),
    'Falta input o no es un objeto.',
  );
  assert(
    pkg.result && typeof pkg.result === 'object' && !Array.isArray(pkg.result),
    'Falta result o no es un objeto.',
  );
  assert(
    typeof pkg.result.input_sha256 === 'string' && /^[0-9a-f]{64}$/.test(pkg.result.input_sha256),
    'input_sha256 ausente o malformado.',
  );
  assert((await hash(pkg.input)) === pkg.result.input_sha256, 'El hash de la entrada no coincide.');
  validate(pkg.input);
  assert(
    Object.keys(pkg.result).every(function (k) {
      return [
        'engine_version',
        'schema_version',
        'model_id',
        'rule_profile',
        'validation',
        'scenario_results',
        'comparisons_to_baseline',
        'delta_reach',
        'scientific_interpretation',
        'semantic_identity_version',
        'semantic_sha256',
        'input_sha256',
        'result_sha256',
      ].includes(k);
    }),
    'El resultado contiene campos desconocidos.',
  );
  assert(
    typeof pkg.package_sha256 === 'string' && /^[0-9a-f]{64}$/.test(pkg.package_sha256),
    'package_sha256 ausente o malformado.',
  );
  assert(
    typeof pkg.result.engine_version === 'string' && pkg.result.engine_version.trim().length > 0,
    'Declaración de versión del motor ausente o malformada.',
  );
  assert(
    pkg.result.schema_version === pkg.input.schema_version,
    'La versión de esquema del resultado no coincide con la entrada.',
  );
  assert(
    pkg.result.model_id === pkg.input.model_id,
    'El model_id del resultado no coincide con la entrada.',
  );
  assert(
    canonical(pkg.result.rule_profile) === canonical(pkg.input.rule_profile),
    'El perfil de reglas del resultado no coincide con la entrada.',
  );
  assert(pkg.result.validation === 'PASS', 'El resultado no declara validation=PASS.');
  if (pkg.outcome_record !== undefined) {
    var outcome = pkg.outcome_record;
    assert(
      outcome && typeof outcome === 'object' && !Array.isArray(outcome),
      'outcome_record debe ser un objeto.',
    );
    assert(
      Object.keys(outcome).every(function (k) {
        return [
          'outcome_schema',
          'outcome_id',
          'execution_id',
          'execution_trace_sha256',
          'model_id',
          'scenario_id',
          'source_kind',
          'value',
          'unit',
          'timing',
          'uncertainty_status',
          'provenance',
          'executed_transformation_ids',
          'transformation_source',
        ].includes(k);
      }),
      'El resultado contiene campos desconocidos.',
    );
    assert(
      outcome.outcome_schema === 'collective-toy-outcome-001',
      'Esquema de resultado desconocido o no compatible.',
    );
    assert(
      pkg.concrete_execution_trace &&
        pkg.concrete_execution_trace.status === 'COMPLETED' &&
        outcome.execution_id === pkg.concrete_execution_trace.execution_id,
      'El resultado no está vinculado a la traza de ejecución exportada o requiere una traza COMPLETED.',
    );
    assert(
      outcome.execution_trace_sha256 === pkg.concrete_execution_trace.trace_sha256,
      'El hash de traza del resultado no coincide con la traza exportada.',
    );
    assert(
      outcome.model_id === pkg.input.model_id &&
        outcome.model_id === pkg.concrete_execution_trace.model_id,
      'El model_id del resultado no coincide con la entrada y la traza exportadas.',
    );
    assert(
      outcome.scenario_id === pkg.concrete_execution_trace.scenario_id,
      'El scenario_id del resultado no coincide con la traza exportada.',
    );
    assert(
      typeof outcome.outcome_id === 'string' &&
        outcome.outcome_id.trim().length > 0 &&
        typeof outcome.value === 'string' &&
        outcome.value.trim().length > 0,
      'El resultado explícito carece de identificador o valor.',
    );
    assert(
      ['synthetic', 'observed'].includes(outcome.source_kind),
      'source_kind del resultado no es válido.',
    );
    assert(
      ['value', 'unit', 'timing', 'uncertainty_status', 'provenance'].every(function (k) {
        return typeof outcome[k] === 'string' && outcome[k].trim().length > 0;
      }),
      'El resultado contiene campos obligatorios vacíos o de tipo incorrecto.',
    );
    if (pkg.concrete_execution_trace.trajectory_source === 'TGCV_TRANSFORMATION_GRAPH') {
      assert(
        outcome.transformation_source === 'TGCV_TRANSFORMATION_GRAPH' &&
          Array.isArray(outcome.executed_transformation_ids) &&
          outcome.executed_transformation_ids.every(function (id) {
            return typeof id === 'string' && id.trim().length > 0;
          }),
        'Un resultado de ejecución TGCV debe conservar su procedencia y los identificadores de transformación.',
      );
      assert(
        pkg.concrete_execution_trace.tgcv_trajectory &&
          Array.isArray(pkg.concrete_execution_trace.tgcv_trajectory.transformation_ids) &&
          canonical(outcome.executed_transformation_ids) ===
            canonical(pkg.concrete_execution_trace.tgcv_trajectory.transformation_ids),
        'Las transformaciones del resultado no coinciden con la trayectoria TGCV exportada.',
      );
    } else if (
      outcome.transformation_source !== undefined ||
      outcome.executed_transformation_ids !== undefined
    ) {
      assert(
        outcome.transformation_source === 'TGCV_TRANSFORMATION_GRAPH' &&
          Array.isArray(outcome.executed_transformation_ids) &&
          outcome.executed_transformation_ids.every(function (id) {
            return typeof id === 'string' && id.trim().length > 0;
          }),
        'La procedencia TGCV del resultado está malformada.',
      );
      assert(
        pkg.concrete_execution_trace &&
          pkg.concrete_execution_trace.trajectory_source === 'TGCV_TRANSFORMATION_GRAPH' &&
          pkg.concrete_execution_trace.tgcv_trajectory &&
          canonical(outcome.executed_transformation_ids) ===
            canonical(pkg.concrete_execution_trace.tgcv_trajectory.transformation_ids),
        'Las transformaciones del resultado no coinciden con la trayectoria TGCV exportada.',
      );
    }
  }
  if (pkg.value_assessment !== undefined) {
    var assessment = pkg.value_assessment;
    assert(
      pkg.outcome_record &&
        assessment &&
        typeof assessment === 'object' &&
        !Array.isArray(assessment),
      'La valoración requiere un resultado explícito.',
    );
    assert(
      Object.keys(assessment).every(function (k) {
        return [
          'assessment_schema',
          'assessment_id',
          'outcome_id',
          'execution_id',
          'outcome_sha256',
          'observer',
          'context',
          'criterion',
          'valuation_rule',
          'rationale',
          'status',
          'perceived_value_score',
        ].includes(k);
      }),
      'La valoración contiene campos desconocidos.',
    );
    assert(
      assessment.assessment_schema === 'collective-toy-value-assessment-001' &&
        assessment.status === 'ASSESSED',
      'Esquema o estado de valoración desconocido.',
    );
    assert(
      typeof assessment.assessment_id === 'string' && assessment.assessment_id.trim().length > 0,
      'La valoración carece de un identificador válido.',
    );
    assert(
      assessment.outcome_id === pkg.outcome_record.outcome_id &&
        assessment.execution_id === pkg.outcome_record.execution_id,
      'La valoración no está vinculada al resultado y ejecución exportados.',
    );
    assert(
      typeof assessment.outcome_sha256 === 'string' &&
        /^[0-9a-f]{64}$/.test(assessment.outcome_sha256),
      'La valoración carece de hash de resultado válido.',
    );
    assert(
      (await hash(pkg.outcome_record, 'outcome_record')) === assessment.outcome_sha256,
      'El hash del resultado de valoración no coincide con outcome_record.',
    );
    assert(
      ['observer', 'context', 'criterion', 'valuation_rule', 'rationale'].every(function (k) {
        return typeof assessment[k] === 'string' && assessment[k].trim().length > 0;
      }),
      'La valoración está incompleta.',
    );
    if (assessment.perceived_value_score !== undefined)
      assert(
        Number.isInteger(assessment.perceived_value_score) &&
          assessment.perceived_value_score >= 0 &&
          assessment.perceived_value_score <= 100,
        'El valor percibido debe ser un entero entre 0 y 100.',
      );
    assert(
      pkg.value_assessment_status === undefined,
      'Un paquete evaluado no puede declarar NOT_ASSESSED.',
    );
  } else {
    assert(
      pkg.value_assessment_status === 'NOT_ASSESSED',
      'Un paquete sin valoración debe declarar value_assessment_status=NOT_ASSESSED.',
    );
  }
  var inputScenarioIds =
    pkg.input && Array.isArray(pkg.input.scenarios)
      ? pkg.input.scenarios.map(function (s) {
          return s && s.id;
        })
      : [];
  assert(
    inputScenarioIds.length > 0,
    'La entrada debe declarar escenarios antes de validar resultados.',
  );
  var inputStateIds = new Set(pkg.input.states),
    inputTransitions = new Map(
      pkg.input.transitions.map(function (t) {
        return [t.id, t];
      }),
    );
  assert(
    pkg.result.scenario_results &&
      typeof pkg.result.scenario_results === 'object' &&
      !Array.isArray(pkg.result.scenario_results),
    'scenario_results ausente o malformado.',
  );
  assert(
    pkg.result.comparisons_to_baseline &&
      typeof pkg.result.comparisons_to_baseline === 'object' &&
      !Array.isArray(pkg.result.comparisons_to_baseline),
    'comparisons_to_baseline ausente o malformado.',
  );
  assert(
    typeof pkg.result.scientific_interpretation === 'string',
    'scientific_interpretation ausente o malformado.',
  );
  if (pkg.result.semantic_identity_version !== undefined) {
    assert(
      pkg.result.semantic_identity_version === 'collective-toy-semantic-identity-001',
      'Versión de identidad semántica no admitida.',
    );
    assert(
      typeof pkg.result.semantic_sha256 === 'string' &&
        /^[0-9a-f]{64}$/.test(pkg.result.semantic_sha256),
      'semantic_sha256 ausente o malformado.',
    );
    assert(
      (await hash(semanticResultProjection(pkg.result), 'result')) === pkg.result.semantic_sha256,
      'La identidad semántica no coincide.',
    );
  } else {
    assert(
      pkg.result.semantic_sha256 === undefined,
      'semantic_sha256 requiere una versión explícita.',
    );
  }
  var allowedScenarioKeys = [
    'scenario_id',
    'disabled_transitions',
    'enabled_transitions_at_initial_state',
    'reachable_states',
    'trajectories',
    'truncated',
    'exploration_bounds',
    'relation_effects',
    'effective_disabled_transitions',
    'blocked_temporal_steps',
    'temporal_prerequisites',
  ];
  assert(
    Object.keys(pkg.result.scenario_results).every(function (id) {
      return inputScenarioIds.includes(id);
    }),
    'scenario_results contiene escenarios que no están en la entrada.',
  );
  assert(
    inputScenarioIds.every(function (id) {
      return Object.prototype.hasOwnProperty.call(pkg.result.scenario_results, id);
    }),
    'scenario_results no contiene todos los escenarios de la entrada.',
  );
  Object.keys(pkg.result.scenario_results).forEach(function (id) {
    var sr = pkg.result.scenario_results[id];
    assert(
      sr && typeof sr === 'object' && !Array.isArray(sr),
      'El resultado del escenario ' + id + ' debe ser un objeto.',
    );
    assert(
      Object.keys(sr).every(function (k) {
        return allowedScenarioKeys.includes(k);
      }),
      'El resultado del escenario ' +
        id +
        ' contiene campos desconocidos: ' +
        Object.keys(sr)
          .filter(function (k) {
            return !allowedScenarioKeys.includes(k);
          })
          .join(', ') +
        '.',
    );
    assert(sr.scenario_id === id, 'scenario_id no coincide con la clave ' + id + '.');
    [
      'disabled_transitions',
      'enabled_transitions_at_initial_state',
      'reachable_states',
      'trajectories',
    ].forEach(function (k) {
      assert(
        Array.isArray(sr[k]),
        'El campo ' + k + ' del escenario ' + id + ' debe ser una lista.',
      );
    });
    ['disabled_transitions', 'enabled_transitions_at_initial_state', 'reachable_states'].forEach(
      function (k) {
        assert(
          sr[k].every(function (v) {
            return typeof v === 'string' && v.length > 0;
          }),
          'Todos los elementos de ' + k + ' en ' + id + ' deben ser cadenas no vacías.',
        );
      },
    );
    ['disabled_transitions', 'enabled_transitions_at_initial_state'].forEach(function (k) {
      assert(
        sr[k].every(function (v) {
          return inputTransitions.has(v);
        }),
        'Todos los elementos de ' + k + ' en ' + id + ' deben ser IDs de transición declarados.',
      );
    });
    assert(
      sr.reachable_states.every(function (v) {
        return inputStateIds.has(v);
      }),
      'reachable_states del escenario ' + id + ' debe contener solo IDs de estado declarados.',
    );
    if (Object.prototype.hasOwnProperty.call(sr, 'blocked_temporal_steps')) {
      assert(
        Array.isArray(sr.blocked_temporal_steps),
        'blocked_temporal_steps del escenario ' + id + ' debe ser una lista.',
      );
      sr.blocked_temporal_steps.forEach(function (step, index) {
        assert(
          step && typeof step === 'object' && !Array.isArray(step),
          'blocked_temporal_steps[' + index + '] debe ser un objeto.',
        );
        assert(
          Object.keys(step).every(function (k) {
            return [
              'at_state',
              'transition_id',
              'missing_prerequisites',
              'prior_transitions',
            ].includes(k);
          }),
          'blocked_temporal_steps[' + index + '] contiene campos desconocidos.',
        );
        assert(
          typeof step.at_state === 'string' && inputStateIds.has(step.at_state),
          'at_state de blocked_temporal_steps[' +
            index +
            '] no corresponde a un estado de entrada.',
        );
        assert(
          typeof step.transition_id === 'string' && inputTransitions.has(step.transition_id),
          'transition_id de blocked_temporal_steps[' +
            index +
            '] no corresponde a una transición de entrada.',
        );
        ['missing_prerequisites', 'prior_transitions'].forEach(function (k) {
          assert(
            Array.isArray(step[k]) &&
              step[k].every(function (v) {
                return typeof v === 'string' && inputTransitions.has(v);
              }),
            k +
              ' de blocked_temporal_steps[' +
              index +
              '] debe contener IDs de transiciones de entrada.',
          );
        });
        assert(
          step.missing_prerequisites.length > 0,
          'blocked_temporal_steps[' +
            index +
            '] debe identificar al menos un prerrequisito ausente.',
        );
      });
    }
    if (inputStateIds.has(pkg.input.initial_state))
      assert(
        sr.trajectories.every(function (path) {
          return (
            Array.isArray(path) &&
            path.length > 0 &&
            path.every(function (step, i) {
              if (!(
                step &&
                typeof step === 'object' &&
                !Array.isArray(step) &&
                typeof step.state === 'string' &&
                inputStateIds.has(step.state) &&
                (!Object.prototype.hasOwnProperty.call(step, 'transition') ||
                  typeof step.transition === 'string') &&
                Object.keys(step).every(function (k) {
                  return k === 'state' || k === 'transition';
                })
              ))
                return false;
              if (i === 0)
                return (
                  !Object.prototype.hasOwnProperty.call(step, 'transition') &&
                  step.state === pkg.input.initial_state
                );
              var edge = inputTransitions.get(step.transition),
                prev = path[i - 1];
              return !!edge && edge.source === prev.state && edge.target === step.state;
            })
          );
        }),
        'trajectories del escenario ' +
          id +
          ' debe contener rutas válidas y transiciones coherentes con la entrada.',
      );
    assert(
      typeof sr.truncated === 'boolean',
      'truncated del escenario ' + id + ' debe ser booleano.',
    );
    assert(
      sr.exploration_bounds &&
        typeof sr.exploration_bounds === 'object' &&
        !Array.isArray(sr.exploration_bounds),
      'exploration_bounds del escenario ' + id + ' debe ser un objeto.',
    );
    assert(
      Object.keys(sr.exploration_bounds).every(function (k) {
        return ['max_depth', 'max_trajectories'].includes(k);
      }),
      'exploration_bounds contiene campos desconocidos.',
    );
    assert(
      Number.isInteger(sr.exploration_bounds.max_depth) &&
        sr.exploration_bounds.max_depth >= 0 &&
        sr.exploration_bounds.max_depth <= 100 &&
        Number.isInteger(sr.exploration_bounds.max_trajectories) &&
        sr.exploration_bounds.max_trajectories >= 1 &&
        sr.exploration_bounds.max_trajectories <= 10000,
      'exploration_bounds debe respetar max_depth entre 0 y 100 y max_trajectories entre 1 y 10000.',
    );
    var groupedTemporal = {};
    (pkg.input.relations || []).forEach(function (r) {
      (groupedTemporal[r.transition_id] || (groupedTemporal[r.transition_id] = new Set())).add(
        r.requires_transition_id,
      );
    });
    var expectedTemporalPrerequisites = Object.keys(groupedTemporal)
      .sort()
      .map(function (transitionId) {
        return {
          transition_id: transitionId,
          requires_transition_ids: Array.from(groupedTemporal[transitionId]).sort(),
        };
      });
    assert(
      Array.isArray(sr.temporal_prerequisites) &&
        canonical(sr.temporal_prerequisites) === canonical(expectedTemporalPrerequisites),
      'temporal_prerequisites no coincide con las relaciones temporales de entrada.',
    );
    assert(
      !Object.prototype.hasOwnProperty.call(sr, 'effective_disabled_transitions'),
      'El perfil temporal no debe convertir los prerrequisitos de secuencia en deshabilitaciones globales.',
    );
    assert(
      !Object.prototype.hasOwnProperty.call(sr, 'relation_effects'),
      'El perfil temporal no debe exportar efectos de relaciones heredados.',
    );
  });
  var allowedComparisonKeys = [
    'intervention',
    'enabled_at_initial_added',
    'enabled_at_initial_removed',
    'reachable_states_added',
    'reachable_states_removed',
    'trajectories_added',
    'trajectories_removed',
    'truncated',
  ];
  assert(
    Object.keys(pkg.result.comparisons_to_baseline).every(function (id) {
      return inputScenarioIds.includes(id) && id !== 'baseline';
    }),
    'comparisons_to_baseline contiene una clave de escenario no compatible.',
  );
  inputScenarioIds
    .filter(function (id) {
      return id !== 'baseline';
    })
    .forEach(function (id) {
      assert(
        Object.prototype.hasOwnProperty.call(pkg.result.comparisons_to_baseline, id),
        'Falta comparación baseline para ' + id + '.',
      );
    });
  Object.keys(pkg.result.comparisons_to_baseline).forEach(function (id) {
    var cr = pkg.result.comparisons_to_baseline[id];
    assert(
      cr && typeof cr === 'object' && !Array.isArray(cr),
      'La comparación ' + id + ' debe ser un objeto.',
    );
    assert(
      Object.keys(cr).every(function (k) {
        return allowedComparisonKeys.includes(k);
      }),
      'La comparación ' + id + ' contiene campos desconocidos.',
    );
    [
      'enabled_at_initial_added',
      'enabled_at_initial_removed',
      'reachable_states_added',
      'reachable_states_removed',
      'trajectories_added',
      'trajectories_removed',
    ].forEach(function (k) {
      assert(
        Array.isArray(cr[k]),
        'El campo ' + k + ' de la comparación ' + id + ' debe ser una lista.',
      );
    });
    ['enabled_at_initial_added', 'enabled_at_initial_removed'].forEach(function (k) {
      assert(
        cr[k].every(function (v) {
          return typeof v === 'string' && inputTransitions.has(v);
        }),
        'Todos los elementos de ' + k + ' en ' + id + ' deben ser IDs de transición declarados.',
      );
    });
    ['reachable_states_added', 'reachable_states_removed'].forEach(function (k) {
      assert(
        cr[k].every(function (v) {
          return typeof v === 'string' && inputStateIds.has(v);
        }),
        'Todos los elementos de ' + k + ' en ' + id + ' deben ser IDs de estado declarados.',
      );
    });
    ['trajectories_added', 'trajectories_removed'].forEach(function (k) {
      if (inputStateIds.has(pkg.input.initial_state))
        assert(
          cr[k].every(function (path) {
            return (
              Array.isArray(path) &&
              path.length > 0 &&
              path.every(function (step, i) {
                if (!(
                  step &&
                  typeof step === 'object' &&
                  !Array.isArray(step) &&
                  typeof step.state === 'string' &&
                  inputStateIds.has(step.state) &&
                  (!Object.prototype.hasOwnProperty.call(step, 'transition') ||
                    typeof step.transition === 'string') &&
                  Object.keys(step).every(function (key) {
                    return key === 'state' || key === 'transition';
                  })
                ))
                  return false;
                if (i === 0)
                  return (
                    !Object.prototype.hasOwnProperty.call(step, 'transition') &&
                    step.state === pkg.input.initial_state
                  );
                var edge = inputTransitions.get(step.transition),
                  prev = path[i - 1];
                return !!edge && edge.source === prev.state && edge.target === step.state;
              })
            );
          }),
          k + ' en ' + id + ' debe contener rutas coherentes con las transiciones de entrada.',
        );
    });
    assert(
      typeof cr.truncated === 'boolean',
      'truncated de la comparación ' + id + ' debe ser booleano.',
    );
    assert(
      cr.intervention && typeof cr.intervention === 'object' && !Array.isArray(cr.intervention),
      'intervention de la comparación ' + id + ' debe ser un objeto.',
    );
    assert(
      Object.keys(cr.intervention).every(function (k) {
        return k === 'disabled_transitions';
      }),
      'intervention contiene campos desconocidos.',
    );
    assert(
      Array.isArray(cr.intervention.disabled_transitions),
      'disabled_transitions de intervention debe ser una lista.',
    );
  });
  if (Object.prototype.hasOwnProperty.call(pkg.result, 'delta_reach')) {
    var deltaReach = pkg.result.delta_reach;
    assert(
      deltaReach && typeof deltaReach === 'object' && !Array.isArray(deltaReach),
      'delta_reach debe ser un objeto.',
    );
    var deltaKeys = [
      'baseline_source_sha256',
      'intervention_source_sha256',
      'reachable_states_added',
      'reachable_states_removed',
      'enabled_at_initial_added',
      'enabled_at_initial_removed',
      'trajectories_added',
      'trajectories_removed',
      'truncated',
      'baseline_truncated',
      'intervention_truncated',
    ];
    var interventionIds = inputScenarioIds
      .filter(function (id) {
        return id !== 'baseline';
      })
      .sort();
    assert(
      canonical(Object.keys(deltaReach).sort()) === canonical(interventionIds),
      'delta_reach debe contener exactamente una entrada por escenario de intervención.',
    );
    for (var id of Object.keys(deltaReach)) {
      var delta = deltaReach[id],
        cmp = pkg.result.comparisons_to_baseline[id],
        base = pkg.result.scenario_results.baseline,
        intervention = pkg.result.scenario_results[id];
      assert(
        delta &&
          typeof delta === 'object' &&
          !Array.isArray(delta) &&
          Object.keys(delta).length === deltaKeys.length &&
          Object.keys(delta).every(function (k) {
            return deltaKeys.includes(k);
          }),
        'delta_reach de ' + id + ' contiene campos ausentes o desconocidos.',
      );
      ['baseline_source_sha256', 'intervention_source_sha256'].forEach(function (k) {
        assert(
          typeof delta[k] === 'string' && /^[0-9a-f]{64}$/.test(delta[k]),
          k + ' de delta_reach en ' + id + ' debe ser SHA-256 válido.',
        );
      });
      var sourceCommon = {
        schema_version: pkg.input.schema_version,
        model_id: pkg.input.model_id,
        initial_state: pkg.input.initial_state,
        states: pkg.input.states,
        transitions: pkg.input.transitions,
        relations: pkg.input.relations || [],
        rule_profile: pkg.input.rule_profile,
        exploration: pkg.input.exploration || {},
      };
      var baselineScenario = pkg.input.scenarios.find(function (s) {
          return s.id === 'baseline';
        }),
        interventionScenario = pkg.input.scenarios.find(function (s) {
          return s.id === id;
        });
      assert(
        !!baselineScenario && !!interventionScenario,
        'No se puede identificar la fuente de baseline/intervención para delta_reach en ' +
          id +
          '.',
      );
      assert(
        delta.baseline_source_sha256 ===
          (await hash(
            Object.assign({}, sourceCommon, { scenario: baselineScenario }),
            'delta_reach_baseline_source',
          )),
        'baseline_source_sha256 de delta_reach en ' +
          id +
          ' no corresponde a la fuente del escenario baseline.',
      );
      assert(
        delta.intervention_source_sha256 ===
          (await hash(
            Object.assign({}, sourceCommon, { scenario: interventionScenario }),
            'delta_reach_intervention_source',
          )),
        'intervention_source_sha256 de delta_reach en ' +
          id +
          ' no corresponde a la fuente del escenario de intervención.',
      );
      ['reachable_states_added', 'reachable_states_removed'].forEach(function (k) {
        assert(
          Array.isArray(delta[k]) &&
            delta[k].every(function (v) {
              return typeof v === 'string' && inputStateIds.has(v);
            }),
          k + ' de delta_reach en ' + id + ' debe contener IDs de estado válidos.',
        );
      });
      ['enabled_at_initial_added', 'enabled_at_initial_removed'].forEach(function (k) {
        assert(
          Array.isArray(delta[k]) &&
            delta[k].every(function (v) {
              return typeof v === 'string' && inputTransitions.has(v);
            }),
          k + ' de delta_reach en ' + id + ' debe contener IDs de transición válidos.',
        );
      });
      ['trajectories_added', 'trajectories_removed'].forEach(function (k) {
        assert(Array.isArray(delta[k]), k + ' de delta_reach en ' + id + ' debe ser una lista.');
        if (inputStateIds.has(pkg.input.initial_state))
          assert(
            delta[k].every(function (path) {
              return (
                Array.isArray(path) &&
                path.length > 0 &&
                path.every(function (step, i) {
                  if (
                    !step ||
                    typeof step !== 'object' ||
                    Array.isArray(step) ||
                    typeof step.state !== 'string' ||
                    !inputStateIds.has(step.state) ||
                    Object.keys(step).some(function (key) {
                      return key !== 'state' && key !== 'transition';
                    })
                  )
                    return false;
                  if (i === 0)
                    return (
                      step.state === pkg.input.initial_state &&
                      !Object.prototype.hasOwnProperty.call(step, 'transition')
                    );
                  var edge = inputTransitions.get(step.transition),
                    prev = path[i - 1];
                  return !!edge && edge.source === prev.state && edge.target === step.state;
                })
              );
            }),
            k + ' de delta_reach en ' + id + ' debe contener trayectorias válidas.',
          );
      });
      ['truncated', 'baseline_truncated', 'intervention_truncated'].forEach(function (k) {
        assert(
          typeof delta[k] === 'boolean',
          k + ' de delta_reach en ' + id + ' debe ser booleano.',
        );
      });
      assert(
        cmp &&
          canonical(delta.reachable_states_added) ===
            canonical(cmp.reachable_states_added.slice().sort()) &&
          canonical(delta.reachable_states_removed) ===
            canonical(cmp.reachable_states_removed.slice().sort()) &&
          canonical(delta.enabled_at_initial_added) ===
            canonical(cmp.enabled_at_initial_added.slice().sort()) &&
          canonical(delta.enabled_at_initial_removed) ===
            canonical(cmp.enabled_at_initial_removed.slice().sort()) &&
          canonical(delta.trajectories_added) === canonical(cmp.trajectories_added) &&
          canonical(delta.trajectories_removed) === canonical(cmp.trajectories_removed),
        'delta_reach de ' + id + ' no coincide con la comparación baseline exportada.',
      );
      assert(
        delta.baseline_truncated === base.truncated &&
          delta.intervention_truncated === intervention.truncated &&
          delta.truncated === (base.truncated || intervention.truncated),
        'Los indicadores de truncamiento de delta_reach en ' +
          id +
          ' no coinciden con los escenarios.',
      );
      // H8: independently derive the comparison and delta from the scenario results.
      // Neither a forged comparison nor a delta copied from it is authoritative.
      var baselineTrajectorySet = new Set(base.trajectories.map(canonical)),
        interventionTrajectorySet = new Set(intervention.trajectories.map(canonical));
      var expectedDelta = {
        reachable_states_added: intervention.reachable_states
          .filter(function (v) {
            return !base.reachable_states.includes(v);
          })
          .sort(),
        reachable_states_removed: base.reachable_states
          .filter(function (v) {
            return !intervention.reachable_states.includes(v);
          })
          .sort(),
        enabled_at_initial_added: intervention.enabled_transitions_at_initial_state
          .filter(function (v) {
            return !base.enabled_transitions_at_initial_state.includes(v);
          })
          .sort(),
        enabled_at_initial_removed: base.enabled_transitions_at_initial_state
          .filter(function (v) {
            return !intervention.enabled_transitions_at_initial_state.includes(v);
          })
          .sort(),
        trajectories_added: intervention.trajectories.filter(function (path) {
          return !baselineTrajectorySet.has(canonical(path));
        }),
        trajectories_removed: base.trajectories.filter(function (path) {
          return !interventionTrajectorySet.has(canonical(path));
        }),
      };
      assert(
        canonical({
          reachable_states_added: cmp.reachable_states_added.slice().sort(),
          reachable_states_removed: cmp.reachable_states_removed.slice().sort(),
          enabled_at_initial_added: cmp.enabled_at_initial_added.slice().sort(),
          enabled_at_initial_removed: cmp.enabled_at_initial_removed.slice().sort(),
          trajectories_added: cmp.trajectories_added,
          trajectories_removed: cmp.trajectories_removed,
        }) === canonical(expectedDelta),
        'La comparación baseline de ' +
          id +
          ' no coincide con la derivación independiente a partir de los resultados de escenario.',
      );
      assert(
        canonical({
          reachable_states_added: delta.reachable_states_added,
          reachable_states_removed: delta.reachable_states_removed,
          enabled_at_initial_added: delta.enabled_at_initial_added,
          enabled_at_initial_removed: delta.enabled_at_initial_removed,
          trajectories_added: delta.trajectories_added,
          trajectories_removed: delta.trajectories_removed,
        }) === canonical(expectedDelta),
        'delta_reach de ' +
          id +
          ' no coincide con la derivación independiente a partir de los resultados de escenario.',
      );
    }
  }
  if (Object.prototype.hasOwnProperty.call(pkg, 'concrete_execution_trace')) {
    var trace = pkg.concrete_execution_trace;
    assert(
      trace && typeof trace === 'object' && !Array.isArray(trace),
      'concrete_execution_trace debe ser un objeto.',
    );
    var traceBaseKeys = [
        'trace_schema',
        'execution_id',
        'model_id',
        'input_sha256',
        'scenario_id',
        'candidate_index',
        'submitted_transition_ids',
        'initial_state',
        'steps',
        'final_state',
        'status',
        'blocked_step',
        'trace_sha256',
      ],
      traceKeys = traceBaseKeys.concat(['trajectory_source', 'tgcv_trajectory']);
    assert(
      Object.keys(trace).every(function (k) {
        return traceKeys.includes(k);
      }) &&
        traceBaseKeys.every(function (k) {
          return Object.prototype.hasOwnProperty.call(trace, k);
        }),
      'La traza contiene campos desconocidos o ausentes.',
    );
    assert(
      trace.trace_schema === 'collective-toy-sequence-trace-001' &&
        ['COMPLETED', 'BLOCKED'].includes(trace.status) &&
        (packageV2 || trace.status === 'COMPLETED'),
      'La traza concreta tiene esquema o estado no compatible.',
    );
    assert(
      typeof trace.execution_id === 'string' &&
        trace.execution_id.length > 0 &&
        trace.model_id === pkg.input.model_id,
      'La identidad de la traza no coincide con la entrada.',
    );
    assert(
      typeof trace.input_sha256 === 'string' && trace.input_sha256 === pkg.result.input_sha256,
      'input_sha256 de la traza no coincide con la entrada exportada.',
    );
    assert(
      typeof trace.scenario_id === 'string' && inputScenarioIds.includes(trace.scenario_id),
      'scenario_id de la traza no existe en la entrada.',
    );
    assert(
      trace.candidate_index === null ||
        (Number.isInteger(trace.candidate_index) && trace.candidate_index >= 0),
      'candidate_index debe ser null o un entero no negativo.',
    );
    assert(
      Array.isArray(trace.submitted_transition_ids) &&
        trace.submitted_transition_ids.every(function (id) {
          return typeof id === 'string' && id.length > 0 && inputTransitions.has(id);
        }),
      'submitted_transition_ids debe contener únicamente IDs de transiciones existentes.',
    );
    assert(
      typeof trace.initial_state === 'string' &&
        inputStateIds.has(trace.initial_state) &&
        typeof trace.final_state === 'string' &&
        inputStateIds.has(trace.final_state),
      'Los estados inicial/final de la traza deben existir en la entrada.',
    );
    assert(
      trace.initial_state === pkg.input.initial_state,
      'initial_state de la traza no coincide con el estado inicial del modelo.',
    );
    assert(Array.isArray(trace.steps), 'steps de la traza debe ser una lista.');
    var stepKeys = [
        'step',
        'transition_id',
        'state_before',
        'state_after',
        'prior_transitions',
        'prerequisites',
        'status',
      ],
      stateNow = trace.initial_state,
      history = [];
    trace.steps.forEach(function (step, index) {
      assert(
        step &&
          typeof step === 'object' &&
          !Array.isArray(step) &&
          Object.keys(step).every(function (k) {
            return stepKeys.includes(k) || k === 'tgcv_transformation_id';
          }) &&
          stepKeys.every(function (k) {
            return Object.prototype.hasOwnProperty.call(step, k);
          }),
        'La traza contiene un paso malformado o con campos desconocidos.',
      );
      if (step.tgcv_transformation_id !== undefined)
        assert(
          typeof step.tgcv_transformation_id === 'string' &&
            step.tgcv_transformation_id.trim().length > 0,
          'tgcv_transformation_id del paso debe ser texto no vacío.',
        );
      assert(
        step.step === index + 1 &&
          step.status === 'EXECUTED' &&
          typeof step.transition_id === 'string' &&
          typeof step.state_before === 'string' &&
          typeof step.state_after === 'string',
        'La numeración o los tipos del paso son inválidos.',
      );
      var edge = inputTransitions.get(step.transition_id);
      assert(
        edge &&
          edge.source === stateNow &&
          step.state_before === stateNow &&
          edge.target === step.state_after,
        'La secuencia de estados/transiciones de la traza no es coherente con la entrada.',
      );
      assert(
        Array.isArray(step.prior_transitions) &&
          canonical(step.prior_transitions) === canonical(history),
        'prior_transitions no coincide con el prefijo ejecutado.',
      );
      assert(
        Array.isArray(step.prerequisites) &&
          step.prerequisites.every(function (id) {
            return typeof id === 'string' && inputTransitions.has(id);
          }),
        'prerequisites del paso contiene IDs inválidos.',
      );
      var temporalStepProfile =
        canonical(pkg.input.rule_profile) ===
        canonical({ type: 'temporal_prerequisite_graph', version: '1' });
      var expectedPrerequisites = temporalStepProfile
        ? (pkg.input.relations || [])
            .filter(function (rel) {
              return rel.transition_id === step.transition_id;
            })
            .map(function (rel) {
              return rel.requires_transition_id;
            })
            .sort()
        : [];
      assert(
        canonical(step.prerequisites) === canonical(expectedPrerequisites),
        'prerequisites del paso no coincide con las relaciones temporales declaradas para el perfil activo.',
      );
      if (temporalStepProfile) {
        assert(
          expectedPrerequisites.every(function (id) {
            return history.includes(id);
          }),
          'El paso no satisface los prerrequisitos temporales declarados.',
        );
      }
      history.push(step.transition_id);
      stateNow = step.state_after;
    });
    assert(
      trace.final_state === stateNow,
      'final_state no coincide con el último estado válido de la traza.',
    );
    if (trace.status === 'COMPLETED') {
      assert(
        trace.blocked_step === null || trace.blocked_step === undefined,
        'Una traza COMPLETED no puede incluir blocked_step.',
      );
      assert(
        trace.steps.length === trace.submitted_transition_ids.length &&
          canonical(
            trace.steps.map(function (s) {
              return s.transition_id;
            }),
          ) === canonical(trace.submitted_transition_ids),
        'Una traza COMPLETED debe ejecutar exactamente la secuencia enviada.',
      );
    } else {
      var blocked = trace.blocked_step;
      assert(
        canonical(
          trace.steps.map(function (s) {
            return s.transition_id;
          }),
        ) === canonical(trace.submitted_transition_ids.slice(0, trace.steps.length)),
        'Una traza BLOCKED debe coincidir con el prefijo de transiciones enviadas que realmente se ejecutó.',
      );
      assert(
        blocked &&
          typeof blocked === 'object' &&
          !Array.isArray(blocked) &&
          Object.keys(blocked).every(function (k) {
            return [
              'index',
              'transition_id',
              'reason',
              'required_transition_ids',
              'tgcv_transformation_id',
            ].includes(k);
          }),
        'Una traza BLOCKED debe conservar los metadatos del bloqueo.',
      );
      if (blocked.tgcv_transformation_id !== undefined)
        assert(
          typeof blocked.tgcv_transformation_id === 'string' &&
            blocked.tgcv_transformation_id.trim().length > 0,
          'tgcv_transformation_id del bloqueo debe ser texto no vacío.',
        );
      assert(
        Number.isInteger(blocked.index) &&
          blocked.index === trace.steps.length + 1 &&
          blocked.index <= trace.submitted_transition_ids.length &&
          blocked.transition_id === trace.submitted_transition_ids[blocked.index - 1] &&
          typeof blocked.reason === 'string' &&
          blocked.reason.length > 0,
        'El paso bloqueado no es coherente con la secuencia intentada.',
      );
      assert(
        Array.isArray(blocked.required_transition_ids) &&
          blocked.required_transition_ids.every(function (id) {
            return typeof id === 'string' && inputTransitions.has(id);
          }),
        'required_transition_ids del bloqueo contiene IDs inválidos.',
      );
      var blockedTransition = inputTransitions.get(blocked.transition_id);
      var traceScenario = pkg.input.scenarios.find(function (s) {
        return s.id === trace.scenario_id;
      });
      assert(traceScenario, 'El escenario de la traza no existe en la entrada.');
      var disabledInTraceScenario = new Set(
        (traceScenario && traceScenario.disabled_transitions) || [],
      );
      var temporalProfile =
        canonical(pkg.input.rule_profile) ===
        canonical({ type: 'temporal_prerequisite_graph', version: '1' });
      var requiredForBlocked = temporalProfile
        ? (pkg.input.relations || [])
            .filter(function (rel) {
              return rel.transition_id === blocked.transition_id;
            })
            .map(function (rel) {
              return rel.requires_transition_id;
            })
            .sort()
        : [];
      var missingForBlocked = requiredForBlocked
        .filter(function (id) {
          return !history.includes(id);
        })
        .sort();
      var expectedBlockedReason = disabledInTraceScenario.has(blocked.transition_id)
        ? 'transition_disabled_by_scenario'
        : blockedTransition.source !== stateNow
          ? 'transition_source_mismatch'
          : missingForBlocked.length
            ? 'temporal_prerequisite_not_satisfied'
            : null;
      assert(
        expectedBlockedReason !== null && blocked.reason === expectedBlockedReason,
        'El motivo del bloqueo no coincide con el contexto del escenario de la traza, el estado y los prerrequisitos.',
      );
      assert(
        canonical(blocked.required_transition_ids) === canonical(missingForBlocked),
        'required_transition_ids del bloqueo no coincide con los prerrequisitos realmente ausentes.',
      );
      assert(
        !pkg.outcome_record && !pkg.value_assessment,
        'Una traza BLOCKED no puede tener resultado ni valoración asociados.',
      );
    }
    if (trace.trajectory_source !== undefined || trace.tgcv_trajectory !== undefined) {
      assert(
        trace.trajectory_source === 'TGCV_TRANSFORMATION_GRAPH' &&
          trace.tgcv_trajectory &&
          typeof trace.tgcv_trajectory === 'object' &&
          !Array.isArray(trace.tgcv_trajectory),
        'La procedencia de trayectoria TGCV está incompleta.',
      );
      assert(
        Object.keys(trace.tgcv_trajectory).every(function (k) {
          return ['transformation_ids', 'mapping_rule'].includes(k);
        }) &&
          Array.isArray(trace.tgcv_trajectory.transformation_ids) &&
          trace.tgcv_trajectory.transformation_ids.length ===
            trace.submitted_transition_ids.length &&
          trace.tgcv_trajectory.transformation_ids.every(function (id) {
            return typeof id === 'string' && id.trim().length > 0;
          }) &&
          typeof trace.tgcv_trajectory.mapping_rule === 'string' &&
          trace.tgcv_trajectory.mapping_rule.trim().length > 0,
        'tgcv_trajectory contiene datos ausentes o incoherentes.',
      );
      assert(
        trace.steps.every(function (step, i) {
          return step.tgcv_transformation_id === trace.tgcv_trajectory.transformation_ids[i];
        }) &&
          (!trace.blocked_step ||
            trace.blocked_step.tgcv_transformation_id ===
              trace.tgcv_trajectory.transformation_ids[trace.blocked_step.index - 1]),
        'Los IDs TGCV de los pasos no coinciden con la trayectoria declarada.',
      );
    } else {
      assert(
        trace.steps.every(function (step) {
          return step.tgcv_transformation_id === undefined;
        }) &&
          (!trace.blocked_step || trace.blocked_step.tgcv_transformation_id === undefined),
        'La traza contiene IDs TGCV sin declarar su procedencia.',
      );
    }
    assert(
      typeof trace.trace_sha256 === 'string' && /^[0-9a-f]{64}$/.test(trace.trace_sha256),
      'trace_sha256 ausente o malformado.',
    );
    var traceBody = Object.assign({}, trace);
    delete traceBody.trace_sha256;
    assert(
      (await hash(traceBody)) === trace.trace_sha256,
      'El hash de la traza concreta no coincide.',
    );
  }
  if (packageV2) {
    var hasTrace = Object.prototype.hasOwnProperty.call(pkg, 'concrete_execution_trace'),
      hasOutcome = Object.prototype.hasOwnProperty.call(pkg, 'outcome_record'),
      hasAssessment = Object.prototype.hasOwnProperty.call(pkg, 'value_assessment');
    var expectedStage = hasAssessment
      ? 'ASSESSMENT'
      : hasOutcome
        ? 'OUTCOME'
        : hasTrace
          ? 'EXECUTION'
          : 'EXPLORATION';
    assert(
      pkg.package_stage === expectedStage,
      'package_stage no coincide con los artefactos presentes.',
    );
    assert(!hasOutcome || hasTrace, 'outcome_record requiere concrete_execution_trace.');
    assert(!hasAssessment || hasOutcome, 'value_assessment requiere outcome_record.');
  }
  var packageBody = Object.assign({}, pkg);
  delete packageBody.package_sha256;
  assert((await hash(packageBody)) === pkg.package_sha256, 'El hash del paquete no coincide.');
  var correspondenceReviewSummary = null;
  if (pkg.tgcv_correspondence_review !== undefined) {
    var review = pkg.tgcv_correspondence_review;
    assert(
      review && typeof review === 'object' && !Array.isArray(review),
      'tgcv_correspondence_review debe ser un objeto.',
    );
    assert(
      review.schema === 'tgcv-correspondence-review-001',
      'Esquema de revisión de correspondencias desconocido.',
    );
    assert(
      review.source_model_sha256 === (await hash(pkg.input)),
      'La revisión de correspondencias no está vinculada al modelo de entrada de este paquete.',
    );
    assert(
      typeof review.catalogue_version === 'string' && review.catalogue_version.trim().length > 0,
      'catalogue_version ausente en la revisión de correspondencias.',
    );
    assert(
      typeof review.catalogue_sha256 === 'string' && /^[0-9a-f]{64}$/.test(review.catalogue_sha256),
      'catalogue_sha256 ausente o malformado en la revisión de correspondencias.',
    );
    assert(
      review.catalogue_snapshot &&
        typeof review.catalogue_snapshot === 'object' &&
        !Array.isArray(review.catalogue_snapshot) &&
        review.catalogue_snapshot.schema === 'tgcv-target-catalogue-001' &&
        review.catalogue_snapshot.version === review.catalogue_version &&
        Array.isArray(review.catalogue_snapshot.transformations),
      'Falta un snapshot de catálogo compatible en la revisión de correspondencias.',
    );
    assert(
      (await hash(review.catalogue_snapshot, 'tgcv_correspondence_catalogue')) ===
        review.catalogue_sha256,
      'El hash del snapshot del catálogo no coincide con catalogue_sha256.',
    );
    assert(
      Array.isArray(review.candidates),
      'La revisión de correspondencias debe contener una lista de candidatos.',
    );
    var candidateIds = new Set(),
      acceptedCount = 0,
      rejectedCount = 0;
    review.candidates.forEach(function (candidate) {
      assert(
        candidate && typeof candidate === 'object' && !Array.isArray(candidate),
        'Candidato de correspondencia malformado.',
      );
      assert(
        typeof candidate.candidate_id === 'string' &&
          candidate.candidate_id.trim().length > 0 &&
          !candidateIds.has(candidate.candidate_id),
        'candidate_id ausente o duplicado en la revisión.',
      );
      candidateIds.add(candidate.candidate_id);
      assert(
        candidate.source_model_sha256 === review.source_model_sha256,
        'El candidato no está vinculado al modelo de origen de la revisión.',
      );
      assert(
        candidate.catalogue_version === review.catalogue_version,
        'La versión del catálogo del candidato no coincide con el snapshot.',
      );
      assert(
        ['PROPOSED', 'NEEDS_REVIEW'].includes(candidate.status),
        'Estado de propuesta de correspondencia no compatible.',
      );
      assert(
        candidate.algorithm === 'tgcv-correspondence-exact-boundary-001' &&
          candidate.algorithm_version === '1',
        'Algoritmo de derivación de correspondencias no compatible.',
      );
      assert(
        typeof candidate.system_transition_id === 'string' &&
          typeof candidate.tgcv_transformation_id === 'string',
        'La propuesta carece de referencias de transición/transformación.',
      );
      var referencedTransition = (pkg.input.transitions || []).find(function (transition) {
        return transition && transition.id === candidate.system_transition_id;
      });
      assert(
        referencedTransition,
        'La propuesta referencia una transición inexistente en el modelo exportado.',
      );
      var referencedTransformation = (review.catalogue_snapshot.transformations || []).find(
        function (transformation) {
          return transformation && transformation.id === candidate.tgcv_transformation_id;
        },
      );
      assert(
        referencedTransformation,
        'La propuesta referencia una transformación inexistente en el snapshot del catálogo TGCV.',
      );
      assert(
        referencedTransition.source === referencedTransformation.source_state &&
          referencedTransition.target === referencedTransformation.target_state,
        'La correspondencia propuesta no conserva los límites de estado declarados por la transición y la transformación del catálogo.',
      );
      assert(
        candidate.evidence &&
          typeof candidate.evidence === 'object' &&
          !Array.isArray(candidate.evidence),
        'La propuesta carece de evidencia estructurada.',
      );
      assert(
        candidate.evidence.kind === 'exact_declared_state_boundary_match' &&
          candidate.evidence.system_source_state === referencedTransition.source &&
          candidate.evidence.system_target_state === referencedTransition.target &&
          candidate.evidence.catalogue_source_state === referencedTransformation.source_state &&
          candidate.evidence.catalogue_target_state === referencedTransformation.target_state,
        'La evidencia de correspondencia no coincide con los límites verificados del modelo y catálogo.',
      );
      assert(
        candidate.decision === null ||
          candidate.decision === 'ACCEPTED' ||
          candidate.decision === 'REJECTED',
        'Decisión de revisión no compatible.',
      );
      assert(
        candidate.decision !== 'ACCEPTED' || candidate.status === 'PROPOSED',
        'Una propuesta que requiere revisión no puede figurar como aceptada.',
      );
      if (candidate.decision === 'ACCEPTED') acceptedCount++;
      if (candidate.decision === 'REJECTED') rejectedCount++;
    });
    correspondenceReviewSummary = {
      candidate_count: review.candidates.length,
      accepted_count: acceptedCount,
      rejected_count: rejectedCount,
      pending_count: review.candidates.filter(function (candidate) {
        return candidate.decision === null;
      }).length,
      source_model_sha256: review.source_model_sha256,
      catalogue_version: review.catalogue_version,
      catalogue_sha256: review.catalogue_sha256,
    };
  }
  assert(
    typeof pkg.result.result_sha256 === 'string' && /^[0-9a-f]{64}$/.test(pkg.result.result_sha256),
    'result_sha256 ausente o malformado.',
  );
  var resultBody = Object.assign({}, pkg.result);
  delete resultBody.input_sha256;
  delete resultBody.result_sha256;
  assert(
    (await hash(resultBody)) === pkg.result.result_sha256,
    'El hash del resultado no coincide.',
  );
  // Validate the declared input schema before any compatibility fallback. A valid hash
  // proves byte-level consistency, not that the input is a supported model.
  var supportedEngine = 'collective-toy-engine-001';
  if (pkg.result.engine_version !== supportedEngine)
    return {
      status: 'inspect-only/replay-unavailable',
      message:
        'Consistencia interna de hashes verificada; esto no autentica el origen ni demuestra la corrección del resultado. Entrada estructuralmente válida. Motor declarado no compatible con este ejecutor; no se ha intentado reproducir.' +
        (correspondenceReviewSummary
          ? ' Snapshot de correspondencias validado (' +
            correspondenceReviewSummary.candidate_count +
            ' propuestas; ' +
            correspondenceReviewSummary.accepted_count +
            ' aceptadas, ' +
            correspondenceReviewSummary.rejected_count +
            ' rechazadas). Las decisiones se conservan como evidencia de auditoría y no se aplican al grafo TGCV.'
          : ''),
      integrity: true,
      replay: false,
      correspondence_review: correspondenceReviewSummary,
    };
  var replay = execute(pkg.input);
  await addDeltaReach(pkg.input, replay);
  replay.semantic_identity_version = 'collective-toy-semantic-identity-001';
  replay.semantic_sha256 = await hash(semanticResultProjection(replay), 'result');
  replay.input_sha256 = await hash(pkg.input);
  var replayBody = Object.assign({}, replay);
  delete replayBody.input_sha256;
  replay.result_sha256 = await hash(replayBody);
  if (pkg.result.semantic_identity_version === undefined) {
    var legacyReplay = Object.assign({}, replay);
    delete legacyReplay.delta_reach;
    delete legacyReplay.semantic_identity_version;
    delete legacyReplay.semantic_sha256;
    delete legacyReplay.input_sha256;
    delete legacyReplay.result_sha256;
    legacyReplay.input_sha256 = await hash(pkg.input);
    var legacyBody = Object.assign({}, legacyReplay);
    delete legacyBody.input_sha256;
    legacyReplay.result_sha256 = await hash(legacyBody);
    assert(
      canonical(legacyReplay) === canonical(pkg.result),
      'La reproducción compatible del paquete histórico difiere del resultado exportado.',
    );
  } else {
    assert(
      canonical(replay) === canonical(pkg.result),
      'La reproducción independiente difiere del resultado exportado.',
    );
  }
  return {
    status: 'replay-verified',
    message:
      'Integridad verificada y reproducción independiente coincidente bajo el contrato declarado.' +
      (correspondenceReviewSummary
        ? ' Snapshot de correspondencias validado (' +
          correspondenceReviewSummary.candidate_count +
          ' propuestas; ' +
          correspondenceReviewSummary.accepted_count +
          ' aceptadas, ' +
          correspondenceReviewSummary.rejected_count +
          ' rechazadas). Las decisiones se conservan como evidencia de auditoría y no se aplican al grafo TGCV.'
        : ''),
    integrity: true,
    replay: true,
    correspondence_review: correspondenceReviewSummary,
  };
}

export { assessImportedBrowserPackage };
