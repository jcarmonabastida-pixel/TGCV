import { test, expect } from '@playwright/test';
import { env } from 'node:process';
import { reveal, tool } from '../pt4-controls';

async function openTools(workspace: import('@playwright/test').Locator) {
  const panel = workspace.locator('details[data-region=instruments]');
  if (!((await panel.getAttribute('open')) !== null))
    await panel.locator(':scope > summary').click();
  return panel.locator('nav');
}

const widths = [320, 390, 768, 1024, 1440, 1920];
const locales = [
  {
    path: '/experimenta/',
    lang: 'es',
    diamond: 'Abrir Diamond',
    clinic: 'Explorar caso clínico',
    tools: 'Instrumentos',
  },
  {
    path: '/en/experiment/',
    lang: 'en',
    diamond: 'Open Diamond',
    clinic: 'Explore the clinical case',
    tools: 'Instruments',
  },
] as const;

for (const locale of locales) {
  test('Q17 Q21 Q25 Q26 · Diamond runs in ' + locale.lang, async ({ page }) => {
    await page.goto(locale.path);
    await page.getByRole('button', { name: locale.diamond }).click();
    const workspace = page.locator('[data-workspace]');
    await expect(workspace.getByRole('heading', { name: 'Diamond', exact: true })).toBeVisible();
    const instruments = await openTools(workspace);
    await expect(instruments.getByRole('button')).toHaveCount(6);
    const stages = workspace.locator('details:has(> [data-chain-stages])');
    await reveal(stages);
    await stages.locator(':scope > summary').click();
    await expect(stages.locator('ol > li')).toHaveCount(10);
    await tool(workspace, 2).click();
    await workspace.locator('select[name=scenario]').selectOption('baseline');
    await (await reveal(workspace.locator('button[data-action="explore"]'))).click();
    await expect(workspace.getByText('A, B, C, D', { exact: false }).first()).toBeVisible();
    await (await reveal(workspace.locator('select[name="mode"]'))).selectOption('free');
    await expect(workspace.locator('[data-region=value] nav button')).toHaveCount(7);
    await expect(workspace.locator('[data-action=guideHelp]')).toBeVisible();
    await expect(workspace.getByText('A, B, C, D', { exact: false }).first()).toBeVisible();
    await page.reload();
    await expect(page.locator('.pt4-entrance article')).toHaveCount(3);
    await expect(workspace).toBeHidden();
    await page.locator('[data-case=recover]').click();
    await workspace.locator('form[data-command=resumeCase] button').click();
    await expect(workspace.getByRole('heading', { name: 'Diamond', exact: true })).toBeVisible();
  });

  test(
    'Q14 Q15 Q25 · CLINIC provenance and free navigation in ' + locale.lang,
    async ({ page }) => {
      await page.goto(locale.path);
      await page.getByRole('button', { name: locale.clinic }).click();
      const workspace = page.locator('[data-workspace]');
      await expect(
        workspace.getByRole('heading', { name: locale.lang === 'es' ? 'Acceso a citas clínicas' : 'Access to clinical appointments', exact: true }),
      ).toBeVisible();
      for (const phase of ['ALIGN', 'SENSE', 'CONNECT', 'DESIGN', 'DECIDE', 'ACT', 'LEARN']) {
        const button = workspace.getByRole('button', { name: phase, exact: true });
        await button.click();
        await expect(button).toHaveAttribute('aria-pressed', 'true');
      }
      const orientation = workspace.locator('details[data-region=value-instructions]');
      if ((await orientation.getAttribute('open')) === null)
        await orientation.locator(':scope > summary').click();
      await expect(workspace.locator('input[name=gate][value=G6]')).toHaveAttribute(
        'data-gate-status',
        'NOT_REVIEWED',
      );
      await (await openTools(workspace)).locator('button[data-index="0"]').click();
      await workspace.locator('select[name=representation]').selectOption('tgcv');
      await (await reveal(workspace.locator('button[data-action=inspect]'))).click();
      await expect(page.locator('[data-demo-status]')).toHaveAttribute('data-error', 'true');
      await workspace.locator('select[name=representation]').selectOption('vsm');
      await expect(workspace.locator('select[name=view] option')).toHaveCount(5);
    },
  );

  test('R5 · capturas de la guía ' + locale.lang, async ({ page }, info) => {
    test.skip(
      env.TGCV_R5_VALIDATION !== '1' || info.project.name !== 'chromium-desktop',
      'The bilingual guide is recorded once in Chromium.',
    );
    const capture = async (label: string, area: import('@playwright/test').Locator) => {
      const path = info.outputPath('guia-' + locale.lang + '-' + label + '.png');
      await area.screenshot({ path, animations: 'disabled' });
      await info.attach(label, { path, contentType: 'image/png' });
    };
    const work = page.locator('[data-workspace]');
    const surface = work.locator('[data-region=work]');
    const chooseCase = work.locator('[data-region=session] [data-action=casePicker]');
    await page.emulateMedia({ colorScheme: locale.lang === 'es' ? 'light' : 'dark' });
    await page.goto(locale.path);
    await capture('entrada', page.locator('.pt4-entrance'));
    await page.getByRole('button', { name: locale.diamond, exact: true }).click();
    await tool(work, 2).click();
    await expect(surface.locator('svg [data-graph-item="A"]')).toBeVisible();
    await capture('explorar', surface);
    await (await openTools(work)).locator('button[data-index="1"]').click();
    const change = work.locator('[data-editor-trigger=diamond]');
    const editor = page.getByRole('dialog');
    await change.click();
    await expect(editor).toBeVisible();
    await expect(work.locator('[data-diamond-metric=states]')).toHaveText('4');
    await expect(work.locator('[data-diamond-metric=paths]')).toHaveText('2');
    await capture('diamond-previa', editor);
    await editor.locator('[data-editor-confirm]').click();
    await expect(work.locator('[data-comparison-active=diamond-restored]')).toBeVisible();
    await capture('diamond-confirmado', surface.locator('[data-compare-pair]'));
    await chooseCase.click();
    await page.getByRole('button', { name: locale.clinic, exact: true }).click();
    for (const [phase, control, label] of [
      ['CONNECT', 'svg [data-vsm-node="E01"]', 'modelizar'],
      ['DECIDE', '[data-editor-key=decision]', 'evaluar'],
      ['ACT', '[data-editor-key=plan-scope]', 'realizar'],
    ]) {
      await work.getByRole('button', { name: phase, exact: true }).click();
      await expect(work.locator(control)).toBeVisible();
      await capture(label, surface);
    }
    await work.getByRole('button', { name: 'LEARN', exact: true }).click();
    const indicators = work.locator('[data-clinic-indicators]');
    await expect(indicators).toContainText('−10 pp');
    await capture('valorar', indicators);
    await work
      .locator('[data-region=context] [data-action=artifactOpen][data-code=A8]')
      .first()
      .click();
    const record = surface.locator('[data-region=work-document]');
    await expect(record.locator('.pt4-v00-document-text').first()).not.toBeEmpty();
    await capture('expediente', record);
    await chooseCase.click();
    await page.locator('[data-case=workspace]').click();
    const form = work.locator('form[data-command=createOwn]');
    const name = locale.lang === 'es' ? 'Caso propio de ejemplo' : 'Example of an own case';
    await form.locator('input[name=name]').fill(name);
    await form.getByRole('button').click();
    await expect(work.getByRole('heading', { name, exact: true })).toBeVisible();
    await expect(surface.locator('[data-editor-key=first-actor]')).toBeVisible();
    await capture('caso-propio', surface);
  });

  for (const theme of ['light', 'dark'] as const) {
    for (const width of widths) {
      test('Q27 · ' + locale.lang + ' ' + theme + ' ' + width, async ({ page }, info) => {
        test.skip(
          env.TGCV_R5_VALIDATION === '1'
            ? !info.project.name.endsWith('-desktop')
            : info.project.name !== 'chromium-desktop',
          'Q27 sets each of its six viewport widths explicitly.',
        );
        await page.setViewportSize({ width, height: 900 });
        await page.emulateMedia({ colorScheme: theme });
        await page.goto(locale.path);
        const composition =
          width === 320 || width === 1440
            ? 'visual'
            : width === 390 || width === 1920
              ? 'comparison'
              : 'documentary';
        const documentary = composition === 'documentary';
        await page
          .getByRole('button', { name: documentary ? locale.clinic : locale.diamond })
          .click();
        const workspace = page.locator('[data-workspace]');
        await expect(
          workspace.getByRole('heading', {
            name: documentary ? (locale.lang === 'es' ? 'Acceso a citas clínicas' : 'Access to clinical appointments') : 'Diamond',
            exact: true,
          }),
        ).toBeVisible();
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        if (documentary)
          await workspace.getByRole('button', { name: 'LEARN', exact: true }).click();
        const instruments = await openTools(workspace);
        await expect(instruments.getByRole('button')).toHaveCount(6);
        if (composition === 'comparison') {
          await instruments.locator('button[data-index="1"]').click();
          await workspace.locator('select[name="scenario"]').selectOption('block_ac');
          await workspace.locator('[data-editor-trigger="diamond"]').click();
          await page.getByRole('dialog').locator('[data-editor-confirm]').click();
          await expect(workspace.locator('select[name="scenario"]')).toHaveValue(
            'diamond-restored',
          );
          await expect(workspace.locator('[data-compare-pair] svg')).toHaveCount(2);
          if (env.TGCV_R5_VALIDATION === '1' && width >= 768) {
            const positions = await workspace
              .locator('[data-compare-pair] svg')
              .evaluateAll((graphs) => graphs.map((graph) => graph.getBoundingClientRect().top));
            expect(Math.abs(positions[0] - positions[1])).toBeLessThan(1);
          }
        } else if (documentary) {
          await instruments.locator('button[data-index="5"]').click();
          await expect(workspace.getByText('−10 pp', { exact: true })).toBeVisible();
        } else {
          await instruments.locator('button[data-index="0"]').click();
          await workspace.locator('select[name="representation"]').selectOption('state');
          await expect(workspace.locator('svg [data-graph-item="A"]')).toBeVisible();
        }
        await expect(workspace.locator('[data-composition]')).toHaveAttribute(
          'data-composition',
          composition,
        );
        if (width < 1280) {
          const disclosure = workspace.locator('details[data-region=instruments]');
          const summary = disclosure.locator(':scope > summary');
          if ((await summary.isVisible()) && (await disclosure.getAttribute('open')) !== null)
            await summary.click();
        }
        const heading = page.locator('.demo-heading');
        await expect
          .poll(() =>
            heading.evaluate((element) => {
              const box = element.getBoundingClientRect();
              return box.width <= 1 && box.height <= 1;
            }),
          )
          .toBe(true);
        await page.evaluate(() => window.scrollTo(0, 0));
        await expect(workspace.locator('[data-region="work"] h4').first()).toBeInViewport();
        const metrics = await workspace.evaluate(async (element) => {
          await document.fonts.ready;
          return {
            family: getComputedStyle(element).fontFamily,
            loaded: [...document.fonts].some(
              (font) => font.family.includes('IBM Plex Sans') && font.status === 'loaded',
            ),
            reflow: document.documentElement.scrollWidth <= window.innerWidth,
          };
        });
        expect(metrics.family).toContain('IBM Plex Sans');
        expect(metrics.loaded).toBe(true);
        expect(metrics.reflow).toBe(true);
        if (env.TGCV_R5_VALIDATION === '1' && !documentary) {
          const graph = workspace.locator('[data-region=work] figure[data-zoom]').first();
          const zoom = graph.locator('[data-action=graphZoom][data-view=zoom]');
          await zoom.focus();
          await zoom.press('Enter');
          await expect(graph).toHaveAttribute('data-zoom', 'zoom');
          await expect(zoom).toHaveAttribute('aria-pressed', 'true');
          await expect(zoom).toBeFocused();
          await expect
            .poll(() => page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
            .toBe(true);
          const fit = graph.locator('[data-action=graphZoom][data-view=fit]');
          await fit.click();
          await expect(graph).toHaveAttribute('data-zoom', 'fit');
          await page.evaluate(() => window.scrollTo(0, 0));
        }
        const capture = info.outputPath('pt4-' + locale.lang + '-' + theme + '-' + width + '.png');
        await page.screenshot({ path: capture, fullPage: true });
        await info.attach('Q27', { path: capture, contentType: 'image/png' });
      });
    }
  }
}

test('Q31 · Home loads without the interactive workspace; Experimenta defers it', async ({
  page,
}, info) => {
  const paths = ['/', '/en/', '/experimenta/', '/en/experiment/'];
  const metrics = [];
  for (const path of paths) {
    await page.goto(path, { waitUntil: 'load' });
    const data = await page.evaluate(() => {
      const navigation = performance.getEntriesByType(
        'navigation',
      )[0] as PerformanceNavigationTiming;
      const resources = performance.getEntriesByType('resource') as PerformanceResourceTiming[];
      return {
        responseMs: navigation.responseEnd,
        loadMs: navigation.loadEventEnd,
        transferBytes:
          navigation.transferSize + resources.reduce((sum, item) => sum + item.transferSize, 0),
        scripts: resources.filter((item) => item.name.endsWith('.js')).map((item) => item.name),
      };
    });
    expect(data.scripts.some((url) => /browser\.[\w-]+\.js/.test(url))).toBe(false);
    metrics.push({ path, ...data });
  }
  await info.attach('q31-candidate-load', {
    body: JSON.stringify(metrics, null, 2),
    contentType: 'application/json',
  });
});

test('Q14 Q28 · a VSM graph node and its structured editor share identity', async ({ page }) => {
  await page.goto('/experimenta/');
  await page.getByRole('button', { name: 'Explorar caso clínico' }).click();
  const workspace = page.locator('[data-workspace]');
  const node = workspace.locator('svg [data-vsm-node="E01"]');
  await node.focus();
  await node.press('Enter');
  await workspace.locator('[data-editor-key=edit-element]').click();
  const editor = page.getByRole('dialog');
  await expect(editor.locator('select[name=id]')).toHaveValue('E01');
  await expect(editor.locator('input[name=label]')).toBeFocused();
  await editor.locator('input[name=label]').fill('Grupo de pacientes');
  await editor.getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect(node).toHaveAttribute('aria-label', 'Grupo de pacientes');
  const labelledCell = workspace
    .locator('td')
    .filter({ hasText: /^Grupo de pacientes$/ })
    .first();
  await expect(await reveal(labelledCell)).toBeVisible();
  for (const index of ['0', '1', '2', '3', '4']) {
    await workspace.locator('select[name=view]').selectOption(index);
    await expect(workspace.locator('select[name=view]')).toHaveValue(index);
  }
  await workspace.locator('select[name=view]').selectOption('0');
  await expect(node).toHaveAttribute('aria-label', 'Grupo de pacientes');
});

test('CAS05 CAS07 · simulation, rejection and bilingual recovery use the same case', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  await page.getByRole('button', { name: 'Abrir Diamond' }).click();
  const workspace = page.locator('[data-workspace]');
  const tools = await openTools(workspace);
  await tools.locator('button[data-index="4"]').click();
  const simulation = workspace.locator('details:has(> form[data-command="appendStep"])');
  if ((await simulation.getAttribute('open')) === null)
    await simulation.locator(':scope > summary').click();
  await workspace.locator('select[name=scenario]').selectOption('block_ac');
  const step = simulation.locator('select[name=step]');
  await step.selectOption('t_ac');
  await simulation.locator('form[data-command=appendStep] button').click();
  await workspace.locator('[data-action=simulateSteps]').click();
  await expect(workspace.locator('[data-trace-status=BLOCKED]').getByRole('status')).toContainText(
    'Bloqueado',
  );
  await (await reveal(workspace.locator('[data-action=removeStep]'))).click();
  await step.selectOption('t_ab');
  await simulation.locator('form[data-command=appendStep] button').click();
  await step.selectOption('t_bd');
  await simulation.locator('form[data-command=appendStep] button').click();
  await workspace.locator('[data-action=simulateSteps]').click();
  await expect(
    workspace.locator('[data-trace-status=COMPLETED]').getByRole('status'),
  ).toContainText('Completado · Estado final D');
  await page.locator('header a[hreflang]').click();
  await expect(page).toHaveURL('/en/experiment/');
  await expect(page.locator('.pt4-entrance')).toBeVisible();
  await page.locator('[data-case=recover]').click();
  await workspace.locator('form[data-command=resumeCase] button').click();
  await expect(workspace.locator('select[name=scenario]')).toHaveValue('block_ac');
  await expect(workspace.locator('[data-region=work] h4')).toHaveText('Realize');
});

test('CAS04 CAS05 · direct create, review an invalid import, and recover locally', async ({
  page,
}) => {
  await page.goto('/en/experiment/');
  await page.locator('[data-case=workspace]').click();
  const workspace = page.locator('[data-workspace]');
  const name = workspace.locator('form[data-command=createOwn] input');
  await expect(name).toBeFocused();
  await name.fill('R2 independent case');
  await workspace.locator('form[data-command=createOwn] button').click();
  await expect(workspace.getByRole('heading', { name: 'R2 independent case' })).toBeVisible();
  await workspace.locator('[data-region=session] [data-action=casePicker]').click();
  await page.locator('[data-case=recover]').click();
  const saved = workspace.locator('select[name=activeCase]');
  await expect(saved).toBeFocused();
  const file = workspace.locator('form[data-command=import] input[type=file]');
  await file.setInputFiles({
    name: 'invalid.json',
    mimeType: 'application/json',
    buffer: Buffer.from('{}'),
  });
  await workspace.locator('form[data-command=import] button').click();
  await expect(page.locator('[data-demo-status]')).toHaveAttribute('data-error', 'true');
  await page.reload();
  await expect(page.locator('.pt4-entrance')).toBeVisible();
  await page.locator('[data-case=recover]').click();
  await workspace.locator('form[data-command=resumeCase] button').click();
  await expect(workspace.getByRole('heading', { name: 'R2 independent case' })).toBeVisible();
});

test('R5 M1 · A → C permite previsualizar, cancelar y confirmar una variante independiente', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  await page.getByRole('button', { name: 'Abrir Diamond' }).click();
  const workspace = page.locator('[data-workspace]');
  await (await openTools(workspace)).getByRole('button', { name: 'Experimentar' }).click();
  await expect(workspace.locator('[data-region=work-title] h4')).toHaveText('Experimentar');
  const scenario = workspace.locator('select[name=scenario]');
  const sessionRevision = workspace.locator('[data-region=session] p');
  const states = workspace.locator('[data-diamond-metric=states]');
  const paths = workspace.locator('[data-diamond-metric=paths]');
  const editor = page.getByRole('dialog', { name: 'Transición A → C' });
  const control = workspace.locator('[data-editor-trigger=diamond]');
  const revision = await sessionRevision.innerText();
  await expect(scenario).toHaveValue('block_ac');
  await expect(states).toHaveText('3');
  await expect(paths).toHaveText('1');

  await control.press('Enter');
  await expect(editor.getByRole('combobox')).toBeFocused();
  await expect(states).toHaveText('4');
  await expect(paths).toHaveText('2');
  await expect(scenario).toHaveValue('block_ac');
  await expect(sessionRevision).toHaveText(revision, { useInnerText: true });
  await expect(scenario.locator('option[value=diamond-restored]')).toHaveCount(0);

  await editor.getByRole('combobox').press('Escape');
  await expect(editor).toBeHidden();
  await expect(control).toBeFocused();
  await expect(states).toHaveText('3');
  await expect(paths).toHaveText('1');
  await expect(sessionRevision).toHaveText(revision, { useInnerText: true });

  const edge = workspace.locator('svg [data-action=diamondToggle]');
  await edge.focus();
  await edge.press('Enter');
  await editor.getByRole('combobox').selectOption('no');
  await expect(editor.getByRole('button', { name: 'Crear variante' })).toBeDisabled();
  await editor.getByRole('combobox').selectOption('yes');
  await editor.getByRole('button', { name: 'Crear variante' }).click();
  await expect(editor).toBeHidden();
  await expect(scenario).toHaveValue('diamond-restored');
  await expect(states).toHaveText('4');
  await expect(paths).toHaveText('2');
  await expect(workspace.locator('[data-comparison-reference=block_ac]')).toBeVisible();
  await expect(
    workspace.locator('[data-compare-pair] section').first().locator('[data-link-id=t_ac]'),
  ).toHaveAttribute('data-edge-state', 'blocked');
});

test('R5 M2 · Modelizar añade dos actores y permite inspeccionar y editar la relación', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case=workspace]').click();
  const work = page.locator('[data-workspace]');
  await work.locator('form[data-command=createOwn] input').fill('Caso de comprobación R5');
  await work.locator('form[data-command=createOwn] button').click();
  for (const [action, label] of [
    ['first-actor', 'Actor A'],
    ['add-element', 'Actor B'],
  ]) {
    await work.locator(`[data-editor-key=${action}]`).click();
    const editor = page.getByRole('dialog');
    await editor.getByRole('textbox', { name: 'Nombre' }).fill(label);
    await editor.locator('[data-editor-confirm]').click();
    await expect(editor).toBeHidden();
  }
  await work.locator('[data-editor-key=add-relation]').click();
  const editor = page.getByRole('dialog');
  await editor
    .getByRole('combobox', { name: 'Origen', exact: true })
    .selectOption({ label: 'Actor A' });
  await editor
    .getByRole('combobox', { name: 'Destino', exact: true })
    .selectOption({ label: 'Actor B' });
  await editor.getByRole('textbox', { name: 'Relación' }).fill('coordination');
  await editor.locator('[data-editor-confirm]').click();
  await expect(editor).toBeHidden();
  await work.locator('svg [data-vsm-relation]').press('Enter');
  const inspector = work.locator('[data-vsm-relation-inspector]');
  await expect(inspector).toContainText('Actor A → Actor B');
  await inspector.locator('[data-editor-key=edit-relation]').click();
  await editor.getByRole('textbox', { name: 'Relación' }).fill('flow');
  await editor.locator('[data-editor-confirm]').click();
  await expect(inspector).toContainText('Flujo');
});

test('R5 M2 · Explorar transfiere una candidata y Valorar reusa la traza vigente', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case=diamond]').click();
  const work = page.locator('[data-workspace]');
  await tool(work, 2).click();
  await work.locator('select[name=exploreView]').selectOption('paths');
  await work.locator('select[name=targetState]').selectOption('D');
  await work.locator('[data-action=chooseCandidate]').filter({ hasText: 'A → B → D' }).click();
  await work.locator('[data-action=candidateTransfer]').click();
  await expect(work.getByRole('heading', { name: 'Realizar', exact: true })).toBeVisible();
  await expect(work.locator('[data-trace-preview]')).toBeVisible();
  await work.locator('[data-action=simulateSteps]').click();
  await expect(work.locator('[data-trace-status=COMPLETED]')).toContainText('Estado final D');
  await (await openTools(work)).getByRole('button', { name: 'Valorar', exact: true }).click();
  await work.getByRole('button', { name: 'Revisar y registrar resultado sintético' }).click();
  const editor = page.getByRole('dialog');
  await expect(
    editor.getByText('Resultado', { exact: true }).locator('xpath=following-sibling::dd'),
  ).toHaveText('D');
  await expect(
    editor.getByText('Unidad', { exact: true }).locator('xpath=following-sibling::dd'),
  ).toHaveText('Estado del modelo');
  await expect(
    editor.getByText('Fuente', { exact: true }).locator('xpath=following-sibling::dd'),
  ).toHaveText(/Motor TGCV/);
  await editor.locator('[data-editor-confirm]').click();
  await expect(work.locator('[data-outcome-comparison]')).toContainText('D Estado del modelo');
});

test('R5 M2 · CLINIC contrapone criterios, mantiene A7 propuesto y muestra denominadores', async ({
  page,
}) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case=clinic]').click();
  const work = page.locator('[data-workspace]');
  await (await openTools(work)).getByRole('button', { name: 'Evaluar', exact: true }).click();
  await expect(
    work.getByRole('table', { name: 'Matriz de observaciones por criterio' }),
  ).toBeVisible();
  await (await reveal(work.locator('select[name=evaluationRight]'))).selectOption('O3');
  await expect(work.getByRole('columnheader', { name: /Aumentar capacidad/ })).toBeVisible();
  await work.locator('[data-editor-key=decision]').click();
  await expect(page.getByRole('dialog').getByLabel('Conclusión')).toBeVisible();
  await page.getByRole('dialog').getByRole('button', { name: 'Cancelar' }).click();
  await (await openTools(work)).getByRole('button', { name: 'Realizar', exact: true }).click();
  await work.locator('[data-editor-key=plan-scope]').click();
  await expect(page.getByRole('dialog').getByRole('textbox', { name: 'Alcance' })).toHaveValue(
    /cuatro semanas/,
  );
  await page.getByRole('dialog').getByRole('button', { name: 'Cancelar' }).click();
  await expect(work.locator('form[data-command=VAPI12]')).toHaveCount(0);
  await (await openTools(work)).getByRole('button', { name: 'Valorar', exact: true }).click();
  const indicators = work.locator('[data-clinic-indicators]');
  for (const outcome of [
    '56/200',
    '36/200',
    '48/50',
    '30/200',
    '24/200',
    '−10 pp',
    '0 pp',
    '−3 pp',
  ])
    await expect(indicators).toContainText(outcome);
});

test('R5 M3 · el expediente recupera foco, borrador y contexto de CLINIC', async ({ page }) => {
  await page.goto('/experimenta/');
  await page.locator('[data-case=clinic]').click();
  const work = page.locator('[data-workspace]');
  await work.getByRole('button', { name: 'LEARN', exact: true }).click();
  await expect(work.getByRole('heading', { name: 'Valorar', exact: true })).toBeVisible();
  const opener = work.getByRole('button', { name: 'Revisar borrador A8', exact: true });
  await opener.click();
  const document = work.locator('form[data-command=artifact]');
  const edit = work
    .locator('[data-region=work-document] [data-action=editArtifactSegment]')
    .first();
  await edit.click();
  const draft = 'QA · pregunta abierta pendiente de contraste';
  await document.getByRole('textbox', { name: 'Contenido' }).fill(draft);
  await expect(work.locator('[data-unsaved-document]')).toBeVisible();
  await work.getByRole('button', { name: 'Volver al instrumento' }).click();
  await expect(opener).toBeFocused();
  await expect(work.getByRole('button', { name: 'LEARN', exact: true })).toHaveAttribute(
    'aria-pressed',
    'true',
  );
  await (await reveal(work.locator('select[name=depth]'))).selectOption('expanded');
  await page.reload();
  await expect(work).toBeHidden();
  await page.locator('[data-case=recover]').click();
  await work.locator('form[data-command=resumeCase] button').click();
  await expect(work.locator('select[name=depth]')).toHaveValue('expanded');
  await expect(work.getByRole('heading', { name: 'Valorar', exact: true })).toBeVisible();
  await opener.click();
  await edit.click();
  await expect(document.getByRole('textbox', { name: 'Contenido' })).toHaveValue(draft);
  await work.getByRole('button', { name: 'Volver al instrumento' }).click();
  await work
    .locator('[data-region=context]')
    .getByRole('button', { name: 'Volver a SENSE' })
    .click();
  await expect(work.getByRole('heading', { name: 'Modelizar', exact: true })).toBeVisible();
  const sense = work.locator('[data-clinic-phase=SENSE] select');
  await reveal(sense);
  await expect(sense.locator('option')).toHaveCount(6);
});
