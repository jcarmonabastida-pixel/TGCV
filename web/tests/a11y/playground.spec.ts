import AxeBuilder from '@axe-core/playwright';
import { test, expect } from '@playwright/test';
for (const path of ['/', '/en/'])
  test('Playground axe ' + path, async ({ page }) => {
    await page.goto(path);
    await page.locator('#pg-p0').click();
    await page.locator('.pg [data-pg-process] > summary').click();
    await page.locator('.pg [data-pg-method] > summary').click();
    for (const mode of ['compare', 'm2']) {
      await page.locator('#pg-' + mode).click();
      const result = await new AxeBuilder({ page })
        .include('.pg')
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
        .analyze();
      expect(result.violations).toEqual([]);
    }
  });
