import { expect, test } from '@playwright/test';
import { connectContent } from '../../src/lib/connect-content';
import { connectRoutes, homeRoutes, investigateRoutes, learnRoutes, site } from '../../src/lib/site-navigation';

for (const lang of ['es', 'en'] as const) {
  const path = connectRoutes[lang];
  const other = connectRoutes[lang === 'es' ? 'en' : 'es'];
  const t = connectContent[lang];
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
    await expect(page.locator('main h2')).toHaveText([t.programme, t.participation, t.contribute, t.contact]);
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
    await expect(page.locator('.guide-status')).toHaveText(t.guideStatus);
    await expect(page.locator('.contribute a')).toHaveCount(0);
    await expect(page.locator('main form, .contact [action], .contact [name]')).toHaveCount(0);
    await expect(page.locator('#contact-status')).toHaveText(t.pending);
    await expect(page.locator('.contact fieldset')).toHaveJSProperty('disabled', true);
    const controls = page.locator('.contact :is(input,textarea,select,button)');
    await expect(controls).toHaveCount(6);
    for (const control of await controls.all()) await expect(control).toBeDisabled();
    await expect(page.locator('.send')).toHaveText(t.send);
    const cta = page.getByRole('main').getByRole('link', { name: t.heroLink, exact: true });
    await expect(cta).toHaveAttribute('href', '#participation');
    await cta.press('Enter');
    await expect(page).toHaveURL(path + '#participation');
    await expect(page.locator('#participation')).toBeVisible();
    await page.locator('header a[hreflang]').click();
    await expect(page).toHaveURL(other);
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
