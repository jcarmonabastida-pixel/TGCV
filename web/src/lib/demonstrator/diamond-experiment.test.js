import { describe, expect, it } from 'vitest';
import { createCoordinator } from './coordinator.mjs';
import {
  diamondComparison,
  diamondPathsToGoal,
  draftDiamondIntervention,
} from './diamond-experiment.mjs';
import { caseTemplate } from './fixtures/cases.mjs';
import { createStore, newCase } from './store.mjs';

describe('Diamond transition preview', () => {
  it('computes both scenarios without writing and confirms an independent variant', async () => {
    const store = createStore({
      save: async (snapshot) => snapshot.token,
    });
    const coordinator = createCoordinator(store);
    await store.addCase(newCase(caseTemplate('diamond', 'es')));
    const original = store.current().snapshot;
    const model = store.state().model;

    const before = diamondComparison(model, 'block_ac', 'block_ac');
    expect(before.reference.reachable_states).toEqual(['A', 'B', 'D']);
    expect(diamondPathsToGoal(before.reference)).toBe(1);

    const draft = draftDiamondIntervention(model, 'block_ac', 'block_ac', true);
    expect(draft.comparison.variant.reachable_states).toEqual(['A', 'B', 'C', 'D']);
    expect(diamondPathsToGoal(draft.comparison.variant)).toBe(2);
    expect(store.current().snapshot).toBe(original);

    const command = await coordinator.execute('FCAPI06', {
      id: draft.id,
      parentId: 'block_ac',
      changes: draft.changes,
    });
    expect(command.status).toBe('PASS');
    expect(store.state().model.scenarios.slice(0, -1)).toEqual(model.scenarios);
    expect(store.state().model.scenarios.at(-1)).toEqual({
      id: draft.id,
      disabled_transitions: [],
    });
    expect(store.state().revision).toBe(original.cases[original.active].revision + 1);

    const sibling = draftDiamondIntervention(store.state().model, 'block_ac', 'block_ac', true);
    expect(sibling.id).not.toBe(draft.id);
    expect(sibling.model.scenarios.slice(0, -1)).toEqual(store.state().model.scenarios);
    expect(draftDiamondIntervention(model, 'block_ac', 'block_ac', false).changed).toBe(false);
  });
});
