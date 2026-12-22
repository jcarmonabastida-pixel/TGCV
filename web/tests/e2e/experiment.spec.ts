import { test, expect } from '@playwright/test';
for (const [lang, path, other] of [
  ['es', '/experimenta/', '/en/experiment/'],
  ['en', '/en/experiment/', '/experimenta/'],
]) {
  test('Experimenta ' + lang, async ({ page }) => {
    expect((await page.goto(path))?.status()).toBe(200);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('#primary-navigation a[aria-current="page"]')).toHaveAttribute(
      'href',
      path,
    );
    await expect(page.locator('header a[href="' + other + '"]')).toHaveCount(1);
    await expect(page.locator('main h1')).toHaveCount(1);
    // DEC-WEB-EXPERIMENTA-001: a single integrated demonstrator, no duplicated Playground or MOI.
    await expect(
      page.locator('main .pg, main [data-moi-map], main [data-moi-constellation]'),
    ).toHaveCount(0);
    await expect(page.locator('#demonstrator')).toHaveText(
      lang === 'es' ? 'Demostrador Integrado TGCV' : 'TGCV Integrated Demonstrator',
    );
    await page.keyboard.press('Tab');
    const skip = page.getByRole('link', {
      name: lang === 'es' ? 'Saltar al contenido' : 'Skip to content',
    });
    await expect(skip).toBeFocused();
    await skip.press('Enter');
    await expect(page.locator('main')).toBeFocused();
    // The Gate 2 entry integrates the demonstrator directly. The original
    // illustration remains available and keeps the accepted intrinsic size.
    const illustration = await page.evaluate(async () => {
      const image = new Image();
      image.src = '/images/hero-experimenta.webp';
      await image.decode();
      return { width: image.naturalWidth, height: image.naturalHeight };
    });
    expect(illustration).toEqual({ width: 1774, height: 887 });
    const demo = page.locator('[data-pt4-demo]');
    await expect(demo).toHaveCount(1);
    await expect(demo.locator('.pt4-entrance article')).toHaveCount(3);
    await expect(page.locator('.guide-cta[href], .review-note')).toHaveCount(0);
    await demo.locator('[data-case=diamond]').click();
    await expect(demo.locator('[data-action=guideHelp]')).toBeVisible();
    await demo.locator('[data-action=guideHelp]').click();
    await expect(demo.locator('[data-diamond-guide] > details > summary')).toBeFocused();
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(
      true,
    );
    await page.locator('header a[hreflang]').click();
    await expect(page).toHaveURL(other);
    await expect(page.locator('html')).toHaveAttribute('lang', lang === 'es' ? 'en' : 'es');
  });
}
