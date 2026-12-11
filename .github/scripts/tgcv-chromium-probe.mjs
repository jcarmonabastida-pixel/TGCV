import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { basename, dirname } from 'node:path';
import { env, getuid } from 'node:process';

const require = createRequire(new URL('../../web/package.json', import.meta.url));
const { chromium } = require('playwright');
const executablePath = env.TGCV_CHROMIUM_EXECUTABLE;
assert.ok(executablePath);
assert.notEqual(getuid(), 0);

async function status(pid) {
  assert.ok(Number.isSafeInteger(pid) && pid > 0);
  const fields = Object.fromEntries(
    (await readFile(`/proc/${pid}/status`, 'utf8'))
      .split('\n')
      .map((line) => line.split(/:\s*/, 2)),
  );
  for (const key of ['Uid', 'NSpid', 'NoNewPrivs', 'Seccomp', 'Seccomp_filters']) {
    assert.match(fields[key], /^\d+(?:\s+\d+)*$/, `Invalid /proc status field ${key}`);
  }
  return fields;
}

const browser = await chromium.launch({ executablePath, chromiumSandbox: true, timeout: 30_000 });
try {
  assert.equal(browser.version(), '159.0.8154.6');
  const page = await browser.newPage();
  await page.goto('data:text/html,<title>TGCV sandbox probe</title><main>Chromium ready</main>', {
    timeout: 15_000,
  });
  assert.equal(await page.title(), 'TGCV sandbox probe');
  assert.equal(await page.locator('main').textContent({ timeout: 5_000 }), 'Chromium ready');
  console.log('Navigation and DOM PASS');

  const cdp = await browser.newBrowserCDPSession();
  const { processInfo } = await cdp.send('SystemInfo.getProcessInfo');
  const browserPid = processInfo.find(({ type }) => type === 'browser')?.id;
  const renderers = processInfo.filter(({ type }) => type === 'renderer');
  assert.ok(renderers.length, 'CDP reported no renderer');
  const browserStatus = await status(browserPid);
  const label = (await readFile(`/proc/${browserPid}/attr/current`, 'utf8')).trim();
  const expectedProfile = basename(dirname(dirname(executablePath)));
  console.log(`Browser PID=${browserPid} AppArmor=${label} UID=${browserStatus.Uid}`);
  assert.equal(label.split(/\s/)[0], expectedProfile);
  assert.equal(Number(browserStatus.Uid.split(/\s/)[0]), getuid());
  assert.equal(browserStatus.NoNewPrivs, '1');

  for (const { id } of renderers) {
    const renderer = await status(id);
    console.log(JSON.stringify({
      rendererPid: id,
      browserNSpid: browserStatus.NSpid,
      rendererNSpid: renderer.NSpid,
      rendererSeccomp: renderer.Seccomp,
      browserFilters: browserStatus.Seccomp_filters,
      rendererFilters: renderer.Seccomp_filters,
      rendererNoNewPrivs: renderer.NoNewPrivs,
    }));
    assert.equal(renderer.NoNewPrivs, '1');
    assert.equal(renderer.Seccomp, '2');
    assert.ok(Number(renderer.Seccomp_filters) > Number(browserStatus.Seccomp_filters));
    assert.ok(renderer.NSpid.split(/\s+/).length > browserStatus.NSpid.split(/\s+/).length);
  }
  console.log('Effective sandbox PASS (AppArmor attachment, nested renderer PID namespace, additional Seccomp filters)');
} finally {
  await browser.close();
}
