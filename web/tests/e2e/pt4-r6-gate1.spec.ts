import { readFileSync } from 'node:fs';
import { expect, test, type Page, type TestInfo } from '@playwright/test';

const approvedHtml = process.env.TGCV_R6_APPROVED_HTML;
test.skip(!approvedHtml, 'La Puerta 1 requiere el HTML aprobado verificado por blob.');

async function capture(page: Page, info: TestInfo, name: string) {
  await atTop(page);
  const options = { animations: 'disabled', scale: 'css' } as const;
  await page.screenshot({ ...options, path: info.outputPath(name + '-viewport.png') });
  await page.screenshot({
    ...options,
    path: info.outputPath(name + '-completa.png'),
    fullPage: true,
  });
}

async function atTop(page: Page) {
  await page.evaluate(async () => {
    await document.fonts.ready;
    window.scrollTo({ top: 0, behavior: 'instant' });
  });
}

async function checkWorkTitle(page: Page) {
  const title = page.locator('[data-region="work-title"]');
  const help = await title.getByRole('button', { name: 'Ayuda del caso' }).boundingBox();
  const description = await title.locator('p').boundingBox();
  expect(help).not.toBeNull();
  expect(description).not.toBeNull();
  expect(help!.y + help!.height).toBeLessThanOrEqual(description!.y);
}

async function checkLayout(page: Page) {
  const regions = await page.locator('[data-r6-layout]').evaluate((layout) => {
    const rect = (selector: string) => {
      const { x, y, width, bottom } = layout.querySelector(selector)!.getBoundingClientRect();
      return { x, y, width, bottom };
    };
    return {
      rail: rect('[data-region="instruments"]'),
      work: rect('[data-region="work"]'),
      inspector: rect('[data-region="context"]'),
      viewport: window.innerWidth,
      documentWidth: document.documentElement.scrollWidth,
    };
  });
  expect(regions.documentWidth).toBeLessThanOrEqual(regions.viewport);
  if (regions.viewport === 1440) {
    expect(regions.rail.width).toBe(158);
    expect(regions.inspector.width).toBe(248);
    expect(regions.rail.x).toBeLessThan(regions.work.x);
    expect(regions.work.x).toBeLessThan(regions.inspector.x);
    expect(regions.work.width).toBeGreaterThan(regions.rail.width + regions.inspector.width);
  } else {
    expect(regions.rail.bottom).toBeLessThanOrEqual(regions.work.y);
    expect(regions.work.bottom).toBeLessThanOrEqual(regions.inspector.y);
  }
  await expect(page.locator('[data-region="work-surface"] form:visible')).toHaveCount(0);
}

test('Puerta 1 · Entrada, intervención Diamond y exploración', async ({ context, page }, info) => {
  const reference = await context.newPage();
  await reference.setContent(readFileSync(approvedHtml!, 'utf8'));
  const fontFaces = [400, 500, 600, 700].map((weight) => {
    const file =
      'node_modules/@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-' +
      weight +
      '-normal.woff2';
    const data = readFileSync(file).toString('base64');
    return `@font-face { font-family: "IBM Plex Sans"; font-weight: ${weight}; src: url(data:font/woff2;base64,${data}) format("woff2"); }`;
  });
  await reference.addStyleTag({
    content: ['.review,.note,.reviewfoot { display: none !important; }', ...fontFaces].join('\n'),
  });
  const action = async (target: string) => {
    await reference
      .locator(`[data-act="${target}"]`)
      .first()
      .evaluate((control) => {
        control.dispatchEvent(new MouseEvent('click', { bubbles: true }));
      });
  };
  await action('v0');
  await capture(reference, info, '01-boceto-entrada');
  await action('v2');
  await capture(reference, info, '03-boceto-experimentar');
  await action('togglePop');
  await capture(reference, info, '03-boceto-editor');
  await action('enable');
  await action('v3');
  await capture(reference, info, '04-boceto-explorar');
  await reference.close();

  await page.emulateMedia({ colorScheme: 'light', reducedMotion: 'reduce' });
  await page.goto('/experimenta/');
  const entry = page.locator('.pt4-entrance');
  await expect(entry.locator('article')).toHaveCount(3);
  await capture(page, info, '01-candidato-entrada');
  await entry.getByRole('button', { name: 'Abrir Diamond', exact: true }).click();
  const work = page.locator('[data-region="work"]');
  const metrics = (key: string) => work.locator(`[data-diamond-metric="${key}"]`);
  await expect(work.getByRole('heading', { name: 'Experimentar', exact: true })).toBeVisible();
  await expect(metrics('states')).toHaveText('3');
  await expect(metrics('paths')).toHaveText('1');
  await page.locator('select[name="mode"]').selectOption('free');
  const scenario = page.locator('select[name="scenario"]');
  await expect(scenario).toHaveValue('block_ac');
  const contextLine = page.locator('[data-region="session"] h3 + p');
  const revision = await contextLine.innerText();
  await atTop(page);
  await checkLayout(page);
  await checkWorkTitle(page);
  await expect(metrics('states')).toBeInViewport({ ratio: 1 });
  await expect(metrics('paths')).toBeInViewport({ ratio: 1 });
  await expect(work.locator('.pt4-graph-canvas svg').first()).toBeInViewport({ ratio: 1 });
  if (info.project.name.endsWith('mobile')) {
    const more = page.locator('.pt4-v00-rail-more');
    await expect(more).not.toHaveAttribute('open', '');
    await more.locator('summary').press('Enter');
    await expect(more.getByRole('button', { name: 'Expediente A1–A8' })).toBeVisible();
    await expect(more.getByRole('button', { name: 'Sesión y recuperación' })).toBeVisible();
    await more.locator('summary').press('Enter');
    await expect(more).not.toHaveAttribute('open', '');
  }
  await capture(page, info, '03-candidato-experimentar');

  const edge = work.locator('svg [data-action="diamondToggle"]');
  await edge.press('Enter');
  const editor = page.getByRole('dialog', { name: 'Transición A → C' });
  await expect(editor).toBeVisible();
  await expect(editor.getByRole('status')).toContainText('4 estados alcanzables · 2 trayectorias');
  await expect(metrics('states')).toHaveText('4');
  await expect(metrics('paths')).toHaveText('2');
  await expect(scenario).toHaveValue('block_ac');
  await expect(contextLine).toHaveText(revision);
  await capture(page, info, '03-candidato-editor');
  await page.keyboard.press('Escape');
  await expect(editor).toBeHidden();
  await expect(edge).toBeFocused();
  await expect(metrics('states')).toHaveText('3');
  await expect(metrics('paths')).toHaveText('1');
  await expect(contextLine).toHaveText(revision);

  await edge.click();
  await editor.getByRole('button', { name: 'Crear variante', exact: true }).click();
  await expect(editor).toBeHidden();
  await expect(scenario).toHaveValue('diamond-restored');
  await expect(contextLine).not.toHaveText(revision);
  await expect(work.locator('[data-comparison-reference]')).toHaveAttribute(
    'data-comparison-reference',
    'block_ac',
  );
  await expect(metrics('states')).toHaveText('4');
  await expect(metrics('paths')).toHaveText('2');
  await capture(page, info, '03-candidato-variante-confirmada');

  const rail = page.getByRole('navigation', { name: 'Instrumentos', exact: true });
  await rail.getByRole('button', { name: 'Explorar', exact: true }).click();
  await expect(work.getByRole('heading', { name: 'Explorar', exact: true })).toBeVisible();
  await expect(work.locator('select[name="localState"]')).toHaveCount(1);
  await expect(metrics('reach')).toHaveText('4');
  await expect(metrics('candidates')).toHaveText('2');
  await atTop(page);
  await checkWorkTitle(page);
  await expect(work.getByRole('group', { name: 'Sistema explorado', exact: true })).toBeInViewport({
    ratio: 1,
  });
  await expect(metrics('reach')).toBeInViewport({ ratio: 1 });
  await expect(metrics('candidates')).toBeInViewport({ ratio: 1 });
  if (info.project.name.endsWith('desktop')) {
    await expect(work.getByRole('button', { name: 'A → B → D', exact: true })).toBeInViewport({
      ratio: 1,
    });
  }
  const route = work.getByRole('button', { name: 'A → C → D', exact: true });
  await route.click();
  await expect(route).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('[data-selected-route]')).toHaveText('A → C → D');
  await expect(work.locator('[data-edge-state="candidate"]')).toHaveCount(2);
  await checkLayout(page);
  await capture(page, info, '04-candidato-explorar');

  await scenario.selectOption('block_ac');
  await expect(metrics('reach')).toHaveText('3');
  await expect(metrics('candidates')).toHaveText('1');
  await expect(route).toHaveCount(0);
  await capture(page, info, '04-candidato-recalculado');
  await work.getByRole('combobox', { name: 'Origen', exact: true }).selectOption('B');
  await expect(metrics('reach')).toHaveText('2');
  await expect(metrics('candidates')).toHaveText('1');
});
