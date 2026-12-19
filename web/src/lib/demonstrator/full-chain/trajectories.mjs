// Candidate navigation, snapshots and ranking adapted from the historical Full Chain.
import { canonical, compareCodePoints, freezeDeep, hash } from './identity.mjs';
function enumerateTgcvTrajectories(model, scenarioId, source) {
  if (
    !model ||
    !source ||
    source.system_model_id !== model.model_id ||
    source.source_model_canonical !== canonical(model)
  )
    return [];
  var tgcv = source.current;
  if (!tgcv || tgcv.scenario_id !== scenarioId) return [];
  var scenario = (model.scenarios || []).find(function (x) {
    return x.id === scenarioId;
  });
  if (!scenario) return [];
  var mappingByTransformation = new Map(),
    transitionById = new Map(
      (model.transitions || []).map(function (t) {
        return [t.id, t];
      }),
    );
  (source.mappings || []).forEach(function (m) {
    if (mappingByTransformation.has(m.tgcv_transformation_id))
      mappingByTransformation.set(m.tgcv_transformation_id, null);
    else mappingByTransformation.set(m.tgcv_transformation_id, m);
  });
  // Candidates are enumerated from the current scenario's TGCV accessibility graph.
  // Scenario conditions and disabled transitions determine T_acc upstream in tgcvDemoFixture;
  // temporal prerequisites and state continuity are checked when executing a selected candidate.
  // Only TGCV relations generate candidate continuations; system transitions are provenance/validation.
  var declared = new Set(
    (tgcv.transformations || []).filter(function (id) {
      return typeof id === 'string';
    }),
  );
  var topologyRelations = (tgcv.relations || []).filter(function (pair) {
    return (
      Array.isArray(pair) && pair.length === 2 && declared.has(pair[0]) && declared.has(pair[1])
    );
  });
  var successors = new Map(),
    topologySuccessors = new Map();
  declared.forEach(function (id) {
    successors.set(id, []);
    topologySuccessors.set(id, []);
  });
  topologyRelations.forEach(function (pair) {
    successors.get(pair[0]).push(pair[1]);
    topologySuccessors.get(pair[0]).push(pair[1]);
  });
  successors.forEach(function (ids) {
    ids.sort(compareCodePoints);
  });
  topologySuccessors.forEach(function (ids) {
    ids.sort(compareCodePoints);
  });
  // Determine entry points from the declared TGCV topology, not from the subset
  // that happens to have valid mappings. An ambiguous/missing mapping must not
  // turn its descendants into artificial new roots.
  // Find strongly connected components. A cycle must not erase all entry points
  // merely because every node has an incoming edge. For a source cyclic component,
  // choose its lexicographically first TGCV transformation as a deterministic seed.
  function reachableFrom(seed) {
    var seen = new Set([seed]),
      queue = [seed];
    while (queue.length) {
      var current = queue.shift();
      (topologySuccessors.get(current) || []).forEach(function (next) {
        if (!seen.has(next)) {
          seen.add(next);
          queue.push(next);
        }
      });
    }
    return seen;
  }
  var reachability = new Map();
  declared.forEach(function (id) {
    reachability.set(id, reachableFrom(id));
  });
  var unassigned = new Set(declared),
    components = [];
  while (unassigned.size) {
    var seed = Array.from(unassigned).sort(compareCodePoints)[0],
      forward = reachability.get(seed);
    var component = Array.from(unassigned)
      .filter(function (id) {
        return forward.has(id) && reachability.get(id).has(seed);
      })
      .sort(compareCodePoints);
    component.forEach(function (id) {
      unassigned.delete(id);
    });
    components.push(component);
  }
  var componentOf = new Map();
  components.forEach(function (component, index) {
    component.forEach(function (id) {
      componentOf.set(id, index);
    });
  });
  var hasExternalIncoming = new Set();
  topologyRelations.forEach(function (pair) {
    var from = componentOf.get(pair[0]),
      to = componentOf.get(pair[1]);
    if (from !== to) hasExternalIncoming.add(to);
  });
  var starts = components
    .filter(function (component, index) {
      return !hasExternalIncoming.has(index);
    })
    .map(function (component) {
      return component[0];
    })
    .sort(compareCodePoints);
  var maxDepth =
      model.exploration && Number.isInteger(model.exploration.max_depth)
        ? model.exploration.max_depth
        : 100,
    cap =
      model.exploration && Number.isInteger(model.exploration.max_trajectories)
        ? model.exploration.max_trajectories
        : 1000,
    paths = [],
    truncated = false;
  if (maxDepth <= 0 || cap <= 0)
    return {
      scenario_id: scenarioId,
      paths: paths,
      truncated: starts.length > 0,
      source: 'tgcv-transformations',
      mapping_rule: source.mapping_rule,
    };
  function visit(id, path, visited) {
    if (paths.length >= cap) {
      truncated = true;
      return;
    }
    // A TGCV transformation may enter a candidate only once; this makes cyclic
    // TGCV topology finite without inventing repeated execution steps.
    if (visited.has(id)) return;
    var mapping = mappingByTransformation.get(id),
      transition = mapping && transitionById.get(mapping.system_transition_id);
    // Preserve TGCV accessibility even when its system correspondence is absent,
    // ambiguous or invalid; execution must report that limitation explicitly.
    var entry = {
      transformation: id,
      system_transition: transition ? transition.id : null,
      source_state: transition ? transition.source : null,
      target_state: transition ? transition.target : null,
      mapping_status: !mapping
        ? 'MISSING_OR_AMBIGUOUS'
        : !transition
          ? 'INVALID_SYSTEM_TRANSITION'
          : 'MAPPED',
    };
    var nextPath = path.concat([entry]),
      nextVisited = new Set(visited);
    nextVisited.add(id);

    // Candidate continuations follow TGCV relations only; mappings are execution evidence.
    var validNext = (successors.get(id) || []).filter(function (nextId) {
      return !nextVisited.has(nextId);
    });
    // A cyclic relation is cut at the first repeated transformation. State
    // continuity, disabled flags, conditions and temporal prerequisites are
    // evaluated only when this candidate is submitted for concrete execution.
    if (nextPath.length >= maxDepth && validNext.length) {
      truncated = true;
      paths.push(nextPath);
      return;
    }
    if (!validNext.length) {
      paths.push(nextPath);
      return;
    }
    validNext.forEach(function (nextId) {
      if (paths.length < cap) visit(nextId, nextPath, nextVisited);
      else truncated = true;
    });
  }
  starts.forEach(function (id) {
    if (paths.length < cap) visit(id, [], new Set());
    else truncated = true;
  });
  return {
    scenario_id: scenarioId,
    paths: paths,
    truncated: truncated,
    source: 'tgcv-transformations',
    mapping_rule: source.mapping_rule,
  };
}

async function createTgcvCandidateSnapshot(model, scenarioId, source, enumeratedOverride) {
  function abstain(reason) {
    return freezeDeep({
      contract_version: 'tgcv-candidate-snapshot-001',
      status: 'ABSTAIN',
      reason: reason,
    });
  }
  if (!model || !source || source.system_model_id !== model.model_id)
    return abstain('MODEL_OR_TGCV_RESULT_MISSING');
  if (source.source_model_canonical !== canonical(model)) return abstain('MODEL_SOURCE_STALE');
  var tgcv = source.current;
  if (!tgcv || tgcv.scenario_id !== scenarioId) return abstain('SCENARIO_PROVENANCE_MISMATCH');
  var scenario = (model.scenarios || []).find(function (item) {
    return item.id === scenarioId;
  });
  if (!scenario) return abstain('SCENARIO_NOT_FOUND');
  var enumerated = enumeratedOverride || enumerateTgcvTrajectories(model, scenarioId, source);
  if (
    !enumerated ||
    enumerated.scenario_id !== scenarioId ||
    !Array.isArray(enumerated.paths) ||
    enumerated.source !== 'tgcv-transformations'
  )
    return abstain('TGCV_CANDIDATE_SOURCE_INVALID');
  var mappingByTransformation = new Map(),
    transitionById = new Map(
      (model.transitions || []).map(function (t) {
        return [t.id, t];
      }),
    );
  (source.mappings || []).forEach(function (mapping) {
    if (mappingByTransformation.has(mapping.tgcv_transformation_id))
      mappingByTransformation.set(mapping.tgcv_transformation_id, null);
    else mappingByTransformation.set(mapping.tgcv_transformation_id, mapping);
  });
  var candidates;
  try {
    candidates = enumerated.paths.map(function (path, index) {
      var steps = path.map(function (step, stepIndex) {
        var mapping = mappingByTransformation.get(step.transformation),
          transition = mapping && transitionById.get(mapping.system_transition_id);
        if (!transition)
          return {
            step_index: stepIndex,
            transformation_id: step.transformation,
            system_transition_id: null,
            source_state: null,
            target_state: null,
            mapping_status: step.mapping_status || 'MISSING_OR_INVALID',
            condition: null,
            condition_status: 'NOT_EVALUABLE',
            prerequisites: [],
          };
        if (
          transition.id !== step.system_transition ||
          transition.source !== step.source_state ||
          transition.target !== step.target_state
        )
          throw new Error('TGCV candidate mapping provenance mismatch');
        var evaluation = (scenario.condition_evaluations || {})[transition.id];
        return {
          step_index: stepIndex,
          transformation_id: step.transformation,
          system_transition_id: transition.id,
          source_state: transition.source,
          target_state: transition.target,
          mapping_status: 'MAPPED',
          condition: transition.condition || null,
          condition_status: transition.condition
            ? evaluation && evaluation.condition === transition.condition
              ? evaluation.result
              : 'NOT_EVALUABLE'
            : 'NOT_REQUIRED',
          prerequisites: (model.relations || [])
            .filter(function (relation) {
              return relation.transition_id === transition.id;
            })
            .map(function (relation) {
              return relation.requires_transition_id;
            })
            .sort(compareCodePoints),
        };
      });
      return {
        candidate_id: 'tgcv-candidate-' + String(index + 1).padStart(4, '0'),
        transformation_ids: steps.map(function (step) {
          return step.transformation_id;
        }),
        steps: steps,
      };
    });
  } catch {
    return abstain('CANDIDATE_MAPPING_PROVENANCE_MISMATCH');
  }
  var payload = {
    contract_version: 'tgcv-candidate-snapshot-001',
    status: 'READY',
    source: 'tgcv-transformations',
    model_id: model.model_id,
    scenario_id: scenarioId,
    model_sha256: await hash(model, 'tgcv_candidate_model'),
    tgcv_result_sha256: await hash(source, 'tgcv_candidate_source'),
    mapping_rule: source.mapping_rule || null,
    exploration: {
      max_depth:
        model.exploration && Number.isInteger(model.exploration.max_depth)
          ? model.exploration.max_depth
          : 100,
      max_trajectories:
        model.exploration && Number.isInteger(model.exploration.max_trajectories)
          ? model.exploration.max_trajectories
          : 1000,
      truncated: !!enumerated.truncated,
    },
    condition_evaluations: JSON.parse(canonical(scenario.condition_evaluations || {})),
    candidates: candidates,
  };
  payload.snapshot_sha256 = await hash(payload, 'tgcv_candidate_snapshot');
  return freezeDeep(payload);
}
async function rankTgcvCandidates(snapshot, configuration) {
  function abstain(reason) {
    return freezeDeep({
      contract_version: 'tgcv-heuristic-ranking-001',
      status: 'ABSTAIN',
      reason,
      claim: 'HEURISTIC_RANKING_NOT_PREDICTION',
    });
  }
  if (
    !snapshot ||
    snapshot.status !== 'READY' ||
    snapshot.contract_version !== 'tgcv-candidate-snapshot-001' ||
    !Array.isArray(snapshot.candidates) ||
    !snapshot.exploration
  )
    return abstain('INVALID_INPUT_PROVENANCE');
  if (!/^[a-f0-9]{64}$/.test(snapshot.snapshot_sha256 || ''))
    return abstain('INVALID_INPUT_PROVENANCE');
  var source = {};
  Object.keys(snapshot).forEach(function (key) {
    if (key !== 'snapshot_sha256') source[key] = snapshot[key];
  });
  if ((await hash(source, 'tgcv_rank_input')) !== snapshot.snapshot_sha256)
    return abstain('INVALID_INPUT_PROVENANCE');
  if (
    !configuration ||
    configuration.contract_version !== 'tgcv-heuristic-config-001' ||
    !Array.isArray(configuration.criteria) ||
    !Array.isArray(configuration.constraints) ||
    configuration.criteria.length === 0
  )
    return abstain('INVALID_CRITERIA_CONFIGURATION');
  var criteria = configuration.criteria;
  for (var i = 0; i < criteria.length; i++) {
    var criterion = criteria[i];
    if (
      !criterion ||
      typeof criterion.id !== 'string' ||
      !criterion.id ||
      ![
        'minimize_steps',
        'maximize_steps',
        'prefer_transformation',
        'avoid_transformation',
      ].includes(criterion.type)
    )
      return abstain('UNSUPPORTED_OR_MALFORMED_CRITERION');
    if (
      (criterion.type === 'prefer_transformation' || criterion.type === 'avoid_transformation') &&
      (typeof criterion.transformation_id !== 'string' || !criterion.transformation_id)
    )
      return abstain('CRITERION_PARAMETER_MISSING');
  }
  var constraints = configuration.constraints;
  for (var j = 0; j < constraints.length; j++) {
    var constraint = constraints[j];
    if (
      !constraint ||
      typeof constraint.id !== 'string' ||
      !['require_transformation', 'forbid_transformation'].includes(constraint.type) ||
      typeof constraint.transformation_id !== 'string' ||
      !constraint.transformation_id
    )
      return abstain('UNSUPPORTED_OR_MALFORMED_CONSTRAINT');
  }
  var seen = new Set(),
    evaluated = [];
  for (var k = 0; k < snapshot.candidates.length; k++) {
    var candidate = snapshot.candidates[k];
    if (
      !candidate ||
      typeof candidate.candidate_id !== 'string' ||
      !Array.isArray(candidate.transformation_ids) ||
      !Array.isArray(candidate.steps) ||
      candidate.transformation_ids.length !== candidate.steps.length ||
      candidate.transformation_ids.some(function (id, index) {
        return typeof id !== 'string' || candidate.steps[index].transformation_id !== id;
      }) ||
      seen.has(candidate.candidate_id)
    )
      return abstain('MALFORMED_CANDIDATE_DATA');
    seen.add(candidate.candidate_id);
    var reasons = [];
    constraints.forEach(function (rule) {
      var contains = candidate.transformation_ids.includes(rule.transformation_id);
      if (
        (rule.type === 'require_transformation' && !contains) ||
        (rule.type === 'forbid_transformation' && contains)
      )
        reasons.push(rule.id);
    });
    var metrics = [];
    criteria.forEach(function (rule) {
      var value;
      if (rule.type === 'minimize_steps' || rule.type === 'maximize_steps')
        value = candidate.steps.length;
      else {
        var found = candidate.transformation_ids.includes(rule.transformation_id);
        value = rule.type === 'prefer_transformation' ? (found ? 0 : 1) : found ? 1 : 0;
      }
      metrics.push({ criterion_id: rule.id, type: rule.type, value: value });
    });
    var mappingComplete = candidate.steps.every(function (step) {
      return step.mapping_status === 'MAPPED' && !!step.system_transition_id;
    });
    evaluated.push({
      candidate_id: candidate.candidate_id,
      transformation_ids: candidate.transformation_ids.slice(),
      eligibility: reasons.length ? 'INELIGIBLE' : 'ELIGIBLE',
      mapping_status: mappingComplete ? 'COMPLETE' : 'INCOMPLETE',
      execution_note: mappingComplete
        ? 'La correspondencia está disponible; condiciones, continuidad y prerrequisitos se validan al ejecutar.'
        : 'Candidata TGCV accesible, pero no ejecutable hasta resolver la correspondencia con el sistema.',
      violated_constraints: reasons,
      metrics: metrics,
      lexicographic_key: metrics.map(function (metric) {
        return metric.value;
      }),
    });
  }
  var eligible = evaluated.filter(function (item) {
    return item.eligibility === 'ELIGIBLE';
  });
  if (!eligible.length) return abstain('NO_ADMISSIBLE_TRAJECTORIES');
  function compare(a, b) {
    for (var q = 0; q < criteria.length; q++) {
      var av = a.metrics[q].value,
        bv = b.metrics[q].value;
      if (av !== bv) {
        var minimize = criteria[q].type !== 'maximize_steps';
        return (av < bv ? -1 : 1) * (minimize ? 1 : -1);
      }
    }
    return 0;
  }
  eligible.sort(function (a, b) {
    return compare(a, b) || a.candidate_id.localeCompare(b.candidate_id);
  });
  var groups = [],
    rank = 0,
    previous = null;
  eligible.forEach(function (item, index) {
    if (index === 0 || compare(previous, item) !== 0) {
      rank = index + 1;
      groups.push({ rank: rank, candidate_ids: [item.candidate_id] });
    } else groups[groups.length - 1].candidate_ids.push(item.candidate_id);
    item.rank = rank;
    item.tie_size = groups[groups.length - 1].candidate_ids.length;
    item.explanation =
      criteria
        .map(function (rule, i) {
          return rule.id + '=' + item.metrics[i].value;
        })
        .join('; ') || 'No preference criteria';
    previous = item;
  });
  groups.forEach(function (group) {
    group.candidate_ids.forEach(function (id) {
      var item = eligible.find(function (entry) {
        return entry.candidate_id === id;
      });
      if (item) item.tie_size = group.candidate_ids.length;
    });
  });
  return freezeDeep({
    contract_version: 'tgcv-heuristic-ranking-001',
    status: snapshot.exploration.truncated ? 'PARTIAL_TRUNCATED' : 'RANKED',
    claim: 'HEURISTIC_RANKING_NOT_PREDICTION',
    input_snapshot_sha256: snapshot.snapshot_sha256,
    model_sha256: snapshot.model_sha256,
    scenario_id: snapshot.scenario_id,
    exploration: {
      truncated: !!snapshot.exploration.truncated,
      max_depth: snapshot.exploration.max_depth,
      max_trajectories: snapshot.exploration.max_trajectories,
    },
    configuration: JSON.parse(canonical(configuration)),
    results: evaluated
      .filter(function (item) {
        return item.eligibility === 'INELIGIBLE';
      })
      .concat(eligible),
    ranked_candidate_ids: eligible.map(function (item) {
      return item.candidate_id;
    }),
    ties: groups.filter(function (group) {
      return group.candidate_ids.length > 1;
    }),
    warning: snapshot.exploration.truncated
      ? 'Exploration truncated; ranking applies only to observed candidates and does not establish global optimality.'
      : null,
  });
}

export { enumerateTgcvTrajectories, createTgcvCandidateSnapshot, rankTgcvCandidates };
