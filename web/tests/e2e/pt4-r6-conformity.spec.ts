import { readFileSync } from 'node:fs';
import { expect, test, type Page, type TestInfo } from '@playwright/test';

const source = process.env.TGCV_R6_CONFORMITY_HTML;
test.skip(!source, 'La revisión integral requiere el HTML aprobado verificado por blob.');
test.use({ hasTouch: true });

async function capture(page: Page, info: TestInfo, name: string) {
  const saved = await page.evaluate(async () => {
    await document.fonts.ready;
    const scroll = { left: window.scrollX, top: window.scrollY, behavior: 'instant' as const };
    if (!document.querySelector('dialog[open]')) window.scrollTo({ top: 0, behavior: 'instant' });
    return scroll;
  });
  const settings = { animations: 'disabled', scale: 'css' } as const;
  try {
    await page.screenshot({ ...settings, path: info.outputPath(name + '-viewport.png') });
    await page.screenshot({
      ...settings,
      path: info.outputPath(name + '-completa.png'),
      fullPage: true,
    });
  } finally {
    await page.evaluate((scroll) => window.scrollTo(scroll), saved);
  }
}

async function assertSurface(page: Page, heading: string) {
  const section = page.locator('[data-region="work"]');
  await expect(section.getByRole('heading', { name: heading, exact: true })).toBeVisible();
  await expect(section.locator('[data-region="work-title"]')).toBeInViewport();
  await expect(section.locator('[data-region="work-surface"] form:visible')).toHaveCount(0);
  const box = await page.evaluate(() => ({
    layout: document.querySelector<HTMLElement>('[data-r6-layout]')!.offsetWidth,
    main: document.querySelector<HTMLElement>('[data-region="work"]')!.offsetWidth,
    width: document.documentElement.scrollWidth,
    viewport: window.innerWidth,
  }));
  expect(box.width).toBeLessThanOrEqual(box.viewport);
  expect(box.main).toBeGreaterThan(box.layout / 2);
  const railOverflow = await page.locator('[data-region="instruments"]').evaluate((rail) => {
    const bounds = rail.getBoundingClientRect();
    return [...rail.querySelectorAll('button, summary')]
      .filter((control) => control.checkVisibility({ contentVisibilityAuto: true }))
      .flatMap((control) => {
        const box = control.getBoundingClientRect();
        return box.left >= bounds.left - 1 &&
          box.right <= bounds.right + 1 &&
          control.scrollWidth <= control.clientWidth + 1
          ? []
          : [
              {
                label: control.textContent?.trim(),
                width: control.clientWidth,
                content: control.scrollWidth,
              },
            ];
      });
  });
  expect(railOverflow).toEqual([]);
}

function instrument(page: Page, name: string) {
  return page
    .getByRole('navigation', { name: 'Instrumentos', exact: true })
    .getByRole('button', { name, exact: true })
    .click();
}

test.beforeEach(async ({ page }) => {
  await page.emulateMedia({ colorScheme: 'light', reducedMotion: 'reduce' });
});

test('V00–V09 · boceto aprobado en el viewport de la revisión', async ({ page }, info) => {
  test.skip(process.env.TGCV_R6_REUSE_DESIGN === '1', 'Boceto preservado en el run 50931390865.');
  await page.setContent(readFileSync(source!, 'utf8'));
  const fontFaces = [400, 500, 600, 700].map((weight) => {
    const file =
      'node_modules/@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-' +
      weight +
      '-normal.woff2';
    return `@font-face { font-family: "IBM Plex Sans"; font-weight: ${weight}; src: url(data:font/woff2;base64,${readFileSync(file).toString('base64')}) format("woff2"); }`;
  });
  await page.addStyleTag({
    content: ['.review,.note,.reviewfoot { display: none !important; }', ...fontFaces].join('\n'),
  });
  const action = async (target: string) => {
    await page
      .locator(`[data-act="${target}"]`)
      .first()
      .evaluate((control) => control.dispatchEvent(new MouseEvent('click', { bubbles: true })));
  };
  const existing = info.project.name.endsWith('desktop') || info.project.name.endsWith('mobile');
  for (const [view, name] of [
    [0, 'V01'],
    [1, 'V02'],
    [2, 'V03'],
    [3, 'V04'],
    [4, 'V05'],
    [5, 'V06'],
    [6, 'V07'],
    [7, 'V08'],
    [8, 'V09'],
  ] as const) {
    await action('v' + view);
    if (view === 3 || view === 5) await action('s1');
    if ((view !== 0 && view !== 2 && view !== 3) || !existing)
      await capture(page, info, name + '-boceto');
    if (view === 1) {
      await action('node-B');
      await capture(page, info, name + '-boceto-seleccion');
    } else if (view === 2) {
      await action('togglePop');
      if (!existing) await capture(page, info, name + '-boceto-edicion');
      await action('enable');
    } else if (view === 5) {
      await action('flip');
      await capture(page, info, name + '-boceto-bloqueo');
    } else if (view === 7) {
      await action('edit');
      await capture(page, info, name + '-boceto-edicion');
    } else if (view === 8) {
      await action('add');
      await action('add');
      await action('link');
      await capture(page, info, name + '-boceto-relacion');
    }
  }
});

test('Diamond · modelo, intervención, alcance y simulación', async ({ page }, info) => {
  await page.goto('/experimenta/');
  const entry = page.locator('.pt4-entrance');
  await expect(entry.locator('article')).toHaveCount(3);
  if (!info.project.name.endsWith('mobile')) {
    const alignedCompactActions = await entry
      .locator('article > button:first-of-type')
      .evaluateAll((buttons) => {
        const bottoms = buttons.map((button) => button.getBoundingClientRect().bottom);
        return (
          Math.max(...bottoms) - Math.min(...bottoms) <= 1 &&
          buttons.every(
            (button) => button.getBoundingClientRect().width < button.parentElement!.clientWidth,
          )
        );
      });
    expect(alignedCompactActions).toBe(true);
  }
  await capture(page, info, 'V01-candidato');
  await entry.getByRole('button', { name: 'Abrir Diamond' }).click();
  const work = page.locator('[data-region="work"]');
  const metrics = (key: string) => work.locator(`[data-diamond-metric="${key}"]`);
  const scenario = page.locator('select[name="scenario"]');
  const revision = page.locator('[data-region="session"] h3 + p');
  await assertSurface(page, 'Experimentar');
  await expect(metrics('states')).toHaveText('3');
  await expect(metrics('paths')).toHaveText('1');
  await expect(metrics('states')).toBeInViewport();
  await capture(page, info, 'V03-candidato');
  const before = await revision.innerText();
  const edge = work.locator('svg [data-action="diamondToggle"]');
  const editor = page.getByRole('dialog');
  for (const key of ['diamond-edge', 'diamond-control', 'diamond-inspector']) {
    const trigger = page.locator(`[data-editor-key="${key}"]`);
    if (key === 'diamond-edge') await trigger.press('Enter');
    else if (info.project.name.endsWith('mobile')) await trigger.tap();
    else await trigger.click();
    await expect(editor.getByRole('status')).toContainText(
      '4 estados alcanzables · 2 trayectorias',
    );
    await expect(revision).toHaveText(before);
    await expect(scenario).toHaveValue('block_ac');
    if (key === 'diamond-edge') await capture(page, info, 'V03-candidato-edicion');
    await page.keyboard.press('Escape');
    await expect(trigger).toBeFocused();
    await expect(metrics('states')).toHaveText('3');
  }
  for (const panel of await work.locator('[data-compare-pair] > section').all()) {
    const title = await panel.locator('[data-graph-scenario]').boundingBox();
    const controls = await panel.locator('.pt4-graph-controls').boundingBox();
    expect(
      title &&
        controls &&
        (title.x + title.width <= controls.x || title.y + title.height <= controls.y),
    ).toBe(true);
  }

  await instrument(page, 'Modelizar');
  await assertSurface(page, 'Modelizar');
  const graph = work.locator('svg[aria-label="Grafo del sistema"]');
  await graph.locator('[data-graph-item="B"]').press('Enter');
  const inspector = page.locator('[data-region="context"]');
  await expect(inspector.getByRole('heading', { name: 'Estado B' })).toBeVisible();
  await capture(page, info, 'V02-candidato-seleccion');
  await graph.locator('[data-system-transition="t_ac"]').click();
  await inspector.getByRole('button', { name: 'Editar transición', exact: true }).click();
  await expect(editor.getByLabel('Estado origen')).toHaveValue('A');
  await expect(editor.getByLabel('Estado destino')).toHaveValue('C');
  await capture(page, info, 'V02-candidato-edicion');
  await page.keyboard.press('Escape');
  await expect(revision).toHaveText(before);

  await instrument(page, 'Experimentar');
  await edge.click();
  await editor.getByRole('button', { name: 'Crear variante' }).click();
  await expect(scenario).toHaveValue('diamond-restored');
  await expect(work.locator('[data-comparison-reference="block_ac"]')).toBeVisible();
  await expect(metrics('states')).toHaveText('4');
  await expect(metrics('paths')).toHaveText('2');
  await capture(page, info, 'V03-candidato-variante');
  await instrument(page, 'Explorar');
  await assertSurface(page, 'Explorar');
  await expect(metrics('reach')).toHaveText('4');
  await expect(metrics('candidates')).toHaveText('2');
  const route = work.getByRole('button', { name: 'A → C → D', exact: true });
  await route.click();
  await expect(route).toHaveAttribute('aria-pressed', 'true');
  await expect(inspector.locator('[data-selected-route]')).toHaveText('A → C → D');
  await expect(work.locator('[data-edge-state="candidate"]')).toHaveCount(2);
  await capture(page, info, 'V04-candidato');
  const goal = work.getByRole('combobox', { name: 'Objetivo', exact: true });
  await goal.selectOption('C');
  await expect(metrics('reach')).toHaveText('4');
  await expect(metrics('candidates')).toHaveText('0');
  await work.getByRole('button', { name: 'A → C', exact: true }).click();
  await expect(inspector.locator('[data-intermediate-route]')).toHaveText('A → C');
  await expect(work.locator('[data-edge-state="candidate"]')).toHaveCount(1);
  await capture(page, info, 'V04-candidato-intermedio');
  await inspector.getByRole('button', { name: 'Abrir Realizar' }).click();
  await expect(work.locator('[data-trace-status="COMPLETED"]')).toContainText('Estado final C');
  await instrument(page, 'Explorar');
  await goal.selectOption('D');
  await scenario.selectOption('block_ac');
  await expect(metrics('reach')).toHaveText('3');
  await expect(metrics('candidates')).toHaveText('1');
  await work.getByRole('combobox', { name: 'Origen', exact: true }).selectOption('B');
  await expect(metrics('reach')).toHaveText('2');
  await work.getByRole('combobox', { name: 'Origen', exact: true }).selectOption('A');
  await scenario.selectOption('diamond-restored');
  await route.click();
  await inspector.getByRole('button', { name: 'Abrir Realizar' }).click();
  await assertSurface(page, 'Realizar');
  await expect(work.locator('[data-trace-status="COMPLETED"]')).toContainText('Estado final D');
  await capture(page, info, 'V06-candidato');
  await scenario.selectOption('block_ac');
  await expect(work.locator('[data-first-blocked]')).toBeVisible();
  await expect(work.locator('[data-trace-status="BLOCKED"]')).toContainText('Sin ejecutar');
  await capture(page, info, 'V06-candidato-bloqueo');
  await work.getByRole('button', { name: 'A → B → D', exact: true }).click();
  await expect(work.locator('[data-trace-status="COMPLETED"]')).toContainText('Estado final D');
  await scenario.selectOption('diamond-restored');
  await work.getByRole('button', { name: 'A → C → D', exact: true }).click();
  await work.locator('[data-action="simulateSteps"]').click();
  await expect(work.locator('[data-trace-preview]')).toHaveCount(0);
  await instrument(page, 'Valorar');
  const proposal = work.locator('[data-synthetic-proposal]').first();
  await expect(proposal.locator('dl')).toContainText('Estado del modelo');
  await capture(page, info, 'V07-candidato-ficha');
  await work.getByRole('button', { name: 'Revisar y registrar resultado sintético' }).click();
  await expect(editor.getByRole('textbox', { name: 'Resultado registrado' })).toHaveCount(0);
  await expect(editor.locator('dl')).toContainText('Motor TGCV');
  await expect(editor.locator('dl')).toContainText('Estado del modelo');
  await expect(editor.locator('dl')).toContainText('D');
  await editor.getByText('Ajustar fecha e incertidumbre').click();
  await expect(editor.getByLabel('Fecha')).not.toHaveValue('');
  await expect(editor.getByLabel('Incertidumbre')).toHaveValue(/condicionado/);
  await capture(page, info, 'V07-candidato-traza');
  await editor.getByRole('button', { name: 'Confirmar registro' }).click();
  await expect(work.locator('[data-outcome-comparison]')).toContainText('D Estado del modelo');
});

test('R6-05 · los accesos alternativos confirman, conservan la referencia y recuperan la variante', async ({
  page,
}) => {
  const region = page.locator('[data-region="work"]');
  for (const key of ['diamond-control', 'diamond-inspector']) {
    await page.goto('/experimenta/');
    await page.locator('[data-case="diamond"]').click();
    const trigger = page.locator(`[data-editor-key="${key}"]`);
    await trigger.click();
    const editor = page.getByRole('dialog');
    await expect(editor.getByRole('status')).toContainText(
      '4 estados alcanzables · 2 trayectorias',
    );
    await editor.getByRole('button', { name: 'Crear variante' }).click();
    await expect(editor).toBeHidden();
    await expect(trigger).toBeFocused();
    await expect(region.locator('[data-diamond-metric="states"]')).toHaveText('4');
    await expect(region.locator('[data-comparison-reference="block_ac"]')).toBeVisible();
    await page.reload();
    await page.locator('[data-case="recover"]').click();
    await page.getByRole('button', { name: 'Abrir caso guardado' }).click();
    await expect(region.locator('[data-diamond-metric="states"]')).toHaveText('4');
    await expect(region.locator('[data-comparison-reference="block_ac"]')).toBeVisible();
    await instrument(page, 'Explorar');
    await expect(region.getByRole('button', { name: 'A → C → D' })).toBeVisible();
  }
});

test('CLINIC-001 · comparación, plan A7, resultados y expediente A8', async ({ page }, info) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case="clinic"]').click();
  const work = page.locator('[data-region="work"]');
  const inspector = page.locator('[data-region="context"]');
  const editor = page.getByRole('dialog');
  await page.getByRole('button', { name: 'CONNECT', exact: true }).click();
  await assertSurface(page, 'Modelizar');
  await work.locator('svg [data-vsm-node="E01"]').press('Enter');
  await expect(inspector.locator('.pt4-graph-inspector')).toBeVisible();
  await capture(page, info, 'V02-candidato-clinic');
  await page.getByRole('button', { name: 'DECIDE', exact: true }).click();
  await assertSurface(page, 'Evaluar');
  await expect(
    work.getByRole('table', { name: 'Matriz de observaciones por criterio' }),
  ).toBeVisible();
  await expect
    .poll(() =>
      work
        .locator('.pt4-evaluation-matrix')
        .evaluate((matrix) => matrix.scrollWidth <= matrix.clientWidth),
    )
    .toBe(true);
  await expect(work.getByText('Sin observación').first()).toBeVisible();
  await capture(page, info, 'V05-candidato');
  await work.locator('.pt4-v00-panel [data-code="O3"]').click();
  await expect(work.getByRole('columnheader', { name: /Aumentar capacidad/ })).toBeVisible();
  await work.locator('[data-editor-key="criterion-O3-0"]').click();
  await expect(editor.getByRole('heading')).toContainText('Demoras');
  await expect(editor.getByRole('textbox', { name: 'Observación', exact: true })).toBeFocused();
  await expect(editor.getByLabel('Abstenerse')).toBeVisible();
  await capture(page, info, 'V05-candidato-edicion');
  await editor
    .getByLabel('Observación', { exact: true })
    .fill('Observación ficticia para el cotejo');
  await editor.getByText('Unidad, contexto y fundamento').click();
  await expect(editor.getByLabel('Contexto')).toHaveValue('Acceso a citas clínicas');
  await editor.getByLabel('Unidad').fill('solicitudes');
  await editor.getByLabel('Observador').fill('Dirección de revisión');
  await editor.getByLabel('Fundamento y límites').fill('Ejemplo de prueba sin inferencia');
  await editor.locator('[data-editor-confirm]').click();
  await expect(work.locator('[data-editor-key="criterion-O3-0"]').locator('..')).toContainText(
    'Observación ficticia para el cotejo',
  );
  await inspector.getByRole('button', { name: 'Evidencias A5' }).click();
  await expect(work.getByRole('heading', { name: /A5 ·/ })).toBeVisible();
  await work.getByRole('button', { name: 'Volver al instrumento' }).click();
  await expect(inspector.getByRole('button', { name: 'Evidencias A5' })).toBeFocused();

  await page.getByRole('button', { name: 'ACT', exact: true }).click();
  await assertSurface(page, 'Realizar');
  await expect(work.locator('[data-plan-overview]')).toContainText(
    'Autorización de ejecución pendiente',
  );
  await capture(page, info, 'V06-candidato-clinic');
  await work.locator('[data-editor-key="plan-responsible"]').click();
  await expect(editor.getByLabel('Responsable')).toHaveValue(/Coordinación/);
  await capture(page, info, 'V06-candidato-plan-edicion');
  await editor.getByLabel('Responsable').fill('Coordinación de citas · revisión ficticia');
  await editor.locator('[data-editor-confirm]').click();
  await expect(work.locator('[data-plan-overview]')).toContainText('revisión ficticia');

  await page.getByRole('button', { name: 'LEARN', exact: true }).click();
  await assertSurface(page, 'Valorar');
  const indicators = work.locator('[data-clinic-indicators]');
  for (const item of [
    '56/200 · 28%',
    '36/200 · 18%',
    '48/50 · 96%',
    '30/200 · 15%',
    '24/200 · 12%',
    '−10 pp',
    '0 pp',
    '−3 pp',
  ])
    await expect(indicators).toContainText(item);
  await capture(page, info, 'V07-candidato');
  await indicators.getByRole('combobox', { name: 'Perspectiva' }).selectOption('patients');
  await indicators.getByRole('button', { name: 'Demoras', exact: true }).click();
  await expect(indicators).toContainText('Demoras · Pacientes');
  await expect(indicators.locator('.pt4-indicator-detail > .pt4-v00-caption')).toContainText('Datos de simulación clínica · v0.1');
  const sourceDetails = indicators.locator('.pt4-indicator-detail details');
  await expect(sourceDetails).not.toHaveAttribute('open', '');
  await sourceDetails.getByText('Referencias técnicas', { exact: true }).click();
  await expect(sourceDetails.getByText('SIM-CLINIC-001-DATA-v0.1', { exact: true })).toBeVisible();
  await sourceDetails.getByText('Referencias técnicas', { exact: true }).click();
  await capture(page, info, 'V07-candidato-indicador');
  await inspector.getByRole('button', { name: 'Revisar borrador A8' }).click();
  await expect(work.getByRole('heading', { name: /A8 ·/ })).toBeVisible();
  await expect(work.locator('form[data-command="artifact"]')).toHaveCount(0);
  await capture(page, info, 'V08-candidato');
  await work.getByRole('button', { name: 'Editar preguntas abiertas' }).click();
  await expect(editor.getByLabel('Preguntas abiertas')).toBeFocused();
  await page.keyboard.press('Escape');
  const edit = work.getByRole('button', { name: 'Editar Registro de aprendizaje' });
  await edit.click();
  const section = work.locator('form[data-command="artifact"]');
  await expect(section.getByRole('textbox')).toBeFocused();
  await section
    .getByRole('textbox')
    .fill('Revisión ficticia. La carga queda pendiente de medición.');
  await capture(page, info, 'V08-candidato-edicion');
  await section.getByRole('button', { name: 'Cancelar edición' }).click();
  await expect(edit).toBeFocused();
  await expect(work).not.toContainText('Revisión ficticia.');
  await edit.click();
  await section
    .getByRole('textbox')
    .fill('Revisión ficticia. La carga queda pendiente de medición.');
  await section.getByRole('button', { name: 'Guardar sección' }).click();
  await expect(section).toHaveCount(0);
  await expect(work).toContainText('Revisión documental 2');
  await work.getByRole('button', { name: 'Editar aprendizaje', exact: true }).click();
  await expect(editor.getByRole('textbox')).toHaveCount(1);
  await editor
    .getByLabel('Aprendizaje', { exact: true })
    .fill('Conservar las diferencias como ficticias.');
  await capture(page, info, 'V08-candidato-aprendizaje');
  await editor.getByRole('button', { name: 'Guardar borrador' }).click();
  await expect(work.locator('[data-learning-section="finding"]')).toContainText('Borrador');
  await expect(work.locator('[data-learning-section="uncertainty"]')).toContainText(
    'Pendiente de registrar.',
  );
  for (let index = 1; index <= 8; index++) {
    await inspector.getByRole('button', { name: new RegExp(`^A${index} ·`) }).click();
    await expect(work.getByRole('heading', { name: new RegExp(`^A${index} ·`) })).toBeVisible();
    await expect(work.locator('form[data-command="artifact"]')).toHaveCount(0);
    await work
      .getByRole('button', { name: /^Editar / })
      .first()
      .click();
    await expect(work.locator('form[data-command="artifact"]').getByRole('textbox')).toHaveCount(1);
    await work.getByRole('button', { name: 'Cancelar edición' }).click();
  }
  await work.getByRole('button', { name: 'Volver al instrumento' }).click();
  await expect(inspector.getByRole('button', { name: 'Revisar borrador A8' })).toBeFocused();
});

test('V09 · caso propio desde el lienzo y recuperación de la sesión', async ({ page }, info) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case="workspace"]').click();
  const create = page.locator('form[data-command="createOwn"]');
  await create.getByRole('textbox').fill('Caso propio de revisión');
  await create.getByRole('button').click();
  await assertSurface(page, 'Modelizar');
  const work = page.locator('[data-region="work"]');
  await expect(work.getByRole('heading', { name: 'Tu modelo empieza aquí' })).toBeVisible();
  await capture(page, info, 'V09-candidato');
  const editor = page.getByRole('dialog');
  for (const [key, name] of [
    ['first-actor', 'Coordinación'],
    ['add-element', 'Operaciones'],
  ]) {
    await work.locator(`[data-editor-key="${key}"]`).click();
    await editor.getByRole('textbox', { name: 'Nombre' }).fill(name);
    if (key === 'first-actor') await capture(page, info, 'V09-candidato-edicion');
    await editor.locator('[data-editor-confirm]').click();
    await expect(editor).toBeHidden();
  }
  await work.locator('[data-editor-key="add-relation"]').click();
  await editor
    .getByRole('combobox', { name: 'Origen', exact: true })
    .selectOption({ label: 'Coordinación' });
  await editor
    .getByRole('combobox', { name: 'Destino', exact: true })
    .selectOption({ label: 'Operaciones' });
  await editor.getByRole('textbox', { name: 'Relación' }).fill('coordination');
  await editor.locator('[data-editor-confirm]').click();
  await expect(editor).toBeHidden();
  await work.locator('svg [data-vsm-relation]').press('Enter');
  await expect(page.locator('[data-vsm-relation-inspector]')).toContainText(
    'Coordinación → Operaciones',
  );
  await capture(page, info, 'V09-candidato-relacion');
  await page.reload();
  await page.locator('[data-case="recover"]').click();
  await page.locator('form[data-command="resumeCase"] button').click();
  await expect(work.locator('svg [data-vsm-relation]')).toHaveCount(1);
});
