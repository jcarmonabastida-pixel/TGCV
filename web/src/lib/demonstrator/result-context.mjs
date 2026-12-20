import { canonical } from './full-chain/identity.mjs';

const modelOperations = new Set([
  'FCAPI07',
  'FCAPI08',
  'FCAPI09',
  'FCAPI10',
  'FCAPI11',
  'FCAPI12',
  'FCAPI13',
  'FCAPI15',
  'FCAPI16',
]);
const fullScenarioSet = new Set(['FCAPI11', 'FCAPI12', 'FCAPI13', 'FCAPI15', 'FCAPI16']);
const useMapping = new Set([
  'FCAPI08',
  'FCAPI10',
  'FCAPI11',
  'FCAPI12',
  'FCAPI13',
  'FCAPI15',
  'FCAPI16',
]);

export function resultContext(state, operation, scenario, input = {}) {
  if (!state) return null;
  if (operation === 'FCAPI14') {
    return canonical([state.id, state.traces, state.outcomes, state.assessments]);
  }
  if (!modelOperations.has(operation) || !state.model) {
    return canonical([state.id, state.activeCycle, state.revision]);
  }
  const { scenarios, ...model } = state.model;
  const compared =
    operation === 'FCAPI10' ? [input.referenceId ?? 'baseline', scenario] : [scenario];
  return canonical([
    state.id,
    state.activeCycle,
    state.modelRevision,
    model,
    fullScenarioSet.has(operation)
      ? scenarios
      : scenarios.filter((row) => compared.includes(row.id)),
    useMapping.has(operation) ? state.effectiveMappings : [],
    state.templateId === 'CLINIC-001'
      ? [
          state.vsm.revision,
          state.formalizations.map((entry) => [entry.id, state.validity[entry.id] ?? null]),
        ]
      : null,
    operation === 'FCAPI16' ? [state.traces, state.outcomes, state.assessments] : null,
  ]);
}

export function displaysResult(entry, state, scenario) {
  return (
    entry.result.caseId === state?.id &&
    entry.result.scenarioId === scenario &&
    entry.result.status !== 'NOT_RUN' &&
    entry.context === resultContext(state, entry.result.operationId, scenario, entry.input)
  );
}
