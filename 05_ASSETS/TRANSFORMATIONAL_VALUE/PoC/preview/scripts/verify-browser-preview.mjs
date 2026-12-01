import { chromium } from "playwright";
const baseUrl = "http://127.0.0.1:4321";
const chapters = [
  ["es", "chapter-01", 9],
  ["es", "chapter-02", 9],
  ["es", "chapter-03", 10],
  ["en", "chapter-01", 9],
  ["en", "chapter-02", 9],
  ["en", "chapter-03", 10]
];

let serverReady = false;
for (let attempt = 0; attempt < 40; attempt++) {
  try {
    const response = await fetch(`${baseUrl}/es/`);
    if (response.ok) {
      serverReady = true;
      break;
    }
  } catch {
    // The local preview server may still be starting.
  }
  await new Promise((resolve) => setTimeout(resolve, 500));
}
if (!serverReady) throw new Error("The local Astro preview server did not become ready.");

const browser = await chromium.launch({ headless: true });
const errors = [];
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  page.on("pageerror", (error) => errors.push(error.message));

  // The language landing pages must expose all three chapters before a reader enters one.
  for (const lang of ["es", "en"]) {
    const landingUrl = `${baseUrl}/${lang}/`;
    const landingResponse = await page.goto(landingUrl, { waitUntil: "networkidle" });
    if (!landingResponse?.ok()) throw new Error(`Landing route failed: ${landingUrl}`);
    const chapterNavigation = page.locator("nav.chapter-navigation");
    if (await chapterNavigation.count() !== 1 || !(await chapterNavigation.isVisible())) {
      throw new Error(`Three-chapter navigation is not visible on landing page: ${landingUrl}`);
    }
    const chapterLinks = await chapterNavigation.locator("a").evaluateAll((items) =>
      items.map((item) => item.getAttribute("href"))
    );
    for (const number of ["01", "02", "03"]) {
      if (!chapterLinks.includes(`/${lang}/chapter-${number}/`)) {
        throw new Error(`Landing page is missing chapter ${number}: ${landingUrl}; links=${JSON.stringify(chapterLinks)}`);
      }
    }
  }

  for (const [lang, chapter, expectedSections] of chapters) {
    const url = `${baseUrl}/${lang}/${chapter}/`;
    const response = await page.goto(url, { waitUntil: "networkidle" });
    if (!response?.ok()) throw new Error(`Chapter route failed: ${url} (${response?.status()})`);

    const chapterNavigation = page.locator("nav.chapter-navigation");
    if (await chapterNavigation.count() !== 1 || !(await chapterNavigation.isVisible())) {
      throw new Error(`Three-chapter navigation missing or not visible: ${url}`);
    }
    const chapterNavigationLinks = await chapterNavigation.locator("a").evaluateAll((items) =>
      items.map((item) => item.getAttribute("href"))
    );
    for (const number of ["01", "02", "03"]) {
      if (!chapterNavigationLinks.includes(`/${lang}/chapter-${number}/`)) {
        throw new Error(`Chapter ${number} missing from sidebar on ${url}`);
      }
    }

    const index = page.locator("nav.chapter-index");
    if (await index.count() !== 1 || !(await index.isVisible())) {
      throw new Error(`Chapter index missing or not visible: ${url}`);
    }

    const links = index.locator("a");
    const count = await links.count();
    if (count !== expectedSections) {
      const renderedHeadings = await page.locator("main h1, main h2, main h3, main h4").allTextContents();
      const sidebarText = await index.textContent();
      throw new Error(
        `Expected ${expectedSections} section links on ${url}; found ${count}. ` +
        `Rendered headings: ${JSON.stringify(renderedHeadings.slice(0, 40))}. ` +
        `Sidebar text: ${JSON.stringify(sidebarText)}`
      );
    }

    const invalidAnchors = await links.evaluateAll((items) =>
      items.filter((item) => {
        const target = decodeURIComponent(item.getAttribute("href") || "").replace(/^#/, "");
        return !target || !document.getElementById(target);
      }).map((item) => item.textContent?.trim())
    );
    if (invalidAnchors.length) {
      throw new Error(`Broken section anchors on ${url}: ${invalidAnchors.join(" | ")}`);
    }

    const labels = await links.allTextContents();
    if (!labels.every((label) => /^\s*\d+\.\d+(?:\.|\s)/.test(label))) {
      throw new Error(`Non-numbered section entry on ${url}: ${labels.join(" | ")}`);
    }

    // Capture diagnostic DOM before asserting language-switch behaviour.
    const otherLanguage = lang === "es" ? "en" : "es";
    const pairedRoute = `/${otherLanguage}/${chapter}/`;
    const languageSelect = page.locator("starlight-lang-select select").first();
    const languageOptions = await languageSelect.locator("option").evaluateAll((items) =>
      items.map((item) => item.value)
    );
    if (!languageOptions.some((value) => value === pairedRoute || value === pairedRoute.slice(0, -1))) {
      throw new Error(
        `Language counterpart option missing on ${url}: expected ${pairedRoute}. ` +
        `Rendered language options: ${JSON.stringify(languageOptions)}`
      );
    }
    const pairedValue = languageOptions.find((value) => value === pairedRoute || value === pairedRoute.slice(0, -1));
    await languageSelect.selectOption(pairedValue);
    await page.waitForURL((current) =>
      current.pathname === pairedRoute || current.pathname === pairedRoute.slice(0, -1)
    );
    await page.goto(url);

    // Verify each diagram is inserted immediately after its contextual source paragraph, not appended to the chapter.
    const expectedDiagrams = chapter === "chapter-01"
      ? [{
          id: "TV-DIA-002",
          anchor: lang === "es"
            ? "El esquema de apoyo de este apartado utiliza una red de suministro simplificada"
            : "The supporting diagram in this section uses a simplified water supply network"
        }]
      : chapter === "chapter-03"
        ? [
            {
              id: "TV-DIA-001",
              anchor: lang === "es"
                ? "Esta secuencia representa una organización analítica de las observaciones"
                : "This sequence provides an analytical organisation of observations"
            },
            {
              id: "TV-DIA-002",
              anchor: lang === "es"
                ? "Considera cinco transformaciones candidatas"
                : "Consider five candidate transformations"
            }
          ]
        : [];
    const diagramPlacementResults = await page.locator("main").evaluate((main, expected) =>
      expected.map(({ id, anchor }) => {
        const figure = main.querySelector(`figure[data-poc-diagram="${id}"]`);
        const paragraph = [...main.querySelectorAll("p")].find((item) => item.textContent.includes(anchor));
        return {
          id,
          found: Boolean(figure),
          anchorFound: Boolean(paragraph),
          correctlyPlaced: Boolean(figure && paragraph &&
            (paragraph.compareDocumentPosition(figure) & Node.DOCUMENT_POSITION_FOLLOWING))
        };
      }), expectedDiagrams);
    for (const result of diagramPlacementResults) {
      if (!result.found || !result.anchorFound || !result.correctlyPlaced) {
        throw new Error(`Diagram ${result.id} is missing or misplaced on ${url}: ${JSON.stringify(result)}`);
      }
    }
    const renderedDiagramCount = await page.locator('main figure[data-poc-diagram]').count();
    if (renderedDiagramCount !== expectedDiagrams.length) {
      throw new Error(`Unexpected diagram count on ${url}: expected ${expectedDiagrams.length}, found ${renderedDiagramCount}`);
    }

    // Verify generated previous/next chapter navigation at the end of each chapter.
    const expectedPrevious = chapter === "chapter-01" ? null : `/${lang}/chapter-0${Number(chapter.slice(-2)) - 1}/`;
    const expectedNext = chapter === "chapter-03" ? null : `/${lang}/chapter-0${Number(chapter.slice(-2)) + 1}/`;
    const mainLinks = await page.locator("main a[href]").evaluateAll((items) =>
      items.map((item) => item.getAttribute("href"))
    );
    for (const [direction, expected] of [["previous", expectedPrevious], ["next", expectedNext]]) {
      if (expected && !mainLinks.some((href) => href === expected || href === expected.slice(0, -1))) {
        throw new Error(`Expected ${direction} chapter navigation missing on ${url}: ${expected}`);
      }
      if (!expected) {
        const boundaryLink = mainLinks.find((href) => href?.includes(direction === "previous" ? "chapter-00" : "chapter-04"));
        if (boundaryLink) throw new Error(`Unexpected ${direction} chapter navigation on boundary page ${url}`);
      }
    }

    // Resolve all generated internal Markdown resources linked from chapter content.
    const internalTargets = [...new Set(mainLinks
      .filter((href) => href?.startsWith("/") && !href.startsWith("//"))
      .map((href) => new URL(href, baseUrl).pathname))];
    for (const target of internalTargets) {
      const resourceResponse = await page.request.get(new URL(target, baseUrl).toString());
      if (!resourceResponse.ok()) {
        throw new Error(`Internal linked route failed from ${url}: ${target} (HTTP ${resourceResponse.status()})`);
      }
    }

    const chapterHeading = await index.locator("h2").textContent();
    if (!chapterHeading?.trim().startsWith(chapter.slice(-2).replace(/^0/, "") + ".")) {
      throw new Error(`Chapter number missing from index heading on ${url}: ${chapterHeading}`);
    }
  }

  const references = await page.request.get(`${baseUrl}/references/references.yml`);
  if (!references.ok()) throw new Error(`References YAML returned HTTP ${references.status()}`);
  const yaml = await references.text();
  if (!yaml.trim() || !yaml.includes("references:")) {
    throw new Error("References YAML response is empty or does not contain the expected registry root.");
  }

  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(`${baseUrl}/es/chapter-01/`, { waitUntil: "networkidle" });
  const mobileOverflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  if (mobileOverflow) throw new Error("Mobile chapter page has horizontal viewport overflow.");

  if (errors.length) throw new Error(`Browser page errors: ${errors.join(" | ")}`);
  console.log("PASS: both language landing pages and all six chapter pages visibly expose all three chapters; chapter section indexes are visible and complete; all four contextual diagram placements are correct; section anchors, language counterparts, previous/next navigation and generated internal resource routes resolve; references YAML responds; mobile viewport has no horizontal overflow.");
} finally {
  await browser.close();
}
