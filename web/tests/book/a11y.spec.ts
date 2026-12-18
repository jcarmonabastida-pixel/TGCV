import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('Libro · accesibilidad de portada, lectura y consulta ' + lang + ' ' + theme, async ({ page }, info) => {
      test.setTimeout(180_000);
      const base = (lang === 'en' ? '/en' : '') + '/library/book/';
      await page.addInitScript(value => localStorage.setItem('starlight-theme', value), theme);
      for (const route of ['', 'contents/', 'part-01/ch-01/', 'part-01/ch-02/', 'glossary/', 'references/']) {
        expect((await page.goto(base + route))?.status()).toBe(200);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        await expect(page.locator('html')).toHaveAttribute('data-tgcv-book', '');
        await page.evaluate(() => document.fonts.ready);
        const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
        await info.attach('axe-' + (route || 'cover').replaceAll('/', '-') + lang + '-' + theme + '.json', { body: JSON.stringify(result), contentType: 'application/json' });
        expect.soft(result.passes.length, base + route).toBeGreaterThan(0);
        expect.soft(result.violations, base + route).toEqual([]);
      }
    });
  }
}
