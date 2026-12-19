import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { connectRoutes, contributionRoutes, participationRoutes } from '../../src/lib/site-navigation';

for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('Conecta ' + lang + ' ' + theme, async ({ page }, info) => {
      await page.emulateMedia({ colorScheme: theme });
      expect((await page.goto(connectRoutes[lang]))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await page.evaluate(() => document.fonts.ready);
      // PT1.7-COR-002: retain the visible text and native strong semantics.
      const wordmark = page.locator('strong.core-wordmark');
      await expect(wordmark).toHaveCount(1);
      await expect(wordmark).toBeVisible();
      expect(await wordmark.textContent()).toBe('TGCV');
      expect(await wordmark.getAttribute('aria-label')).toBeNull();
      await expect(wordmark.locator('.core-tg')).toHaveText('TG');
      await expect(wordmark.locator('.core-cv')).toHaveText('CV');
      const snapshot = await wordmark.ariaSnapshot();
      expect(snapshot).toMatch(/TG[\s\S]*CV/);
      await info.attach('wordmark-accessibility.yml', { body: snapshot, contentType: 'text/yaml' });
      const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa']).analyze();
      await info.attach('axe-connect-' + lang + '-' + theme + '.json', { body: JSON.stringify(result), contentType: 'application/json' });
      expect(result.passes.length).toBeGreaterThan(0);
      expect(result.violations).toEqual([]);
      expect(result.incomplete.filter(rule => rule.id === 'aria-prohibited-attr')).toEqual([]);
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(1);
    });
  }
}

for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    for (const [name, route] of [['ecosystem', participationRoutes[lang]], ['contribution', contributionRoutes[lang]]]) {
      test('PT2.5 ' + name + ' ' + lang + ' ' + theme, async ({ page }, info) => {
        await page.emulateMedia({ colorScheme: theme });
        expect((await page.goto(route))?.status()).toBe(200);
        await page.evaluate(() => document.fonts.ready);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa']).analyze();
        await info.attach('axe-' + name + '-' + lang + '-' + theme + '.json', { body: JSON.stringify(result), contentType: 'application/json' });
        expect(result.passes.length).toBeGreaterThan(0);
        expect(result.violations).toEqual([]);
        expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(1);
      });
    }
  }
}
