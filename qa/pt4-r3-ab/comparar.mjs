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
    await workspace
      .getByRole("cell", { name: "C", exact: true })
      .first()
      .waitFor();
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

async function graphMetrics(page) {
  return page
    .locator("[data-region=work] section:not([hidden]) svg")
    .first()
    .evaluate((graph) => {
      const rect = (element) => {
        const box = element.getBBox();
        return { x: box.x, y: box.y, w: box.width, h: box.height };
      };
      const nodes = [...graph.querySelectorAll("[data-node-kind]")].map(
        (node) => {
          const outer = rect(node.querySelector("rect,circle"));
          const label = node.querySelector(".pt4-node-label");
          return {
            id:
              node.dataset.nodeId ??
              node.dataset.vsmNode ??
              node.dataset.graphItem,
            outer,
            label: label ? rect(label) : null,
            name: node.getAttribute("aria-label"),
          };
        },
      );
      const covers = (a, b) =>
        a.x <= b.x &&
        a.y <= b.y &&
        a.x + a.w >= b.x + b.w &&
        a.y + a.h >= b.y + b.h;
      const overlaps = (a, b) =>
        a.x < b.x + b.w &&
        b.x < a.x + a.w &&
        a.y < b.y + b.h &&
        b.y < a.y + a.h;
      return {
        nodes,
        overflowing: nodes
          .filter((item) => item.label && !covers(item.outer, item.label))
          .map((item) => item.id),
        labelNodeCollisions: [
          ...graph.querySelectorAll(".pt4-edge-label"),
        ].filter((label) =>
          nodes.some((node) => overlaps(rect(label), node.outer)),
        ).length,
        directed: graph.querySelectorAll("[marker-end]").length,
        bidirectional: graph.querySelectorAll("[marker-start]").length,
      };
    });
}

async function captureB(browser, label, url, output) {
  const improved = label === "candidato";
  for (const [lang, width, theme] of [
    ["es", 1440, "light"],
    ["en", 768, "dark"],
  ]) {
    const session = await browser.newContext({
      viewport: { width, height: 900 },
      colorScheme: theme,
    });
    try {
      const page = await session.newPage();
      page.setDefaultTimeout(12000);
      await page.goto(
        new URL(lang === "es" ? "/experimenta/" : "/en/experiment/", url).href,
      );
      const workspace = page.locator("[data-workspace]");
      await page.locator("[data-case=clinic]").click();
      await workspace.locator("h3").waitFor();
      await workspace
        .getByRole("button", { name: "CONNECT", exact: true })
        .click();
      const names = new Set();
      const capture = async (id, metrics) => {
        const name = `B-clinic-${lang}-${id}-${label}.png`;
        await page.evaluate(async () => {
          await document.fonts.ready;
          window.scrollTo(0, 0);
        });
        await page.screenshot({ fullPage: true, path: join(directory, name) });
        output.push({
          label,
          capture: name,
          scenario: { fixture: "clinic", lang, width, theme, id },
          metrics,
        });
      };
      for (let view = 0; view < 5; view++) {
        await workspace.locator("select[name=view]").selectOption(String(view));
        await page.evaluate(() => document.fonts.ready);
        const metrics = await graphMetrics(page);
        names.add(
          metrics.nodes
            .map((item) => item.id)
            .sort()
            .join(","),
        );
        assert(metrics.nodes.length > 0);
        if (improved) {
          assert.deepEqual(metrics.overflowing, []);
          assert.equal(metrics.labelNodeCollisions, 0);
          if (view === 0) {
            assert(metrics.directed >= 7 && metrics.bidirectional === 3);
            assert(
              metrics.nodes.some(
                (node) =>
                  node.name ===
                  (lang === "es" ? "Paciente o cuidador" : "Patient or carer"),
              ),
            );
            assert(
              metrics.nodes.some(
                (node) =>
                  node.name ===
                  (lang === "es" ? "Sistema de registro" : "Records system"),
              ),
            );
          }
        }
        await capture("vista-" + view, metrics);
      }
      assert.equal(names.size, 5);
      await workspace.locator("select[name=view]").selectOption("0");
      const current = await graphMetrics(page);
      await workspace.locator("select[name=layer]").selectOption("desired");
      const desired = await graphMetrics(page);
      const common = current.nodes.filter((node) =>
        desired.nodes.some((item) => item.id === node.id),
      );
      const stable = common.filter((node) => {
        const other = desired.nodes.find((item) => item.id === node.id);
        return other.outer.x === node.outer.x && other.outer.y === node.outer.y;
      });
      if (improved) {
        assert.equal(stable.length, common.length);
        const patient = workspace.locator('svg [data-vsm-node="E01"]');
        await patient.press("Enter");
        assert.equal(
          await workspace
            .locator("form[data-command=vsmElement] select[name=id]")
            .inputValue(),
          "E01",
        );
        const zoom = workspace
          .locator("figure:visible [data-action=graphZoom][data-view=zoom]")
          .first();
        await zoom.press("Enter");
        assert.equal(await zoom.getAttribute("aria-pressed"), "true");
        await workspace
          .locator("figure:visible [data-action=graphZoom][data-view=fit]")
          .first()
          .press("Enter");
      }
      await capture("deseada", {
        ...desired,
        common: common.length,
        stable: stable.length,
      });
      if (improved) {
        await workspace.locator("select[name=layer]").selectOption("compare");
        assert.equal(await workspace.locator("[data-vsm-pair] svg").count(), 2);
        assert.equal(
          await workspace
            .locator("[data-vsm-pair] [data-node-id=F02][data-delta=added]")
            .count(),
          1,
        );
        await capture("actual-deseada", {
          common: common.length,
          stable: stable.length,
          proposed: "F02",
        });
      }
    } finally {
      await session.close();
    }
  }

  const session = await browser.newContext({
    viewport: { width: 1440, height: 900 },
    colorScheme: "dark",
  });
  try {
    const page = await session.newPage();
    page.setDefaultTimeout(12000);
    await page.goto(new URL("/experimenta/", url).href);
    const workspace = page.locator("[data-workspace]");
    await page.locator("[data-case=diamond]").click();
    await workspace.locator("h3").waitFor();
    const instruments = await open(page, "details[data-region=instruments]");
    const tool = async (index) =>
      instruments.locator(`nav button[data-index="${index}"]`).click();
    const capture = async (id, metrics) => {
      const name = `B-diamond-${id}-${label}.png`;
      await page.evaluate(async () => {
        await document.fonts.ready;
        window.scrollTo(0, 0);
      });
      await page.screenshot({ fullPage: true, path: join(directory, name) });
      output.push({
        label,
        capture: name,
        scenario: {
          fixture: "diamond",
          lang: "es",
          width: 1440,
          theme: "dark",
          id,
        },
        metrics,
      });
    };
    await tool(0);
    await workspace.locator("[name=representation]").selectOption("tgcv");
    const graph = workspace.locator("svg[aria-label=TGCV]");
    await graph.waitFor();
    assert.equal(
      await graph.locator("[data-node-kind=transformation] > rect").count(),
      4,
    );
    if (improved) {
      await graph.locator("[data-graph-item=tau_t_ab]").press("Enter");
      assert.equal(
        await workspace.locator("select[name=graphItem]:visible").inputValue(),
        "tau_t_ab",
      );
    }
    await capture("tgcv", { transformations: 4 });
    await tool(1);
    await workspace.locator("[name=scenario]").selectOption("block_ac");
    await workspace.locator("[data-action=diamondToggle]").click();
    await workspace
      .locator("[name=scenario]")
      .locator("option[value=diamond-restored]")
      .waitFor({ state: "attached" });
    await workspace
      .getByRole("cell", { name: "C", exact: true })
      .first()
      .waitFor();
    if (improved)
      await workspace.locator("[data-node-id=C][data-delta=added]").waitFor();
    await workspace.locator("[name=compareView]").selectOption("difference");
    if (improved)
      await workspace
        .locator("[data-link-id=t_ac][data-edge-state=added]")
        .waitFor();
    await capture("diferencias", { restored: "t_ac" });
    await tool(2);
    await workspace.locator("[name=scenario]").selectOption("block_ac");
    await workspace.locator("[name=exploreView]").selectOption("access");
    await workspace.locator("[data-region=work] [data-action=inspect]").click();
    if (improved) {
      await workspace
        .locator("[data-link-id=t_ac][data-edge-state=blocked]")
        .waitFor();
      await workspace
        .locator("[data-link-id=t_ab][data-edge-state=accessible]")
        .waitFor();
    }
    await capture("accesibilidad", { scenario: "block_ac", state: "A" });
    await workspace.locator("[data-action=explore]").click();
    await workspace.getByText("A, B, D", { exact: false }).first().waitFor();
    await capture("alcanzabilidad", { reached: ["A", "B", "D"] });
    await workspace.locator("[name=exploreView]").selectOption("paths");
    if (improved)
      await workspace.locator("[data-edge-state=candidate]").first().waitFor();
    await capture("trayectorias", { kind: "candidate" });
  } finally {
    await session.close();
  }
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
        page.setDefaultTimeout(12000);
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
  if (phase === "AB")
    for (const [label, url] of [
      ["base", base],
      ["candidato", candidate],
    ])
      await captureB(browser, label, url, output);
} finally {
  await browser.close();
}
await writeFile(
  join(directory, "comparacion.json"),
  JSON.stringify(output, null, 2) + "\n",
);
