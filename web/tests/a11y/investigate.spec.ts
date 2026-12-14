import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { investigateRoutes } from '../../src/lib/site-navigation';
for (const route of Object.values(investigateRoutes)) {
  test('Investiga ' + route, async ({ page }) => {
    await page.goto(route);
    await page.evaluate(() => document.fonts.ready);
    const result = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'])
      .analyze();
    expect(result.violations).toEqual([]);
  });
}
