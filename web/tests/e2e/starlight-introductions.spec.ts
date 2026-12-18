import { expect, test } from '@playwright/test';

const researchSlugs = ['vision', 'concept-core', 'evidence-open-questions', 'impact-transfer', 'opportunities', 'guide'];
for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('Starlight · introducciones y enlaces editoriales ' + lang + ' ' + theme, async ({ page }) => {
      test.setTimeout(60_000);
      const prefix = lang === 'en' ? '/en' : '';
      await page.addInitScript(value => localStorage.setItem('starlight-theme', value), theme);
      const foundations = prefix + '/library/foundations/';
      const research = prefix + '/library/research/';
      expect((await page.goto(foundations))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await expect(page.locator('.tgcv-library-symbols img')).toHaveCount(4);
      await expect(page.locator('.tgcv-library-grid a.tgcv-editorial-link')).toHaveCount(4);
      expect((await page.goto(research))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await expect(page.locator('.tgcv-library-research-symbols > span')).toHaveCount(6);
      const cards = page.locator('.tgcv-research-grid .tgcv-research-card');
      await expect(cards).toHaveCount(6);
      for (const [i, slug] of researchSlugs.entries()) {
        const link = cards.nth(i).locator('a.tgcv-editorial-link');
        const target = research + slug + '/#_top';
        await expect(link).toHaveAttribute('href', target);
        await expect(link).toHaveCSS('text-decoration-line', 'none');
        await expect(link.locator('.tgcv-link-arrow')).toBeVisible();
        await expect(link.locator('.tgcv-link-arrow')).toHaveAttribute('aria-hidden', 'true');
        expect((await page.request.get(research + slug + '/')).status(), target).toBe(200);
      }
      for (const slug of researchSlugs) {
        expect((await page.goto(research + slug + '/#_top'))?.status()).toBe(200);
        await expect(page.locator('h1#_top')).toBeVisible();
        await expect(page.locator('html')).toHaveAttribute('lang', lang);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), slug).toBeLessThanOrEqual(1);
      }
    });
  }
}
