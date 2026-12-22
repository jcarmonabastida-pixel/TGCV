import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const locales = [
  { lang: 'es', demo: '/experimenta/', guide: '/library/guides/demonstrator/', title: 'Guía de uso del Demostrador TGCV', link: 'Guía de uso del Demostrador', back: 'Vuelve al demostrador', destinations: [{ path: '/library/foundations/', name: 'Profundiza en los fundamentos' }, { path: '/explora/', name: 'Explora TGCV' }] },
  { lang: 'en', demo: '/en/experiment/', guide: '/en/library/guides/demonstrator/', title: 'TGCV Demonstrator user guide', link: 'Demonstrator user guide', back: 'Return to the demonstrator', destinations: [{ path: '/en/library/foundations/', name: 'Explore the foundations' }, { path: '/en/explore/', name: 'Explore TGCV' }] },
] as const;

for (const locale of locales) {
  test('GUIDE · entry, guide, illustrations, accessibility and return · ' + locale.lang, async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce', colorScheme: 'light' });
    await page.goto(locale.demo);
    const link = page.getByRole('link', { name: locale.link, exact: true });
    await expect(link).toHaveAttribute('href', locale.guide);
    await link.focus();
    await expect(link).toBeFocused();
    await link.press('Enter');
    await expect(page).toHaveURL(new RegExp(locale.guide + '$'));
    await expect(page.locator('html')).toHaveAttribute('lang', new RegExp('^' + locale.lang + '(-|$)'));
    const main = page.locator('main');
    await expect(main.getByRole('heading', { name: locale.title, level: 1 })).toBeVisible();
    await expect(page.locator('a[href="' + locale.guide + '"]').first()).toHaveAttribute('href', locale.guide);
    const images = main.locator('img[src*="/assets/guide-demonstrator/"]');
    await expect(images).toHaveCount(7);
    for (const name of ['entrada','diamond','explore','trace','clinic-matrix','clinic-indicators','own']) {
      const image = main.locator('img[src$="/' + locale.lang + '-' + name + '.png"]');
      await expect(image).toHaveCount(1);
      await image.scrollIntoViewIfNeeded();
      await expect(image).toHaveAttribute('alt', /\S/);
      await expect.poll(() => image.evaluate((img: HTMLImageElement) => img.complete && img.naturalWidth > 0)).toBe(true);
    }
    await expect.poll(() => page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBe(true);
    for (const { path, name } of locale.destinations) {
      const editorialLink = main.getByRole('link', { name, exact: true });
      await expect(editorialLink).toBeVisible();
      await expect(editorialLink).toHaveAttribute('href', path);
      expect((await page.request.get(path)).ok()).toBe(true);
    }
    const tables = main.locator('table[tabindex="0"][aria-label]');
    await expect(tables).toHaveCount(5);
    for (const table of await tables.all()) {
      await table.focus();
      await expect(table).toBeFocused();
    }
    const report = await new AxeBuilder({ page }).include('main')
      .withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
    await test.info().attach('guide-axe', { body: JSON.stringify(report, null, 2), contentType: 'application/json' });
    expect(report.violations).toEqual([]);
    const back = main.getByRole('link', { name: locale.back, exact: true });
    await back.focus();
    await back.press('Enter');
    await expect(page).toHaveURL(new RegExp(locale.demo + '$'));
    await expect(page.locator('[data-case="diamond"]')).toBeVisible();
  });
}
