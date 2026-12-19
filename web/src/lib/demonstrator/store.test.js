import { expect, it } from 'vitest';
import { createCoordinator } from './coordinator.mjs';
import { caseTemplate } from './fixtures/cases.mjs';
import { createStore, exportCase, inspectCase, newCase } from './store.mjs';

function memory() {
  let confirmed = null;
  let fail = false;
  return {
    load: async () => confirmed,
    save: async (state, expected) => {
      if (fail || (confirmed?.token ?? null) !== expected) throw new Error('REVISION_CONFLICT');
      confirmed = state;
      return state.token;
    },
    fail: () => {
      fail = true;
    },
  };
}

it('Q17/Q20/Q21 · nav keeps revision, stale results cannot mutate and failed write recovers prior snapshot', async () => {
  const persistence = memory();
  const store = createStore(persistence);
  const original = await store.addCase(newCase(caseTemplate('diamond', 'es')));
  store.navigate({ mode: 'free', phase: 4, scenario: 'block_ac' });
  expect(store.state().revision).toBe(original.revision);
  expect(store.state().cycles[0].gates.every((gate) => gate.status === 'NOT_REVIEWED')).toBe(true);
  await store.command('editArtifact', { code: 'A1', patch: { text: 'confirmed' } });
  const obsolete = await store.command(
    'computation',
    { kind: 'FCAPI09', scenario: 'baseline' },
    original,
  );
  expect(obsolete).toBeNull();
  persistence.fail();
  await store.command('editArtifact', { code: 'A1', patch: { text: 'in memory' } });
  expect(store.current().runtime.persistence).toBe('UNSAVED');
  const recovered = createStore(persistence);
  await recovered.load();
  expect(recovered.state().cycles[0].artifacts.A1.text).toBe('confirmed');
});

it('Q15/Q16 · decisions never grant authorisation and renewal preserves learning', async () => {
  const store = createStore(memory());
  await store.addCase(newCase(caseTemplate('clinic', 'es')));
  const coordinator = createCoordinator(store);
  const run = async (id, input) => (await coordinator.execute(id, input)).output;
  const alternative = await run('VAPI05', { title: 'Propuesta', description: 'Revisión diaria' });
  const decision = await run('VAPI09', {
    authority: 'Dir.',
    rationale: 'Considerar piloto',
    scope: 'Piloto',
    conclusion: 'test',
    alternativeId: alternative.id,
  });
  const scope = {
    scope: 'Piloto',
    responsible: 'Coordinación',
    actions: 'Revisar',
    safeguards: 'Mantener reglas',
    resources: 'Equipo',
  };
  const plan = await run('VAPI11', { ...scope, decisionId: decision.id });
  const realization = {
    ...scope,
    planId: plan.id,
    executionDate: '2026-12-19',
    description: 'Registro de prueba',
  };
  await expect(run('VAPI12', { ...realization, authorizationId: 'missing' })).rejects.toThrow();
  const limited = await run('VAPI10', {
    authority: 'Dir.',
    decisionId: decision.id,
    permission: 'design',
    scope: scope.scope,
    resources: scope.resources,
    safeguards: scope.safeguards,
    validUntil: '2026-12-31',
  });
  await expect(run('VAPI12', { ...realization, authorizationId: limited.id })).rejects.toThrow(
    'REALIZATION_NOT_AUTHORIZED',
  );
  for (const gate of store.state().cycles[0].gates) {
    await run('VAPI16', {
      gate: gate.id,
      status: 'revise',
      reviewer: 'Dir.',
      rationale: 'Revisión humana',
    });
  }
  expect(store.state().gateReviews).toHaveLength(7);
  const previous = store.state().activeCycle;
  const learning = await run('VAPI15', {
    finding: 'Conservar referencia',
    uncertainty: 'Carga',
    nextAction: 'Medir',
  });
  const renewed = await run('VAPI17', {
    learningId: learning.id,
    capabilities: ['Comparar carga'],
  });
  expect(renewed.previousId).toBe(previous);
  expect(renewed.capabilities[0].source).toBe(learning.id);
  expect(store.state().cycles).toHaveLength(2);
});

it('Q19/Q22/Q23 · variant preserves baseline and package links survive recovery', async () => {
  const store = createStore(memory());
  await store.addCase(newCase(caseTemplate('diamond', 'en')));
  const coordinator = createCoordinator(store);
  const reference = store.state().model.scenarios[0];
  await coordinator.execute('FCAPI06', {
    id: 'trial',
    parentId: 'baseline',
    changes: { disabled_transitions: ['t_ab'] },
  });
  expect(store.state().model.scenarios[0]).toEqual(reference);
  const pkg = await exportCase(store);
  const restored = createStore(memory());
  const owner = createCoordinator(restored);
  await owner.confirmImport(await owner.inspectImport(JSON.stringify(pkg)));
  expect(restored.state().model.scenarios).toEqual(store.state().model.scenarios);
  await expect(inspectCase({ ...pkg, case: { ...pkg.case, revision: 82 } })).rejects.toThrow();
});
