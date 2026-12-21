import { expect, test, type Locator, type Page } from '@playwright/test';

async function diamond(page: Page) {
  await page.goto('/experimenta/');
  await page.locator('[data-case=diamond]').click();
  const work = page.locator('[data-workspace]');
  await expect(work.locator('[data-region=session] h3')).toHaveText('Diamond');
  return work;
}

async function instrument(work: Locator, index: number) {
  const panel = work.locator('details[data-region=instruments]');
  if ((await panel.getAttribute('open')) === null) await panel.locator(':scope > summary').click();
  await panel.locator(`nav button[data-index="${index}"]`).click();
}

async function command(work: Locator, action: string) {
  const form = work.locator(`form[data-command="${action}"]:visible`);
  if (!(await form.count())) {
    const hidden = work.locator(`form[data-command="${action}"]`);
    const summary = hidden.locator('xpath=ancestor::details[1]/summary');
    if (await summary.isVisible()) await summary.click();
  }
  await expect(form).toBeVisible();
  return form;
}

async function fill(form: Locator, values: Record<string, string>) {
  for (const [name, value] of Object.entries(values))
    await form.locator(`[name="${name}"]`).fill(value);
}

async function simulate(work: Locator, steps: string[]) {
  for (const item of await work
    .locator('[data-action=removeStep]')
    .all()
    .then((items) => items.reverse()))
    await item.click();
  const append = await command(work, 'appendStep');
  for (const step of steps) {
    await append.locator('select').selectOption(step);
    await append.locator('button').click();
  }
  await work.locator('[data-action=simulateSteps]').click();
}

test('R4-C · Modelizar y Experimentar conservan la referencia y distinguen condición y cambio', async ({
  page,
}) => {
  const work = await diamond(page);
  await instrument(work, 0);
  await work.locator('select[name=transition]:visible').selectOption('t_ac');
  const model = await command(work, 'transition');
  await model.locator('[name=condition]').fill('prueba del modelo');
  await model.locator('button').click();
  await expect(
    work.locator('[data-region=work] td').filter({ hasText: 'prueba del modelo' }),
  ).toBeVisible();
  const session = work.locator('[data-region=session] p');
  const revision = await session.innerText();
  await instrument(work, 1);
  await expect(session).toHaveText(revision);
  const variants = await command(work, 'variant');
  const comparison = work.locator('form[data-command=compare]');
  for (const [id, condition] of [
    ['c-verdadera', 'TRUE'],
    ['c-falsa', 'FALSE'],
    ['c-incierta', 'UNKNOWN'],
  ]) {
    await work.locator('select[name=scenario]').selectOption('baseline');
    await variants.locator('[name=id]').fill(id);
    await variants.locator('[name=transition]').selectOption('t_ac');
    await variants.locator('[name=condition]').selectOption(condition);
    await variants.locator('button').click();
    await expect(work.locator('select[name=scenario]')).toHaveValue(id);
    await comparison.locator('select[name=referenceId]').selectOption('baseline');
    await comparison.locator('button').click();
    const result = work.locator(
      `[data-comparison-reference=baseline][data-comparison-active=${id}]`,
    );
    await expect(result).toBeVisible();
    if (condition === 'TRUE')
      await expect(result.getByRole('cell', { name: 'C', exact: true })).toBeVisible();
    else await expect(result.getByRole('cell', { name: 'C', exact: true })).toHaveCount(0);
  }
  await work.locator('select[name=scenario]').selectOption('baseline');
  await expect(work.locator('[data-comparison-active]')).toHaveCount(0);
});

test('R4-C · Explorar mantiene rutas alternativas y una preferencia reversible', async ({
  page,
}, info) => {
  const work = await diamond(page);
  await work.locator('select[name=scenario]').selectOption('block_ac');
  await instrument(work, 1);
  await work.locator('[data-editor-trigger="diamond"]').click();
  await page.getByRole('dialog').getByRole('button', { name: 'Crear variante' }).click();
  await expect(work.locator('[data-comparison-active=diamond-restored]')).toBeVisible();
  await instrument(work, 2);
  await work.locator('select[name=exploreView]').selectOption('paths');
  await work.locator('[data-action=explore]').click();
  await work.locator('select[name=targetState]').selectOption('D');
  const candidates = work.locator('select[name=candidate] option');
  await expect(candidates).toHaveCount(2);
  await expect(
    work.locator('[data-enumerated-state-paths]').getByText('A → B → D', { exact: true }),
  ).toBeVisible();
  await expect(
    work.locator('[data-enumerated-state-paths]').getByText('A → C → D', { exact: true }),
  ).toBeVisible();
  await work.locator('select[name=candidate]').selectOption({ index: 1 });
  await expect(work.locator('[data-edge-state=candidate]')).toHaveCount(2);
  const ranking = await command(work, 'rank');
  await ranking.locator('button').click();
  await expect(work.getByText(/^Empate /).first()).toBeVisible();
  await ranking.locator('[name=constraint]').selectOption('forbid_transformation');
  await ranking.locator('[name=restricted]').fill('tau_t_ac');
  await ranking.locator('button').click();
  await expect(work.getByRole('cell', { name: 'No admisible', exact: true }).first()).toBeVisible();
  await expect(work.getByRole('cell', { name: 'Admisible', exact: true }).first()).toBeVisible();
  await work.locator('[data-region=work]').screenshot({ path: info.outputPath('C-explorar.png') });
});

test('R4-C · Evaluar vincula evidencia contradictoria, incomparabilidad y abstención', async ({
  page,
}, info) => {
  const work = await diamond(page);
  await instrument(work, 3);
  const alternative = await command(work, 'VAPI05');
  for (const title of ['QA referencia', 'QA alternativa']) {
    await fill(alternative, { title, description: 'Ensayo sintético y límites documentados' });
    await alternative.locator('button').click();
    await expect(
      work.locator('[data-alternative-comparison] h5').filter({ hasText: title }),
    ).toBeVisible();
  }
  const hypothesis = await command(work, 'VAPI06');
  await fill(hypothesis, {
    statement: 'Hipótesis de contraste',
    mechanism: 'Cambiar la ruta',
    test: 'Comparar las rutas',
  });
  await hypothesis.locator('button').click();
  await expect(
    work
      .locator('[data-alternative-comparison]')
      .getByText('Hipótesis de contraste', { exact: true }),
  ).toBeVisible();
  const evidence = await command(work, 'VAPI07');
  for (const direction of ['supports', 'contradicts']) {
    await evidence.locator('[name=hypothesisId]').selectOption({ index: 1 });
    await fill(evidence, {
      statement: 'Evidencia QA ' + direction,
      source: 'Informe sintético QA',
      context: 'Diamond',
      method: 'Comparación',
      limitations: 'Contexto limitado',
    });
    await evidence.locator('[name=direction]').selectOption(direction);
    await evidence.locator('button').click();
    await expect(evidence.locator('[name=statement]')).toHaveValue('');
  }
  await expect(work.locator('[data-evidence-conflict]')).toBeVisible();
  const evaluate = await command(work, 'evaluate');
  for (const [index, unit, status] of [
    [0, 'pasos', 'ASSESSED'],
    [1, 'horas', 'INCOMPARABLE'],
    [1, 'pasos', 'ABSTAINED'],
  ] as const) {
    await evaluate.locator('[name=alternativeId]').selectOption({ index });
    await fill(evaluate, {
      criterion0: 'Esfuerzo',
      observation0: '2',
      unit0: unit,
      context0: 'Misma sesión',
      observer0: 'QA',
      rationale: 'Interpretación limitada a la unidad registrada',
    });
    if (status === 'ABSTAINED') await evaluate.locator('[name=abstain]').check();
    await evaluate.locator('button').click();
    await expect(work.locator(`[data-evaluation-status=${status}]`).last()).toBeVisible();
  }
  const decision = await command(work, 'VAPI09');
  await decision.locator('[name=conclusion]').selectOption('defer');
  await fill(decision, {
    authority: 'QA',
    scope: 'Ensayo sintético',
    rationale: 'Revisar el contraste de evidencias',
  });
  await decision.locator('[name=evidenceIds]').first().check();
  await decision.locator('button').click();
  const authorisation = await command(work, 'VAPI10');
  await expect(authorisation.locator('[name=decisionId] option')).toHaveCount(1);
  await expect(authorisation.locator('[name=permission]')).toHaveValue('design');
  await work.locator('[data-region=work]').screenshot({ path: info.outputPath('C-evaluar.png') });
});

test('R4-C · Realizar y Valorar recuperan la primera detención, trazas y perspectivas', async ({
  page,
}, info) => {
  const work = await diamond(page);
  await instrument(work, 4);
  await work.locator('select[name=scenario]').selectOption('block_ac');
  await simulate(work, ['t_ac', 't_cd']);
  const blocked = work.locator('[data-trace-status=BLOCKED]');
  await expect(blocked.locator('[data-first-blocked]')).toHaveCount(1);
  await expect(blocked).toContainText('Estado final A');
  await expect(blocked.getByRole('button')).toHaveCount(1);
  await simulate(work, ['t_ab', 't_bd']);
  const complete = work.locator('[data-trace-status=COMPLETED]');
  await expect(complete).toContainText('Estado final D');
  await complete.locator('button[data-action=traceStep]').first().click();
  await expect(complete.locator('button[data-action=traceStep]').first()).toHaveAttribute(
    'aria-pressed',
    'true',
  );
  await simulate(work, ['t_ab']);
  const traces = await command(work, 'compareTraces');
  await traces.locator('button').click();
  await expect(work.locator('[data-trace-comparison] [data-trace-status]')).toHaveCount(2);
  await work.locator('[data-region=work]').screenshot({ path: info.outputPath('C-realizar.png') });

  await instrument(work, 5);
  const outcome = await command(work, 'VAPI13');
  for (const [index, value] of [
    [0, 'Dos pasos QA'],
    [1, 'Un paso QA'],
  ] as const) {
    await outcome.locator('[name=execution_id]').selectOption({ index });
    await fill(outcome, {
      value,
      unit: 'pasos',
      observedAt: '2026-12-19',
      source: 'Traza sintética QA',
      uncertainty: 'Válido para el modelo de juguete',
    });
    await outcome.locator('button').click();
    await expect(
      work.locator('[data-outcome-comparison]').getByText(value + ' pasos', { exact: true }),
    ).toBeVisible();
  }
  const assessment = await command(work, 'VAPI14');
  for (const [index, observer] of [
    [0, 'Operaciones QA'],
    [1, 'Revisión QA'],
  ] as const) {
    await assessment.locator('[name=outcome_id]').selectOption({ index });
    await fill(assessment, {
      observer,
      criterion: 'Esfuerzo',
      context: 'Modelo de juguete',
      rule: 'Pasos observados',
      rationale: 'Cada observador conserva su interpretación',
    });
    await assessment.locator('button').click();
    await expect(
      work.locator('select[name=perspective] option').filter({ hasText: observer }),
    ).toHaveCount(1);
  }
  await expect(work.locator('[data-outcomes-incomparable]')).toBeVisible();
  await work.locator('select[name=perspective]').selectOption('Operaciones QA');
  await expect(
    work.locator('[data-outcome-comparison]').getByText('Operaciones QA', { exact: true }),
  ).toBeVisible();
  await expect(
    work.locator('[data-outcome-comparison]').getByText('Revisión QA', { exact: true }),
  ).toHaveCount(0);
  await work.locator('[data-region=work]').screenshot({ path: info.outputPath('C-valorar.png') });
});
