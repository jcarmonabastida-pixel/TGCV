import assert from "node:assert/strict";
import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { chromium } from "../../web/node_modules/playwright/index.mjs";

const [base, candidate, directory, phase] = process.argv.slice(2);
assert(base && candidate && directory && ["A", "AB"].includes(phase));
await mkdir(directory, { recursive: true });

const scenarios = [
  {
    id: "diamond-sistema",
    fixture: "diamond",
    width: 1440,
    lang: "es",
    theme: "light",
    tool: 0,
    representation: "state",
  },
  {
    id: "diamond-comparacion",
    fixture: "diamond",
    width: 1920,
    lang: "en",
    theme: "dark",
    tool: 1,
  },
  {
    id: "diamond-libre",
    fixture: "diamond",
    width: 390,
    lang: "es",
    theme: "dark",
    tool: 2,
    free: true,
  },
  {
    id: "clinic-documental",
    fixture: "clinic",
    width: 768,
    lang: "en",
    theme: "light",
    tool: 5,
    phase: "LEARN",
  },
  {
    id: "clinic-vsm-esencial",
    fixture: "clinic",
    width: 1440,
    lang: "es",
    theme: "light",
    tool: 0,
    phase: "CONNECT",
  },
  {
    id: "clinic-vsm-ampliado",
    fixture: "clinic",
    width: 1440,
    lang: "es",
    theme: "light",
    tool: 0,
    phase: "CONNECT",
    depth: "expanded",
  },
  {
    id: "clinic-vsm-tecnico",
    fixture: "clinic",
    width: 1440,
    lang: "es",
    theme: "light",
    tool: 0,
    phase: "CONNECT",
    depth: "detail",
  },
  {
    id: "clinic-act-a7",
    fixture: "clinic",
    width: 1920,
    lang: "en",
    theme: "dark",
    tool: 4,
    phase: "ACT",
    artifact: "A7",
  },
];

async function open(page, selector) {
  const panel = page.locator(selector);
  if ((await panel.getAttribute("open")) === null)
    await panel.locator(":scope > summary").click();
  return panel;
}
async function inspect(page, config, improved) {
  const workspace = page.locator("[data-workspace]");
  await page.locator(`[data-case="${config.fixture}"]`).click();
  await workspace.locator("h3").waitFor();
  if (config.phase)
    await workspace
      .getByRole("button", { name: config.phase, exact: true })
      .click();
  const picker = await open(page, "details[data-region=instruments]");
  await picker.locator(`nav button[data-index="${config.tool}"]`).click();
  if (config.representation)
    await workspace
      .locator("select[name=representation]")
      .selectOption(config.representation);
  if (config.depth)
    await workspace.locator("select[name=depth]").selectOption(config.depth);
  if (config.tool === 1) {
    await workspace.locator("select[name=scenario]").selectOption("block_ac");
    await workspace.locator("[data-action=diamondToggle]").click();
    await workspace.getByText("C", { exact: true }).first().waitFor();
    assert.equal(await workspace.locator("[data-compare-pair] svg").count(), 2);
  }
  if (config.free) {
    await workspace.locator("[data-action=explore]").click();
    await workspace.getByText("A, B, C, D", { exact: false }).first().waitFor();
    const revision = await workspace
      .locator("[data-region=session] p")
      .textContent();
    await workspace.locator("[name=depth]").selectOption("detail");
    await workspace.locator("[name=mode]").selectOption("free");
    await workspace.locator("[name=depth]").selectOption("essential");
    await workspace.getByText("A, B, C, D", { exact: false }).first().waitFor();
    assert.equal(await workspace.locator("[data-region=value]").count(), 0);
    assert.equal(
      await workspace.locator("[data-region=session] p").textContent(),
      revision,
    );
  }
  if (config.width < 1280 && (await picker.getAttribute("open")) !== null)
    await picker.locator(":scope > summary").click();
  if (config.artifact) {
    const context = await open(page, "details[data-region=context]");
    if (improved)
      await context
        .locator(`button[data-code=${config.artifact}]`)
        .first()
        .press("Enter");
    else
      await context
        .locator("summary")
        .filter({ hasText: /^A7 ·/ })
        .first()
        .click();
  }
  if (config.fixture === "clinic" && config.tool === 5)
    assert.equal(
      await workspace.getByText("−10 pp", { exact: true }).count(),
      1,
    );
  await page.evaluate(async () => {
    await document.fonts.ready;
    window.scrollTo(0, 0);
  });
  const result = await workspace.evaluate((element) => {
    const heading = element.querySelector("[data-region=work] h4");
    const graph = element.querySelector("[data-region=work] .pt4-graph");
    return {
      composition:
        element.querySelector("[data-composition]").dataset.composition,
      workTop: Math.round(heading.getBoundingClientRect().top),
      graphTop: graph ? Math.round(graph.getBoundingClientRect().top) : null,
      graphHeight: graph
        ? Math.round(graph.getBoundingClientRect().height)
        : null,
      width: innerWidth,
      reflow: document.documentElement.scrollWidth <= innerWidth,
      theme: document.documentElement.dataset.theme,
      internalLinks: element.querySelectorAll(
        'a[href*="github.com/"][href*="/blob/"]',
      ).length,
      exposesTechnicalName: /Full Chain/i.test(element.innerText),
    };
  });
  assert.equal(result.theme, config.theme);
  assert(result.reflow);
  if (improved) {
    assert.equal(result.internalLinks, 0);
    assert.equal(result.exposesTechnicalName, false);
    assert(result.workTop < 750);
    if (config.artifact) {
      assert.equal(result.composition, "documentary");
      const heading = workspace.locator("[data-region=work] h4");
      assert(await heading.evaluate((item) => item === document.activeElement));
      const input = workspace.locator("[data-region=work] textarea[name=text]");
      const original = await input.inputValue();
      await input.fill(original + " R3 draft A7.");
      const other = workspace.locator("button[data-code=A8]");
      await other.locator("xpath=../..").locator(":scope > summary").click();
      await other.click();
      assert(!(await input.inputValue()).includes("R3 draft A7."));
      await workspace.locator("button[data-code=A7]").first().click();
      assert((await input.inputValue()).endsWith(" R3 draft A7."));
      await input.fill(original);
      await heading.focus();
    }
    if (config.id.startsWith("clinic-vsm")) {
      const technicalImport = workspace
        .locator("form[data-command=modelJson]")
        .locator("xpath=../..");
      assert.equal(
        await technicalImport.isVisible(),
        config.depth === "detail",
      );
    }
  }
  return result;
}

const browser = await chromium.launch({
  chromiumSandbox: true,
  executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE,
});
const output = [];
try {
  for (const [label, url] of [
    ["base", base],
    ["candidato", candidate],
  ]) {
    for (const scenario of scenarios) {
      const session = await browser.newContext({
        viewport: { width: scenario.width, height: 900 },
        colorScheme: scenario.theme,
        reducedMotion: "reduce",
      });
      try {
        const page = await session.newPage();
        await page.goto(
          new URL(
            scenario.lang === "es" ? "/experimenta/" : "/en/experiment/",
            url,
          ).href,
        );
        const metrics = await inspect(page, scenario, label === "candidato");
        const capture = `A-${scenario.id}-${label}.png`;
        await page.screenshot({
          fullPage: true,
          path: join(directory, capture),
        });
        output.push({ label, capture, scenario, metrics });
      } finally {
        await session.close();
      }
    }
  }
} finally {
  await browser.close();
}
await writeFile(
  join(directory, "comparacion.json"),
  JSON.stringify(output, null, 2) + "\n",
);
