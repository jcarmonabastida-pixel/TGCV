import { expect, test } from '@playwright/test';

const chapters = Array.from({ length: 6 }, (_, index) => 'part-01/ch-0' + (index + 1) + '/');
const routes = ['', 'contents/', 'part-01/', ...chapters, 'part-01/synthesis/', 'glossary/', 'references/'];

for (const lang of ['es', 'en'] as const) {
  const es = lang === 'es';
  const base = (es ? '' : '/en') + '/library/book/';
  const otherBase = (es ? '/en' : '') + '/library/book/';

  test('Libro · acceso real desde Aprende, índice, búsqueda y cambio de idioma ' + lang, async ({ page }) => {
    test.setTimeout(60_000);
    expect((await page.goto(es ? '/aprende/' : '/en/learn/'))?.status()).toBe(200);
    const link = page.locator('main a[href="' + base + '"]');
    await expect(link).toHaveCount(1);
    await link.click();
    await expect(page).toHaveURL(base);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('html')).toHaveAttribute('data-tgcv-book', '');
    await expect(page.locator('.book-cover .book-hero h1')).toContainText(es ? 'Valor' : 'Transformational');
    await expect(page.locator('.book-cover .book-tile')).toHaveCount(6);
    await page.locator('.book-cover a[href="' + base + 'contents/"]').first().click();
    await expect(page).toHaveURL(base + 'contents/');
    const index = page.locator('.book-index');
    await expect(index.locator('details')).toHaveCount(6);
    await expect(index.locator('details[open]')).toHaveCount(0);
    const expand = page.getByRole('button', { name: es ? 'Expandir todos' : 'Expand all', exact: true });
    await expand.press('Enter');
    await expect(index.locator('details[open]')).toHaveCount(6);
    await expect(index.locator('li a')).toHaveCount(56);
    await index.locator('details').first().locator('a[href="' + base + chapters[0] + '"]').click();
    await expect(page).toHaveURL(base + chapters[0]);
    await expect(page.locator('h1#_top')).toContainText(es ? 'Pensar en sistemas' : 'Thinking in Systems');
    const trigger = page.locator('.tgcv-document-tools button[data-open-modal]');
    await trigger.press('Enter');
    const dialog = page.locator('dialog[open]');
    await expect(dialog).toBeVisible();
    await dialog.locator('input').first().fill(es ? 'Pensar en sistemas' : 'Thinking in Systems');
    const result = dialog.locator('a[href*="' + base + chapters[0] + '"]').first();
    await expect(result).toBeVisible({ timeout: 15_000 });
    const destination = new URL((await result.getAttribute('href'))!, page.url());
    expect(destination.pathname).toBe(base + chapters[0]);
    await result.click();
    await expect(page).toHaveURL(destination.href);
    await expect(page.locator('h1#_top')).toContainText(es ? 'Pensar en sistemas' : 'Thinking in Systems');
    await page.locator('.tgcv-starlight-header .header__languages a[hreflang]').click();
    await expect(page).toHaveURL(new RegExp(otherBase + chapters[0] + '(?:#.*)?$'));
    await expect(page.locator('html')).toHaveAttribute('lang', es ? 'en' : 'es');
  });

  test('Libro · inventario renderizado en preview, destinos y anclas internos ' + lang, async ({ page }) => {
    test.setTimeout(150_000);
    const errors: string[] = [];
    page.on('pageerror', error => errors.push(error.message));
    // Each locale has 12 book routes: cover, contents, part introduction, six chapters, synthesis, glossary, references.
    const targets = new Map<string, Set<string>>();
    const inbound = new Set<string>();
    const canonicalPath = (path: string) => path.replace(/\/?$/, '/');
    for (const route of routes) {
      expect((await page.goto(base + route))?.status(), base + route).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      await expect(page.locator('html')).toHaveAttribute('data-tgcv-book', '');
      const main = page.locator('.sl-markdown-content');
      await expect(main).toBeVisible();
      // Audit every link inside the book content plus real links to this locale's
      // book in Starlight navigation (including the cover, not linked by the prose).
      const contentLinks = await main.locator('a[href]').evaluateAll(nodes => nodes.map(a => (a as HTMLAnchorElement).href));
      const navigationLinks = await page.locator('a[href]').evaluateAll((nodes, root) =>
        nodes.map(a => (a as HTMLAnchorElement).href).filter(href => {
          const url = new URL(href);
          return url.origin === location.origin && url.pathname.replace(/\/?$/, '/').startsWith(root);
        }), base);
      await expect(main.locator('a[href*="references/references.yml"]')).toHaveCount(0);
      for (const href of [...new Set([...contentLinks, ...navigationLinks])]) {
        const url = new URL(href, page.url());
        if (url.origin !== new URL(page.url()).origin) continue;
        const key = url.pathname + url.search;
        if (canonicalPath(url.pathname) !== canonicalPath(new URL(page.url()).pathname)) {
          inbound.add(canonicalPath(url.pathname));
        }
        const anchors = targets.get(key) ?? new Set<string>();
        if (url.hash.length > 1) anchors.add(decodeURIComponent(url.hash.slice(1)));
        targets.set(key, anchors);
      }
    }
    // A numeric count could be satisfied by an accidental or broken URL.
    // Instead require a real cross-page link to every admitted book route.
    expect(routes.map(route => base + route).filter(path => !inbound.has(path)), 'Book routes without inbound navigation').toEqual([]);
    const failures: string[] = [];
    for (const [url, anchors] of targets) {
      const response = await page.request.get(url);
      if (!response.ok()) { failures.push(url + ' HTTP ' + response.status()); continue; }
      if (anchors.size) {
        const missing = await page.evaluate(({ html, ids }) => {
          const doc = new DOMParser().parseFromString(html, 'text/html');
          return ids.filter(id => !doc.getElementById(id));
        }, { html: await response.text(), ids: [...anchors] });
        failures.push(...missing.map(id => url + '#' + id));
      }
    }
    expect(failures).toEqual([]);
    expect(errors).toEqual([]);
  });

  test('Libro · glosario y referencias consultables ' + lang, async ({ page }) => {
    test.setTimeout(45_000);
    for (const [route, count] of [['glossary/', 43], ['references/', 35]] as const) {
      expect((await page.goto(base + route))?.status()).toBe(200);
      const search = page.locator('.book-search input[type=search]');
      await expect(search).toBeVisible();
      const status = page.locator('.sl-markdown-content [role=status]');
      await expect(status).toHaveText(count + ' / ' + count);
      const entries = page.locator('.sl-markdown-content a[data-book-entry="'+route.slice(0,-1)+'"]');
      await expect(entries).toHaveCount(count);
      const hidden = page.locator('.sl-markdown-content [data-book-filter-item][hidden]');
      // A real query must exclude some entries and preserve at least one match.
      const query = route === 'glossary/' ? await entries.evaluateAll(nodes => {
        const ids = new Set(nodes.map(n => n.id));
        const labels = [...document.querySelectorAll('.sl-markdown-content li a[href^="#"]')]
          .filter(a => ids.has(a.getAttribute('href')!.slice(1)))
          .map(a => a.textContent!.trim()).filter(Boolean).sort((a, b) => b.length - a.length);
        return labels[0];
      }) : 'Meadows';
      expect(query).toBeTruthy();
      await search.fill(query);
      await expect.poll(async () => Number((await status.textContent())?.split(' / ')[0])).toBeGreaterThan(0);
      await expect.poll(async () => Number((await status.textContent())?.split(' / ')[0])).toBeLessThan(count);
      expect(await hidden.count()).toBeGreaterThan(0);
      await search.fill('zzzz-no-match-98765');
      await expect(status).toHaveText('0 / ' + count);
      expect(await entries.evaluateAll(nodes => nodes.every(n => !!n.closest('[data-book-filter-item][hidden]')))).toBe(true);
      await search.fill('');
      await expect(status).toHaveText(count + ' / ' + count);
      await expect(hidden).toHaveCount(0);
    }
  });

  for (const theme of ['light', 'dark'] as const) {
    test('Libro · figuras y recursos didácticos ' + lang + ' ' + theme, async ({ page }, info) => {
      test.setTimeout(120_000);
      await page.addInitScript(value => localStorage.setItem('starlight-theme', value), theme);
      expect((await page.goto(base + chapters[0]))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await page.evaluate(() => document.fonts.ready);
      const main = page.locator('.sl-markdown-content');
      await expect.poll(() => main.locator('table').evaluateAll(tables => tables.filter(t => t.clientWidth > 0 && t.scrollWidth > t.clientWidth).every(t => t.getAttribute('tabindex') === '0'))).toBe(true);
      for (const table of await main.locator('table[tabindex="0"]').all()) {
        await table.focus();
        await expect(table).toBeFocused();
      }
      const language = page.locator('.tgcv-starlight-header .header__languages a[hreflang]');
      if ((page.viewportSize()?.width ?? 0) <= 480) {
        const box = await language.boundingBox();
        expect(box).not.toBeNull();
        expect(box!.width).toBeGreaterThanOrEqual(24);
        expect(box!.height).toBeGreaterThanOrEqual(24);
      }
      const figures = main.locator('img[src*="/assets/book/"]');
      await expect(figures).toHaveCount(11);
      for (const image of await figures.all()) {
        await expect(image).toHaveAttribute('src', theme === 'dark' ? /\.dark\.svg$/ : /(?<!\.dark)\.svg$/);
        await expect(image).toHaveAttribute('alt', /\S/);
        await image.scrollIntoViewIfNeeded();
        await expect.poll(() => image.evaluate((img: HTMLImageElement) => img.complete && img.naturalWidth > 0)).toBe(true);
      }
      const zoom = main.locator('button.book-zoom').first();
      await zoom.press('Enter');
      const viewer = page.locator('dialog.book-viewer[open]');
      await expect(viewer).toBeVisible();
      await viewer.getByRole('button', { name: es ? 'Ampliar' : 'Zoom in', exact: true }).click();
      await expect(viewer.locator('img')).toHaveCSS('max-width', 'none');
      await page.keyboard.press('Escape');
      await expect(viewer).toHaveCount(0);
      await expect(zoom).toBeFocused();
      await main.locator('h2,h3').first().scrollIntoViewIfNeeded();
      await info.attach('chapter01-' + lang + '-' + theme + '.png', { body: await page.screenshot({ animations: 'disabled' }), contentType: 'image/png' });

      expect((await page.goto(base + chapters[1]))?.status()).toBe(200);
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      const solution = page.locator('details.book-solution').first();
      await expect(solution).toBeVisible();
      await expect(solution).not.toHaveAttribute('open', '');
      const summary = solution.locator('summary');
      await summary.press('Enter');
      await expect(solution).toHaveAttribute('open', '');
      await expect(solution.locator('.book-solution-body')).toBeVisible();
      await info.attach('worked-solution-' + lang + '-' + theme + '.png', { body: await page.screenshot({ animations: 'disabled' }), contentType: 'image/png' });
      await summary.press('Space');
      await expect(solution).not.toHaveAttribute('open', '');
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(1);
    });
  }
}
