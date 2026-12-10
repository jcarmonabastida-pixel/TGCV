import process from 'node:process';
import { chromium, firefox, webkit } from '@playwright/test';

const fixture = process.argv[2];
if (!['broken-a', 'fixed'].includes(fixture) || !process.env.TGCV_CHROMIUM_EXECUTABLE) {
  throw new Error('browser-input');
}
const results = [];
for (const engine of [chromium, firefox, webkit]) {
  const name = engine.name();
  const options =
    name === 'chromium'
      ? { chromiumSandbox: true, executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE }
      : {};
  const browser = await engine.launch({ ...options, timeout: 15_000 });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await page.setContent('<main id="fixture"></main>', { timeout: 5000 });
    const target = page.locator('#fixture');
    await target.evaluate((element, value) => {
      element.textContent = value;
    }, fixture);
    const observed = await target.textContent({ timeout: 5000 });
    results.push({
      engine: name,
      version: browser.version(),
      viewport: page.viewportSize(),
      observed,
      result: observed === 'fixed' ? 'PASS' : 'FAIL',
    });
  } finally {
    await browser.close();
  }
}
process.stdout.write(JSON.stringify(results));
