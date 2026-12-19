import { expect, test } from '@playwright/test';
import { collaborationAccents, connectContent, participationAccents, participationContent } from '../../src/lib/connect-content';
import { connectRoutes, contributionRoutes, participationRoutes, homeRoutes, investigateRoutes, learnRoutes, site } from '../../src/lib/site-navigation';

for (const lang of ['es', 'en'] as const) {
  const path = connectRoutes[lang];
  const other = connectRoutes[lang === 'es' ? 'en' : 'es'];
  const t = connectContent[lang];
  const ecosystem = participationContent[lang];
  test('PT1.6 Conecta · copy, Hero, iconografía y límites ' + lang, async ({ page }) => {
    expect((await page.goto(path))?.status()).toBe(200);
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page).toHaveTitle(t.label + ' · TGCV');
    await expect(page.locator('meta[name=description]')).toHaveAttribute('content', t.lead);
    for (const [locale, href] of Object.entries(connectRoutes)) {
      await expect(page.locator('link[rel=alternate][hreflang=' + locale + ']')).toHaveAttribute('href', href);
    }
    await expect(page.locator('#primary-navigation a[aria-current=page]')).toHaveAttribute('href', path);
    await expect(page.locator('main h1')).toHaveText(t.hero);
    await expect(page.locator('main h2')).toHaveText([ecosystem.title, t.programme, t.participation, t.contribute, t.contact]);
    const hero = page.locator('.hero-media img');
    await expect(hero).toHaveAttribute('src', '/images/hero-conecta.webp');
    await expect(hero).toHaveAttribute('alt', '');
    await expect(hero).toHaveJSProperty('naturalWidth', 1774);
    await expect(hero).toHaveJSProperty('naturalHeight', 887);
    await expect(page.locator('.principle h4')).toHaveText(t.principles.map(([title]) => title));
    await expect(page.locator('.mode h3')).toHaveText(t.modes.map(([title]) => title));
    await expect(page.locator('.mode p')).toHaveText(t.modes.map(([, detail]) => detail));
    await expect(page.locator('.step h3')).toHaveText(t.steps.map(([title]) => title));
    const icons = page.locator('.mode-icon svg');
    await expect(icons).toHaveCount(4);
    for (const icon of await icons.all()) {
      await expect(icon).toHaveAttribute('aria-hidden', 'true');
      await expect(icon).toHaveCSS('width', '36px');
      await expect(icon).toHaveCSS('height', '36px');
    }
    expect(new Set(await icons.locator('path').evaluateAll(nodes => nodes.map(n => n.getAttribute('d')))).size).toBe(4);
    await expect(page.locator('.guide-status')).toHaveCount(0);
    await expect(page.locator('.contribute a')).toHaveAttribute('href', participationRoutes[lang]);
    await expect(page.locator('main form, .contact [action], .contact [name]')).toHaveCount(0);
    await expect(page.locator('#contact-status')).toHaveText(t.pending);
    await expect(page.locator('.contact fieldset')).toHaveJSProperty('disabled', true);
    const controls = page.locator('.contact :is(input,textarea,select,button)');
    await expect(controls).toHaveCount(6);
    for (const control of await controls.all()) await expect(control).toBeDisabled();
    await expect(page.locator('.send')).toHaveText(t.send);
    const cta = page.getByRole('main').getByRole('link', { name: t.heroLink, exact: true });
    await expect(cta).toHaveAttribute('href', '#ecosystem');
    await cta.press('Enter');
    await expect(page).toHaveURL(path + '#ecosystem');
    await expect(page.locator('#ecosystem')).toBeVisible();
    await page.locator('header a[hreflang]').click();
    await expect(page).toHaveURL(other);
  });
  test('PT2.5 Conecta · recorridos y ecosistema ' + lang, async ({ page }) => {
    await page.goto(path);
    await expect(page.locator('.way h3')).toHaveText(ecosystem.ways.map(w => w.title));
    await expect(page.locator('.ecosystem-node')).toHaveCount(5);
    for (const [i, w] of ecosystem.ways.entries()) {
      const way = page.locator('.way').nth(i);
      await expect(way).toHaveAttribute('data-accent', participationAccents[w.id]);
      await expect(way.locator('a')).toHaveAttribute('href', participationRoutes[lang] + '#participation-' + w.id);
    }
    for (const [i, n] of ecosystem.nodes.entries()) {
      const button = page.locator('.ecosystem-node').nth(i);
      await button.press('Enter');
      await expect(button).toHaveAttribute('aria-pressed', 'true');
      await expect(page.locator('.ecosystem-node[aria-pressed=true]')).toHaveCount(1);
      const summary = page.locator('.node-summary-item:visible');
      await expect(summary).toHaveCount(1);
      await expect(summary.locator('h3')).toHaveText(n.title);
      await expect(summary).toHaveAttribute('data-accent', participationAccents[n.id]);
      await expect(summary.locator('a')).toHaveAttribute('href', participationRoutes[lang] + '#participation-' + n.id);
    }
    await page.locator('.node-summary-item:visible a').click();
    await expect(page).toHaveURL(participationRoutes[lang] + '#participation-learning');
    for (const item of [...ecosystem.ways, ...ecosystem.nodes]) {
      const heading = page.locator('#participation-' + item.id);
      await expect(heading).toHaveText(item.title);
      await expect(heading).toHaveAttribute('data-accent', participationAccents[item.id]);
    }
    const principles = page.locator('.sl-markdown-content p.tgcv-participation-principle');
    await expect(principles).toHaveText(ecosystem.ways.map(w => w.return));
    for (const principle of await principles.all()) {
      await expect(principle).toBeVisible();
      await expect(principle).toHaveCSS('border-inline-start-width', '3px');
    }
    for (const [i, accent] of collaborationAccents.entries()) {
      await expect(page.locator('.tgcv-participation-areas li').nth(i)).toHaveAttribute('data-accent', accent);
    }
    await page.locator('.sl-markdown-content a[href="' + contributionRoutes[lang] + '"]').click();
    await expect(page).toHaveURL(contributionRoutes[lang]);
    await expect(page.locator('.sl-markdown-content h3 .tgcv-guide-icon')).toHaveCount(4);
    await expect(page.locator('.sl-markdown-content h2 .tgcv-guide-icon')).toHaveCount(5);
    await expect(page.locator('.sl-markdown-content a[href="' + path + '"]')).toBeVisible();
    for (const source of [participationRoutes[lang], contributionRoutes[lang]]) {
      // Verify a fresh HTTP request independently of the browser cache.
      const fresh = await page.request.get(source, { headers: { 'cache-control': 'no-cache' } });
      expect(fresh.status()).toBe(200);
      // A revisited document may legitimately return 304 (not modified).
      const response = await page.goto(source);
      expect([200, 304]).toContain(response?.status());
      await expect(page).toHaveURL(source);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      if (source === participationRoutes[lang]) {
        await expect(page.locator('#participation-contribute')).toHaveText(ecosystem.ways[0].title);
        await expect(page.locator('.sl-markdown-content p.tgcv-participation-principle')).toHaveText(ecosystem.ways.map(w => w.return));
      } else {
        await expect(page.locator('.sl-markdown-content h3 .tgcv-guide-icon')).toHaveCount(4);
        await expect(page.locator('.sl-markdown-content h2 .tgcv-guide-icon')).toHaveCount(5);
      }
      expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)).toBe(true);
    }
  });
  test('PT1.6 Conecta · enlaces entrantes ' + lang, async ({ page }) => {
    const home = lang === 'es' ? 'Conoce cómo participar' : 'Find out how to participate';
    const participate = lang === 'es' ? 'Participa →' : 'Take part →';
    for (const [source, label] of [[homeRoutes[lang], home], [investigateRoutes[lang], participate], [learnRoutes[lang], participate]]) {
      await page.goto(source);
      const link = page.getByRole('main').getByRole('link', { name: label, exact: true });
      await expect(link).toHaveAttribute('href', path);
      await link.press('Enter');
      await expect(page).toHaveURL(path);
    }
    // Shared Astro/Starlight header and footer expose the same localized pair.
    for (const source of [homeRoutes[lang], homeRoutes[lang] + 'library/foundations/']) {
      await page.goto(source);
      const header = page.locator('#primary-navigation');
      const toggle = page.locator('.header__toggle');
      if (await toggle.isVisible()) await toggle.click();
      const link = header.getByRole('link', { name: site[lang].navigation.connect, exact: true });
      await expect(link).toHaveAttribute('href', path);
      const footer = page.locator('.footer').getByRole('link', { name: site[lang].navigation.connect, exact: true });
      await expect(footer).toHaveAttribute('href', path);
      await link.press('Enter');
      await expect(page).toHaveURL(path);
    }
  });
  test('PT1.6 Conecta · composición responsive ' + lang, async ({ page }, info) => {
    await page.goto(path);
    await page.evaluate(() => document.fonts.ready);
    const width = page.viewportSize()!.width;
    const boxes = await page.locator('.mode').evaluateAll(nodes => nodes.map(el => el.getBoundingClientRect().toJSON()));
    expect(boxes).toHaveLength(4);
    expect(boxes.filter(r => Math.abs(r.top - boxes[0].top) < 1)).toHaveLength(width <= 640 ? 1 : width <= 1024 ? 2 : 4);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await info.attach('conecta-' + lang + '.png', { body: await page.screenshot({fullPage:true, animations:'disabled'}), contentType:'image/png' });
  });
}
