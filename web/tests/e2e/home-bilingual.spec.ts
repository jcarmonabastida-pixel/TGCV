import { expect, test } from '@playwright/test';

for (const lang of ['es', 'en']) {
  const en = lang === 'en';
  const path = en ? '/en/' : '/';
  const other = en ? '/' : '/en/';
  test(`Home ${lang} — equivalencia y retorno por teclado`, async ({ page }, info) => {
    const response = await page.goto(path);
    expect(response?.status()).toBe(200);
    await expect(page).toHaveTitle('TGCV');
    await expect(page.locator('html')).toHaveAttribute('lang', lang);
    await expect(page.locator('meta[name=description]')).toHaveAttribute(
      'content',
      en ? /^A programme of applied research/ : /^Un programa de investigación/,
    );
    for (const [locale, href] of Object.entries({ es: '/', en: '/en/' })) {
      await expect(page.locator(`link[rel=alternate][hreflang=${locale}]`)).toHaveAttribute(
        'href',
        href,
      );
    }
    await expect(page.getByRole('banner').locator('.header__identity')).toHaveAttribute(
      'href',
      path,
    );
    await expect(page.locator('main h1')).toHaveCount(1);
    if (en) {
      await expect(page.locator('main h1, main h2')).toHaveText([
        /Unlock new possibilities\.\s*Build value\./,
        'The potential of systems',
        'Four complementary concepts',
        'From possibilities to value.',
        'From exploration to practice',
        'Discover TGCV',
      ]);
      await expect(page.locator('.hero__actions a')).toHaveText([
        'Explore the programme',
        'View the demo',
      ]);
    }
    const actions = page.locator('main a');
    await expect(actions).toHaveCount(8);
    for (const link of await actions.all()) {
      if (
        /^(Conocer la investigación|Explore the research)$/.test((await link.innerText()).trim())
      ) {
        await expect(link).toHaveAttribute('href', en ? '/en/investigate/' : '/investiga/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      if (
        /^(Explorar el programa|Explore the programme|Descubrir la propuesta|Discover the proposition)$/.test(
          (await link.innerText()).trim(),
        )
      ) {
        await expect(link).toHaveAttribute('href', en ? '/en/explore/' : '/explora/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      await expect(link).toHaveAttribute('href', path);
      await expect(link).toHaveAccessibleName(/\S/);
      await expect(link).toHaveAccessibleDescription(/pending|pendiente/);
    }
    await expect(
      page.locator('.possibilities__preview,footer a:not(.header__identity),.social-links'),
    ).toHaveCount(0);
    await expect(page.locator('footer .header__identity')).toHaveAttribute('href', path);
    await expect(page.locator('main img, .concepts__item > svg')).toHaveCount(6);
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all(
        [...document.images].map((img) => {
          img.loading = 'eager';
          return img.decode();
        }),
      );
    });
    await info.attach(`home-${lang}.png`, {
      body: await page.screenshot({ fullPage: true, animations: 'disabled' }),
      contentType: 'image/png',
    });
    const toggle = page.locator('.header__toggle');
    const compact = await toggle.isVisible();
    if (compact) {
      await toggle.press('Enter');
      await expect(toggle).toHaveAccessibleName(
        en ? 'Close navigation menu' : 'Cerrar menú de navegación',
      );
    }
    const summary = page.locator('.header__dropdown summary');
    await expect(summary).toHaveAccessibleName(
      en ? 'Show Learn options' : 'Mostrar opciones de Aprende',
    );
    await summary.press('Enter');
    await expect(page.locator('.header__submenu')).toBeVisible();
    await page.keyboard.press('Escape');
    await expect(summary).toBeFocused();
    if (compact) {
      await page.keyboard.press('Escape');
      await expect(toggle).toBeFocused();
    }
    await page.keyboard.press('Tab');
    const pair = page.locator('.header__languages a');
    await expect(pair).toBeFocused();
    await expect(pair).toHaveCSS('outline-style', 'solid');
    await expect(pair).toHaveAccessibleName(en ? 'ES — Español' : 'EN — English');
    await expect(pair).toHaveAttribute('hreflang', en ? 'es' : 'en');
    await pair.press('Enter');
    await expect(page).toHaveURL(other);
    await expect(page.locator('html')).toHaveAttribute('lang', en ? 'es' : 'en');
    await pair.click();
    await expect(page).toHaveURL(path);
  });
}

for (const path of ['/', '/en/']) {
  test(`Home ${path} — salir del menú con Tab conserva el foco`, async ({ page }) => {
    await page.goto(path);
    const toggle = page.locator('.header__toggle');
    if (await toggle.isVisible()) await toggle.press('Enter');
    const summary = page.locator('.header__dropdown summary');
    await summary.press('Enter');
    await expect(page.locator('.header__submenu')).toBeVisible();
    await page.keyboard.press('Tab');
    await expect(page.locator('.header__languages a')).toBeFocused();
    await expect(page.locator('.header__submenu')).toBeHidden();
    await page.keyboard.press('Tab');
    const action = page.locator('.hero__actions a').first();
    await expect(action).toBeFocused();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await page.keyboard.press('Escape');
    await expect(action).toBeFocused();
  });
}
