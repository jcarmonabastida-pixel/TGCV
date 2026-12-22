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

it('preserves independently saved A8 sections without creating a formal learning record', async () => {
  const persistence = memory();
  const store = createStore(persistence);
  await store.addCase(newCase(caseTemplate('clinic', 'es')));
  const coordinator = createCoordinator(store);
  const write = (field, text) => store.command('saveLearningSection', { field, text });
  await write('finding', 'Conservar la comparación');
  await expect(
    coordinator.execute('VAPI15', { finding: 'Conservar la comparación' }),
  ).rejects.toThrow('REQUIRED_FIELDS');
  await write('nextAction', 'Revisar cobertura');
  const recovered = createStore(persistence);
  await recovered.load();
  const state = recovered.state();
  const draft = state.cycles[0].artifacts.A8.learningDraft;
  expect(draft).toEqual({ finding: 'Conservar la comparación', nextAction: 'Revisar cobertura' });
  expect(state.learning).toHaveLength(0);
  const inspected = await inspectCase(await exportCase(recovered));
  expect(inspected.case.cycles[0].artifacts.A8.learningDraft).toEqual(draft);
  await createCoordinator(recovered).execute('VAPI15', { ...draft, uncertainty: 'Comparabilidad' });
  expect(recovered.state().learning).toHaveLength(1);
  expect(recovered.state().cycles[0].artifacts.A8.learningDraft).toBeUndefined();
  expect(
    recovered.current().snapshot.records.at(-1).snapshot.cycles[0].artifacts.A8.learningDraft,
  ).toEqual(draft);
});

it('Q10/Q11/Q12 · preserves heterogeneous criteria and separate contextual assessments', async () => {
  const store = createStore(memory());
  await store.addCase(newCase(caseTemplate('diamond', 'es')));
  const coordinator = createCoordinator(store);
  const run = async (id, input) => (await coordinator.execute(id, input)).output;
  const alternative = await run('VAPI05', {
    title: 'Probar',
    description: 'Evaluación por criterio',
  });
  const views = [
    {
      criterion: 'Acceso',
      observation: 'Más opciones',
      unit: 'cualitativo',
      context: 'Prueba',
      observer: 'Participante',
    },
    {
      criterion: 'Esfuerzo',
      observation: 'Mayor carga',
      unit: 'horas',
      context: 'Prueba',
      observer: 'Analista',
    },
  ];
  const evaluation = await run('VAPI08', {
    alternativeId: alternative.id,
    criteria: views,
    rationale: 'Trade-offs',
  });
  expect(evaluation.criteria).toEqual(views);
  expect(evaluation).not.toHaveProperty('score');
  const incompatible = await run('VAPI08', {
    alternativeId: alternative.id,
    criteria: [{ ...views[0], observer: 'Otro' }],
    rationale: 'Diferente perspectiva',
  });
  expect(incompatible.status).toBe('INCOMPARABLE');
  const trace = await run('FCAPI13', { sequence: ['t_ab', 't_bd'] });
  expect(store.state().outcomes).toEqual([]);
  const outcome = await run('VAPI13', {
    execution_id: trace.execution_id,
    value: 'D',
    unit: 'estado',
    observedAt: '2026-12-19',
    source: 'Modelo',
    uncertainty: 'Sintético',
  });
  expect(outcome.nature).toBe('synthetic');
  expect(store.state().assessments).toEqual([]);
  for (const view of views) {
    await run('VAPI14', {
      outcome_id: outcome.id,
      criterion: view.criterion,
      observer: view.observer,
      context: view.context,
      rule: 'Explícita',
      rationale: 'Valoración contextual',
    });
  }
  expect(store.state().assessments.map((item) => item.observer)).toEqual([
    'Participante',
    'Analista',
  ]);
});

it('Q14/Q18 · contextual revisions invalidate formalisation while keeping prior records', async () => {
  const store = createStore(memory());
  await store.addCase(newCase(caseTemplate('clinic', 'es')));
  const coordinator = createCoordinator(store);
  const run = async (id, input) => (await coordinator.execute(id, input)).output;
  const model = caseTemplate('own', 'es', 'Trabajo').model;
  await store.command('model', { model });
  await expect(run('FCAPI09', {})).rejects.toThrow('FORMALIZATION_REQUIRED');
  const fields = {
    selection: 'E01',
    abstraction: 'Estados',
    assumptions: 'Simplificación',
    basis: 'R01',
    reviewer: 'Revisor',
    vsmRevision: store.state().vsm.revision,
    modelRevision: store.state().modelRevision,
  };
  const proposed = await run('VAPI04', { ...fields, status: 'PROPOSED' });
  await expect(run('FCAPI09', {})).rejects.toThrow('FORMALIZATION_REQUIRED');
  const approved = await run('VAPI04', { ...fields, status: 'CONFIRMED', proposalId: proposed.id });
  expect((await run('FCAPI09', {})).reachable_states).toEqual(['S0']);
  const before = store.state().vsm;
  await run('VAPI03', {
    ...before,
    elements: [
      ...before.elements,
      { id: 'USER-1', label: 'Nueva capacidad', type: 'capability', nature: 'hypothesis' },
    ],
  });
  expect(store.view(3, 'capability', 'current').elements.some((item) => item.id === 'USER-1')).toBe(
    true,
  );
  expect(store.state().validity[approved.id]).toBe('STALE');
  await expect(run('FCAPI09', {})).rejects.toThrow('FORMALIZATION_REQUIRED');
});
