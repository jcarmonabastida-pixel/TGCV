import { expect, test } from '@playwright/test';
import catalog from '../../src/components/playground/catalog.json' with { type: 'json' };
for (const path of ['/', '/en/'])
  test('Playground ' + path, async ({ page }) => {
    await page.goto(path);
    const pg = page.locator('.pg');
    const control = (id: string) => pg.locator('#pg-' + id);
    for (let j = 0; j < 2; j++) {
      await control('apply').press('Enter');
      await expect(pg).toContainText('+1');
      await control('apply').press('Space');
      await expect(pg.locator('.axis')).toHaveCount(0);
    }
    await control('m1').click();
    await pg.locator('summary').click();
    for (const [j, row] of catalog.rows.entries()) {
      await control(j < 9 ? 'profile' : 'contrast').selectOption(String(j % 9));
      for (const x of [row.estimate, row.lower, row.upper])
        await expect(pg.locator('table')).toContainText(
          x
            .toFixed(6)
            .replace('-', '−')
            .replace('.', path === '/' ? ',' : '.'),
        );
    }
    await control('compare').click();
    await expect(pg.locator('.mini')).toHaveCount(3);
    await page.locator('header a[hreflang]').first().click();
    await expect(pg.locator('.mini')).toHaveCount(3);
    await expect(control('profile')).toHaveValue('8');
    await control('m2').click();
    for (let k = 0; k < 3; k++)
      for (let b = 0; b < 6; b++) {
        await control('k').selectOption(String(k));
        await control('bar').selectOption(String(b));
        await expect(pg.locator('.axis,table')).toHaveCount(0);
        expect(await pg.ariaSnapshot()).not.toMatch(/[.,]\d{6}/);
      }
    await control('restore').click();
    await expect(control('profile')).toBeFocused();
    await expect(control('profile')).toHaveValue('8');
  });
test('static fallback', async ({ browser, baseURL }) => {
  const p = await browser.newPage({ javaScriptEnabled: false, baseURL });
  await p.goto('/');
  await expect(p.locator('.pg p')).toBeVisible();
  await expect(p.locator('.pg button')).toHaveCount(0);
  await p.close();
});
