import { expect, test, type Locator } from '@playwright/test';
import { reveal } from '../pt4-controls';

async function openDetails(details: Locator) {
  if ((await details.getAttribute('open')) === null)
    await details.locator(':scope > summary').click();
}

async function activity(work: Locator, index: number) {
  const selector = work.locator('[data-diamond-guide] > details');
  await openDetails(selector);
  await selector.locator(`[data-action=activity][data-index="${index}"]`).click();
  await expect(work.locator('[data-diamond-guide]')).toHaveAttribute(
    'data-diamond-guide',
    String(index),
  );
  return work.locator('[data-diamond-guide]');
}

async function append(work: Locator, ids: string[]) {
  const form = work.locator('form[data-command=appendStep]');
  await openDetails(form.locator('xpath=ancestor::details[1]'));
  for (const id of ids) {
    await form.locator('select').selectOption(id);
    await form.locator('button').click();
  }
  await work.locator('[data-action=simulateSteps]').click();
}

test('R4-D · Diamond enlaza descubrimientos, diagnóstico, alternativas, traza y recuperación', async ({
  page,
}, info) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case=diamond]').click();
  const work = page.locator('[data-workspace]');
  await expect(work.locator('select[name=depth]')).toHaveValue('essential');
  let guide = await activity(work, 0);
  await expect(work.locator('select[name=representation]')).toHaveValue('state');
  await guide.locator('[data-action=guideTgcv]').click();
  await expect(work.locator('[data-node-kind=transformation]').first()).toBeVisible();

  guide = await activity(work, 1);
  await guide.locator('[data-action=guideBlocked]').click();
  await expect(guide.locator('[data-guide-finding]')).toContainText('Deshabilitada');
  guide = await activity(work, 2);
  await guide.locator('[data-action=diamondToggle]').click();
  await page.getByRole('dialog').getByRole('button', { name: 'Crear variante' }).click();
  await expect(
    work.locator('[data-comparison-reference=block_ac][data-comparison-active=diamond-restored]'),
  ).toBeVisible();
  guide = await activity(work, 3);
  await expect(guide.locator('[data-guide-finding]')).toContainText('C');

  guide = await activity(work, 4);
  await guide.locator('[data-action=guidePaths]').click();
  await work.locator('select[name=targetState]').selectOption('D');
  await expect(work.locator('[data-action=chooseCandidate]')).toHaveCount(2);
  await work.locator('[data-action=chooseCandidate]').filter({ hasText: 'A → C → D' }).click();
  await expect(work.locator('[data-edge-state=candidate]')).toHaveCount(2);
  if (info.project.name === 'chromium-desktop')
    await work
      .locator('[data-region=work]')
      .screenshot({ path: info.outputPath('D-Diamond-ES-rutas.png') });

  guide = await activity(work, 5);
  await work.locator('select[name=scenario]').selectOption('block_ac');
  await append(work, ['t_ac', 't_cd']);
  await expect(work.locator('[data-first-blocked]')).toContainText('Deshabilitada');
  await reveal(work.locator('[data-action=removeStep]'));
  await work.locator('[data-action=removeStep]').nth(1).click();
  await work.locator('[data-action=removeStep]').first().click();
  await append(work, ['t_ab', 't_bd']);
  await expect(guide.locator('[data-guide-finding]')).toContainText('D · Completado');

  guide = await activity(work, 6);
  await expect(guide.locator('h5')).toContainText('criterio');
  await activity(work, 7);
  const exportRun = work.locator('form[data-command=exportRun]');
  await openDetails(exportRun.locator('xpath=ancestor::details[1]'));
  const runChoice = exportRun.locator('select option').last();
  await exportRun.locator('select').selectOption((await runChoice.getAttribute('value'))!);
  const downloadEvent = page.waitForEvent('download');
  await exportRun.locator('button').click();
  const download = await downloadEvent;
  expect(download.suggestedFilename()).toMatch(/\.json$/);

  const revision = await work.locator('[data-region=session] p').innerText();
  await (await reveal(work.locator('select[name=mode]'))).selectOption('free');
  await (await reveal(work.locator('select[name=depth]'))).selectOption('detail');
  await page.reload();
  await expect(page.locator('.pt4-entrance')).toBeVisible();
  await page.locator('[data-case=recover]').click();
  await work.locator('form[data-command=resumeCase] button').click();
  await expect(work.locator('[data-region=session] p')).toHaveText(revision);
  await expect(work.locator('select[name=scenario]')).toHaveValue('block_ac');
  await expect(work.locator('select[name=mode]')).toHaveValue('free');
  await (await reveal(work.locator('select[name=mode]'))).selectOption('guided');
  await expect(work.locator('[data-diamond-guide="7"] h5')).toBeVisible();
  await work.locator('[data-diamond-guide] [data-action=casePicker]').click();
  await page.locator('[data-case=recover]').click();
  const input = work.locator('form[data-command=import] input[type=file]');
  if (!(await input.isVisible())) await openDetails(input.locator('xpath=ancestor::details[1]'));
  await input.setInputFiles((await download.path())!);
  await work.locator('form[data-command=import] button').click();
  await expect(work.getByText('Replay verificado', { exact: true }).first()).toBeVisible();
});

test('R4-D · CLINIC-001 separa hipótesis, decisión, plan y resultados ficticios', async ({
  page,
}, info) => {
  await page.goto('/en/experiment/');
  await page.locator('[data-case=clinic]').click();
  const work = page.locator('[data-workspace]');
  const go = async (phase: string) => {
    await work.getByRole('button', { name: phase, exact: true }).click();
    const card = work.locator(`[data-clinic-phase=${phase}]`);
    await openDetails(card.locator('xpath=parent::details'));
    await expect(card).toBeVisible();
    await expect(card.locator('[data-action=artifactOpen][data-code=A5]')).toBeVisible();
    return card;
  };

  let card = await go('ALIGN');
  await expect(card).toContainText('sustainable workloads');
  card = await go('SENSE');
  for (const id of ['H1', 'H2', 'H3', 'H4', 'H5', 'H6']) {
    await card.locator('select').selectOption(id);
    await expect(card.locator(`[data-clinic-hypothesis=${id}]`)).toContainText(
      'Unconfirmed hypothesis',
    );
  }
  await card.locator('[data-code=A5]').click();
  await expect(work.locator('[data-region=work] h4')).toContainText('A5');
  await work.locator('[data-action=closeArtifact]').click();
  card = await go('CONNECT');
  await card.locator('[data-action=clinicVsm]').click();
  const view = work.locator('select[name=view]');
  for (const index of ['0', '1', '2', '3', '4']) await view.selectOption(index);
  await work.locator('select[name=layer]').selectOption('compare');
  await expect(work.locator('[data-vsm-pair] svg')).toHaveCount(2);

  card = await go('DESIGN');
  await expect(card).toContainText('H-V1');
  await expect(card.getByRole('row')).toHaveCount(6);
  card = await go('DECIDE');
  await expect(card).toContainText('no permission');
  await expect(card).not.toContainText('56/200');

  card = await go('ACT');
  await card.locator('[data-action=clinicPlan]').click();
  const plan = page.getByRole('dialog');
  await expect(plan.locator('[name=actions]')).toBeFocused();
  await expect(work.locator('[data-plan-overview]')).toContainText('four-week');
  await plan.getByRole('button', { name: 'Cancel' }).click();
  await work.locator('[data-editor-key=plan-responsible]').click();
  await expect(plan.locator('[name=responsible]')).toHaveValue(/Appointments coordination/);
  await plan.locator('[name=responsible]').fill('QA · proposed coordination');
  await plan.locator('[data-editor-confirm]').click();
  await expect(work.locator('[data-plan-overview]')).toContainText('QA · proposed coordination');
  await expect(work.locator('form[data-command=VAPI12]')).toHaveCount(0);
  await expect(work.locator('[data-action=simulateSteps]')).toHaveCount(0);
  await card.locator('[data-code=A7]').click();
  await work
    .locator('[data-region=work-document] [data-action=editArtifactSegment]')
    .first()
    .click();
  await work.locator('form[data-command=artifact] textarea').fill('QA A7 draft');
  await work.locator('[data-action=closeArtifact]').click();

  card = await go('LEARN');
  const indicators = work.locator('[data-clinic-indicators]');
  for (const value of [
    '56/200 · 28%',
    '36/200 · 18%',
    '48/50 · 96%',
    '30/200 · 15%',
    '24/200 · 12%',
  ])
    await expect(indicators).toContainText(value);
  await expect(indicators).toContainText('priority denominator is assumed');
  if (info.project.name === 'chromium-desktop')
    await indicators.screenshot({ path: info.outputPath('D-CLINIC-EN-learn.png') });
  await card.locator('[data-code=A8]').click();
  await work
    .locator('[data-region=work-document] [data-action=editArtifactSegment]')
    .first()
    .click();
  await work.locator('form[data-command=artifact] textarea').fill('QA A8 draft');
  await work.locator('[data-action=closeArtifact]').click();
  card = await go('ACT');
  await card.locator('[data-code=A7]').click();
  await work
    .locator('[data-region=work-document] [data-action=editArtifactSegment]')
    .first()
    .click();
  await expect(work.locator('form[data-command=artifact] textarea')).toHaveValue('QA A7 draft');
  await work.locator('[data-action=closeArtifact]').click();
  card = await go('LEARN');
  await card.locator('[data-code=A8]').click();
  await work
    .locator('[data-region=work-document] [data-action=editArtifactSegment]')
    .first()
    .click();
  await expect(work.locator('form[data-command=artifact] textarea')).toHaveValue('QA A8 draft');
  await work.locator('[data-action=closeArtifact]').click();

  const revision = await work.locator('[data-region=session] p').innerText();
  await (await reveal(work.locator('select[name=mode]'))).selectOption('free');
  await (await reveal(work.locator('select[name=depth]'))).selectOption('detail');
  await page.reload();
  await expect(page.locator('.pt4-entrance')).toBeVisible();
  await page.locator('[data-case=recover]').click();
  await work.locator('form[data-command=resumeCase] button').click();
  await expect(work.locator('[data-region=session] p')).toHaveText(revision);
  await expect(work.locator('select[name=mode]')).toHaveValue('free');
  await expect(work.locator('select[name=depth]')).toHaveValue('detail');
});

test('R4-E · formularios laterales contenidos y recuperación operable', async ({ page }, info) => {
  const language = info.project.name.endsWith('tablet') ? 'en' : 'es';
  await page.goto(language === 'es' ? '/experimenta/' : '/en/experiment/');
  await page.locator('[data-case=diamond]').click();
  const work = page.locator('[data-workspace]');
  const sidebar = work.locator('details[data-region=context]');
  await openDetails(sidebar);
  const session = sidebar.locator('details[data-region=recovery]');
  await reveal(session.locator(':scope > summary'));
  await openDetails(session);
  const checkContainment = () =>
    sidebar.evaluate((element) => {
      const rail = element.getBoundingClientRect();
      const session = element.querySelector('.pt4-session')!.getBoundingClientRect();
      const inputs = [
        ...element.querySelectorAll('button, summary, select, form, input, textarea, label'),
      ].filter((field) => field.getClientRects().length);
      const outside = inputs.flatMap((field) => {
        const rect = field.getBoundingClientRect();
        const parent = field.closest('.pt4-session') ? session : rail;
        return rect.left < parent.left - 1 || rect.right > parent.right + 1
          ? [field.getAttribute('name') ?? field.tagName]
          : [];
      });
      const fields = [
        ...element.querySelectorAll('.pt4-session input, .pt4-session select'),
      ].filter((field) => field.getClientRects().length);
      const overlaps = fields.some((field, index) => {
        const a = field.getBoundingClientRect();
        return fields.slice(index + 1).some((other) => {
          const b = other.getBoundingClientRect();
          return (
            a.left < b.right - 1 &&
            a.right > b.left + 1 &&
            a.top < b.bottom - 1 &&
            a.bottom > b.top + 1
          );
        });
      });
      return { outside, overlaps, reflow: document.documentElement.scrollWidth <= innerWidth };
    });
  await expect.poll(checkContainment).toEqual({ outside: [], overlaps: false, reflow: true });

  const name = session.locator('form[data-command=createOwn] input');
  await name.fill('QA · Caso con nombre largo para revisar la recuperación desde el panel lateral');
  await session.locator('form[data-command=createOwn] button').click();
  await expect(work.locator('[data-region=session] h3')).toContainText('QA · Caso');
  await openDetails(sidebar);
  await reveal(session.locator(':scope > summary'));
  await openDetails(session);

  const downloadEvent = page.waitForEvent('download');
  await session.locator('[data-action=exportCase]').click();
  const download = await downloadEvent;
  expect(download.suggestedFilename()).toBe('tgcv-expediente.json');
  const { readFile } = await import('node:fs/promises');
  const recovery = session.locator('form[data-command=import]');
  const file = recovery.locator('input[type=file]');
  const filename = 'paquete-de-recuperacion-' + 'TGCV'.repeat(14) + '.json';
  await file.setInputFiles({
    name: filename,
    mimeType: 'application/json',
    buffer: await readFile((await download.path())!),
  });
  await expect(recovery.locator('[data-recovery-file-name]')).toHaveText(filename);
  const viewport = page.viewportSize()!;
  const depths = work.locator('select[name=depth]');
  const originalDepth = await depths.inputValue();
  const alternateDepth = originalDepth === 'detail' ? 'essential' : 'detail';
  const alternateWidth = viewport.width >= 1280 ? 767 : 1280;
  for (const [width, depth] of [
    [alternateWidth, alternateDepth],
    [viewport.width, originalDepth],
  ] as const) {
    await page.setViewportSize({ ...viewport, width });
    await expect.poll(() => page.evaluate(() => innerWidth)).toBe(width);
    await expect(recovery.locator('[data-recovery-file-name]')).toHaveText(filename);
    const previousSidebar = await sidebar.elementHandle();
    await (await reveal(depths)).selectOption(depth);
    await expect(work.locator('[data-r6-layout]')).toHaveAttribute('data-depth', depth);
    await expect.poll(() => previousSidebar!.evaluate((node) => node.isConnected)).toBe(false);
    await openDetails(sidebar);
    await reveal(session.locator(':scope > summary'));
    await openDetails(session);
    await expect(recovery.locator('[data-recovery-file-name]')).toHaveText(filename);
    await expect
      .poll(() => file.evaluate((input) => (input as HTMLInputElement).files?.[0]?.name))
      .toBe(filename);
    await expect.poll(checkContainment).toEqual({ outside: [], overlaps: false, reflow: true });
  }
  await session.screenshot({ path: info.outputPath('E-sesion-' + info.project.name + '.png') });

  await recovery.locator('button').click();
  await expect(work.locator('[data-action=confirmImport]')).toBeVisible();
  await work.locator('[data-action=confirmImport]').click();
  await expect(work.locator('[data-region=session] h3')).toContainText('QA · Caso');
});

test('R4-E · entrada visible con sesión previa y creación propia directa', async ({ page }) => {
  await page.goto('/experimenta/');
  const entrance = page.locator('.pt4-entrance');
  const work = page.locator('[data-workspace]');
  await expect(
    entrance.getByRole('heading', { name: '¿Por dónde quieres comenzar?' }),
  ).toBeVisible();
  await expect(entrance.locator('article')).toHaveCount(3);
  for (const article of await entrance.locator('article').all()) {
    await expect(article.locator('p').first()).not.toBeEmpty();
    await expect(article.getByRole('button').first()).toBeVisible();
    await expect(article.getByRole('button').first()).not.toBeEmpty();
  }
  await expect(entrance.locator('[data-case=recover]')).toBeVisible();
  await expect(work).toBeHidden();

  const create = async (label: string) => {
    await entrance.locator('[data-case=workspace]').click();
    const form = work.locator('form[data-command=createOwn]');
    await expect(form.locator('[name=name]')).toBeFocused();
    await expect(work.locator('[data-region=session]')).toHaveCount(0);
    await form.locator('[name=name]').fill(label);
    await form.locator('button').click();
    await expect(work.locator('[data-region=session] h3')).toHaveText(label);
    await (await reveal(work.locator('select[name=representation]'))).selectOption('state');
    await expect(work.locator('[data-graph-item=S0]')).toBeVisible();
  };

  await create('QA · Caso propio inicial');
  const revision = await work.locator('[data-region=session] p').innerText();
  await page.reload();
  await expect(entrance).toBeVisible();
  await expect(work).toBeHidden();
  await entrance.locator('[data-case=recover]').click();
  await expect(work.locator('[data-region=session]')).toHaveCount(0);
  await work.locator('form[data-command=resumeCase] button').click();
  await expect(work.locator('[data-region=session] p')).toHaveText(revision);
  await expect(work.locator('select[name=representation]')).toHaveValue('state');

  await work.locator('[data-region=session] [data-action=casePicker]').click();
  await create('QA · Segundo caso independiente');
  await work.locator('[data-region=session] [data-action=casePicker]').click();
  await entrance.locator('[data-case=recover]').click();
  const recovery = work.locator('form[data-command=resumeCase]');
  const firstCopy = await recovery
    .locator('option')
    .filter({ hasText: 'QA · Caso propio inicial' })
    .getAttribute('value');
  await recovery.locator('select').selectOption(firstCopy!);
  await expect(work.locator('[data-region=session]')).toHaveCount(0);
  await recovery.locator('button').click();
  await expect(work.locator('[data-region=session] h3')).toHaveText('QA · Caso propio inicial');
  await expect(work.locator('[data-region=session] p')).toHaveText(revision);
});

test('R4-E · siete copias guardadas distinguibles sin alterar sus expedientes', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  const entry = page.locator('.pt4-entrance');
  const work = page.locator('[data-workspace]');
  const names = ['diamond', 'diamond', 'diamond', 'diamond', 'diamond', 'clinic', 'clinic'];
  for (const kind of names) {
    await entry.locator(`[data-case=${kind}]`).click();
    await expect(work.locator('[data-region=session] h3')).toHaveText(
      kind === 'diamond' ? 'Diamond' : 'Acceso a citas clínicas',
    );
    await work.locator('[data-region=session] [data-action=casePicker]').click();
  }
  await entry.locator('[data-case=workspace]').click();
  const create = work.locator('form[data-command=createOwn]');
  await create.locator('[name=name]').fill('Diamond');
  await create.locator('button').click();
  await expect(work.locator('[data-region=session] h3')).toHaveText('Diamond');
  await work.locator('[data-region=session] [data-action=casePicker]').click();

  const listCases = async () => {
    await entry.locator('[data-case=recover]').click();
    const recovery = work.locator('form[data-command=resumeCase]');
    await expect(recovery.locator('option')).toHaveCount(8);
    return recovery.locator('option').evaluateAll((options) =>
      options.map((option) => ({
        id: option.getAttribute('value'),
        label: option.textContent,
      })),
    );
  };
  const initial = await listCases();
  expect(new Set(initial.map(({ id }) => id)).size).toBe(8);
  expect(new Set(initial.map(({ label }) => label)).size).toBe(8);
  expect(initial.map(({ label }) => label)).toEqual([
    'Copia 01 · Diamond',
    'Copia 02 · Diamond',
    'Copia 03 · Diamond',
    'Copia 04 · Diamond',
    'Copia 05 · Diamond',
    'Copia 06 · Acceso a citas clínicas',
    'Copia 07 · Acceso a citas clínicas',
    'Caso propio 08 · Diamond',
  ]);
  await page.reload();
  expect(await listCases()).toEqual(initial);
  const recovery = work.locator('form[data-command=resumeCase]');
  await recovery.locator('select').selectOption(initial[5].id!);
  await expect(recovery.locator('[data-saved-case-label]')).toHaveText('Copia 06 · Acceso a citas clínicas');
  await recovery.locator('button').click();
  await expect(work.locator('[data-region=session] h3')).toHaveText('Acceso a citas clínicas');
  await work.locator('[data-region=session] [data-action=casePicker]').click();
  expect(await listCases()).toEqual(initial);
});

// PT5.1 reception: focalized navigation and narrow records, not a new R6 matrix.
for (const lang of ['es', 'en'] as const) {
  test('PT5.1 · final demonstrator presentation ' + lang, async ({ page }) => {
    await page.goto(lang === 'es' ? '/experimenta/' : '/en/experiment/');
    const work = page.locator('[data-workspace]');
    await page.locator('[data-case=diamond]').click();
    const guide = await activity(work, 2);
    await expect(guide.locator('h5')).toBeFocused();
    const phases = work.locator('[data-region=value] nav');
    await phases.getByRole('button', { name: 'ALIGN', exact: true }).click();
    await expect(work.locator('[data-region=value-instructions]')).toHaveAttribute('open', '');
    await expect(work.locator('[data-region=value-instructions]')).toContainText(lang === 'es' ? 'no tiene una actividad Diamond específica' : 'no specific Diamond activity');
    await phases.getByRole('button', { name: 'CONNECT', exact: true }).click();
    await expect(work.locator('[data-diamond-guide]')).toHaveAttribute('data-diamond-guide', '0');
    await work.locator('[data-region=session] [data-action=casePicker]').click();
    await page.locator('[data-case=clinic]').click();
    await expect(work.locator('[data-region=session] h3')).toHaveText(lang === 'es' ? 'Acceso a citas clínicas' : 'Access to clinical appointments');
    const context = work.locator('[data-region=context]');
    await openDetails(context);
    await openDetails(context.locator('[data-region=case-context-extra]'));
    const evidence = context.locator('details').filter({ has: page.locator('summary').filter({ hasText: lang === 'es' ? 'A5 · Evidencia transversal' : 'A5 · Shared evidence' }) }).last();
    await openDetails(evidence);
    await expect(evidence.locator('table')).toContainText(lang === 'es' ? 'Evidencia sobre demoras' : 'Evidence on delays');
    await expect(evidence.locator('table')).toContainText(lang === 'es' ? 'Datos de simulación clínica · v0.1' : 'Clinical simulation data · v0.1');
    await expect(evidence.locator('table')).not.toContainText('EV-DELAY');
    await expect(evidence.locator('table')).not.toContainText('SIM-CLINIC-001-DATA-v0.1');
    const cell = evidence.locator('.pt4-record-table td[data-column]').first();
    await expect(cell).toBeVisible();
    await expect(cell).toHaveCSS('display', 'block');
    await expect(cell).toHaveCSS('word-break', 'normal');
    await work.getByRole('button', { name: 'DECIDE', exact: true }).click();
    await work.locator('[data-region=work] .pt4-v00-panel [data-code="O1"]').click();
    const hypothesis = context.locator('[data-alternative-comparison] details').first();
    await openDetails(context);
    await openDetails(hypothesis);
    const wide = hypothesis.locator('.pt4-record-table tr').last();
    await expect(wide.locator('td')).toHaveCount(6);
    await expect(wide.locator('td').first()).toHaveCSS('display', 'block');
  });
}
