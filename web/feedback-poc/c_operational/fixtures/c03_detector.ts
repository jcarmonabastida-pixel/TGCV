import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

test('C03 — axe detects an unnamed navigation toggle', async ({ page }) => {
  const response = await page.goto('/');
  expect(response?.status()).toBe(200);
  const target = 'button[aria-controls="primary-navigation"]';
  await expect(page.locator(target)).toBeVisible();
  const outcome = await new AxeBuilder({ page }).withRules(['button-name']).analyze();
  const matchingViolations = outcome.violations.filter(({ nodes }) =>
    nodes.some(({ html }) => html.includes('aria-controls="primary-navigation"')),
  );
  const expected = process.env.PT0_C03_MUTANT === '1' ? ['button-name'] : [];
  expect(matchingViolations.map(({ id }) => id)).toEqual(expected);
  await test.info().attach('c03-axe.json', {
    body: JSON.stringify({
      expected,
      rule: 'button-name',
      matches: matchingViolations.map(({ id }) => id),
      passes: outcome.passes.map(({ id }) => id),
    }),
    contentType: 'application/json',
  });
  if (expected.length === 0) expect(outcome.passes.map(({ id }) => id)).toContain('button-name');
  console.log(
    `PT0 C03 ${expected.length ? 'mutant button-name detected' : 'baseline button-name PASS'}`,
  );
});
