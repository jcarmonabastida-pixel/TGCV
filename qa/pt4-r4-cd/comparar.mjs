import assert from "node:assert/strict";
import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { chromium } from "../../web/node_modules/playwright/index.mjs";

const [base, candidate, directory, phase] = process.argv.slice(2);
assert(base && candidate && directory && ["R", "C", "D", "E"].includes(phase));
await mkdir(directory, { recursive: true });

const widths = [320, 390, 768, 1024, 1440, 1920];
const layouts = ["current", "desired", "compare"];
const report = {};
const failures = [];
const browser = await chromium.launch({
  chromiumSandbox: true,
  executablePath: process.env.TGCV_CHROMIUM_EXECUTABLE,
});

async function session(url, lang, theme, fixture, task) {
  const context = await browser.newContext({
    viewport: { width: 1440, height: 900 },
    colorScheme: theme,
    reducedMotion: "reduce",
  });
  try {
    const page = await context.newPage();
    page.setDefaultTimeout(10000);
    await page.goto(
      new URL(lang === "es" ? "/experimenta/" : "/en/experiment/", url).href,
    );
    await page.locator(`[data-case=${fixture}]`).click();
    const workspace = page.locator("[data-workspace]");
    await workspace.locator("h3").waitFor();
    await page.evaluate(() => document.fonts.ready);
    return await task(page, workspace);
  } finally {
    await context.close();
  }
}

async function instrument(workspace, index) {
  const menu = workspace.locator("details[data-region=instruments]");
  if ((await menu.getAttribute("open")) === null)
    await menu.locator("summary").click();
  await menu.locator(`nav button[data-index="${index}"]`).click();
}

async function reflow(workspace) {
  return workspace.evaluate((root) => {
    const labels = [
      ...root.querySelectorAll(
        ".pt4-context > label, .pt4-graph-toolbar > label",
      ),
    ].filter((label) => label.getClientRects().length);
    const broken = labels.flatMap((label) => {
      const control = label.querySelector("select");
      const parent = label.parentElement.getBoundingClientRect();
      const bounds = control.getBoundingClientRect();
      const siblings = labels.filter(
        (other) =>
          other !== label && other.parentElement === label.parentElement,
      );
      const overlap = siblings.some((other) => {
        const rect = other.getBoundingClientRect();
        return (
          bounds.left < rect.right - 1 &&
          bounds.right > rect.left + 1 &&
          bounds.top < rect.bottom - 1 &&
          bounds.bottom > rect.top + 1
        );
      });
      return bounds.left < parent.left - 1 ||
        bounds.right > parent.right + 1 ||
        overlap
        ? [control.name]
        : [];
    });
    return {
      broken,
      pageOverflow: document.documentElement.scrollWidth - innerWidth,
    };
  });
}

async function scale(figure, view) {
  await figure.locator(`[data-view=${view}]`).press("Enter");
  await figure.locator(`[data-view=${view}][aria-pressed=true]`).waitFor();
  await figure.evaluate(
    () =>
      new Promise((resolve) =>
        requestAnimationFrame(() => requestAnimationFrame(() => resolve())),
      ),
  );
}

async function graphMetrics(figure) {
  return figure.evaluate((element) => {
    const svg = element.querySelector("svg");
    const surface = element.querySelector(".pt4-graph-scroll");
    const box = (item) => {
      const { x, y, width, height } = item.getBBox();
      return { x, y, width, height };
    };
    const nodes = [...svg.querySelectorAll("[data-node-id]")].map((node) => ({
      id: node.dataset.nodeId,
      type: node.dataset.nodeKind,
      box: box(node.querySelector("rect, circle")),
      label: box(node.querySelector(".pt4-node-label")),
      selected: node.dataset.selected,
      isolated: node.dataset.isolated ?? null,
    }));
    const edges = [...svg.querySelectorAll("[data-link-id]")].map((edge) => ({
      id: edge.dataset.linkId,
      directed: edge.querySelector("[marker-end]").hasAttribute("marker-start")
        ? "both"
        : "forward",
      leader: edge.querySelector(".pt4-edge-leader")?.getTotalLength() ?? 0,
    }));
    return {
      width: svg.getBoundingClientRect().width,
      mode: element.dataset.zoom,
      cssWidth: getComputedStyle(svg).width,
      maxWidth: getComputedStyle(svg).maxWidth,
      canvasWidth: svg.parentElement.getBoundingClientRect().width,
      canvasCss: [
        "width",
        "min-width",
        "max-width",
        "inline-size",
        "--pt4-natural",
      ].map((property) =>
        getComputedStyle(svg.parentElement).getPropertyValue(property),
      ),
      natural: svg.getAttribute("viewBox"),
      styles: svg.parentElement.getAttribute("style"),
      notice: document.querySelector("[data-demo-status]").textContent,
      surface: surface.clientWidth,
      scrollWidth: surface.scrollWidth,
      nodes,
      edges,
    };
  });
}

async function sampleVsm(url, label, lang, theme) {
  return session(url, lang, theme, "clinic", async (page, workspace) => {
    await workspace
      .getByRole("button", { name: "CONNECT", exact: true })
      .click();
    const view = workspace.locator("select[name=view]");
    const layer = workspace.locator("select[name=layer]");
    const viewport = {};
    for (const width of widths) {
      await page.setViewportSize({ width, height: 900 });
      await view.selectOption("2");
      await layer.selectOption("compare");
      viewport[width] = await reflow(workspace);
    }
    await page.setViewportSize({ width: 1440, height: 900 });
    const graphs = {};
    if (theme === "light") {
      for (let index = 0; index < 5; index++) {
        await view.selectOption(String(index));
        for (const mode of layouts) {
          await layer.selectOption(mode);
          const figures = await workspace
            .locator("figure.pt4-graph:visible")
            .all();
          assert.equal(figures.length, mode === "compare" ? 2 : 1);
          const variants = [];
          for (const figure of figures) {
            const fit = await graphMetrics(figure);
            await scale(figure, "zoom");
            const enlarged = await graphMetrics(figure);
            if (label === "candidato") {
              assert(
                enlarged.width > fit.width * 1.15,
                `Scale ${lang} ${index}/${mode}: ${fit.width}px → ${enlarged.width}px ${JSON.stringify({ mode: enlarged.mode, svg: enlarged.cssWidth, max: enlarged.maxWidth, canvas: enlarged.canvasWidth, canvasCss: enlarged.canvasCss, surface: enlarged.surface, natural: enlarged.natural, styles: enlarged.styles, notice: enlarged.notice })}`,
              );
              assert(enlarged.scrollWidth > enlarged.surface);
              const structure = ({ nodes }) =>
                nodes.map(({ id, type, box, selected, isolated }) => ({
                  id,
                  type,
                  box,
                  selected,
                  isolated,
                }));
              assert.deepEqual(structure(enlarged), structure(fit));
              if (index === 0 && mode === "current") {
                const surface = figure.locator(".pt4-graph-scroll");
                await surface.press("End");
                await surface.press("ArrowRight");
                await page.waitForFunction(
                  () =>
                    document.activeElement?.classList.contains(
                      "pt4-graph-scroll",
                    ) && document.activeElement.scrollLeft > 0,
                );
              }
            }
            await scale(figure, "fit");
            assert.equal((await graphMetrics(figure)).width, fit.width);
            variants.push({ fit, enlargedWidth: enlarged.width });
          }
          graphs[`${index}-${mode}`] = variants;
          if (mode === "current" || (mode === "compare" && index === 0))
            await workspace.locator("[data-region=work]").screenshot({
              path: join(
                directory,
                `R-clinic-${lang}-${index}-${mode}-${label}.png`,
              ),
            });
        }
      }
      const node = workspace
        .locator("figure:visible [data-vsm-node=E01]")
        .first();
      await node.press("Enter");
      const editor = workspace.locator("form[data-command=vsmElement]");
      assert.equal(await editor.locator("select[name=id]").inputValue(), "E01");
      if (label === "candidato") {
        await editor.locator("[name=label]").press("Escape");
        assert.equal(
          await page.evaluate(() => document.activeElement.name),
          "vsmSelection",
        );
        assert.equal(
          await workspace.locator("select[name=vsmSelection]").inputValue(),
          "E01",
        );
        assert.equal(await node.getAttribute("aria-pressed"), "true");
        await workspace.locator("select[name=filter]").selectOption("actor");
        await workspace
          .locator("select[name=vsmSelection]")
          .selectOption("E01");
        await workspace.locator(".pt4-graph-inspector:visible").waitFor();
      }
    }
    return { viewport, graphs };
  });
}

async function sampleDiamond(url, label, lang, theme) {
  return session(url, lang, theme, "diamond", async (page, workspace) => {
    assert.equal(
      await workspace
        .locator("nav button[data-action=instrument][aria-pressed=true]")
        .getAttribute("data-index"),
      "2",
    );
    await instrument(workspace, 0);
    const representation = workspace.locator("select[name=representation]");
    const modelDefault = await representation.inputValue();
    if (label === "candidato") {
      assert.equal(modelDefault, "state");
      await workspace.locator("svg:visible [data-graph-item=B]").press("Enter");
      assert.equal(
        await workspace.locator("select[name=graphItem]:visible").inputValue(),
        "B",
      );
      await representation.selectOption("vsm");
      await page.reload();
      await page.locator(".pt4-entrance").waitFor();
      await page.locator("[data-case=recover]").click();
      await workspace.locator("form[data-command=resumeCase] button").click();
      assert.equal(await representation.inputValue(), "vsm");
      await representation.selectOption("state");
    }
    await instrument(workspace, 1);
    const scenario = workspace.locator("select[name=scenario]");
    await scenario.selectOption("block_ac");
    await workspace.locator("[data-action=diamondToggle]").click();
    await workspace
      .getByRole("cell", { name: "C", exact: true })
      .first()
      .waitFor();
    const reference = workspace.locator("select[name=referenceId]:visible");
    const selected = await reference.inputValue();
    const result = workspace.locator(
      "[data-comparison-reference=block_ac][data-comparison-active=diamond-restored]",
    );
    const viewport = {};
    for (const width of widths) {
      await page.setViewportSize({ width, height: 900 });
      viewport[width] = await reflow(workspace);
      if (width === 390 || width === 1440) {
        await page.evaluate(() => scrollTo(0, 0));
        await page.screenshot({
          fullPage: true,
          path: join(
            directory,
            `R-diamond-${lang}-${theme}-${width}-${label}.png`,
          ),
        });
      }
    }
    if (label === "candidato") {
      assert.equal(selected, "block_ac");
      assert.match(await result.innerText(), /A → C/);
      await reference.selectOption("baseline");
      assert.equal(await result.count(), 0);
      await workspace.locator("form[data-command=compare] button").click();
      await workspace.locator("[data-comparison-reference=baseline]").waitFor();
      await scenario.selectOption("block_ac");
      assert.equal(
        await workspace.locator("[data-comparison-reference]").count(),
        0,
      );
      await instrument(workspace, 2);
      await workspace.locator("[data-action=inspect]:visible").click();
      await workspace
        .locator("svg:visible [data-link-id=t_ac][data-edge-state=blocked]")
        .waitFor();
      await workspace
        .locator("svg:visible [data-link-id=t_bd][data-edge-state=not-enabled]")
        .waitFor();
    }
    return { viewport, reference: selected, modelDefault };
  });
}

async function captureJourney(url, label, lang, theme) {
  return session(url, lang, theme, "clinic", async (page, workspace) => {
    await workspace.getByRole("button", { name: "LEARN", exact: true }).click();
    await instrument(workspace, 5);
    const table = workspace.getByText("−10 pp", { exact: true });
    await table.waitFor();
    await page.evaluate(() => scrollTo(0, 0));
    const capture = `E-clinic-learn-${lang}-${theme}-1440-${label}.png`;
    await page.screenshot({ fullPage: true, path: join(directory, capture) });
    return { capture, fixture: "CLINIC-001", phase: "LEARN", width: 1440 };
  });
}

try {
  for (const [label, url] of [
    ["base", base],
    ["candidato", candidate],
  ]) {
    report[label] = {};
    for (const lang of ["es", "en"]) {
      for (const theme of ["light", "dark"]) {
        const current = {};
        report[label][`${lang}-${theme}`] = current;
        for (const [fixture, sample] of [
          ["vsm", sampleVsm],
          ["diamond", sampleDiamond],
          ...(phase === "E" ? [["journey", captureJourney]] : []),
        ]) {
          try {
            current[fixture] = await sample(url, label, lang, theme);
          } catch (error) {
            failures.push(
              `${label} ${lang}/${theme} ${fixture}: ${error.message}`,
            );
          }
        }
      }
    }
  }
  assert.deepEqual(failures, [], "Browser tasks");
  for (const [key, { vsm, diamond }] of Object.entries(report.candidato)) {
    const historical = report.base[key].vsm;
    for (const [name, observed] of Object.entries(vsm.graphs)) {
      observed.forEach(({ fit }, index) => {
        const earlier = historical.graphs[name][index].fit;
        assert.deepEqual(
          fit.nodes.map(({ id, type }) => [id, type]),
          earlier.nodes.map(({ id, type }) => [id, type]),
        );
        assert.deepEqual(
          fit.edges.map(({ id, directed }) => [id, directed]),
          earlier.edges.map(({ id, directed }) => [id, directed]),
        );
        for (const { id, box, label } of fit.nodes)
          assert(
            label.x >= box.x && label.x + label.width <= box.x + box.width,
            `Label inside ${id}`,
          );
      });
    }
    for (const view of [vsm, diamond])
      for (const [width, metrics] of Object.entries(view.viewport))
        assert.deepEqual(
          metrics,
          { broken: [], pageOverflow: 0 },
          `${key} ${width}`,
        );
  }
} finally {
  await browser.close();
  await writeFile(
    join(directory, "reservas-R.json"),
    JSON.stringify({ ...report, failures }, null, 2) + "\n",
  );
}
