import { mkdir, readFile, writeFile, rm, copyFile } from "node:fs/promises";
import { dirname, resolve, relative, basename } from "node:path";
import { fileURLToPath } from "node:url";
import { execFile } from "node:child_process";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);
const here = dirname(fileURLToPath(import.meta.url));
const previewRoot = resolve(here, "..");
const repoRoot = resolve(previewRoot, "../../../..");
const contentRoot = resolve(repoRoot, "05_ASSETS/TRANSFORMATIONAL_VALUE");
const outputRoot = resolve(previewRoot, "src/content/docs");
const publicRoot = resolve(previewRoot, "public/diagrams");
const publicReferencesRoot = resolve(previewRoot, "public/references");

const chapters = [
  { lang: "es", slug: "chapter-01", source: "book/es/part-01-understanding-transformation/ch-01-pensar-en-sistemas.md", diagrams: [{ id: "TV-DIA-002", after: "El esquema de apoyo de este apartado utiliza una red de suministro simplificada" }] },
  { lang: "es", slug: "chapter-02", source: "book/es/part-01-understanding-transformation/ch-02-transformacion-como-capacidad-del-sistema.md", diagrams: [] },
  { lang: "es", slug: "chapter-03", source: "book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md", diagrams: [
    { id: "TV-DIA-001", after: "Esta secuencia representa una organización analítica de las observaciones" },
    { id: "TV-DIA-002", after: "Considera cinco transformaciones candidatas" }
  ] },
  { lang: "en", slug: "chapter-01", source: "book/en/part-01-understanding-transformation/ch-01-thinking-in-systems.md", diagrams: [{ id: "TV-DIA-002", after: "The supporting diagram in this section uses a simplified water supply network" }] },
  { lang: "en", slug: "chapter-02", source: "book/en/part-01-understanding-transformation/ch-02-transformation-as-a-system-capability.md", diagrams: [] },
  { lang: "en", slug: "chapter-03", source: "book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md", diagrams: [
    { id: "TV-DIA-001", after: "This sequence provides an analytical organisation of observations" },
    { id: "TV-DIA-002", after: "Consider five candidate transformations" }
  ] }
];

const renderedDiagrams = new Map();

const diagrams = {
  "TV-DIA-001": {
    source: {
      es: "assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.es.mmd",
      en: "assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.mmd"
    },
    caption: {
      es: "De las condiciones del sistema al siguiente espacio de transformaciones accesibles.",
      en: "From system conditions to the next accessible transformation space."
    },
    alt: {
      es: "El diagrama muestra que el estado del sistema y sus condiciones relevantes permiten evaluar el espacio de transformaciones accesibles. Una transformación accesible puede realizarse o no. Si se realiza, modifica el estado del sistema; junto con las nuevas condiciones, ese estado sirve para evaluar el siguiente espacio accesible. Se distinguen accesibilidad, realización, trayectoria, resultado y valor.",
      en: "The diagram shows how system state and relevant conditions inform the assessment of the accessible transformation space. An accessible transformation may or may not be realised. If realised, it changes the system state; together with the next relevant conditions, that state informs the assessment of the next accessible space. Accessibility, realisation, trajectory, outcome and value are distinguished."
    }
  },
  "TV-DIA-002": {
    source: {
      es: "assets/diagrams/TV-DIA-002/source/system-relationships-water-network.es.mmd",
      en: "assets/diagrams/TV-DIA-002/source/system-relationships-water-network.en.mmd"
    },
    caption: {
      es: "Relaciones y estructura de una red de suministro de agua.",
      en: "Relationships and structure in a water supply network."
    },
    alt: {
      es: "El diagrama representa una red de suministro de agua formada por depósito, tratamiento, estación de bombeo, red de distribución y zonas de consumo. También muestra mediciones, sensores, supervisión y control, órdenes y ajustes de válvulas, así como dependencias externas de energía y mantenimiento.",
      en: "The diagram represents a water-supply network consisting of a reservoir, treatment, a pumping station, a distribution network and demand zones. It also shows measurements, sensors, monitoring and control, commands and valve adjustments, as well as external dependencies on electricity and maintenance."
    }
  }
};

function normalizeMathDelimiters(markdown) {
  let fence = null;
  return markdown.split(/(\r?\n)/).map((part) => {
    if (part === "\n" || part === "\r\n") return part;
    const fenceMatch = part.match(/^\s*(\x60{3}|~~~)/);
    if (fenceMatch) {
      fence = fence === null ? fenceMatch[1] : (fence === fenceMatch[1] ? null : fence);
      return part;
    }
    if (fence !== null) return part;
    const dollar = String.fromCharCode(36);
    const displayMath = dollar + dollar;
    return part
      .replace(/\\\(/g, () => dollar)
      .replace(/\\\)/g, () => dollar)
      .replace(/\\\[/g, () => displayMath)
      .replace(/\\\]/g, () => displayMath);
  }).join("");
}

function escapeAttribute(value) {
  return value.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
}

async function renderDiagram(id, lang) {
  const cacheKey = id + ":" + lang;
  if (renderedDiagrams.has(cacheKey)) return renderedDiagrams.get(cacheKey);
  const definition = diagrams[id];
  const assetDir = resolve(publicRoot, lang);
  await mkdir(assetDir, { recursive: true });
  const source = await readFile(resolve(contentRoot, definition.source[lang]), "utf8");
  const desktopMmd = resolve(assetDir, id + "-desktop.mmd");
  const mobileMmd = resolve(assetDir, id + "-mobile.mmd");
  const desktopSvg = resolve(assetDir, id + "-desktop.svg");
  const mobileSvg = resolve(assetDir, id + "-mobile.svg");
  await writeFile(desktopMmd, source, "utf8");
  const mobile = source.replace(/^flowchart\s+LR\s*$/m, "flowchart TB");
  if (mobile === source) throw new Error("Could not derive mobile direction for " + id + "/" + lang + "; expected flowchart LR.");
  await writeFile(mobileMmd, mobile, "utf8");
  const puppeteerConfigArgs = process.env.CI === "true"
    ? ["-p", resolve(previewRoot, "puppeteer-ci-config.json")]
    : [];
  await execFileAsync("mmdc", [...puppeteerConfigArgs, "-i", desktopMmd, "-o", desktopSvg, "-b", "transparent"]);
  await execFileAsync("mmdc", [...puppeteerConfigArgs, "-i", mobileMmd, "-o", mobileSvg, "-b", "transparent"]);
  const figure = '<figure class="poc-diagram" data-poc-diagram="' + id + '">\n  <picture>\n    <source media="(max-width: 700px)" srcset="/diagrams/' + lang + '/' + id + '-mobile.svg" />\n    <img src="/diagrams/' + lang + '/' + id + '-desktop.svg" alt="' + escapeAttribute(definition.alt[lang]) + '" />\n  </picture>\n  <figcaption>' + definition.caption[lang] + '</figcaption>\n</figure>';
  renderedDiagrams.set(cacheKey, figure);
  return figure;
}

function insertDiagramAfterAnchor(markdown, anchor, figure, diagramId, chapterPath) {
  const index = markdown.indexOf(anchor);
  if (index < 0) throw new Error("Diagram placement anchor not found for " + diagramId + " in " + chapterPath + ": " + anchor);
  const paragraphEnd = markdown.indexOf("\n\n", index);
  if (paragraphEnd < 0) throw new Error("Could not locate paragraph boundary for " + diagramId + " in " + chapterPath);
  const insertion = "\n\n" + figure + "\n\n";
  return markdown.slice(0, paragraphEnd) + insertion + markdown.slice(paragraphEnd + 2);
}

function ensureStarlightTitle(markdown, fallbackTitle) {
  const frontMatter = markdown.match(/^---\r?\n[\s\S]*?\r?\n---\r?\n/);
  const heading = markdown.match(/^#\s+(.+?)\s*#*\s*$/m);
  const title = (heading?.[1] || fallbackTitle).trim();

  if (!frontMatter) {
    return "---\ntitle: " + JSON.stringify(title) + "\n---\n\n" + markdown;
  }
  if (/^title\s*:/m.test(frontMatter[0].slice(4, -4))) return markdown;

  const insertion = "title: " + JSON.stringify(title) + "\n";
  const updatedFrontMatter = frontMatter[0].replace(/---\r?\n$/, insertion + "---\n");
  return updatedFrontMatter + markdown.slice(frontMatter[0].length);
}

async function copyLinkedMarkdown(chapter, targetPath, fragment = "") {
  const lang = chapter.lang;
  const normalized = targetPath.replaceAll("\\", "/");
  let outputPath;
  let route;
  if (normalized.startsWith("glossary/" + lang + "/")) {
    const file = basename(normalized);
    outputPath = resolve(outputRoot, lang, "glossary", file);
    route = "/" + lang + "/glossary/" + file.replace(/\.md$/, "") + "/";
  } else if (normalized === "book/" + lang + "/back-matter/" + (lang === "es" ? "bm-06-referencias-y-lecturas-adicionales.md" : "bm-06-references-and-further-reading.md")) {
    outputPath = resolve(outputRoot, lang, "references.md");
    route = "/" + lang + "/references/";
  } else if (normalized === "assets/diagrams/TV-DIA-002/README.md") {
    outputPath = resolve(outputRoot, lang, "diagrams", "tv-dia-002.md");
    route = "/" + lang + "/diagrams/tv-dia-002/";
  } else if (normalized.startsWith("learning-resources/research-notes/" + lang + "/")) {
    const file = basename(normalized);
    outputPath = resolve(outputRoot, lang, "resources", file);
    route = "/" + lang + "/resources/" + file.replace(/\.md$/, "") + "/";
  } else {
    return null;
  }
  await mkdir(dirname(outputPath), { recursive: true });
  const sourcePath = resolve(contentRoot, targetPath);
  let linked = await readFile(sourcePath, "utf8");
  linked = normalizeMathDelimiters(linked);
  linked = ensureStarlightTitle(linked, basename(normalized).replace(/\\.md$/, ""));
  if (normalized === "assets/diagrams/TV-DIA-002/README.md") {
    linked = linked.replaceAll("source/system-relationships-water-network.es.mmd", "/diagrams/es/TV-DIA-002-desktop.mmd");
    linked = linked.replaceAll("source/system-relationships-water-network.en.mmd", "/diagrams/en/TV-DIA-002-desktop.mmd");
  }
  await writeFile(outputPath, linked, "utf8");
  return route + (fragment ? "#" + fragment : "");
}

async function rewriteChapterLinks(markdown, chapter) {
  const sourcePath = resolve(contentRoot, chapter.source);
  const sourceDir = dirname(sourcePath);
  const links = [...markdown.matchAll(/\]\(([^)]+)\)/g)];
  let output = markdown;
  for (const match of links) {
    const href = match[1];
    if (/^(?:https?:|mailto:|#|\/)/i.test(href)) continue;
    const parts = href.split("#");
    const target = parts[0];
    const fragment = parts[1] || "";
    if (!target || !target.endsWith(".md")) continue;
    const resolved = resolve(sourceDir, target);
    const canonicalRelative = relative(contentRoot, resolved).replaceAll("\\", "/");
    if (canonicalRelative.startsWith("../")) continue;
    const route = await copyLinkedMarkdown(chapter, canonicalRelative, fragment);
    if (route) output = output.replace(match[0], match[0].replace(href, route));
  }
  return output;
}

await rm(outputRoot, { recursive: true, force: true });
await rm(publicRoot, { recursive: true, force: true });
await mkdir(outputRoot, { recursive: true });
await mkdir(publicReferencesRoot, { recursive: true });
await copyFile(resolve(contentRoot, "references/references.yml"), resolve(publicReferencesRoot, "references.yml"));

for (const chapter of chapters) {
  const source = await readFile(resolve(contentRoot, chapter.source), "utf8");
  let markdown = normalizeMathDelimiters(source);
  markdown = await rewriteChapterLinks(markdown, chapter);
  const frontMatter = markdown.match(/^---\r?\n[\s\S]*?\r?\n---\r?\n/);
  if (!frontMatter) throw new Error("Missing front matter in " + chapter.source);
  const notice = chapter.lang === "es"
    ? "\n:::caution[PREVIEW EDITORIAL PRIVADA — NO PUBLICADA]\nEsta es una vista local y temporal de trabajo. No constituye una publicación del libro.\n:::\n"
    : "\n:::caution[PRIVATE EDITORIAL PREVIEW — NOT PUBLISHED]\nThis is a temporary local working preview. It is not a publication of the book.\n:::\n";
  let body = markdown.slice(frontMatter[0].length);
  for (const placement of chapter.diagrams) {
    const figure = await renderDiagram(placement.id, chapter.lang);
    body = insertDiagramAfterAnchor(body, placement.after, figure, placement.id, chapter.source);
  }
  const chapterNumber = Number(chapter.slug.slice(-2));
  const previous = chapters.find((x) => x.lang === chapter.lang && x.slug === "chapter-0" + (chapterNumber - 1));
  const next = chapters.find((x) => x.lang === chapter.lang && x.slug === "chapter-0" + (chapterNumber + 1));
  const nav = [];
  if (previous) nav.push('[← ' + (chapter.lang === "es" ? "Capítulo anterior" : "Previous chapter") + '](/' + chapter.lang + '/' + previous.slug + '/)');
  if (next) nav.push('[' + (chapter.lang === "es" ? "Capítulo siguiente" : "Next chapter") + ' →](/' + chapter.lang + '/' + next.slug + '/)');
  const navBlock = nav.length ? "\n\n---\n\n" + nav.join(" · ") + "\n" : "";
  const page = frontMatter[0] + notice + body + navBlock;
  await mkdir(resolve(outputRoot, chapter.lang), { recursive: true });
  await writeFile(resolve(outputRoot, chapter.lang, chapter.slug + ".md"), page, "utf8");
}

for (const lang of ["es", "en"]) {
  const landing = lang === "es"
    ? '---\ntitle: "Vista previa de aprendizaje"\n---\n\n# TRANSFORMATIONAL VALUE — Vista previa de los capítulos 1–3\n\n:::caution[PREVIEW EDITORIAL PRIVADA — NO PUBLICADA]\nVista local y temporal. Los manuscritos canónicos siguen en GitHub; esta preview no es una edición pública.\n:::\n\nEsta preview reúne los tres primeros capítulos en español e inglés para evaluar la lectura secuencial, la navegación bilingüe y los recursos enlazados.\n\n- [1. Pensar en sistemas](./chapter-01/)\n- [2. La transformación como capacidad del sistema](./chapter-02/)\n- [3. El espacio de transformaciones accesibles](./chapter-03/)\n'
    : '---\ntitle: "Learning preview"\n---\n\n# TRANSFORMATIONAL VALUE — Chapters 1–3 preview\n\n:::caution[PRIVATE EDITORIAL PREVIEW — NOT PUBLISHED]\nTemporary local preview. Canonical manuscripts remain in GitHub; this is not a public edition.\n:::\n\nThis preview brings together the first three chapters in Spanish and English to assess sequential reading, bilingual navigation and linked resources.\n\n- [1. Thinking in Systems](./chapter-01/)\n- [2. Transformation as a System Capability](./chapter-02/)\n- [3. The Space of Accessible Transformations](./chapter-03/)\n';
  await writeFile(resolve(outputRoot, lang, "index.md"), landing, "utf8");
}

console.log("Prepared six paired chapter pages (TV-CH-01–03), their linked Markdown resources and the existing bilingual diagram assets.");
