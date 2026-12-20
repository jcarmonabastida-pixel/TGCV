import { describe, expect, it } from 'vitest';
import { diamondActivities } from './case-activities.mjs';
import { createCoordinator } from './coordinator.mjs';
import { caseTemplate } from './fixtures/cases.mjs';
import { createStore, newCase } from './store.mjs';

describe('R2 case readings and reuse', () => {
  it('enumerates the nine Diamond discoveries without editing either reference scenario', async () => {
    expect(diamondActivities.flatMap((item) => item.discoveries).sort()).toEqual(
      Array.from({ length: 9 }, (_, i) => 'D0' + (i + 1)),
    );
    const store = createStore();
    await store.addCase(newCase(caseTemplate('diamond', 'es')));
    const original = store.state().model.scenarios;
    const coordinator = createCoordinator(store);
    await coordinator.execute('FCAPI06', {
      id: 'diamond-restored',
      parentId: 'block_ac',
      changes: { disabled_transitions: [] },
    });
    store.navigate({ scenario: 'diamond-restored' });
    const { output } = await coordinator.execute('FCAPI10', { referenceId: 'block_ac' });
    expect(output.reachability.added).toEqual(['C']);
    expect(output.reachability.removed).toEqual([]);
    expect(store.state().model.scenarios.filter(({ id }) => id !== 'diamond-restored')).toEqual(
      original,
    );
  });

  it('gives CLINIC fictional provenance without fabricating a computable model or authority', () => {
    const record = newCase(caseTemplate('clinic', 'es'));
    const independent = newCase(caseTemplate('clinic', 'en'));
    expect(record.model).toBeNull();
    expect(record.authorizations).toEqual([]);
    expect(record.realizations).toEqual([]);
    expect(record.alternatives.map(({ id }) => id)).toEqual(['O0', 'O1', 'O2', 'O3', 'O4']);
    expect(
      record.evidence.every(
        (item) =>
          item.nature === 'fiction' &&
          item.cycleId === record.activeCycle &&
          item.statement.es &&
          item.statement.en,
      ),
    ).toBe(true);
    expect(
      record.vsm.relations.filter(({ bidirectional }) => bidirectional).map(({ id }) => id),
    ).toEqual(['R03', 'R04', 'R05']);
    expect(independent.evidence[0].cycleId).not.toBe(record.evidence[0].cycleId);
  });
});
