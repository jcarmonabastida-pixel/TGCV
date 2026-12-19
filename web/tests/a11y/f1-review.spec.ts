import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { available, homeRoutes, sections } from '../../src/lib/site-navigation';

const tags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'];
for (const lang of ['es', 'en'] as const) {
  for (const pair of [homeRoutes, ...sections.map((id) => available[id])]) {
    for (const theme of ['light', 'dark'] as const) {
      test('PT1.7 · axe ' + pair[lang] + ' ' + theme, async ({ page }, info) => {
        await page.emulateMedia({ colorScheme: theme });
        expect((await page.goto(pair[lang]))?.status()).toBe(200);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        await page.evaluate(() => document.fonts.ready);
        expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
        const result = await new AxeBuilder({ page }).withTags(tags).analyze();
        await info.attach('pt17-axe.json', { body: JSON.stringify(result), contentType: 'application/json' });
        expect(result.violations).toEqual([]);
      });
    }
  }
}
