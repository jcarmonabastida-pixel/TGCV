import { expect, test } from '@playwright/test';
import { exploreRoutes, homeRoutes } from '../../src/lib/site-navigation';
import { exploreContent } from '../../src/lib/explore-content';
for (const lang of ['es', 'en'] as const) {
  test('PT1.2 ' + lang, async ({ page }) => {
    const other = lang === 'es' ? 'en' : 'es';
    const t = exploreContent[lang];
    await page.goto(homeRoutes[lang]);
    await page.locator('.hero__button--primary').press('Enter');
    await expect(page).toHaveURL(exploreRoutes[lang]);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('main h1, main h2')).toHaveText([
      t.title,
      t.system,
      t.migration,
      t.value,
      t.options,
      t.integration,
      t.closing,
    ]);
    await expect(page.locator('.intro img')).toHaveAttribute('src', '/images/hero-explora.webp');
    await expect(page.locator('.intro img')).toHaveJSProperty('naturalWidth', 1672);
    await expect(page.locator('main svg[role=img]')).toHaveCount(5);
    await expect(page.locator('.panel strong')).toHaveText(t.environments.map((row) => row[3]));
    await expect(page.getByRole('link', { name: t.demo })).toBeDisabled();
    await expect(page.locator('.levels h3')).toHaveText(t.assessment.map((row) => row[0]));
    await page.getByRole('link', { name: t.cta }).press('Enter');
    await expect(page.locator('main section').nth(1)).toBeFocused();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(
      true,
    );
    await page.locator('.header__languages a').click();
    await expect(page).toHaveURL(exploreRoutes[other]);
    await page.locator('.header__identity').click();
    await expect(page).toHaveURL(homeRoutes[other]);
  });
}
