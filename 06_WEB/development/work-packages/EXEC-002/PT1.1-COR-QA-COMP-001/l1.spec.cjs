const { test, expect } = require("../web/node_modules/@playwright/test");
const { AxeBuilder } = require("../web/node_modules/@axe-core/playwright");
const { createHash } = require("node:crypto");
const { rows } = require("./matrix.cjs");
const names = {
  es: "TGCV Transformaciones Generativas y Construcción de Valor",
  en: "TGCV Generative Transformations and Value Construction",
};
const assets = {
  "/favicon.svg": [
    "image/svg+xml",
    "8e314c35b5229f64e72489083a321346fd6d9d423dc913694c3ede3ab7b0c76c",
  ],
  "/favicon.ico": [
    "image/x-icon|image/vnd.microsoft.icon",
    "9d6a1b15c557f15e88f35e60c2ca77643948dc1b6b1a253ec08df42b046ea79d",
  ],
  "/apple-touch-icon.png": [
    "image/png",
    "095fb2456115129471d06ce91577169fb564ae77c201be7b766c63f43af48aec",
  ],
  "/icons/monograma-negativo.svg": [
    "image/svg+xml",
    "8a4c12c4dd94c2d6963cec1ad0b79992fd41a32bd57e027e2e58195eff2f4d75",
  ],
};
assets["/icons/monograma-color.svg"] = assets["/favicon.svg"];
async function tab(page, target) {
  for (let i = 0; i < 24; i++) {
    await page.keyboard.press("Tab");
    if (await target.evaluate((el) => document.activeElement === el)) {
      await expect(target).toBeInViewport();
      expect(
        await target.evaluate(
          (el) =>
            el.matches(":focus-visible") &&
            (getComputedStyle(el).outlineStyle !== "none" ||
              getComputedStyle(el).boxShadow !== "none"),
        ),
      ).toBe(true);
      return;
    }
  }
  throw Error("Tab no alcanza el control");
}
for (const row of rows)
  test.describe(row.id, () => {
    const { width, height, lang, theme, url, site, kind, id } = row;
    const sl = site === "SL";
    test.use({ viewport: { width, height }, colorScheme: theme });
    test("L1", async ({ page, browser, browserName }, info) => {
      let seq = 0;
      async function save(name, bytes, contentType) {
        const path = info.outputPath(String(++seq) + "-" + name);
        await require("node:fs/promises").writeFile(path, bytes);
        await info.attach(name, { path, contentType });
      }
      const json = (name, data) =>
        save(name + ".json", JSON.stringify(data), "application/json");
      const shot = async (name, fullPage = false) =>
        save(
          name + ".png",
          await page.screenshot({ fullPage, animations: "disabled" }),
          "image/png",
        );
      const errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      page.on("response", (r) => {
        if (r.status() >= 400 && r.request().resourceType() !== "document")
          errors.push(r.url());
      });
      const brand = page.locator(".header__identity");
      const ready = async () =>
        page.evaluate(async () => {
          await document.fonts.ready;
          await Promise.all(
            [...document.images].map((i) => {
              i.loading = "eager";
              return i.decode();
            }),
          );
        });
      const geometry = async (w, t) => {
        await ready();
        if (sl)
          await expect(page.locator("html")).toHaveAttribute("data-theme", t);
        await expect(brand.locator("img:visible")).toHaveAttribute(
          "alt",
          "TGCV",
        );
        await expect(brand).toHaveAccessibleName(names[lang]);
        await expect(
          page
            .getByRole("banner")
            .getByRole("link", { name: names[lang], exact: true }),
        ).toHaveCount(1);
        await expect(brand).toHaveAttribute(
          "href",
          lang === "es" ? "/" : "/en/",
        );
        const img = brand.locator("img:visible");
        await expect(img).toHaveCount(1);
        await expect(img).toHaveAttribute(
          "src",
          "/icons/monograma-" +
            (sl && t === "dark" ? "negativo" : "color") +
            ".svg",
        );
        const size = w > 1024 ? 64 : 48;
        const rect = await img.boundingBox();
        expect([rect.width, rect.height]).toEqual([size, size]);
        await expect(img).toBeInViewport({ ratio: 1 });
        await expect(brand.locator(".header__descriptor")).toHaveCSS(
          "font-family",
          /IBM Plex Sans/,
        );
        const dims = await page.evaluate(() => {
          const box = (e) => {
            const { x, y, right, bottom, width, height } =
              e.getBoundingClientRect();
            return { x, y, right, bottom, width, height };
          };
          const list = (s) =>
            Array.from(document.querySelectorAll(s), box).filter(
              (r) => r.width && r.height,
            );
          return {
            width: innerWidth,
            overflow: document.documentElement.scrollWidth - innerWidth,
            parts: list(
              ".header__identity img,.header__separator,.header__descriptor",
            ),
            controls: list(
              ".header__identity,.header__toggle,.header__languages,site-search button[data-open-modal],starlight-theme-select select",
            ),
            header: box(document.querySelector("header")),
            font: document.fonts.check('500 13px "IBM Plex Sans"'),
          };
        });
        await json("geometry-" + w + "-" + t, dims);
        expect(dims.width).toBe(w);
        expect(dims.overflow).toBeLessThanOrEqual(0);
        expect(dims.font).toBe(true);
        const [logo, sep, desc] = dims.parts;
        expect(sep.height).toBeGreaterThan(sep.width);
        expect(logo.right).toBeLessThan(sep.x);
        expect(sep.right).toBeLessThan(desc.x);
        for (const [i, a] of dims.controls.entries()) {
          expect(
            a.x >= 0 &&
              a.right <= w + 0.5 &&
              a.bottom <= dims.header.bottom + 0.5,
          ).toBe(true);
          for (const b of dims.controls.slice(i + 1))
            expect(
              a.right <= b.x ||
                b.right <= a.x ||
                a.bottom <= b.y ||
                b.bottom <= a.y,
            ).toBe(true);
        }
      };
      const audit = async (state) => {
        const a = await new AxeBuilder({ page })
          .withTags([
            "wcag2a",
            "wcag2aa",
            "wcag21a",
            "wcag21aa",
            "wcag22a",
            "wcag22aa",
          ])
          .analyze();
        await json("axe-" + state, a);
        expect.soft(a.violations).toEqual([]);
        expect
          .soft(
            a.incomplete.filter(
              (x) =>
                [
                  "aria-prohibited-attr",
                  "label-content-name-mismatch",
                ].includes(x.id) ||
                x.nodes.some(
                  (n) =>
                    /header__languages/.test(JSON.stringify(n.target)) &&
                    ["critical", "serious"].includes(n.impact),
                ),
            ),
          )
          .toEqual([]);
        expect
          .soft([...a.passes, ...a.inapplicable].map((x) => x.id))
          .toContain("aria-prohibited-attr");
      };
      const response = await page.goto(url);
      const actual = await page.evaluate(() => ({
        lang: document.documentElement.lang,
        dark: matchMedia("(prefers-color-scheme: dark)").matches,
        width: innerWidth,
        height: innerHeight,
        url: location.pathname,
      }));
      await json("execution", {
        row,
        actual,
        browserName,
        version: browser.version(),
        status: response.status(),
        sha: process.env.L1_SHA,
        run: process.env.GITHUB_RUN_ID,
        attempt: process.env.GITHUB_RUN_ATTEMPT,
      });
      expect(browserName).toBe(row.engine);
      expect(actual).toEqual({
        lang,
        dark: theme === "dark",
        width,
        height,
        url,
      });
      expect(sl ? [200, 404] : [200]).toContain(response.status());
      if (sl) await expect(page.locator("main h1")).toContainText("404");
      await geometry(width, theme);
      if (!sl) {
        const hero = await page.locator(".hero").boundingBox();
        await json("hero", hero);
      }
      await shot(id, true);
      if (kind === "core") {
        await shot("fold");
        await audit("initial");
        const links = page.locator(
          'head link[rel~="icon"],head link[rel="apple-touch-icon"]',
        );
        const icons = await links.evaluateAll((xs) =>
          xs.map((x) => x.getAttribute("href")).sort(),
        );
        expect(icons).toEqual([
          "/apple-touch-icon.png",
          "/favicon.ico",
          "/favicon.svg",
        ]);
        await expect(
          page.locator('link[rel="apple-touch-icon"]'),
        ).toHaveAttribute("sizes", "180x180");
        await expect(page.locator('link[href="/favicon.svg"]')).toHaveAttribute(
          "type",
          "image/svg+xml",
        );
        for (const phase of ["cold", "reload"]) {
          if (phase === "reload") {
            await page.reload();
            await geometry(width, theme);
          }
          const log = [];
          for (const [path, [mime, hash]] of Object.entries(assets)) {
            const res = await page.request.get(path, { maxRedirects: 0 });
            const body = await res.body(),
              type = res.headers()["content-type"]?.split(";")[0],
              sha = createHash("sha256").update(body).digest("hex");
            log.push({ path, type, sha, status: res.status() });
            expect.soft(res.status()).toBe(200);
            expect.soft(mime.split("|")).toContain(type);
            expect.soft(sha).toBe(hash);
            if (path.endsWith(".ico"))
              expect
                .soft(
                  Array.from(
                    { length: body.readUInt16LE(4) },
                    (_, i) => body[6 + 16 * i],
                  ).sort((a, b) => a - b),
                )
                .toEqual([16, 24, 32, 48]);
          }
          await json("assets-" + phase, log);
        }
        await tab(page, brand);
        await shot("focus");
        await page.keyboard.press("Shift+Tab");
        await expect(brand).not.toBeFocused();
        await tab(page, brand);
        if (sl) {
          const select = page.locator("starlight-theme-select select"),
            other = theme === "dark" ? "light" : "dark";
          if (await select.isVisible()) await select.selectOption(other);
          else await page.emulateMedia({ colorScheme: other });
          await geometry(width, other);
          await shot("theme");
          await audit("theme");
          const search = page.locator("site-search button[data-open-modal]");
          await expect(search).toBeEnabled();
          await search.click();
          await expect(page.locator("site-search dialog")).toBeVisible();
          await page.keyboard.press("Escape");
          await expect(page.locator("site-search dialog")).not.toBeVisible();
          await brand.press("Enter");
          await expect(page).toHaveURL("http://127.0.0.1:4322/en/");
        } else {
          const toggle = page.locator(".header__toggle"),
            compact = await toggle.isVisible(),
            summary = page.locator("summary");
          if (compact) {
            await tab(page, toggle);
            await page.keyboard.press("Enter");
            await expect(toggle).toHaveAttribute("aria-expanded", "true");
          }
          await tab(page, summary);
          await page.keyboard.press("Enter");
          await expect(page.locator(".header__submenu")).toBeVisible();
          await shot("learn");
          await audit("learn");
          await page.keyboard.press("Escape");
          await expect(summary).toBeFocused();
          if (compact) {
            await page.keyboard.press("Escape");
            await expect(toggle).toBeFocused();
          }
          const link = page.locator(".header__languages a");
          await tab(page, link);
          await expect(link).toHaveAccessibleName(
            lang === "es" ? /^EN/ : /^ES/,
          );
          await page.keyboard.press("Enter");
          await expect(page.locator("html")).toHaveAttribute(
            "lang",
            lang === "es" ? "en" : "es",
          );
        }
      } else {
        await tab(page, brand);
        await shot("focus");
        await page.setViewportSize({ width: height, height: width });
        await geometry(height, theme);
        await page.setViewportSize({ width, height });
        await geometry(width, theme);
      }
      expect(errors).toEqual([]);
    });
  });
