import { describe, expect, it } from 'vitest';
import { caseTemplate } from './fixtures/cases.mjs';
import { executeSequence, explore } from './full-chain/operations.mjs';
import {
  candidateSteps,
  clinicIndicator,
  previewVariant,
  reachableOptions,
  routeThrough,
  transitionDraft,
} from './instrument-drafts.mjs';

describe('Instrument drafts use existing source results', () => {
  it('prepares an independent intervention and transfers a real candidate', async () => {
    const model = caseTemplate('diamond', 'es').model;
    const source = model.scenarios.find(({ id }) => id === 'block_ac');
    const transition = model.transitions.find(({ id }) => id === 't_ac');
    const change = transitionDraft(source, transition, { enabled: true });
    const preview = previewVariant(model, source.id, source.id, 'qa-variant', change.changes);
    expect(model.scenarios).toHaveLength(2);
    expect(preview.reference.reachable_states).toEqual(['A', 'B', 'D']);
    expect(preview.variant.reachable_states).toEqual(['A', 'B', 'C', 'D']);

    const choices = reachableOptions(await explore(preview.model, 'qa-variant'), 'D');
    const candidate = choices.find((item) => routeThrough(item.steps).join('') === 'ACD');
    const prepared = candidateSteps(candidate);
    expect(prepared).toEqual({ source: 'STATE_TRANSITION_GRAPH', sequence: ['t_ac', 't_cd'] });
    const restricted = await executeSequence(preview.model, source.id, prepared.sequence);
    const restored = await executeSequence(preview.model, 'qa-variant', prepared.sequence);
    expect(restricted).toMatchObject({
      status: 'BLOCKED',
      final_state: 'A',
      blocked_step: { index: 1 },
    });
    expect(restored).toMatchObject({ status: 'COMPLETED', final_state: 'D' });
  });

  it('preserves independent condition states and indicator denominators', () => {
    const transition = { id: 't_ac', condition: 'admitted' };
    const parent = {
      id: 'baseline',
      condition_evaluations: { other: { condition: 'other', result: 'TRUE' } },
    };
    for (const condition of ['TRUE', 'FALSE', 'UNKNOWN']) {
      const draft = transitionDraft(parent, transition, { enabled: true, condition });
      expect(draft.changed).toBe(true);
      expect(draft.changes.condition_evaluations).toEqual({
        ...parent.condition_evaluations,
        t_ac: { condition: 'admitted', result: condition },
      });
    }
    expect(clinicIndicator([56, 200], [36, 200])).toEqual({
      before: 28,
      after: 18,
      difference: -10,
    });
    expect(clinicIndicator([48, 50], [48, 50]).difference).toBe(0);
    expect(clinicIndicator([30, 200], [24, 200]).difference).toBe(-3);
  });
});
