import { expect, test } from '@playwright/test';

test.describe('Home — carga e integridad', () => {
  test('F01 — respuesta HTTP satisfactoria', async ({ page }) => {
    const response = await page.goto('/');

    expect(response?.status()).toBe(200);
    await expect(page).toHaveTitle('TGCV');
    await expect(page.locator('html')).toHaveAttribute('lang', 'es');
  });

  test('F02 — estructura semántica', async ({ page }) => {
    await page.goto('/');

    await expect(page.getByRole('banner')).toBeVisible();
    await expect(page.getByRole('main')).toBeVisible();
    await expect(page.getByRole('contentinfo')).toBeVisible();

    await expect(page.getByRole('heading', { level: 1 })).toHaveCount(1);
  });

  test('F03 — secuencia de secciones', async ({ page }) => {
    await page.goto('/');

    const headings = page.getByRole('main').locator('h1, h2');

    await expect(headings).toHaveText([
      /Abre nuevas posibilidades\.\s*Construye valor\./,
      'El potencial de los sistemas',
      'Cuatro conceptos que se complementan',
      'De las posibilidades al valor.',
      'De la exploración a la práctica',
      'Descubre TGCV',
    ]);
  });

  test('F04 — identidad completa sin duplicación en Hero', async ({ page }) => {
    await page.goto('/');

    const identity = page.getByRole('banner').getByRole('link', {
      name: /TGCV.*Transformaciones Generativas.*Construcción de Valor/s,
    });

    await expect(identity).toBeVisible();

    await expect(
      page
        .getByRole('main')
        .locator('.hero')
        .getByText('Transformaciones Generativas y Construcción de Valor', { exact: true }),
    ).toHaveCount(0);
  });

  test('F05 — integridad de recursos gráficos', async ({ page }) => {
    await page.goto('/');

    const images = page.getByRole('main').locator('img');

    await expect(images).toHaveCount(2);
    const icons = page.locator('.concepts__item > svg');
    await expect(icons).toHaveCount(4);
    for (const icon of await icons.all()) {
      await expect(icon).toBeVisible();
      expect(
        await icon.locator('path').evaluate((path: SVGPathElement) => path.getTotalLength()),
      ).toBeGreaterThan(0);
    }

    for (const img of await images.all()) {
      await img.scrollIntoViewIfNeeded();
      await expect(img).toBeVisible();

      await expect
        .poll(() =>
          img.evaluate((element: HTMLImageElement) => element.complete && element.naturalWidth > 0),
        )
        .toBe(true);
    }
  });

  test('F06 — ausencia de excepciones JavaScript no controladas', async ({ page }) => {
    const errors: string[] = [];

    page.on('pageerror', (error) => {
      errors.push(error.message);
    });

    await page.goto('/', { waitUntil: 'load' });

    await expect(page.getByRole('main')).toBeVisible();
    await page.getByRole('contentinfo').scrollIntoViewIfNeeded();

    expect(errors).toEqual([]);
  });
});
