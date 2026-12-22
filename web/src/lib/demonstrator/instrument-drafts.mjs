import { runModel } from './full-chain/engine.mjs';
import { canonical } from './full-chain/identity.mjs';
import { createScenario } from './full-chain/operations.mjs';

export function transitionDraft(parent, transition, { enabled, condition }) {
  const prior = parent.disabled_transitions ?? [];
  const disabled = enabled
    ? prior.filter((id) => id !== transition.id)
    : [...new Set([...prior, transition.id])];
  const evaluations = parent.condition_evaluations ?? {};
  const oldEvaluation = evaluations[transition.id];
  const hasEvaluation = transition.condition && condition && condition !== 'keep';
  const changed =
    enabled === prior.includes(transition.id) ||
    Boolean(
      hasEvaluation &&
      (oldEvaluation?.condition !== transition.condition || oldEvaluation.result !== condition),
    );

  return {
    changed,
    changes: {
      disabled_transitions: disabled,
      ...(hasEvaluation
        ? {
            condition_evaluations: {
              ...evaluations,
              [transition.id]: { condition: transition.condition, result: condition },
            },
          }
        : {}),
    },
  };
}

export function previewVariant(model, reference, parent, id, changes) {
  const updated = createScenario(model, id, parent, changes);
  const output = runModel(updated).scenario_results;
  return { model: updated, reference: output[reference], variant: output[id] };
}

export function reachableOptions(exploration, target) {
  return (exploration?.snapshot?.candidates ?? []).filter(
    (item) => !target || item.steps.at(-1)?.target_state === target,
  );
}

export function routesToIntermediateState(exploration, target) {
  const scenario = exploration?.scenario;
  if (!target || !scenario?.reachable_states.includes(target)) return [];
  const unique = new Map();
  for (const path of scenario.trajectories) {
    const end = path.findIndex(({ state }, index) => index > 0 && state === target);
    if (path[0].state === target || end < 0 || end === path.length - 1) continue;
    const prefix = path.slice(0, end + 1);
    const sequence = prefix.slice(1).map(({ transition }) => transition);
    const id = 'system-prefix:' + JSON.stringify(sequence);
    unique.set(id, { id, sequence, states: prefix.map(({ state }) => state) });
  }
  return [...unique.values()];
}

export function candidateSteps(candidate) {
  const systemSteps = candidate.steps.map((item) => item.system_transition_id);
  return systemSteps.every(Boolean)
    ? { source: 'STATE_TRANSITION_GRAPH', sequence: systemSteps }
    : { source: 'TGCV_TRANSFORMATION_GRAPH', sequence: candidate.transformation_ids };
}

export function routeThrough(steps) {
  return steps.length ? [steps[0].source_state, ...steps.map((step) => step.target_state)] : [];
}

export function clinicIndicator(reference, followUp) {
  const percent = ([count, total]) => (100 * count) / total;
  const before = percent(reference);
  const after = percent(followUp);
  return { before, after, difference: after - before };
}

export function currentTrace(state, trace, contextFingerprint) {
  return Boolean(
    trace &&
    trace.status === 'COMPLETED' &&
    trace.scenario_id &&
    state.model &&
    contextFingerprint === trace.input_sha256 &&
    (trace.trajectory_source !== 'TGCV_TRANSFORMATION_GRAPH' ||
      canonical(trace.effective_mappings) === canonical(state.effectiveMappings)),
  );
}

export function syntheticOutcome(trace, t) {
  return {
    execution_id: trace.execution_id,
    value: trace.final_state,
    unit: t('Estado del modelo', 'Model state'),
    source:
      t('Motor TGCV · simulación ', 'TGCV engine · simulation ') +
      trace.engine_version +
      ' · ' +
      trace.scenario_id,
    observedAt: new Intl.DateTimeFormat('sv-SE').format(new Date()),
    uncertainty: t(
      'Resultado sintético condicionado al modelo, al escenario y a la secuencia. Sin medición empírica.',
      'Synthetic result conditional on the model, scenario and sequence. No empirical measurement.',
    ),
  };
}

export function artifactSegments(text) {
  return String(text ?? '').split(/(\r?\n[\t ]*\r?\n(?:[\t ]*\r?\n)*)/);
}
