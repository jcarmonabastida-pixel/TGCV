import { env } from 'node:process';
import { defineConfig } from '@playwright/test';

const browsers = ['chromium', 'firefox', 'webkit'] as const;

const viewports = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'mobile', width: 390, height: 844 },
];

export default defineConfig({
  testDir: './tests',
  testMatch: ['e2e/**/*.spec.ts', 'a11y/**/*.spec.ts', ...(env.TGCV_BOOK_PREVIEW === '1' ? ['book/**/*.spec.ts'] : [])],
  fullyParallel: false,
  workers: 1,
  retries: 0,
  timeout: 30_000,
  forbidOnly: true,

  reporter: [['list'], ['html', { open: 'never' }]],

  outputDir: 'test-results',

  use: {
    baseURL: 'http://127.0.0.1:4322',
    headless: true,
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },

  projects: browsers.flatMap((browserName) =>
    viewports.map(({ name, width, height }) => ({
      name: `${browserName}-${name}`,
      use: {
        browserName,
        viewport: { width, height },
        launchOptions:
          browserName === 'chromium'
            ? { chromiumSandbox: true, executablePath: env.TGCV_CHROMIUM_EXECUTABLE }
            : {},
      },
    })),
  ),

  webServer: {
    command:
      'npm run build && exec ./node_modules/.bin/astro preview --ignore-lock --host 127.0.0.1 --port 4322',
    env: { TGCV_PLAYWRIGHT_PREVIEW: '1' },
    url: 'http://127.0.0.1:4322',
    reuseExistingServer: false,
    gracefulShutdown: { signal: 'SIGTERM', timeout: 5_000 },
    timeout: 120_000,
  },
});
