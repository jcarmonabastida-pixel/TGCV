import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
for (const [lang, path] of [['es','/experimenta/','/en/experiment/'],['en','/en/experiment/','/experimenta/']]) {
  test('Experimenta ' + lang, async ({ page }) => {
    expect((await page.goto(path))?.status()).toBe(200);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    const report = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
    expect(report.violations).toEqual([]);
  });
}
