'use strict';

const { readFileSync } = require('node:fs');
const { createRequire } = require('node:module');
const { resolve } = require('node:path');
const requireFromTree = createRequire(resolve('package.json'));
function filterCount(status) {
  const match = /^Seccomp_filters:[ 	]+([0-9]+)$/m.exec(status);
  if (!match) throw new Error('Seccomp filter count unavailable');
  return Number(match[1]);
}

function rendererHasSandbox(status, inheritedFilters) {
  return /^Seccomp:[ 	]+2$/m.test(status)
    && /^NoNewPrivs:[ 	]+1$/m.test(status)
    && filterCount(status) > inheritedFilters;
}

async function main() {
  const { chromium } = requireFromTree('playwright');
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
    const browserProcess = processInfo.find(process => process.type === 'browser');
    if (!browserProcess) throw new Error('Chromium browser PID unavailable');
    const inheritedFilters = filterCount(readFileSync(`/proc/${browserProcess.id}/status`, 'utf8'));
    const renderers = processInfo.filter(process => process.type === 'renderer');
    if (renderers.length === 0) throw new Error('Chromium renderer unavailable');
    for (const { id } of renderers) {
      const status = readFileSync(`/proc/${id}/status`, 'utf8');
      if (!rendererHasSandbox(status, inheritedFilters)) {
        throw new Error('Chromium renderer lacks seccomp or no-new-privileges');
      }
    }
  } finally {
    await browser.close();
  }
}

if (require.main === module) {
  main().catch(() => {
    process.exitCode = 1;
  });
}

module.exports = { rendererHasSandbox };
