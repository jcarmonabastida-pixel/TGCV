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
        'From possibilities to value',
        'From exploration to practice',
        'Discover TGCV',
      ]);
    }
    await expect(page.locator('.hero__actions a')).toHaveText(en ? ['Explore the programme', 'Try the demonstrator'] : ['Explora el programa', 'Prueba el demostrador']);
    const destination = en ? '/en/experiment/' : '/experimenta/';
    const heroDemo = page.locator('.hero__actions').getByRole('link', { name: en ? 'Try the demonstrator' : 'Prueba el demostrador', exact: true });
    const cardDemo = page.locator('.discover').getByRole('link', { name: en ? 'Try the demonstrator' : 'Prueba el demostrador', exact: true });
    await expect(heroDemo).toHaveAttribute('href', destination);
    await expect(cardDemo).toHaveAttribute('href', destination);
    await expect(page.getByRole('main').locator('a[href="' + destination + '"]')).toHaveCount(2);
    await expect(page.locator('.discover__item').filter({ has: page.getByRole('heading', { name: en ? 'Experiment' : 'Experimenta', exact: true }) }).locator('.discover__description')).toHaveText(en ? 'Work with system models and explore use cases.' : 'Trabaja con modelos de sistemas y explora casos de uso.');
    const actions = page.locator('main a');
    await expect(actions).toHaveCount(13);
    const concepts = page.locator('.concepts__title a');
    await expect(concepts).toHaveCount(4);
    for (const [i, slug] of ['systems-thinking', 'systems-engineering', 'transformational-intelligence', 'value-construction'].entries()) {
      await expect(concepts.nth(i)).toHaveAttribute('href', path + 'library/foundations/' + slug + '/');
    }
    for (const link of await actions.all()) {
      if (await link.evaluate(el => !!el.closest('.concepts__title'))) continue;
      if (await link.getAttribute('data-moi-link') !== null) {
        await expect(link).toHaveAttribute('href', path + 'library/research/opportunities/#_top');
        continue;
      }
      if (['Prueba el demostrador', 'Try the demonstrator'].includes((await link.innerText()).trim())) {
        await expect(link).toHaveAttribute('href', en ? '/en/experiment/' : '/experimenta/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      if (
        /^(Conoce la investigación|Explore the research)$/.test((await link.innerText()).trim())
      ) {
        await expect(link).toHaveAttribute('href', en ? '/en/investigate/' : '/investiga/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      if (
        /^(Explora el programa|Explore the programme|Descubre la propuesta|Discover the proposition)$/.test(
          (await link.innerText()).trim(),
        )
      ) {
        await expect(link).toHaveAttribute('href', en ? '/en/explore/' : '/explora/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      if (/^(Aprende sus fundamentos|Learn their foundations|Explora los contenidos|Explore the content)$/.test((await link.innerText()).trim())) {
        await expect(link).toHaveAttribute('href', en ? '/en/learn/' : '/aprende/');
        await expect(link).not.toHaveAttribute('aria-description', /.+/);
        continue;
      }
      await expect(link).toHaveText(en ? 'Find out how to participate' : 'Conoce cómo participar');
      await expect(link).toHaveAttribute('href', en ? '/en/connect/' : '/conecta/');
      await expect(link).toHaveAccessibleName(/\S/);
      await expect(link).not.toHaveAttribute('aria-description', /.+/);
    }
    await expect(
      page.locator('.possibilities__preview,.social-links'),
    ).toHaveCount(0);
    await expect(page.locator('footer .header__identity')).toHaveAttribute('href', path);
    // DEC-WEB-FOOTER-NAV-001: five operational primary links; legal drafts
    // remain excluded from this ordinary/isolated-book build.
    const footerLinks = page.locator('footer a:not(.header__identity)');
    const footerDestinations = en
      ? ['/en/explore/', '/en/investigate/', '/en/learn/', '/en/experiment/', '/en/connect/']
      : ['/explora/', '/investiga/', '/aprende/', '/experimenta/', '/conecta/'];
    await expect(footerLinks).toHaveCount(footerDestinations.length);
    for (const [i, href] of footerDestinations.entries()) {
      await expect(footerLinks.nth(i)).toHaveAttribute('href', href);
    }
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
    const learn = page.locator('#primary-navigation').getByRole('link', { name: en ? 'Learn' : 'Aprende', exact: true });
    await expect(learn).toHaveAttribute('href', en ? '/en/learn/' : '/aprende/');
    await learn.focus();
    await expect(learn).toBeFocused();
    if (compact) {
      await page.keyboard.press('Escape');
      await expect(toggle).toBeFocused();
      await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    }
    await page.keyboard.press('Tab');
    if (!compact) {
      await expect(page.locator('#primary-navigation a[href="' + path + (en ? 'experiment/' : 'experimenta/') + '"]')).toBeFocused();
      await page.keyboard.press('Tab');
      await expect(page.locator('#primary-navigation a[href="' + path + (en ? 'connect/' : 'conecta/') + '"]')).toBeFocused();
      await page.keyboard.press('Tab');
    }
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
    const learn = page.locator('#primary-navigation').getByRole('link', { name: path === '/' ? 'Aprende' : 'Learn', exact: true });
    await learn.focus();
    await expect(learn).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.locator('#primary-navigation a[href="' + path + (path === '/' ? 'experimenta/' : 'experiment/') + '"]')).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.locator('#primary-navigation a[href="' + path + (path === '/' ? 'conecta/' : 'connect/') + '"]')).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.locator('.header__languages a')).toBeFocused();
    const action = page.locator('.hero__actions a').first();
    await page.keyboard.press('Tab');
    await expect(page.locator('select[data-tgcv-theme]')).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(action).toBeFocused();
    await expect(toggle).toHaveAttribute('aria-expanded', 'false');
    await page.keyboard.press('Escape');
    await expect(action).toBeFocused();
  });
}
