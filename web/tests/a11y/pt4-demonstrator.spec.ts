import AxeBuilder from '@axe-core/playwright';
import { test, expect } from '@playwright/test';
import { reveal, tool } from '../pt4-controls';

for (const [path, lang, label] of [
  ['/experimenta/', 'es', 'Abrir Diamond'],
  ['/en/experiment/', 'en', 'Open Diamond'],
] as const) {
  test('Q28 · keyboard, live feedback and axe in ' + lang, async ({ page }, info) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(path);
    const open = page.getByRole('button', { name: label });
    await open.focus();
    await open.press('Enter');
    const workspace = page.locator('[data-workspace]');
    await expect(workspace).toBeFocused();
    const firstPhase = workspace.getByRole('button', { name: 'ALIGN', exact: true });
    await firstPhase.focus();
    await firstPhase.press('Space');
    await expect(firstPhase).toBeFocused();
    await expect(firstPhase).toHaveAttribute('aria-pressed', 'true');
    await tool(workspace, 2).press('Enter');
    const button = workspace.locator('button[data-action="explore"]');
    await reveal(button, true);
    await button.focus();
    await button.press('Enter');
    await expect(page.locator('[data-demo-status]')).not.toBeEmpty();
    const tools = workspace.locator('details[data-region=instruments]');
    const summary = tools
      .locator(':scope > summary:visible, .pt4-v00-rail-more > summary:visible')
      .first();
    if (await summary.count()) {
      await summary.focus();
      if ((await tools.getAttribute('open')) === null) await summary.press('Enter');
      await expect(summary).toBeFocused();
    }
    const composition = info.project.name.endsWith('tablet')
      ? 1
      : info.project.name.endsWith('mobile')
        ? 5
        : 2;
    const instrument = tool(workspace, composition);
    await instrument.focus();
    await instrument.press('Enter');
    await expect(instrument).toBeFocused();
    await expect(instrument).toHaveAttribute('aria-pressed', 'true');
    const axe = new AxeBuilder({ page })
      .include('[data-pt4-demo]')
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']);
    if (info.project.name.startsWith('firefox-')) {
      // Firefox has repeatedly crashed in runPartial. This scope has no frame to exclude.
      await expect(page.locator('[data-pt4-demo] iframe')).toHaveCount(0);
      axe.setLegacyMode();
    }
    const report = await axe.analyze();
    await info.attach('q28-axe', {
      body: JSON.stringify(report, null, 2),
      contentType: 'application/json',
    });
    expect(report.violations).toEqual([]);
    expect(
      report.incomplete
        .flatMap((rule) => rule.nodes)
        .filter((node) => node.target.some((target) => String(target).includes('data-workspace'))),
    ).toEqual([]);
  });
}
