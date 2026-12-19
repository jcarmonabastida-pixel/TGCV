import { test, expect } from '@playwright/test';

const widths = [320, 390, 768, 1024, 1440, 1920];
const locales = [
  {
    path: '/experimenta/',
    lang: 'es',
    diamond: 'Abrir Diamond',
    clinic: 'Abrir CLINIC-001',
    tools: 'Instrumentos',
  },
  {
    path: '/en/experiment/',
    lang: 'en',
    diamond: 'Open Diamond',
    clinic: 'Open CLINIC-001',
    tools: 'Instruments',
  },
] as const;

for (const locale of locales) {
  test('Q17 Q21 Q25 Q26 · Diamond runs in ' + locale.lang, async ({ page }) => {
    await page.goto(locale.path);
    await page.getByRole('button', { name: locale.diamond }).click();
    const workspace = page.locator('[data-workspace]');
    await expect(workspace.getByRole('heading', { name: 'Diamond', exact: true })).toBeVisible();
    const instruments = workspace.getByRole('navigation', { name: locale.tools });
    await expect(instruments.getByRole('button')).toHaveCount(6);
    const stages = workspace
      .locator('details')
      .filter({ has: page.locator('[data-chain-stages]') });
    await stages.locator('summary').click();
    await expect(stages.locator('tbody tr')).toHaveCount(10);
    await workspace.locator('button[data-action="explore"]').click();
    await expect(workspace.getByText('A, B, C, D', { exact: false }).first()).toBeVisible();
    await workspace.locator('select[name="mode"]').selectOption('free');
    await expect(workspace.getByRole('navigation', { name: 'VALUE' })).toHaveCount(0);
    await expect(workspace.getByText('A, B, C, D', { exact: false }).first()).toBeVisible();
    await page.reload();
    await expect(workspace.getByRole('heading', { name: 'Diamond', exact: true })).toBeVisible();
  });

  test(
    'Q14 Q15 Q25 · CLINIC provenance and free navigation in ' + locale.lang,
    async ({ page }) => {
      await page.goto(locale.path);
      await page.getByRole('button', { name: locale.clinic }).click();
      const workspace = page.locator('[data-workspace]');
      await expect(
        workspace.getByRole('heading', { name: 'CLINIC-001', exact: true }),
      ).toBeVisible();
      for (const phase of ['ALIGN', 'SENSE', 'CONNECT', 'DESIGN', 'DECIDE', 'ACT', 'LEARN']) {
        const button = workspace.getByRole('button', { name: phase, exact: true });
        await button.click();
        await expect(button).toHaveAttribute('aria-pressed', 'true');
      }
      await expect(workspace.locator('input[name=gate][value=G6]')).toHaveAttribute(
        'data-gate-status',
        'NOT_REVIEWED',
      );
      await workspace.locator('button[data-action=inspect]').click();
      await expect(page.locator('[data-demo-status]')).toHaveAttribute('data-error', 'true');
      await expect(workspace.locator('select[name=view]')).toHaveCount(1);
    },
  );

  for (const theme of ['light', 'dark'] as const) {
    for (const width of widths) {
      test('Q27 · ' + locale.lang + ' ' + theme + ' ' + width, async ({ page }, info) => {
        test.skip(
          info.project.name !== 'chromium-desktop',
          '24-combination Q27 sweep is collected once in Chromium.',
        );
        await page.setViewportSize({ width, height: 900 });
        await page.emulateMedia({ colorScheme: theme });
        await page.goto(locale.path);
        await page.getByRole('button', { name: locale.diamond }).click();
        const workspace = page.locator('[data-workspace]');
        await expect(
          workspace.getByRole('heading', { name: 'Diamond', exact: true }),
        ).toBeVisible();
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        await expect(
          workspace.getByRole('navigation', { name: locale.tools }).getByRole('button'),
        ).toHaveCount(6);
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
  await page.getByRole('button', { name: 'Abrir CLINIC-001' }).click();
  const workspace = page.locator('[data-workspace]');
  const node = workspace.locator('svg [data-vsm-node="E01"]');
  await node.focus();
  await node.press('Enter');
  const editor = workspace.locator('form[data-command="vsmElement"]');
  await expect(editor.locator('select[name=id]')).toHaveValue('E01');
  await expect(editor.locator('input[name=label]')).toBeFocused();
  await editor.locator('input[name=label]').fill('Grupo de pacientes');
  await editor.getByRole('button', { name: 'Guardar', exact: true }).click();
  await expect(node).toHaveAttribute('aria-label', 'Grupo de pacientes');
  await expect(
    workspace.getByRole('cell', { name: 'Grupo de pacientes', exact: true }),
  ).toBeVisible();
  for (const index of ['0', '1', '2', '3', '4']) {
    await workspace.locator('select[name=view]').selectOption(index);
    await expect(workspace.locator('select[name=view]')).toHaveValue(index);
  }
  await workspace.locator('select[name=view]').selectOption('0');
  await expect(node).toHaveAttribute('aria-label', 'Grupo de pacientes');
});
