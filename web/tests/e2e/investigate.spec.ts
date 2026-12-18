import { expect, test } from '@playwright/test';
import { investigateRoutes, exploreRoutes, homeRoutes, learnRoutes, experimentRoutes, connectRoutes } from '../../src/lib/site-navigation';
import { research } from '../../src/lib/investigate-content';
for (const lang of ['es', 'en'] as const) {
  test('PT1.3 ' + lang, async ({ page }) => {
    const route = investigateRoutes[lang];
    for (const source of [homeRoutes[lang], exploreRoutes[lang]]) {
      await page.goto(source);
      await page.locator('main a[href="' + route + '"]').press('Enter');
      await expect(page).toHaveURL(route);
    }
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('header a[aria-current=page]')).toHaveAttribute('href', route);
    await expect(page.locator('main h1,main h2')).toHaveText(research[lang].map((x) => x.title));
    await expect(page.locator('main img')).toHaveJSProperty('naturalWidth', 1774);
    await expect(page.locator('figure').first()).toContainText('T4');
    await expect(page.locator('figure li')).toHaveCount(4);
    const links = page.locator('main a');
    await expect(links).toHaveCount(6);
    const root = homeRoutes[lang] + 'library/research/';
    for (const [i, href] of [root, root + 'concept-core/', root + 'evidence/', learnRoutes[lang], experimentRoutes[lang], connectRoutes[lang]].entries()) {
      await expect(links.nth(i)).toHaveAttribute('href', href);
    }
    await expect(page.locator('main .invitation')).toHaveCount(6);
    for (const invitation of await page.locator('main .invitation').all()) {
      await expect(invitation).toHaveCSS('color', 'rgb(23, 107, 120)');
      await expect(invitation).toHaveCSS('font-weight', '600');
    }
    await page.locator('.header__languages a').click();
    await expect(page).toHaveURL(investigateRoutes[lang === 'es' ? 'en' : 'es']);
  });
  test('PT1.3 responsive ' + lang, async ({ page }) => {
    await page.goto(investigateRoutes[lang]);
    await page.evaluate(() => document.fonts.ready);
    for (const width of [320, 390, 639, 640, 641, 767, 768, 769, 1023, 1024, 1025, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);
      const trios = page.locator('.count3');
      await expect(trios).toHaveCount(2);
      for (const trio of await trios.all()) {
        const boxes = await trio
          .locator('article')
          .evaluateAll((nodes) => nodes.map((el) => el.getBoundingClientRect().toJSON()));
        expect(boxes).toHaveLength(3);
        const columns = width <= 640 ? 1 : width <= 1024 ? 2 : 3;
        expect(boxes.filter((r) => r.top === boxes[0].top)).toHaveLength(columns);
        if (columns === 2) {
          expect(boxes[2].top).toBeGreaterThan(boxes[0].top);
          expect(Math.abs(boxes[2].left + boxes[2].right - width)).toBeLessThan(1);
        }
      }
      for (const size of [5, 4]) {
        const rows = await page
          .locator('.count' + size + ' article')
          .evaluateAll((nodes) => nodes.map((el) => el.getBoundingClientRect().top));
        expect(rows.filter((y) => y === rows[0])).toHaveLength(
          width <= 640 ? 1 : width <= 1024 ? 2 : size === 4 ? 4 : 3,
        );
      }
    }
  });
}
