import type { Locator } from '@playwright/test';

export async function reveal(control: Locator, keyboard = false) {
  for (const details of await control.first().locator('xpath=ancestor::details').all()) {
    const summary = details.locator(':scope > summary');
    if ((await details.getAttribute('open')) === null && (await summary.isVisible())) {
      if (keyboard) await summary.press('Enter');
      else await summary.click();
    }
  }
  return control;
}

export function tool(workspace: Locator, index: number) {
  return workspace.locator(`[data-region=instruments] nav button[data-index="${index}"]`);
}
