import { expect, test } from 'vitest';
import { caseTemplate } from './fixtures/cases.mjs';
import { createCoordinator } from './coordinator.mjs';
import { createStore, newCase } from './store.mjs';
import { displaysResult, resultContext } from './result-context.mjs';

test('Q20 / FID-04-C03: read-only result cannot become current after a model revision', async () => {
  const store = createStore({ save: async (snapshot) => snapshot.token });
  await store.addCase(newCase(caseTemplate('diamond', 'es')));
  const start = store.state();
  const context = resultContext(start, 'FCAPI08', 'baseline');
  const pending = createCoordinator(store).execute('FCAPI08');
  await store.command('model', { model: { ...start.model, initial_state: 'B' } });
  const result = await pending;
  expect(result.revision).toBe(start.revision);
  expect(displaysResult({ result, context }, store.state(), 'baseline')).toBe(false);
});

test('Q17 / FID-04-C03: layout and an unrelated variant preserve the local accessibility result', async () => {
  const store = createStore({ save: async (snapshot) => snapshot.token });
  await store.addCase(newCase(caseTemplate('diamond', 'es')));
  const coordinator = createCoordinator(store);
  const started = store.state();
  const context = resultContext(started, 'FCAPI08', 'baseline');
  const result = await coordinator.execute('FCAPI08');
  await store.command('layout', { id: 'A', x: 77, y: 55 });
  await coordinator.execute('FCAPI06', {
    id: 'trial',
    changes: { disabled_transitions: ['t_ac'] },
  });
  expect(displaysResult({ result, context }, store.state(), 'baseline')).toBe(true);
  expect(displaysResult({ result, context }, store.state(), 'trial')).toBe(false);
});
