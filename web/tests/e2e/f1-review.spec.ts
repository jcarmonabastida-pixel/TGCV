import { expect, test } from '@playwright/test';
import { available, homeRoutes, sections, site } from '../../src/lib/site-navigation';

const destinations = [homeRoutes, ...sections.map((id) => available[id])];

for (const lang of ['es', 'en'] as const) {
  const other = lang === 'es' ? 'en' : 'es';
  for (const pair of destinations) {
    test('PT1.7 · revisión transversal ' + pair[lang], async ({ page, baseURL }, info) => {
      if (!baseURL) throw new Error('Missing local preview base URL');
      const origin = new URL(baseURL).origin;
      const errors: string[] = [];
      const failedResources: string[] = [];
      const cancelledRequests: { url: string; reason: string; resourceType: string; navigation: boolean }[] = [];
      const counterpart = new URL(pair[other], baseURL).href;
      let languageChangeStarted = false;
      page.on('pageerror', (error) => errors.push(error.message));
      page.on('response', (response) => {
        if (new URL(response.url()).origin === origin && response.status() >= 400) {
          failedResources.push(response.status() + ' ' + response.url());
        }
      });
      page.on('requestfailed', (request) => {
        if (new URL(request.url()).origin !== origin) return;
        const reason = request.failure()?.errorText ?? 'Unknown request failure';
        // Preserve the existing Chromium cancellation handling. For Firefox,
        // allow a cancellation only for the exact language target after activation.
        // Confirm actual navigation, HTTP and content below; retain the raw event.
        const expectedCancellation = reason === 'net::ERR_ABORTED' ||
          (reason === 'NS_BINDING_ABORTED' && languageChangeStarted && request.url() === counterpart);
        if (expectedCancellation) {
          cancelledRequests.push({ url: request.url(), reason, resourceType: request.resourceType(), navigation: request.isNavigationRequest() });
        } else {
          failedResources.push(reason + ' ' + request.url());
        }
      });
      await page.emulateMedia({ colorScheme: 'light' });
      expect((await page.goto(pair[lang], { waitUntil: 'load' }))?.status(), pair[lang]).toBe(200);
      await page.evaluate(() => document.fonts.ready);
      await expect(page.locator('html')).toHaveAttribute('lang', lang);
      await expect(page.locator('main h1')).toHaveCount(1);
      await expect(page.locator('main h1')).toBeVisible();
      const section = sections.find((id) => available[id] === pair);
      await expect(page).toHaveTitle(section ? site[lang].navigation[section] + ' · TGCV' : 'TGCV');
      await expect(page.locator('meta[name=description]')).toHaveAttribute('content', /\S/);
      await expect(page.locator('meta[name=viewport]')).toHaveAttribute('content', /width=device-width/);
      for (const locale of ['es', 'en'] as const) {
        const alternate = page.locator('head link[rel=alternate][hreflang=' + locale + ']');
        await expect(alternate).toHaveCount(1);
        await expect(alternate).toHaveAttribute('href', pair[locale]);
      }
      const navigation = page.locator('header #primary-navigation');
      const footer = page.locator('footer.footer .footer__group').first();
      await expect(navigation.locator('a')).toHaveCount(sections.length);
      await expect(footer.getByRole('link')).toHaveCount(sections.length);
      for (const id of sections) {
        await expect(navigation.locator('a').filter({ hasText: site[lang].navigation[id] })).toHaveAttribute('href', available[id][lang]);
        await expect(footer.getByRole('link', { name: site[lang].navigation[id], exact: true })).toHaveAttribute('href', available[id][lang]);
      }
      if (section === 'learn' && process.env.TGCV_BOOK_PREVIEW === '1') {
        const book = lang === 'es' ? '/library/book/' : '/en/library/book/';
        await expect(page.locator('main a[href="' + book + '"]')).toHaveCount(1);
        expect((await page.request.get(book)).status(), book).toBe(200);
      }
      if (pair === homeRoutes) {
        await expect(page.locator('#playground')).toBeVisible();
        await expect(page.locator('[data-moi-constellation]')).toBeVisible();
      }

      // Cold-context, loopback laboratory observation: no throttling, no field CWV,
      // no invented pass thresholds. Preserve raw timing and resource-size evidence.
      const measurement = await page.evaluate(() => {
        const navigation = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming | undefined;
        const resources = performance.getEntriesByType('resource') as PerformanceResourceTiming[];
        const bytes = resources.reduce(
          (sum, r) => ({ transfer: sum.transfer + r.transferSize, encoded: sum.encoded + r.encodedBodySize }),
          { transfer: 0, encoded: 0 },
        );
        return {
          route: location.pathname,
          title: document.title,
          h1: document.querySelector('main h1')?.textContent?.trim(),
          description: document.querySelector('meta[name=description]')?.getAttribute('content'),
          canonical: document.querySelector('link[rel=canonical]')?.getAttribute('href') ?? null,
          alternates: [...document.querySelectorAll('head link[rel=alternate][hreflang]')].map((link) => ({
            language: link.getAttribute('hreflang'), href: link.getAttribute('href'),
          })),
          robots: document.querySelector('meta[name=robots]')?.getAttribute('content') ?? null,
          timingMs: navigation ? {
            responseStart: navigation.responseStart,
            responseEnd: navigation.responseEnd,
            domContentLoaded: navigation.domContentLoadedEventEnd,
            load: navigation.loadEventEnd,
          } : null,
          navigationBytes: navigation ? { transfer: navigation.transferSize, encoded: navigation.encodedBodySize } : null,
          initialResources: resources.length,
          initialResourceBytes: bytes,
        };
      });
      await info.attach('pt17-lab-seo.json', {
        body: JSON.stringify({ project: info.project.name, viewport: page.viewportSize(), ...measurement, errors, failedResources, cancelledRequests }, null, 2),
        contentType: 'application/json',
      });
      expect(errors).toEqual([]);
      expect(failedResources).toEqual([]);

      const appearance = page.locator('select[data-tgcv-theme]');
      for (const theme of ['light', 'dark'] as const) {
        await appearance.selectOption(theme);
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), pair[lang] + ' ' + theme).toBe(true);
        if (['chromium-desktop', 'chromium-mobile'].includes(info.project.name)) {
          await info.attach('viewport-' + theme + '.png', {
            body: await page.screenshot({ animations: 'disabled' }),
            contentType: 'image/png',
          });
        }
      }
      await appearance.selectOption('auto');
      await page.emulateMedia({ colorScheme: 'dark' });
      await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
      await page.emulateMedia({ colorScheme: 'light' });
      await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
      await appearance.selectOption('dark');
      const language = page.locator('header a[hreflang=' + other + ']');
      await expect(language).toHaveAttribute('href', pair[other]);
      await language.focus();
      await expect(language).toBeFocused();
      languageChangeStarted = true;
      const [navigationResponse] = await Promise.all([
        page.waitForNavigation({ url: counterpart, waitUntil: 'load' }),
        language.press('Enter'),
      ]);
      await expect(page).toHaveURL(pair[other]);
      await expect(page.locator('html')).toHaveAttribute('lang', other);
      await expect(page.locator('main h1')).toBeVisible();
      await expect(page).toHaveTitle(section ? site[other].navigation[section] + ' · TGCV' : 'TGCV');
      await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark');
      const targetResponse = await page.request.get(pair[other]);
      await info.attach('pt17-navigation.json', {
        body: JSON.stringify({ counterpart, navigationStatus: navigationResponse?.status(), targetStatus: targetResponse.status(), cancelledRequests, errors, failedResources }, null, 2),
        contentType: 'application/json',
      });
      expect([200, 304]).toContain(navigationResponse?.status());
      expect(targetResponse.status(), counterpart).toBe(200);
      expect(errors).toEqual([]);
      expect(failedResources).toEqual([]);
    });
  }
}
