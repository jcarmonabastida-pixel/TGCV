import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const concepts = ['systems-thinking', 'systems-engineering', 'transformational-intelligence', 'value-construction'];
for (const lang of ['es', 'en']) {
  for (const concept of concepts) {
    for (const theme of ['light', 'dark']) {
      test(`${lang} ${concept} ${theme}`, async ({ page }) => {
        await page.addInitScript((value) => localStorage.setItem('starlight-theme', value), theme);
        const route = `/${lang === 'en' ? 'en/' : ''}library/foundations/${concept}/`;
        const response = await page.goto(route);
        expect(response?.ok()).toBeTruthy();
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
        await expect(page.locator('h1#_top')).toBeVisible();
        const header = page.locator('.tgcv-starlight-header');
        await expect(header.locator('.header__identity')).toBeVisible();
        await expect(header.locator('starlight-theme-select select')).toBeVisible();
        await expect(header.locator('button[data-open-modal]')).toBeVisible();
        const diagnostic = await header.evaluate(el => {
          const selectors = ['.tgcv-global', '.site-header', '.header__inner', '.header__identity', '.header__descriptor', '.tgcv-document-tools', 'button[data-open-modal]', 'button[data-open-modal] kbd'];
          return { viewport: { width: innerWidth, height: innerHeight }, elements: [el, ...selectors.flatMap(s => Array.from(el.querySelectorAll(s)))].map(node => {
            const css = getComputedStyle(node);
            return { tag: node.tagName, className: node.getAttribute('class'), rect: node.getBoundingClientRect().toJSON(), display: css.display, height: css.height, minHeight: css.minHeight, padding: css.padding, gap: css.gap, gridTemplateRows: css.gridTemplateRows, alignItems: css.alignItems, lineHeight: css.lineHeight, flexWrap: css.flexWrap, position: css.position };
          }), search: el.querySelector('button[data-open-modal]')?.outerHTML, visibleText: (el.querySelector('button[data-open-modal]') as HTMLElement | null)?.innerText };
        });
        console.log('COR005_DIAGNOSTIC ' + JSON.stringify({ lang, concept, theme, project: test.info().project.name, ...diagnostic }));
        await test.info().attach('COR005-diagnostic', { body: JSON.stringify(diagnostic, null, 2), contentType: 'application/json' });
        const layout = await header.evaluate(el => {
          const brand = el.querySelector('.header__identity')!.getBoundingClientRect();
          const tools = el.querySelector('.tgcv-document-tools')!.getBoundingClientRect();
          const overlap = Math.min(brand.right, tools.right) - Math.max(brand.left, tools.left) > 1 &&
            Math.min(brand.bottom, tools.bottom) - Math.max(brand.top, tools.top) > 1;
          return { overlap, rowIntrusion: brand.bottom > tools.top + 1, overflow: document.documentElement.scrollWidth > innerWidth + 1 };
        });
        expect(layout).toEqual({ overlap: false, rowIntrusion: false, overflow: false });
        const images = page.locator('.sl-markdown-content img');
        expect(await images.count()).toBeGreaterThanOrEqual(5);
        for (const image of await images.all()) {
          await image.scrollIntoViewIfNeeded();
          await expect.poll(() => image.evaluate((el: HTMLImageElement) => el.complete && el.naturalWidth > 0)).toBe(true);
        }
        const broken = await page.locator('.sl-markdown-content a[href^="#"]').evaluateAll(links => links.map(a => a.getAttribute('href')!).filter(h => h.length > 1 && !document.getElementById(decodeURIComponent(h.slice(1)))));
        expect(broken).toEqual([]);
        const other = lang === 'es' ? '/en' + route : route.replace(/^\/en/, '');
        await expect(header.locator(`a[href="${other}"]`)).toBeVisible();
        const results = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
        expect(results.violations).toEqual([]);
        await header.locator('starlight-theme-select select').selectOption(theme === 'light' ? 'dark' : 'light');
        await expect(page.locator('html')).toHaveAttribute('data-theme', theme === 'light' ? 'dark' : 'light');
      });
    }
  }
}
