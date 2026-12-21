import { runModel } from './full-chain/engine.mjs';
import { createScenario } from './full-chain/operations.mjs';

const resultsByModel = new WeakMap();

export function diamondComparison(model, referenceId, variantId) {
  let results = resultsByModel.get(model);
  if (!results) {
    results = runModel(model).scenario_results;
    resultsByModel.set(model, results);
  }
  return {
    reference: results[referenceId],
    variant: results[variantId],
  };
}

export function diamondPathsToGoal(result) {
  return result.trajectories.filter((path) => path.at(-1)?.state === 'D').length;
}

export function draftDiamondIntervention(model, sourceId, referenceId, enabled) {
  const source = model.scenarios.find(({ id }) => id === sourceId);
  const disabled = source.disabled_transitions ?? [];
  const changed = enabled === disabled.includes('t_ac');
  const stem = enabled ? 'diamond-restored' : 'diamond-restricted';
  let id = stem;
  for (let suffix = 2; model.scenarios.some((scenario) => scenario.id === id); suffix++) {
    id = stem + '-' + suffix;
  }
  const changes = {
    disabled_transitions: enabled
      ? disabled.filter((item) => item !== 't_ac')
      : [...new Set([...disabled, 't_ac'])],
  };
  const draftModel = changed ? createScenario(model, id, sourceId, changes) : model;
  const variantId = changed ? id : sourceId;
  return {
    id: variantId,
    changes,
    changed,
    model: draftModel,
    comparison: diamondComparison(draftModel, referenceId, variantId),
  };
}
