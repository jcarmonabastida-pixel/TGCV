# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: a11y/pt4-demonstrator.spec.ts >> Q28 · keyboard, live feedback and axe in en
- Location: tests/a11y/pt4-demonstrator.spec.ts:8:3

# Error details

```
Error: page.evaluate: Page crashed
```

# Test source

```ts
  1  | import AxeBuilder from '@axe-core/playwright';
  2  | import { test, expect } from '@playwright/test';
  3  | 
  4  | for (const [path, lang, label] of [
  5  |   ['/experimenta/', 'es', 'Abrir Diamond'],
  6  |   ['/en/experiment/', 'en', 'Open Diamond'],
  7  | ] as const) {
  8  |   test('Q28 · keyboard, live feedback and axe in ' + lang, async ({ page }, info) => {
  9  |     await page.emulateMedia({ reducedMotion: 'reduce' });
  10 |     await page.goto(path);
  11 |     const open = page.getByRole('button', { name: label });
  12 |     await open.focus();
  13 |     await open.press('Enter');
  14 |     const workspace = page.locator('[data-workspace]');
  15 |     await expect(workspace).toBeFocused();
  16 |     const firstPhase = workspace.getByRole('button', { name: 'ALIGN', exact: true });
  17 |     await firstPhase.focus();
  18 |     await firstPhase.press('Space');
  19 |     await expect(firstPhase).toBeFocused();
  20 |     await expect(firstPhase).toHaveAttribute('aria-pressed', 'true');
  21 |     const button = workspace.locator('button[data-action="explore"]');
  22 |     await button.focus();
  23 |     await button.press('Enter');
  24 |     await expect(page.locator('[data-demo-status]')).not.toBeEmpty();
  25 |     const tools = workspace.locator('details[data-region=instruments]');
  26 |     const summary = tools.locator(':scope > summary');
  27 |     await summary.focus();
  28 |     if ((await tools.getAttribute('open')) === null) await summary.press('Enter');
  29 |     await expect(summary).toBeFocused();
  30 |     const composition = info.project.name.endsWith('tablet')
  31 |       ? 1
  32 |       : info.project.name.endsWith('mobile')
  33 |         ? 5
  34 |         : 2;
  35 |     const instrument = tools.locator(`nav button[data-index="${composition}"]`);
  36 |     await instrument.focus();
  37 |     await instrument.press('Enter');
  38 |     await expect(instrument).toBeFocused();
  39 |     await expect(instrument).toHaveAttribute('aria-pressed', 'true');
  40 |     const axe = new AxeBuilder({ page })
  41 |       .include('[data-pt4-demo]')
  42 |       .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']);
  43 |     if (info.project.name.startsWith('firefox-')) {
  44 |       // Firefox has repeatedly crashed in runPartial. This scope has no frame to exclude.
  45 |       await expect(page.locator('[data-pt4-demo] iframe')).toHaveCount(0);
  46 |       axe.setLegacyMode();
  47 |     }
> 48 |     const report = await axe.analyze();
     |                    ^ Error: page.evaluate: Page crashed
  49 |     await info.attach('q28-axe', {
  50 |       body: JSON.stringify(report, null, 2),
  51 |       contentType: 'application/json',
  52 |     });
  53 |     expect(report.violations).toEqual([]);
  54 |     expect(
  55 |       report.incomplete
  56 |         .flatMap((rule) => rule.nodes)
  57 |         .filter((node) => node.target.some((target) => String(target).includes('data-workspace'))),
  58 |     ).toEqual([]);
  59 |   });
  60 | }
  61 | 
```