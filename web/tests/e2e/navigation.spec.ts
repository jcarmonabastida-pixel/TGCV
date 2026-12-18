import { expect, test, type Page, type Locator } from '@playwright/test';

function controls(page: Page) {
  const header = page.getByRole('banner');
  const navigation = header.locator('#primary-navigation');
  const toggle = header.locator('button[aria-controls="primary-navigation"]');
  return { header, navigation, toggle };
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
  const label = (await link.innerText()).trim();
  const path =
    (await link.innerText()).trim() === 'Conoce la investigación'
      ? '/investiga/'
      : ['Explora el programa', 'Descubre la propuesta'].includes((await link.innerText()).trim())
        ? '/explora/'
        : ['Aprende sus fundamentos', 'Explora los contenidos'].includes((await link.innerText()).trim())
          ? '/aprende/'
          : ['Prueba el demostrador'].includes((await link.innerText()).trim()) ? '/experimenta/' : label === 'Conoce cómo participar' ? '/conecta/' : await link.evaluate(el => el.classList.contains('header__identity')) ? '/' : undefined;
  if (!path) throw new Error('Unrecognised Home destination: ' + label);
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
    await expect(controls(page).navigation.getByRole('link')).toHaveCount(5);
    await expect(controls(page).navigation.getByRole('link', { name: 'Conecta', exact: true })).toHaveAttribute('href', '/conecta/');
  });

  test('F09 — dos CTA del Hero', async ({ page }) => {
    const actions = page.getByRole('navigation', {
      name: 'Acciones principales',
    });

    await expect(actions.getByRole('link')).toHaveCount(2);

    for (const name of ['Explora el programa', 'Prueba el demostrador']) {
      await expectHomeDestination(page, actions.getByRole('link', { name, exact: true }));
    }
  });

  test('F10 — enlace de Conceptos', async ({ page }) => {
    await expectHomeDestination(
      page,
      page.getByRole('link', {
        name: 'Aprende sus fundamentos',
        exact: true,
      }),
    );
  });

  test('F11 — cinco invitaciones de Descubre TGCV', async ({ page }) => {
    const discover = page.locator('.discover');

    const labels = [
      'Descubre la propuesta',
      'Conoce la investigación',
      'Explora los contenidos',
      'Prueba el demostrador',
      'Conoce cómo participar',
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

test.describe('Home — navegación plana DEC-WEB-NAV-002', () => {
  for (const [home, learn, label] of [['/', '/aprende/', 'Aprende'], ['/en/', '/en/learn/', 'Learn']]) {
    test('Aprende directo ' + home, async ({ page }) => {
      await page.goto(home);
      await exposeNavigation(page);
      const nav = controls(page).navigation;
      await expect(nav.locator('details')).toHaveCount(0);
      const link = nav.getByRole('link', { name: label, exact: true });
      await expect(link).toHaveAttribute('href', learn);
      await link.focus();
      await expect(link).toBeFocused();
      await page.keyboard.press('Enter');
      await expect(page).toHaveURL(learn);
      await expect(page.getByRole('main')).toBeVisible();
    });
  }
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

  test('F22/F23 — enlace Aprende en menú compacto y cierre', async ({ page }) => {
    const { toggle, navigation } = controls(page);
    await toggle.click();
    await expect(navigation.getByRole('link', { name: 'Aprende', exact: true })).toHaveAttribute('href', '/aprende/');
    await toggle.click();
    await expect(navigation).toBeHidden();
    await toggle.click();
    await expect(navigation.getByRole('link', { name: 'Aprende', exact: true })).toBeVisible();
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

  test('F25/F26 — Escape desde Aprende y recuperación del foco', async ({ page }) => {
    const { toggle, navigation } = controls(page);
    await toggle.click();
    const link = navigation.getByRole('link', { name: 'Aprende', exact: true });
    await link.focus();
    await expect(link).toBeFocused();
    await page.keyboard.press('Escape');
    await expect(navigation).toBeHidden();
    await expect(toggle).toBeFocused();
  });
});
