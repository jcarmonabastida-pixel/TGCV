import { test, expect } from '@playwright/test';
const cases = ['egypt','urban-mexico','india-solar','morocco','electricity-transitions','street-paving'];
for (const lang of ['', 'en/']) for (const study of cases) for (const theme of ['light','dark']) {
  test(lang + study + ' ' + theme, async ({page}) => {
    await page.emulateMedia({colorScheme: theme as 'light'|'dark'});
    const response = await page.goto('/' + lang + 'library/research/evidence/' + study + '/');
    expect(response?.ok()).toBeTruthy();
    await page.evaluate(t => document.documentElement.setAttribute('data-theme', t), theme);
    const figures = page.locator('.scientific-figure');
    await expect(figures).toHaveCount(3);
    for (const figure of await figures.all()) {
      const image = figure.locator('.' + theme + '-figure');
      await image.scrollIntoViewIfNeeded();
      await expect(image).toBeVisible();
      await expect.poll(() => image.evaluate((el: HTMLImageElement) => el.complete && el.naturalWidth > 0)).toBe(true);
      await expect(figure.locator('.' + (theme === 'light' ? 'dark' : 'light') + '-figure')).toBeHidden();
      expect(await image.getAttribute('alt')).toBeTruthy();
    }
    if (study === 'urban-mexico') await expect(page.locator('math')).toBeVisible();
    await page.screenshot({path: test.info().outputPath('page.png'), fullPage:true});
  });
}
