'use strict';

const { readFileSync } = require('node:fs');
const { createRequire } = require('node:module');
const { resolve } = require('node:path');
const requireFromTree = createRequire(resolve('package.json'));
const { chromium } = requireFromTree('playwright');

async function main() {
  const browser = await chromium.launch({
    executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE,
    chromiumSandbox: true,
  });
  try {
    const page = await browser.newPage();
    await page.goto('data:text/html,<title>PT0</title>');
    const session = await browser.newBrowserCDPSession();
    const { arguments: args } = await session.send('Browser.getBrowserCommandLine');
    if (args.some(arg => /^--(?:no-sandbox|disable-(?:seccomp-filter|namespace|setuid)-sandbox)(?:=|$)/.test(arg))) {
      throw new Error('Chromium sandbox bypass flag');
    }
    const { processInfo } = await session.send('SystemInfo.getProcessInfo');
    const renderers = processInfo.filter(process => process.type === 'renderer');
    if (renderers.length === 0) throw new Error('Chromium renderer unavailable');
    for (const { id } of renderers) {
      const status = readFileSync(`/proc/${id}/status`, 'utf8');
      if (!/^Seccomp:\s+2$/m.test(status) || !/^NoNewPrivs:\s+1$/m.test(status)) {
        throw new Error('Chromium renderer lacks seccomp or no-new-privileges');
      }
    }
  } finally {
    await browser.close();
  }
}

main().catch(() => {
  process.exitCode = 1;
});
