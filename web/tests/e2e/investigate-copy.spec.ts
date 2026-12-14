import { createHash } from 'node:crypto';
import { expect, test } from '@playwright/test';
import { investigateRoutes } from '../../src/lib/site-navigation';

// SHA-256 of visible units joined with LF, no trailing LF. Source:
// d122286f / 06_WEB / TGCV_WEB_INVESTIGATE_COPY_v1.0.md.
// Read sections 01–07 in order, then graphics separately in display order.
// Expand the A / B shorthand into each configuration and its accessible set.
const approved = {
  es: [
    'f37a7cd0c6126ff43a0186cb89739d71f4f183af6e467f0efcbd7d856757ba11',
    '56c0d565e2c1488d054b2d2e8334b65f95227f3426575de3bf76dd373d75db2e',
  ],
  en: [
    'aaaacb6ce1b4c015620c84b3f04b4a16750d731c0e4e10fb2f4b38e039c29ed0',
    '42c18a8f5116fd9a38a3ffa3d7a1198386064fc8d63fc934f8d4dfd5fca1cae5',
  ],
};
for (const lang of ['es', 'en'] as const) {
  test('Copy v1.0 ' + lang, async ({ page }) => {
    await page.goto(investigateRoutes[lang]);
    const main = page.getByRole('main');
    const body = await main.locator('h1,h2,h3,p,a').allInnerTexts();
    const labels = await main
      .locator('.hero strong,figure strong,figure span,figure figcaption,figure li')
      .allInnerTexts();
    expect(body).toHaveLength(54);
    expect(labels).toHaveLength(11);
    expect(
      [body, labels].map((units) =>
        createHash('sha256')
          .update(units.map((t) => t.trim()).join('\n'))
          .digest('hex'),
      ),
    ).toEqual(approved[lang]);
    await expect(main.getByRole('link')).toHaveCount(1);
    await expect(main.getByRole('link')).toHaveAttribute(
      'href',
      lang === 'es' ? '#objeto' : '#focus',
    );
    await expect(main.locator('article :is(a,button,[tabindex],[role=link])')).toHaveCount(0);
  });
}
