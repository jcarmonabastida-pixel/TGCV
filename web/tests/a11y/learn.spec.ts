import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
for (const [lang, route] of [['es', '/aprende/'], ['en', '/en/learn/']] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('Aprende ' + lang + ' ' + theme, async ({ page }, info) => {
      await page.emulateMedia({ colorScheme: theme });
      expect((await page.goto(route))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await page.evaluate(() => document.fonts.ready);
      const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
      await info.attach('axe-learn-' + lang + '-' + theme + '.json', { body: JSON.stringify(result), contentType: 'application/json' });
      expect(result.passes.length).toBeGreaterThan(0);
      expect(result.violations).toEqual([]);
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(1);
    });
  }
}
