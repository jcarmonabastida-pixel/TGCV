import { expect, test, type Page, type Locator } from '@playwright/test';

function controls(page: Page) {
  const header = page.getByRole('banner');
  const navigation = header.locator('#primary-navigation');
  const toggle = header.locator('button[aria-controls="primary-navigation"]');
  const dropdown = navigation.locator('details');
  const summary = dropdown.locator('summary');
  const submenu = dropdown.locator('ul');

  return { header, navigation, toggle, dropdown, summary, submenu };
}

async function exposeNavigation(page: Page) {
  const { toggle, navigation } = controls(page);

  if (await toggle.isVisible()) {
    await toggle.click();
  }

  await expect(navigation).toBeVisible();
}

async function expectHomeDestination(page: Page, link: Locator) {
  await expect(link).toBeVisible();
  const path =
    (await link.innerText()).trim() === 'Conocer la investigación'
      ? '/investiga/'
      : ['Explorar el programa', 'Descubrir la propuesta'].includes((await link.innerText()).trim())
        ? '/explora/'
        : '/';
  await expect(link).toHaveAttribute('href', path);

  const response = await page.request.get(path);

  expect(response.status()).toBe(200);

  await link.click();
  await expect(page).toHaveURL(path);
  await expect(page.getByRole('main')).toBeVisible();
  if (path !== '/') await page.goto('/');
}

test.describe('Home — navegación y enlaces', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('F07 — identidad enlazada a Home', async ({ page }) => {
    const identity = controls(page).header.locator('.header__identity');

    await expectHomeDestination(page, identity);
  });

  test('F08 — cinco opciones principales ordenadas', async ({ page }) => {
    await exposeNavigation(page);

    const items = controls(page).navigation.locator('.header__links > li > span');

    await expect(items).toHaveText(['Explora', 'Investiga', 'Aprende', 'Experimenta', 'Conecta']);
  });

  test('F09 — dos CTA del Hero', async ({ page }) => {
    const actions = page.getByRole('navigation', {
      name: 'Acciones principales',
    });

    await expect(actions.getByRole('link')).toHaveCount(2);

    for (const name of ['Explorar el programa', 'Ver el demostrador']) {
      await expectHomeDestination(page, actions.getByRole('link', { name, exact: true }));
    }
  });

  test('F10 — enlace de Conceptos', async ({ page }) => {
    await expectHomeDestination(
      page,
      page.getByRole('link', {
        name: 'Conoce los fundamentos en Aprende.',
        exact: true,
      }),
    );
  });

  test('F11 — cinco invitaciones de Descubre TGCV', async ({ page }) => {
    const discover = page.locator('.discover');

    const labels = [
      'Descubrir la propuesta',
      'Conocer la investigación',
      'Explorar los contenidos',
      'Ver experiencias',
      'Conocer cómo participar',
    ];

    await expect(discover.getByRole('link')).toHaveCount(5);
    await expect(discover.getByRole('link')).toHaveText(labels);

    for (const name of labels) {
      await expectHomeDestination(page, discover.getByRole('link', { name, exact: true }));
    }
  });

  test('F12 — estado actual del selector de idioma', async ({ page }) => {
    const languages = controls(page).header.locator('.header__languages');

    await expect(languages.locator('[aria-current="true"]')).toHaveText('ES');

    const english = languages.locator('[lang="en"]');

    await expect(english).toBeVisible();
    await expect(english).toHaveText('EN');
    await expect(english).toHaveAccessibleName('EN — English');
    await expect(languages.getByRole('link')).toHaveAttribute('href', '/en/');
  });
});

test.describe('Home — desplegable Aprende', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    await exposeNavigation(page);
  });

  test('F13 — apertura mediante clic', async ({ page }) => {
    const { dropdown, summary, submenu } = controls(page);

    await expect(submenu).toBeHidden();
    await summary.click();

    await expect(dropdown).toHaveJSProperty('open', true);
    await expect(submenu).toBeVisible();
    await expect(submenu.locator('li')).toHaveText(['Fundamentos', 'Cursos y guías', 'Lecturas']);
  });

  test('F14 — cierre mediante clic', async ({ page }) => {
    const { dropdown, summary, submenu } = controls(page);

    await summary.click();
    await expect(submenu).toBeVisible();

    await summary.click();

    await expect(dropdown).toHaveJSProperty('open', false);
    await expect(submenu).toBeHidden();
  });

  test('F15 — cierre mediante clic exterior', async ({ page }) => {
    const { dropdown, summary, submenu } = controls(page);

    await summary.click();
    await expect(submenu).toBeVisible();

    await controls(page).header.locator('.header__current-language').click();

    await expect(dropdown).toHaveJSProperty('open', false);
    await expect(submenu).toBeHidden();
  });

  test('F16 — apertura mediante Enter', async ({ page }) => {
    const { summary, dropdown, submenu } = controls(page);

    await summary.focus();
    await expect(summary).toBeFocused();
    await page.keyboard.press('Enter');

    await expect(dropdown).toHaveJSProperty('open', true);
    await expect(submenu).toBeVisible();
  });

  test('F17 — Escape y recuperación del foco', async ({ page }) => {
    const { summary, dropdown, submenu } = controls(page);

    await summary.click();
    await expect(submenu).toBeVisible();

    await page.keyboard.press('Escape');

    await expect(dropdown).toHaveJSProperty('open', false);
    await expect(submenu).toBeHidden();
    await expect(summary).toBeFocused();
  });
});

test.describe('Home — menú compacto', () => {
  test.beforeEach(async ({ page }, testInfo) => {
    test.skip(testInfo.project.name.endsWith('-desktop'), 'Control exclusivo de tableta y móvil');

    await page.goto('/');
  });

  test('F18 — estado inicial cerrado', async ({ page }) => {
    const { toggle, navigation } = controls(page);

    await expect(toggle).toBeVisible();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await expect(navigation).toBeHidden();
  });

  test('F19 — apertura del menú', async ({ page }) => {
    const { toggle, navigation } = controls(page);

    await toggle.click();
    await expect(navigation).toBeVisible();
  });

  test('F20 — cierre del menú', async ({ page }) => {
    const { toggle, navigation } = controls(page);

    await toggle.click();
    await expect(navigation).toBeVisible();

    await toggle.click();
    await expect(navigation).toBeHidden();
  });

  test('F21 — estado accesible coherente', async ({ page }) => {
    const { toggle } = controls(page);

    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await expect(toggle).toHaveAccessibleName('Abrir menú de navegación');

    await toggle.click();

    await expect(toggle).toHaveAttribute('aria-expanded', 'true');
    await expect(toggle).toHaveAccessibleName('Cerrar menú de navegación');

    await toggle.click();

    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await expect(toggle).toHaveAccessibleName('Abrir menú de navegación');
  });

  test('F22 — Aprende operativo dentro del menú', async ({ page }) => {
    const { toggle, summary, submenu } = controls(page);

    await toggle.click();
    await summary.click();

    await expect(submenu).toBeVisible();
    await expect(submenu.locator('li')).toHaveCount(3);
  });

  test('F23 — cierre conjunto de menú y Aprende', async ({ page }) => {
    const { toggle, navigation, summary, dropdown, submenu } = controls(page);

    await toggle.click();
    await summary.click();
    await expect(submenu).toBeVisible();

    await toggle.click();

    await expect(navigation).toBeHidden();
    await expect(dropdown).toHaveJSProperty('open', false);

    await toggle.click();

    await expect(navigation).toBeVisible();
    await expect(submenu).toBeHidden();
  });

  test('F24 — apertura y cierre mediante teclado', async ({ page }) => {
    const { toggle, navigation } = controls(page);

    await toggle.focus();
    await expect(toggle).toBeFocused();

    await page.keyboard.press('Enter');
    await expect(navigation).toBeVisible();

    await page.keyboard.press('Enter');
    await expect(navigation).toBeHidden();
  });

  test('F25 — Escape y recuperación del foco', async ({ page }) => {
    const { toggle, navigation, summary } = controls(page);

    await toggle.click();
    await summary.focus();
    await expect(summary).toBeFocused();

    await page.keyboard.press('Escape');

    await expect(navigation).toBeHidden();
    await expect(toggle).toBeFocused();
  });

  test('F26 — Escape consecutivo en Aprende y menú', async ({ page }) => {
    const { toggle, navigation, summary, dropdown, submenu } = controls(page);

    await toggle.click();
    await summary.click();
    await expect(submenu).toBeVisible();

    await page.keyboard.press('Escape');

    await expect(dropdown).toHaveJSProperty('open', false);
    await expect(navigation).toBeVisible();
    await expect(summary).toBeFocused();

    await page.keyboard.press('Escape');

    await expect(navigation).toBeHidden();
    await expect(toggle).toBeFocused();
  });
});
