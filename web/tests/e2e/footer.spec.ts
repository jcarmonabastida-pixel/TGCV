import { expect, test } from '@playwright/test';
import { homeRoutes, investigateRoutes, exploreRoutes, learnRoutes, experimentRoutes, connectRoutes, contributionRoutes, available, sections, site } from '../../src/lib/site-navigation';
for (const lang of ['es', 'en'] as const) {
  test('Descubre TGCV — navegación global ' + lang, async ({ page }) => {
    const group = page.locator('footer.footer .footer__group').first();
    for (const route of [homeRoutes[lang], ...sections.map((id) => available[id][lang]), contributionRoutes[lang]]) {
      expect((await page.goto(route))?.status(), route).toBe(200);
      await expect(group.getByRole('heading')).toHaveText(site[lang].discover);
      await expect(group.getByRole('link')).toHaveCount(sections.length);
      for (const id of sections) {
        const link = group.getByRole('link', { name: site[lang].navigation[id], exact: true });
        await expect(link).toBeVisible();
        await expect(link).toHaveAttribute('href', available[id][lang]);
      }
    }
    const explore = group.getByRole('link', { name: site[lang].navigation.explore, exact: true });
    const destination = new URL(available.explore[lang], page.url()).href;
    await explore.focus();
    await expect(explore).toBeFocused();
    await explore.press('Enter');
    await expect(page).toHaveURL(destination);
  });

  test('Footer común ' + lang, async ({ page }) => {
    let geometry: number[][] | undefined;
    let reference: Buffer | undefined;
    for (const routes of [homeRoutes, exploreRoutes, investigateRoutes, learnRoutes, experimentRoutes, connectRoutes]) {
      await page.goto(routes[lang]);
      const footer = page.getByRole('contentinfo');
      await page.evaluate(() => document.fonts.ready);
      await expect(footer.locator('.header__identity')).toHaveAttribute('href', homeRoutes[lang]);
      await expect(footer.locator('.footer__grid > div')).toHaveCount(4);
      await expect(footer.getByRole('link', { name: lang === 'es' ? 'Conecta' : 'Connect', exact: true })).toHaveAttribute('href', connectRoutes[lang]);
      const boxes = await footer.evaluate((el) => {
        const top = el.getBoundingClientRect().top;
        return [el, ...el.querySelectorAll('*')].map((node) => {
          const { x, y, width, height } = node.getBoundingClientRect();
          return [x, height ? y - top : 0, width, height];
        });
      });
      if (geometry) {
        // Firefox introduces subpixel floating-point noise when subtracting page offsets.
        // Run 49421888138: maximum observed delta 0.00048828125 CSS px.
        const tolerance = 0.001;
        expect(boxes).toHaveLength(geometry.length);
        for (const [index, box] of boxes.entries()) {
          const expected = geometry[index];
          expect(box).toHaveLength(expected.length);
          for (const [axis, value] of box.entries()) {
            expect(
              Math.abs(value - expected[axis]),
              `Footer element ${index}, coordinate ${axis}`,
            ).toBeLessThanOrEqual(tolerance);
          }
        }
      } else geometry = boxes;
      // Anchor the crop at y=0 after measuring the unmodified page. Fractional
      // offsets from different main heights otherwise change font rasterisation.
      await page.addStyleTag({ content: 'header,main{display:none!important}' });
      const capture = await footer.screenshot({ animations: 'disabled' });
      if (reference) expect(capture.equals(reference)).toBe(true);
      else reference = capture;
    }
  });
}
