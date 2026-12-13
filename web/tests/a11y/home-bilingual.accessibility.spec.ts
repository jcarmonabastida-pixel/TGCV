import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

for (const lang of ['es', 'en']) {
  test(`Home ${lang} — selector y menú`, async ({ page }, info) => {
    await page.goto(lang === 'es' ? '/' : '/en/');
    const selector = page.getByRole('navigation', { name: lang === 'es' ? 'Idioma' : 'Language' });
    await expect(selector.getByRole('link')).toHaveCount(1);
    await expect(selector.locator('[aria-current=true]')).toHaveText(lang.toUpperCase());
    for (const state of ['initial', 'learn']) {
      if (state === 'learn') {
        const toggle = page.locator('.header__toggle');
        if (await toggle.isVisible()) await toggle.click();
        await page.locator('.header__dropdown summary').click();
        await expect(page.locator('.header__submenu')).toBeVisible();
      }
      const result = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'])
        .analyze();
      await info.attach(`axe-${lang}-${state}.json`, {
        body: JSON.stringify(result),
        contentType: 'application/json',
      });
      expect(result.violations).toEqual([]);
      expect(
        result.incomplete.filter(
          (rule) =>
            rule.id === 'aria-prohibited-attr' ||
            rule.nodes.some(
              (node) =>
                /header__languages/.test(JSON.stringify(node.target)) &&
                ['critical', 'serious'].includes(node.impact ?? ''),
            ),
        ),
      ).toEqual([]);
      expect([...result.passes, ...result.inapplicable].map((rule) => rule.id)).toContain(
        'aria-prohibited-attr',
      );
    }
  });
}
