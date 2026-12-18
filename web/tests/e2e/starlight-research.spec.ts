import { expect, test } from '@playwright/test';

const sheets = ['rust-dynamics', 'kgfs', 'c10-s', 'next2', 'urban-mexico', 'software-accessibility', 'comparative-evidence', 'transformational-intelligence-programme', 'empirical-identification', 'measurement-traceability', 'possibilities-value', 'applications-demonstrators'];
for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('Investigación · corpus científico, tablas y ecuaciones ' + lang + ' ' + theme, async ({ page }) => {
      test.setTimeout(120_000);
      const prefix = lang === 'en' ? '/en' : '';
      await page.addInitScript(value => localStorage.setItem('starlight-theme', value), theme);
      let tables = 0;
      let equations = 0;
      for (const slug of ['', ...sheets]) {
        const route = prefix + '/library/research/evidence/' + (slug ? slug + '/' : '');
        expect((await page.goto(route))?.status(), route).toBe(200);
        await expect(page.locator('html')).toHaveAttribute('lang', lang);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        await expect(page.locator('h1#_top')).toBeVisible();
        const article = page.locator('.sl-markdown-content');
        await expect(article).toBeVisible();
        expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), route).toBeLessThanOrEqual(1);
        const geometry = await article.evaluate(el => ({
          cells: [...el.querySelectorAll('td,th')].map(e => getComputedStyle(e).textAlign),
          equations: [...el.querySelectorAll('.katex-display,.editorial-equation')].map(e => getComputedStyle(e).textAlign),
        }));
        tables += geometry.cells.length;
        equations += geometry.equations.length;
        expect(geometry.cells.filter(v => v !== 'left'), route + ' table alignment').toEqual([]);
        expect(geometry.equations.filter(v => v !== 'center'), route + ' equation alignment').toEqual([]);
      }
      expect(tables).toBeGreaterThan(0);
      expect(equations).toBeGreaterThan(0);
    });
  }
}
