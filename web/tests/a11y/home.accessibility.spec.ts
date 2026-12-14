import AxeBuilder from '@axe-core/playwright';
import { expect, test, type Page, type TestInfo } from '@playwright/test';

const wcagTags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'];
const selectedRules = ['html-has-lang', 'document-title', 'button-name', 'link-name', 'image-alt'];
const probeId = 'axe-unnamed-button-probe';

async function auditHome(page: Page, testInfo: TestInfo, state: string) {
  const results = await new AxeBuilder({ page }).withTags(wcagTags).analyze();

  await testInfo.attach(`axe-${state}.json`, {
    body: JSON.stringify(results, null, 2),
    contentType: 'application/json',
  });

  return results;
}

test.describe('Home — accesibilidad básica', () => {
  test.beforeEach(async ({ page }) => {
    const response = await page.goto('/');
    expect(response?.status()).toBe(200);
    await expect(page.getByRole('main')).toBeVisible();
  });

  test('A01 — carga efectiva y estructura semántica', async ({ page }) => {
    await expect(page).toHaveTitle('TGCV');
    await expect(page.locator('html')).toHaveAttribute('lang', 'es');
    await expect(page.getByRole('banner')).toBeVisible();
    await expect(page.getByRole('heading', { level: 1 })).toHaveCount(1);
    await expect(page.getByRole('contentinfo')).toBeVisible();
  });

  test('A02–A03 — auditoría WCAG y reglas seleccionadas', async ({ page }, testInfo) => {
    const results = await auditHome(page, testInfo, 'inicial');

    await test.step('A02 — axe ejecuta las reglas WCAG disponibles', () => {
      expect(results.testEngine.name).toBe('axe-core');
      expect(results.passes.length).toBeGreaterThan(0);
    });

    await test.step('A03 — comprobar reglas seleccionadas e infracciones', () => {
      const evaluatedRules = [
        ...results.passes,
        ...results.violations,
        ...results.incomplete,
        ...results.inapplicable,
      ].map(({ id }) => id);
      expect(evaluatedRules).toEqual(expect.arrayContaining(selectedRules));
      expect(results.violations).toEqual([]);
    });
  });

  test('A04 — auditar el menú compacto abierto', async ({ page }, testInfo) => {
    test.skip(
      testInfo.project.name.endsWith('-desktop'),
      'El menú compacto aplica a tableta y móvil',
    );
    const toggle = page.locator('button[aria-controls="primary-navigation"]');
    await expect(toggle).toHaveAccessibleName('Abrir menú de navegación');
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');

    await toggle.click();

    await expect(toggle).toHaveAccessibleName('Cerrar menú de navegación');
    await expect(toggle).toHaveAttribute('aria-expanded', 'true');
    await expect(page.getByRole('navigation', { name: 'Navegación principal' })).toBeVisible();
    expect((await auditHome(page, testInfo, 'menu-abierto')).violations).toEqual([]);
  });

  test('A05 — navegar con Tab y comprobar el indicador de foco', async ({ page }) => {
    const identity = page.getByRole('banner').locator('.header__identity');
    await page.keyboard.press('Tab');
    await expect(page.getByRole('link', { name: 'Saltar al contenido' })).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(identity).toBeFocused();
    await expect(identity).toBeVisible();
    await expect
      .poll(() => identity.evaluate((element) => element.matches(':focus-visible')))
      .toBe(true);
    await expect(identity).toHaveCSS('outline-style', 'solid');
    await expect(identity).toHaveCSS('outline-width', '3px');
  });

  test('A06–A07 — detectar el defecto inyectado y comprobar la restauración', async ({ page }) => {
    const scanButtonNames = () => new AxeBuilder({ page }).withRules(['button-name']).analyze();
    const probe = page.locator(`#${probeId}`);
    const main = page.getByRole('main');
    await expect(probe).toHaveCount(0);
    const originalMarkup = await main.evaluate((element) => element.innerHTML);
    const originalViolations = (await scanButtonNames()).violations;

    try {
      await test.step('A06 — detectar button-name en el botón temporal', async () => {
        await main.evaluate((element, id) => {
          const button = document.createElement('button');
          button.id = id;
          button.type = 'button';
          button.style.cssText = 'display: block; width: 40px; height: 40px';
          element.prepend(button);
        }, probeId);
        await expect(probe).toBeVisible();
        const results = await scanButtonNames();
        const violation = results.violations.find(({ id }) => id === 'button-name');
        expect(violation?.nodes.map(({ target }) => target)).toContainEqual([`#${probeId}`]);
      });
    } finally {
      await test.step('A07 — retirar el botón y repetir la comprobación', async () => {
        await probe.evaluateAll((elements) => elements.forEach((element) => element.remove()));
        await expect(probe).toHaveCount(0);
        expect(await main.evaluate((element) => element.innerHTML)).toBe(originalMarkup);
        expect((await scanButtonNames()).violations).toEqual(originalViolations);
      });
    }
  });

  test('A08 — adjuntar captura de Home al informe Playwright', async ({ page }, testInfo) => {
    await testInfo.attach('home.png', {
      body: await page.screenshot({ animations: 'disabled' }),
      contentType: 'image/png',
    });
  });
});
