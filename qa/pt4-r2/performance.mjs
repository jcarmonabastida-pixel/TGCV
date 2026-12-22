import { chromium, firefox } from "../../web/node_modules/playwright/index.mjs";

const [baseline, candidate] = process.argv.slice(2);
if (!baseline || !candidate)
  throw new Error("Provide baseline and candidate preview origins");
const browser =
  process.env.R2_BROWSER === "chromium"
    ? await chromium.launch({
        chromiumSandbox: true,
        executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE,
      })
    : await firefox.launch();
const routes = ["/", "/en/", "/experimenta/", "/en/experiment/"];
const exercises = [];
try {
  for (const [name, origin] of [
    ["baseline", baseline],
    ["candidate", candidate],
  ]) {
    for (const route of routes) {
      const session = await browser.newContext({
        viewport: { width: 1440, height: 900 },
      });
      try {
        const page = await session.newPage();
        const response = await page.goto(new URL(route, origin).href, {
          waitUntil: "load",
        });
        if (!response?.ok())
          throw new Error("Unexpected HTTP status for " + route);
        const load = await page.evaluate(() => {
          const [nav] = performance.getEntriesByType("navigation");
          const resources = performance.getEntriesByType("resource");
          return {
            responseEnd: nav.responseEnd,
            loadEventEnd: nav.loadEventEnd,
            transferred:
              nav.transferSize +
              resources.reduce((sum, item) => sum + item.transferSize, 0),
            deferredBeforeOpen: !resources.some((item) =>
              /\/browser\.[\w-]+\.js/.test(item.name),
            ),
          };
        });
        if (!load.deferredBeforeOpen)
          throw new Error("Workspace loaded before selection");
        let timings = null;
        if (route.includes("experiment")) {
          const start = performance.now();
          await page.locator("[data-case=diamond]").click();
          await page
            .locator("[data-workspace]")
            .getByRole("heading", { name: "Diamond", exact: true })
            .waitFor();
          const openingMs = performance.now() - start;
          const command = page.locator("button[data-action=explore]");
          const direct = await command.isVisible();
          if (!direct)
            await page.locator("select[name=scenario]").selectOption("baseline");
          const startExplore = performance.now();
          if (direct) {
            await command.click();
            await page
              .locator("[data-workspace]")
              .getByText("A, B, C, D", { exact: false })
              .first()
              .waitFor({ timeout: 10000 });
          } else {
            await page.locator("[data-region=instruments] nav [data-index='2']").click();
            await page.locator("[data-diamond-metric=reach]").filter({ hasText: /^4$/ })
              .waitFor({ timeout: 10000 });
            await page.locator("[data-diamond-metric=candidates]").filter({ hasText: /^2$/ })
              .waitFor({ timeout: 10000 });
          }
          timings = {
            openingMs,
            explorationMs: performance.now() - startExplore,
          };
        }
        exercises.push({ name, route, load, timings });
      } finally {
        await session.close();
      }
    }
  }
  console.log(
    JSON.stringify({ engine: browser.version(), runs: exercises }, null, 2),
  );
} finally {
  await browser.close();
}
