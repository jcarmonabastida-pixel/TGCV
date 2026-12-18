import { expect, test } from '@playwright/test';
import { exploreRoutes, homeRoutes, experimentRoutes } from '../../src/lib/site-navigation';
import { exploreContent } from '../../src/lib/explore-content';
for (const lang of ['es', 'en'] as const) {
  test('PT1.2 ' + lang, async ({ page }) => {
    const other = lang === 'es' ? 'en' : 'es';
    const t = exploreContent[lang];
    expect(t.integration).toBe(
      lang === 'es'
        ? 'Una perspectiva integrada permite orientar la transformación'
        : 'An integrated perspective enables us to guide transformation',
    );
    await page.goto(homeRoutes[lang]);
    await page.locator('.hero__button--primary').press('Enter');
    await expect(page).toHaveURL(exploreRoutes[lang]);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('main h1, main h2')).toHaveText([
      t.title,
      t.system,
      t.migration,
      t.options,
      t.value,
      t.integration,
      t.closing,
    ]);
    await expect(page.locator('.intro img')).toHaveAttribute('src', '/images/explora-v29.webp');
    await expect(page.locator('.intro img')).toHaveJSProperty('naturalWidth', 1672);
    await expect(page.locator('main svg[role=img]')).toHaveCount(2);
    await expect(page.locator('.panel strong')).toHaveText(t.environments.map((row) => row[3]));
    const playground = page.getByRole('link', { name: t.demo, exact: true });
    await expect(playground).toHaveAttribute('href', homeRoutes[lang] + '#playground');
    await expect(playground).toBeEnabled();
    const experiment = page.locator('main .closing').getByRole('link', { name: t.experiment, exact: true });
    await expect(experiment).toHaveAttribute('href', experimentRoutes[lang]);
    await expect(experiment).toBeEnabled();
    await expect(page.locator('.levels h3')).toHaveText(t.assessment.map((row) => row[0]));
    await expect(page.locator('.intro a')).toHaveCount(0);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(
      true,
    );
    await page.locator('.header__languages a').click();
    await expect(page).toHaveURL(exploreRoutes[other]);
    const brand = page.getByRole('banner').locator('.header__identity');
    const footerBrand = page.getByRole('contentinfo').locator('.header__identity');
    await expect(footerBrand).toHaveAttribute('href', homeRoutes[other]);
    await expect(footerBrand).toHaveText(await brand.innerText(), { useInnerText: true });
    await brand.click();
    await expect(page).toHaveURL(homeRoutes[other]);
    // Both destinations are live and localized, without conflating the Playground and the demonstrator.
    await page.goto(exploreRoutes[lang]);
    await playground.press('Enter');
    await expect(page).toHaveURL(homeRoutes[lang] + '#playground');
    await expect(page.locator('#playground .pg')).toBeVisible();
    await page.goto(exploreRoutes[lang]);
    await experiment.press('Enter');
    await expect(page).toHaveURL(experimentRoutes[lang]);
    await expect(page.locator('#demonstrator')).toBeVisible();
  });
}
