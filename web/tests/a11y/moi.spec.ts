import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const tags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa'];
for (const lang of ['es', 'en'] as const) {
  for (const theme of ['light', 'dark'] as const) {
    test('MOI accessibility in both surfaces: ' + lang + ' ' + theme, async ({ page }, info) => {
      test.setTimeout(60_000);
      const prefix = lang === 'en' ? '/en' : '';
      await page.emulateMedia({ colorScheme: theme, reducedMotion: 'reduce' });
      await page.addInitScript((value) => localStorage.setItem('starlight-theme', value), theme);
      const audit = async (target: string, label: string) => {
        const result = await new AxeBuilder({ page }).include(target).withTags(tags).analyze();
        await info.attach(label + '.json', { body: JSON.stringify(result), contentType: 'application/json' });
        expect.soft(result.violations, label + ': axe violations').toEqual([]);
        expect.soft(result.incomplete.filter((rule) => rule.id === 'aria-prohibited-attr'), label + ': ARIA incomplete').toEqual([]);
      };
      await page.goto(prefix + '/');
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      const home = page.locator('[data-moi-constellation]');
      await expect(home.locator('.moi-response')).toHaveAttribute('aria-live', 'polite');
      await expect(home.locator('.moi-response')).toHaveAttribute('aria-atomic', 'true');
      await audit('[data-moi-constellation]', 'home-initial');
      const need = home.locator('[data-need=N5]');
      await expect(need).toHaveAccessibleName(/\S/);
      await need.press('Enter');
      await expect(need).toHaveAttribute('aria-pressed', 'true');
      await expect(home.locator('[data-moi-area]')).toHaveAccessibleName(/\S/);
      await home.locator('[data-moi-area]').selectOption('A1');
      await home.locator('[data-moi-preview] > summary').press('Enter');
      await home.locator('.moi-compact-detail summary').first().press('Enter');
      await audit('[data-moi-constellation]', 'home-selected-details');

      await home.locator('[data-moi-link]').press('Enter');
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      const map = page.locator('[data-moi-map]');
      await expect(map.locator('[data-need=N5]')).toHaveAttribute('aria-pressed', 'true');
      await expect(map.locator('[data-area=A1]')).toHaveAttribute('aria-pressed', 'true');
      await expect(map.getByRole('status')).toBeVisible();
      await audit('[data-moi-map]', 'starlight-context');
      await map.locator('[data-results] h4 a').first().press('Enter');
      await expect(map.locator('[data-results] article')).toHaveCount(1);
      await expect(map.locator('[data-results] article > details').last()).toHaveAttribute('open', '');
      await audit('[data-moi-map]', 'starlight-direct');
      await map.locator('[data-return]').press('Enter');
      await expect(map.locator('[data-reset]')).toBeFocused();
    });
  }
}
