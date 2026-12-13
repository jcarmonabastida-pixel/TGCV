const { engines } = require("./matrix.cjs");
const path = require("node:path");
const web = path.resolve(__dirname, "../web");
const out = path.resolve(__dirname, "../result");
module.exports = {
  testDir: __dirname,
  testMatch: "**/l1.spec.cjs",
  workers: 1,
  retries: 0,
  forbidOnly: true,
  timeout: 60000,
  outputDir: out + "/raw",
  reporter: [
    ["list"],
    ["json", { outputFile: out + "/results.json" }],
    ["html", { outputFolder: out + "/html", open: "never" }],
  ],
  use: {
    baseURL: "http://127.0.0.1:4322",
    trace: "retain-on-failure",
    screenshot: "only-on-failure",
    headless: true,
  },
  projects: engines.map((browserName) => ({
    name: browserName,
    grep: new RegExp(" " + browserName + "-"),
    use: {
      browserName,
      launchOptions:
        browserName === "chromium"
          ? {
              chromiumSandbox: true,
              executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE,
            }
          : {},
    },
  })),
  webServer: {
    cwd: web,
    command:
      "npm run build && exec ./node_modules/.bin/astro preview --ignore-lock --host 127.0.0.1 --port 4322",
    env: { TGCV_PLAYWRIGHT_PREVIEW: "1" },
    url: "http://127.0.0.1:4322",
    reuseExistingServer: false,
    timeout: 120000,
    gracefulShutdown: { signal: "SIGTERM", timeout: 5000 },
  },
};
