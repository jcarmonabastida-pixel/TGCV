import { expect, test, type Page, type Locator } from '@playwright/test';

const tolerance = 2;

function expectedRows(width: number, items: number): number[] {
  if (width <= 640) {
    return Array<number>(items).fill(1);
  }

  if (width <= 1024) {
    return items === 4 ? [2, 2] : [2, 2, 1];
  }

  if (width >= 1146) return [items];
  return items === 5 ? [3, 2] : [items];
}

function footerRows(width: number) {
  return expectedRows(width, 4);
}

async function expectRows(locator: Locator, expected: number[]) {
  await expect(locator).toHaveCount(expected.reduce((sum, count) => sum + count, 0));

  await expect
    .poll(async () => {
      const boxes = await locator.evaluateAll((elements) =>
        elements.map((element) => {
          const rect = element.getBoundingClientRect();

          return {
            top: rect.top,
            left: rect.left,
            width: rect.width,
            height: rect.height,
          };
        }),
      );

      if (boxes.some((box) => box.width <= 0 || box.height <= 0)) {
        return [];
      }

      const rows: { top: number; count: number }[] = [];

      for (const box of boxes.sort((a, b) => a.top - b.top || a.left - b.left)) {
        const row = rows.find((candidate) => Math.abs(candidate.top - box.top) <= tolerance);

        if (row) {
          row.count += 1;
        } else {
          rows.push({ top: box.top, count: 1 });
        }
      }

      return rows.map((row) => row.count);
    })
    .toEqual(expected);
}

async function expectNoOverflow(page: Page) {
  await expect
    .poll(() =>
      page.evaluate(() => {
        const viewport = document.documentElement.clientWidth;

        return Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - viewport;
      }),
    )
    .toBeLessThanOrEqual(1);
}

async function expectHeader(page: Page, width: number) {
  const header = page.getByRole('banner');
  const toggle = header.locator('.header__toggle');
  const navigation = header.locator('#primary-navigation');

  await expect(header.locator('.header__identity')).toBeVisible();
  await expect(header.locator('.header__descriptor')).toBeVisible();
  await expect(header.locator('.header__languages')).toBeVisible();

  if (width <= 1024) {
    await expect(toggle).toBeVisible();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await expect(navigation).toBeHidden();
  } else {
    await expect(toggle).toBeHidden();
    await expect(navigation).toBeVisible();
    await expect(navigation.locator('.header__links')).toHaveCSS('flex-direction', 'row');
  }
}

async function expectHero(page: Page, width: number) {
  const content = page.locator('.hero__content');
  const actions = page.locator('.hero__actions');

  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  await expect(actions.getByRole('link')).toHaveCount(2);

  if (width <= 850) {
    await expect(content).toHaveCSS('text-align', 'center');
    await expect(actions).toHaveCSS('flex-direction', 'row');
    await expect(actions).toHaveCSS('flex-wrap', 'wrap');
  } else {
    await expect(actions).toHaveCSS('flex-direction', 'row');
  }
}

async function expectLayouts(page: Page, width: number) {
  const widths = await page
    .locator('.opportunities__lead,.opportunities__grid,.opportunities__note')
    .evaluateAll((els) => els.map((el) => el.clientWidth));
  expect(widths).toHaveLength(3);
  expect(new Set(widths).size).toBe(1);
  await expectRows(page.locator('.concepts__grid > .concepts__item'), expectedRows(width, 4));

  await expectRows(
    page.locator('.opportunities__grid > .opportunities__item'),
    expectedRows(width, 5),
  );

  await expectRows(page.locator('.discover__grid > .discover__item'), expectedRows(width, 5));

  await expectRows(page.locator('.footer__grid > div'), footerRows(width));
}

for (const route of ['/', '/en/']) {
  test.describe(route + ' Home — composición responsive', () => {
    test.beforeEach(async ({ page }) => {
      await page.goto(route);
      await page.evaluate(() => document.fonts.ready);
    });

    test('F27 — ausencia de desbordamiento horizontal', async ({ page }) => {
      await expectNoOverflow(page);
    });

    test('F28 — adaptación de cabecera', async ({ page }) => {
      await expectHeader(page, page.viewportSize()!.width);
    });

    test('F29 — distribución de Conceptos', async ({ page }) => {
      await expectRows(
        page.locator('.concepts__grid > .concepts__item'),
        expectedRows(page.viewportSize()!.width, 4),
      );
    });

    test('F30 — distribución de Ámbitos', async ({ page }) => {
      await expectRows(
        page.locator('.opportunities__grid > .opportunities__item'),
        expectedRows(page.viewportSize()!.width, 5),
      );
    });

    test('F31 — distribución de Descubre TGCV', async ({ page }) => {
      await expectRows(
        page.locator('.discover__grid > .discover__item'),
        expectedRows(page.viewportSize()!.width, 5),
      );
    });

    test('F32 — distribución del Footer', async ({ page }) => {
      await expectRows(page.locator('.footer__grid > div'), footerRows(page.viewportSize()!.width));
    });
  });

  test.describe(route + ' Home — transiciones responsive', () => {
    test.beforeEach(async ({ page }, testInfo) => {
      test.skip(
        !testInfo.project.name.endsWith('-desktop'),
        'Secuencia dinámica ejecutada una vez por motor',
      );

      await page.goto(route);
      await page.evaluate(() => document.fonts.ready);
    });

    test('F33 — restablecimiento del menú al cambiar de anchura', async ({ page }) => {
      const toggle = page.locator('.header__toggle');
      const navigation = page.locator('#primary-navigation');
      const learn = navigation.getByRole('link', { name: route === '/' ? 'Aprende' : 'Learn', exact: true });

      await page.setViewportSize({ width: 1024, height: 900 });

      await expectHeader(page, 1024);
      await toggle.click();
      await expect(learn).toBeVisible();

      await expect(navigation).toBeVisible();
      await expect(learn).toHaveAttribute('href', route === '/' ? '/aprende/' : '/en/learn/');

      await page.setViewportSize({ width: 1025, height: 900 });

      await expect(toggle).toBeHidden();
      await expect(navigation).toBeVisible();
      await expect(toggle).toHaveAttribute('aria-expanded', 'false');
      await expect(navigation.locator('details')).toHaveCount(0);

      await page.setViewportSize({ width: 1024, height: 900 });

      await expectHeader(page, 1024);
      await expect(navigation.locator('details')).toHaveCount(0);

      await toggle.click();
      await expect(navigation).toBeVisible();
      await expect(navigation.locator('details')).toHaveCount(0);
    });

    test('F34 — límites responsive aprobados', async ({ page }) => {
      test.setTimeout(90_000);

      for (const width of [
        320, 639, 640, 641, 768, 769, 1023, 1024, 1025, 1145, 1146, 1147, 1152, 1200, 1279, 1280,
        1440,
      ]) {
        await test.step(`Viewport de ${width} CSS px`, async () => {
          await page.setViewportSize({ width, height: 900 });

          await expectHeader(page, width);
          await expectHero(page, width);
          await expectLayouts(page, width);
          await expectNoOverflow(page);

          if (width <= 1024) {
            const toggle = page.locator('.header__toggle');
            const navigation = page.locator('#primary-navigation');
            const learn = navigation.getByRole('link', { name: route === '/' ? 'Aprende' : 'Learn', exact: true });

            await toggle.click();
            await expect(navigation).toBeVisible();
            await expectNoOverflow(page);

            await expect(learn).toBeVisible();
            await expect(learn).toHaveAttribute('href', route === '/' ? '/aprende/' : '/en/learn/');
            await expectNoOverflow(page);

            await toggle.click();
            await expect(navigation).toBeHidden();
          }
        });
      }
    });
  });
}
