import { test, expect } from '@playwright/test';
for (const [lang, path, other] of [['es','/experimenta/','/en/experiment/'],['en','/en/experiment/','/experimenta/']]) {
  test('Experimenta ' + lang, async ({ page }) => {
    expect((await page.goto(path))?.status()).toBe(200);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('#primary-navigation a[aria-current="page"]')).toHaveAttribute('href', path);
    await expect(page.locator('header a[href="' + other + '"]')).toHaveCount(1);
    await expect(page.locator('main h1')).toHaveCount(1);
    await expect(page.locator('.hero-image')).toHaveJSProperty('naturalWidth', 1774);
    await expect(page.locator('#demo-mount article')).toHaveCount(3);
    await expect(page.locator('.guide-cta')).toBeVisible();
    await expect(page.locator('.guide-cta[href], .review-note')).toHaveCount(0);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  });
}
