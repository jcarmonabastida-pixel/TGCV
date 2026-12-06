import { expect, test } from '@playwright/test';

test.describe('Home — comportamiento en producción', () => {
  test.beforeEach(async ({ page }) => {
    const response = await page.goto('/');

    expect(response?.status()).toBe(200);
  });

  test('F39 — maqueta del demostrador no renderizada', async ({ page }) => {
    const possibilities = page.locator('.possibilities');

    await expect(possibilities).toHaveCount(1);

    await expect(possibilities.locator('.possibilities__preview')).toHaveCount(0);

    await expect(possibilities.locator('.possibilities__notice')).toHaveCount(0);

    await expect(possibilities.locator('.possibilities__comparison')).toHaveCount(0);

    await expect(possibilities.locator('.possibilities__placeholder')).toHaveCount(0);

    await expect(possibilities.locator('.possibilities__reflection')).toHaveCount(0);

    await expect(
      possibilities.getByText('Maqueta de diseño · Pendiente de integración experimental', {
        exact: true,
      }),
    ).toHaveCount(0);
  });

  test('F40 — introducción de Nuevas posibilidades visible', async ({ page }) => {
    const introduction = page.locator('.possibilities__intro');

    await expect(introduction).toBeVisible();

    await expect(
      introduction.getByRole('heading', {
        level: 2,
        name: '¿Qué nuevas posibilidades pueden abrirse?',
        exact: true,
      }),
    ).toBeVisible();

    const description = introduction.locator('.possibilities__description');

    await expect(description).toBeVisible();

    await expect(description).toHaveText(
      'Una experiencia guiada basada en un experimento sintético para observar cómo cambia el conjunto de transformaciones accesibles cuando se modifica una condición del sistema.',
    );
  });

  test('F41 — iconos sociales provisionales no renderizados', async ({ page }) => {
    const footer = page.getByRole('contentinfo');

    await expect(footer).toBeVisible();
    await expect(footer.locator('.footer__identity')).toBeVisible();

    await expect(footer.locator('.social-links[aria-hidden="true"]')).toHaveCount(0);

    await expect(footer.locator('span.social-links__item')).toHaveCount(0);

    await expect(footer.locator('.social-links')).toHaveCount(0);

    await expect(footer.locator('.social-links__item')).toHaveCount(0);
  });
});
