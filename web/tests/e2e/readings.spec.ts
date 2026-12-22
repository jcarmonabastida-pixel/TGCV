import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';
import { readingMinutes, readings, readingRoutes, readingsRoutes } from '../../src/lib/readings-content';
import { learnRoutes } from '../../src/lib/site-navigation';

for (const lang of ['es', 'en'] as const) {
  const other = lang === 'es' ? 'en' : 'es';
  test('Lecturas · índice, artículos, paridad y accesibilidad ' + lang, async ({ page }) => {
    await page.emulateMedia({ colorScheme: 'light', reducedMotion: 'reduce' });
    await page.goto(learnRoutes[lang]);
    const main = page.locator('main');
    await expect(main.locator('.foundation-title-link')).toHaveCount(4);
    await expect(main.locator('.reading-title-link')).toHaveCount(3);
    await expect(main.locator('[data-reading-meta]')).toHaveCount(3);
    const cta = main.getByRole('link', { name: lang === 'es' ? 'Explora las lecturas →' : 'Explore readings →', exact: true });
    await expect(cta).toHaveAttribute('href', readingsRoutes[lang]);
    await cta.focus();
    await expect(cta).toBeFocused();
    await cta.press('Enter');
    await expect(page).toHaveURL(readingsRoutes[lang]);
    await expect(main.getByRole('heading', { level: 1, name: lang === 'es' ? 'Lecturas' : 'Readings', exact: true })).toBeVisible();
    await expect(main.locator('[data-readings-list] article')).toHaveCount(3);
    await expect(main.locator('[data-readings-list] time[datetime="2026-12-22"]')).toHaveCount(3);
    async function accessible() {
      await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
      const report = await new AxeBuilder({ page }).include('main')
        .withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
      expect(report.violations).toEqual([]);
    }
    await accessible();
    for (const item of readings) {
      const pair = readingRoutes(item);
      const link = main.getByRole('link', { name: item[lang].title, exact: true });
      await expect(link).toHaveAttribute('href', pair[lang]);
      await link.press('Enter');
      await expect(page).toHaveURL(pair[lang]);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      await expect(main.getByRole('heading', { level: 1, name: item[lang].title, exact: true })).toBeVisible();
      await expect(main.locator('.reading section')).toHaveCount(3);
      const metadata = main.locator('.article-heading [data-reading-meta]');
      await expect(metadata.getByText(item[lang].category, { exact: true })).toBeVisible();
      await expect(metadata.locator('time')).toHaveAttribute('datetime', item[lang].editionDate);
      await expect(metadata).toContainText(readingMinutes(item[lang]) + (lang === 'es' ? ' min de lectura' : ' min read'));
      await expect(page.locator('head link[rel="alternate"][hreflang="' + other + '"]')).toHaveAttribute('href', pair[other]);
      await accessible();
      for (const [label, href] of item[lang].links) {
        await expect(main.getByRole('link', { name: label, exact: true })).toHaveAttribute('href', href);
        expect((await page.request.get(href)).ok()).toBe(true);
      }
      await page.locator('header a[hreflang="' + other + '"]').first().click();
      await expect(page).toHaveURL(pair[other]);
      await expect(main.getByRole('heading', { level: 1, name: item[other].title, exact: true })).toBeVisible();
      await page.goto(readingsRoutes[lang]);
    }
  });
}
