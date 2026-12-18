import { expect, test } from '@playwright/test';
import { homeRoutes, investigateRoutes, exploreRoutes, learnRoutes, experimentRoutes, connectRoutes } from '../../src/lib/site-navigation';
for (const lang of ['es', 'en'] as const) {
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
