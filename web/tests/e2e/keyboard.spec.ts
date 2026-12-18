import { expect, test, type Page, type Locator } from '@playwright/test';

function keyboardControls(page: Page) {
  const header = page.getByRole('banner');

  return {
    identity: header.locator('.header__identity'),
    toggle: header.locator('.header__toggle'),
    navigation: header.locator('#primary-navigation'),
    learn: header.locator('#primary-navigation').getByRole('link', { name: 'Aprende', exact: true }),
    heroExplore: page.getByRole('link', {
      name: 'Explora el programa',
      exact: true,
    }),
    heroDemo: page.locator('.hero__actions').getByRole('link', {
      name: 'Prueba el demostrador',
      exact: true,
    }),
    concepts: page.getByRole('link', {
      name: 'Aprende sus fundamentos',
      exact: true,
    }),
    discover: page.locator('.discover').getByRole('link'),
  };
}

async function expectedTabOrder(page: Page): Promise<Locator[]> {
  const controls = keyboardControls(page);

  const order = [page.locator('.skip'), controls.identity];

  if (await controls.toggle.isVisible()) {
    order.push(controls.toggle);
  } else {
    order.push(...(await controls.navigation.locator('a').all()));
  }

  order.push(
    page.locator('.header__languages a'),
    page.locator('select[data-tgcv-theme]'),
    controls.heroExplore,
    controls.heroDemo,
    ...[0, 1, 2, 3].map(i => page.locator('.concepts__title a').nth(i)),
    controls.concepts,
    ...['m0', 'm1', 'm2', 'reset', 'p0', 'p1', 'p2'].map((id) => page.locator('#pg-' + id)),
    page.locator('[data-pg-process] > summary'),
    page.locator('[data-pg-method] > summary'),
    ...['N1','N2','N3','N4','N5','N6'].map(id => page.locator(`[data-moi-constellation] [data-need=${id}]`)),
    page.locator('[data-moi-area]'),
    page.locator('[data-moi-link]'),
    ...(await controls.discover.all()),
  );

  return order;
}

async function expectVisibleFocus(locator: Locator) {
  await expect(locator).toBeFocused();

  await expect
    .poll(() => locator.evaluate((element) => element.matches(':focus-visible')))
    .toBe(true);

  await expect(locator).toHaveCSS('outline-style', 'solid');
  await expect(locator).toHaveCSS('outline-width', /^(2|3)px$/);
  await expect(locator).not.toHaveCSS('outline-color', 'rgba(0, 0, 0, 0)');
  await expect(locator).toHaveCSS('outline-offset', /^(3|4)px$/);
}

test.describe('Home — interacción mediante teclado', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });

  test('F35 — recorrido secuencial mediante Tab', async ({ page }) => {
    const order = await expectedTabOrder(page);

    await expect(keyboardControls(page).discover).toHaveCount(5);

    // 33 controles comunes y, según la vista, el botón de menú o cinco enlaces activos.
    const navigationStops = (await keyboardControls(page).toggle.isVisible()) ? 1 : 5;
    expect(order).toHaveLength(33 + navigationStops);

    for (const target of order) {
      await page.keyboard.press('Tab');
      await expect(target).toBeVisible();
      await expect(target).toBeFocused();
    }

    for (const target of order.slice(0, -1).reverse()) {
      await page.keyboard.press('Shift+Tab');
      await expect(target).toBeFocused();
    }
  });

  test('F36 — indicador de foco visible', async ({ page }) => {
    const order = await expectedTabOrder(page);

    for (const target of order) {
      await page.keyboard.press('Tab');
      await expectVisibleFocus(target);
    }

    const { toggle, learn } = keyboardControls(page);

    if (await toggle.isVisible()) {
      await page.goto('/');

      await page.keyboard.press('Tab');
      await page.keyboard.press('Tab');
      await page.keyboard.press('Tab');

      await expect(toggle).toBeFocused();
      await page.keyboard.press('Enter');

      await page.keyboard.press('Tab');
      await expectVisibleFocus(keyboardControls(page).navigation.locator('a').first());
      await page.keyboard.press('Tab');
      await expectVisibleFocus(keyboardControls(page).navigation.locator('a').nth(1));
      await page.keyboard.press('Tab');
      await expectVisibleFocus(learn);
    }
  });

  test('F37 — elementos ocultos fuera del recorrido de foco', async ({ page }) => {
    const controls = keyboardControls(page);
    const compact = await controls.toggle.isVisible();

    await expect(controls.navigation.locator('details')).toHaveCount(0);

    if (compact) {
      await expect(controls.navigation).toBeHidden();
    }

    const order = await expectedTabOrder(page);

    for (const target of order) {
      await page.keyboard.press('Tab');
      await expect(target).toBeFocused();

      const focusInHiddenContent = await page.evaluate(() => {
        const active = document.activeElement;

        if (!active) {
          return false;
        }

        const navigation = document.querySelector('#primary-navigation');
        const submenu = document.querySelector('.header__submenu');

        return (
          Boolean(submenu?.contains(active)) ||
          Boolean(navigation?.contains(active) && getComputedStyle(navigation).display === 'none')
        );
      });

      expect(focusInHiddenContent).toBe(false);
    }

    if (compact) {
      await page.goto('/');

      await page.keyboard.press('Tab');
      await page.keyboard.press('Tab');
      await page.keyboard.press('Tab');
      await expect(controls.toggle).toBeFocused();

      await page.keyboard.press('Enter');
      await page.keyboard.press('Tab');
      await expect(controls.navigation.locator('a').first()).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(controls.navigation.locator('a').nth(1)).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(controls.learn).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(controls.navigation.getByRole('link', { name: 'Experimenta', exact: true })).toBeFocused();

      await expect(controls.navigation.locator('details')).toHaveCount(0);

      await page.keyboard.press('Tab');
      await expect(controls.navigation.getByRole('link', { name: 'Conecta', exact: true })).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(page.locator('.header__languages a')).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(page.locator('select[data-tgcv-theme]')).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(controls.heroExplore).toBeFocused();
    }
  });

  test('F38 — activación de enlaces mediante teclado', async ({ page }) => {
    test.setTimeout(90_000);

    const initialOrder = await expectedTabOrder(page);
    const links = await Promise.all(
      initialOrder.map((item) => item.evaluate((el) => el.matches('a'))),
    );

    for (let index = 0; index < initialOrder.length; index += 1) {
      if (!links[index]) {
        continue;
      }

      await page.goto('/');

      const order = await expectedTabOrder(page);
      const target = order[index];

      for (let step = 0; step <= index; step += 1) {
        await page.keyboard.press('Tab');
      }

      await expect(target).toBeFocused();
      if (index === 0) {
        await expect(target).toHaveAttribute('href', '#main');
        await page.keyboard.press('Enter');
        await expect(page.getByRole('main')).toBeFocused();
        continue;
      }
      const name = (await target.innerText()).trim();
      const concept = await target.evaluate(el => Array.from(document.querySelectorAll('.concepts__title a')).indexOf(el));
      const path = await target.getAttribute('data-moi-link') !== null ? '/library/research/opportunities/' : concept >= 0 ? '/library/foundations/' + ['systems-thinking', 'systems-engineering', 'transformational-intelligence', 'value-construction'][concept] + '/'
        : ['Conecta', 'Conoce cómo participar'].includes(name) ? '/conecta/'
        : ['Experimenta', 'Prueba el demostrador'].includes(name) ? '/experimenta/'
        : name === 'EN'
          ? '/en/'
          : ['Investiga', 'Conoce la investigación'].includes(name)
            ? '/investiga/'
            : ['Explora', 'Explora el programa', 'Descubre la propuesta'].includes(name)
              ? '/explora/'
              : ['Aprende', 'Aprende sus fundamentos', 'Explora los contenidos'].includes(name)
                ? '/aprende/'
                : '/';
      await expect(target).toHaveAttribute('href', await target.getAttribute('data-moi-link') !== null ? path + '#_top' : path);

      const responsePromise = page.waitForResponse(
        (response) =>
          response.request().isNavigationRequest() &&
          response.request().frame() === page.mainFrame() &&
          new URL(response.url()).pathname === path,
      );

      const navigationPromise = page.waitForEvent(
        'framenavigated',
        (frame) => frame === page.mainFrame(),
      );

      await page.keyboard.press('Enter');

      const [response] = await Promise.all([responsePromise, navigationPromise]);

      expect([200, 304]).toContain(response.status());

      await page.waitForLoadState('load');
      await expect(page).toHaveURL(new RegExp(path + '(?:#_top)?$'));
      await expect(page.getByRole('main')).toBeVisible();
    }
  });
});

for (const route of ['/', '/en/', '/explora/', '/en/explore/', '/investiga/', '/en/investigate/', '/aprende/', '/en/learn/', '/conecta/', '/en/connect/']) {
  test('Salto al contenido ' + route, async ({ page }) => {
    await page.goto(route);
    await page.keyboard.press('Tab');
    const skip = page.getByRole('link', {
      name: route.startsWith('/en/') ? 'Skip to content' : 'Saltar al contenido',
      exact: true,
    });
    await expectVisibleFocus(skip);
    await expect(skip).toBeInViewport();
    await page.keyboard.press('Enter');
    await expect(page.getByRole('main')).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.locator('main a').first()).toBeFocused();
  });
}
