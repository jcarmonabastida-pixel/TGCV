import { ENGINE_VERSION, addDeltaReach, runModel, validateModel } from './engine.mjs';
import { assert, compareCodePoints, freezeDeep, hash } from './identity.mjs';
import {
  deriveTgcvCorrespondenceCandidates,
  validateAcceptedCorrespondenceCandidates,
} from './correspondences.mjs';
import { computeTransformationGraph } from './transformation-graph.mjs';
import {
  createTgcvCandidateSnapshot,
  enumerateTgcvTrajectories,
  rankTgcvCandidates,
} from './trajectories.mjs';

export function normalizeModel(input) {
  const model = typeof input === 'string' ? JSON.parse(input) : globalThis.structuredClone(input);
  validateModel(model);
  if (model.tgcv_mapping) computeTransformationGraph(model, 'baseline');
  return model;
}

export function createScenario(model, id, parentId, changes) {
  assert(
    typeof id === 'string' && id.trim() && !model.scenarios.some((s) => s.id === id),
    'SCENARIO_ID_INVALID',
  );
  const parent = getScenario(model, parentId);
  const scenario = {
    ...globalThis.structuredClone(parent),
    ...globalThis.structuredClone(changes),
    id,
  };
  return normalizeModel({ ...model, scenarios: [...model.scenarios, scenario] });
}

function getScenario(model, id) {
  const scenario = model.scenarios.find((item) => item.id === id);
  assert(scenario, 'SCENARIO_NOT_FOUND');
  return scenario;
}

function conditionStatus(t, scenario) {
  const evaluation = scenario.condition_evaluations?.[t.id];
  if (!t.condition) return 'NOT_REQUIRED';
  if (!evaluation) return 'ABSENT';
  if (evaluation.condition !== t.condition) return 'STALE';
  return evaluation.result;
}

export function evaluateConditions(model, scenarioId) {
  const scenario = getScenario(model, scenarioId);
  return model.transitions.map((t) => ({
    transition_id: t.id,
    condition: t.condition ?? null,
    status: conditionStatus(t, scenario),
    scenario_id: scenario.id,
  }));
}

export function computeAccessibility(
  model,
  scenarioId,
  state = model.initial_state,
  history = [],
  mappings = [],
) {
  const scenario = getScenario(model, scenarioId);
  const source = computeTransformationGraph(model, scenarioId, mappings);
  return {
    graph: source,
    transitions: model.transitions.map((t) => ({
      id: t.id,
      ...transitionDiagnostic(t, model, scenario, state, new Set(history)),
    })),
    transformations:
      source?.mappings.map((mapping) => {
        const t = model.transitions.find((item) => item.id === mapping.system_transition_id);
        const availability = conditionStatus(t, scenario);
        const accessible = source.current.transformations.includes(mapping.tgcv_transformation_id);
        return {
          id: mapping.tgcv_transformation_id,
          status: accessible ? 'ACCESSIBLE' : 'BLOCKED',
          reason: accessible
            ? null
            : scenario.disabled_transitions?.includes(t.id)
              ? 'transition_disabled_by_scenario'
              : ['TRUE', 'NOT_REQUIRED'].includes(availability)
                ? 'unreachable_in_transformation_graph'
                : availability,
        };
      }) ?? [],
  };
}

function transitionDiagnostic(t, model, scenario, state, history) {
  if (!t) return { reason: 'unknown_transition' };
  const condition = conditionStatus(t, scenario);
  if (['ABSENT', 'STALE'].includes(condition)) return { reason: 'condition_not_evaluated' };
  if (['UNKNOWN', 'FALSE'].includes(condition)) return { reason: 'condition_not_true' };
  if (scenario.disabled_transitions?.includes(t.id))
    return { reason: 'transition_disabled_by_scenario' };
  if (state !== t.source) return { reason: 'transition_source_mismatch' };
  const missing = (model.relations ?? [])
    .filter((r) => r.transition_id === t.id && !history.has(r.requires_transition_id))
    .map((r) => r.requires_transition_id)
    .sort(compareCodePoints);
  if (missing.length) {
    return { reason: 'temporal_prerequisite_not_satisfied', required_transition_id: missing[0] };
  }
  return { reason: null };
}

export async function executeSequence(model, scenarioId, transitionIds, context = {}) {
  model = normalizeModel(model);
  assert(
    Array.isArray(transitionIds) &&
      transitionIds.length > 0 &&
      transitionIds.every((id) => typeof id === 'string'),
    'SEQUENCE_INVALID',
  );
  const scenario = getScenario(model, scenarioId);
  const states = [];
  const history = new Set();
  let current = model.initial_state;
  let blockedStep = null;
  for (const [index, id] of transitionIds.entries()) {
    const t = model.transitions.find((item) => item.id === id);
    const diagnostic = transitionDiagnostic(t, model, scenario, current, history);
    if (diagnostic.reason) {
      blockedStep = { index: index + 1, transition_id: id, ...diagnostic };
      break;
    }
    states.push({
      index: index + 1,
      transition_id: id,
      state_before: current,
      state_after: t.target,
      prior_transitions: transitionIds.slice(0, index),
    });
    current = t.target;
    history.add(id);
  }
  const semantic = {
    trace_schema: 'tgcv-integrated-sequence-trace-001',
    engine_version: ENGINE_VERSION,
    input_sha256: await hash(model),
    model_id: model.model_id,
    scenario_id: scenarioId,
    submitted_transition_ids: [...transitionIds],
    initial_state: model.initial_state,
    final_state: current,
    status: blockedStep ? 'BLOCKED' : 'COMPLETED',
    steps: states,
    blocked_step: blockedStep,
    trajectory_source: context.source ?? 'STATE_TRANSITION_GRAPH',
    transformation_ids: context.transformations?.slice() ?? [],
    effective_mappings: context.effectiveMappings ?? [],
  };
  const executionId = context.executionId ?? globalThis.crypto.randomUUID();
  return freezeDeep({ execution_id: executionId, ...semantic, trace_sha256: await hash(semantic) });
}

export async function executeTransformationSequence(
  model,
  scenarioId,
  transformationIds,
  mappings = [],
  executionId = undefined,
) {
  const inputHash = await hash(model);
  assert(
    mappings.every((mapping) => {
      const transition = model.transitions.find((item) => item.id === mapping.system_transition_id);
      return (
        mapping.status === 'EFFECTIVE' &&
        mapping.source_model_sha256 === inputHash &&
        transition &&
        transition.source === mapping.evidence?.system_source_state &&
        transition.target === mapping.evidence?.system_target_state
      );
    }),
    'EFFECTIVE_MAPPING_PROVENANCE_INVALID',
  );
  const graph = computeTransformationGraph(model, scenarioId, mappings);
  assert(
    graph && Array.isArray(transformationIds) && transformationIds.length,
    'TRANSFORMATION_SEQUENCE_INVALID',
  );
  const transitions = transformationIds.map((id) => {
    const mapping = graph.mappings.find((item) => item.tgcv_transformation_id === id);
    assert(mapping, 'TRANSFORMATION_MAPPING_NOT_AVAILABLE');
    return mapping.system_transition_id;
  });
  assert(
    transformationIds
      .slice(1)
      .every((id, i) =>
        graph.relations.some((pair) => pair[0] === transformationIds[i] && pair[1] === id),
      ),
    'TRANSFORMATION_RELATION_REQUIRED',
  );
  return executeSequence(model, scenarioId, transitions, {
    source: 'TGCV_TRANSFORMATION_GRAPH',
    transformations: transformationIds,
    effectiveMappings: globalThis.structuredClone(mappings),
    executionId,
  });
}

export async function compareScenarios(model, first, second, mappings = []) {
  const left = getScenario(model, first);
  const right = getScenario(model, second);
  const run = runModel(model);
  const a = run.scenario_results[first];
  const b = run.scenario_results[second];
  const aGraph = computeTransformationGraph(model, first, mappings)?.current.transformations ?? [];
  const bGraph = computeTransformationGraph(model, second, mappings)?.current.transformations ?? [];
  const changed = (a, b) => ({
    added: b.filter((value) => !a.includes(value)),
    removed: a.filter((value) => !b.includes(value)),
  });
  return {
    accessibility: changed(aGraph, bGraph),
    reachability: changed(a.reachable_states, b.reachable_states),
    initial_transitions: changed(
      a.enabled_transitions_at_initial_state,
      b.enabled_transitions_at_initial_state,
    ),
    enumeration_truncated: a.truncated || b.truncated,
    scenario_refs: await Promise.all(
      [left, right].map(async (scenario) => ({
        id: scenario.id,
        sha256: await hash({ model, scenario }),
      })),
    ),
  };
}

export async function explore(model, scenarioId, mappings = []) {
  const result = runModel(model);
  await addDeltaReach(model, result);
  const source = computeTransformationGraph(model, scenarioId, mappings);
  return {
    scenario: result.scenario_results[scenarioId],
    tgcv: source,
    trajectories: source ? enumerateTgcvTrajectories(model, scenarioId, source) : null,
    snapshot: source ? await createTgcvCandidateSnapshot(model, scenarioId, source) : null,
  };
}

export async function deriveCorrespondences(model, catalogue) {
  validateModel(model);
  const result = await deriveTgcvCorrespondenceCandidates(model, catalogue);
  return { ...result, catalogue_sha256: await hash(catalogue) };
}

export function reviewCorrespondence(review, id, decision, chosenCandidateId = null) {
  assert(['ACCEPTED', 'REJECTED'].includes(decision), 'REVIEW_DECISION_INVALID');
  const candidate = review.candidates.find((item) => item.candidate_id === id);
  assert(candidate, 'UNKNOWN_CORRESPONDENCE');
  if (candidate.status === 'NEEDS_REVIEW' && decision === 'ACCEPTED') {
    assert(chosenCandidateId === id, 'EXPLICIT_CONFLICT_SELECTION_REQUIRED');
  }
  return {
    ...review,
    candidates: review.candidates.map((item) =>
      item === candidate
        ? {
            ...item,
            decision,
            ...(chosenCandidateId === id
              ? { resolution: { action: 'SELECTED_IN_CONFLICT', chosen_candidate_id: id } }
              : {}),
          }
        : item,
    ),
  };
}

export async function applyCorrespondences(model, catalogue, review, prior = []) {
  assert(
    review.source_model_sha256 === (await hash(model)) &&
      review.catalogue_sha256 === (await hash(catalogue)),
    'CORRESPONDENCE_REVIEW_STALE',
  );
  const reference = await deriveCorrespondences(model, catalogue);
  assert(
    review.candidates.length === reference.candidates.length &&
      review.candidates.every((candidate, i) => {
        const { decision, resolution, ...fields } = candidate;
        return (
          ['ACCEPTED', 'REJECTED', null].includes(decision) &&
          (!resolution || resolution.chosen_candidate_id === candidate.candidate_id) &&
          Object.entries(fields).every(
            ([key, value]) =>
              JSON.stringify(reference.candidates[i][key]) === JSON.stringify(value),
          )
        );
      }),
    'CORRESPONDENCE_REVIEW_INVALID',
  );
  const applied = await validateAcceptedCorrespondenceCandidates(
    model,
    catalogue,
    review.candidates,
    prior,
  );
  return applied.conflicts.length ? { ...applied, mappings: prior } : applied;
}

export { rankTgcvCandidates };
