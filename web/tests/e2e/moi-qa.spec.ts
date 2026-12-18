import { expect, test } from '@playwright/test';
import catalog from '../../src/lib/moi/moi-public-catalog.json' with { type: 'json' };
import editorial from '../../src/lib/moi/moi-editorial-approved.json' with { type: 'json' };
import { query } from '../../src/lib/moi/moi-query.mjs';

for (const lang of ['es', 'en'] as const) {
  const prefix = lang === 'en' ? '/en' : '';
  const mapPath = prefix + '/library/research/opportunities/';

  test('MOI all 30 contexts in Home and Starlight: ' + lang, async ({ page }) => {
    test.setTimeout(180_000);
    const errors: string[] = [];
    page.on('pageerror', (error) => errors.push(error.message));
    await page.goto(prefix + '/');
    const home = page.locator('[data-moi-constellation]');
    const preview = home.locator('[data-moi-preview]');
    await expect(home.locator('[data-need]')).toHaveCount(6);
    await expect(home.locator('[data-summary], [data-family-count]')).toHaveCount(0);
    await expect(preview).toBeHidden();
    await home.locator('[data-moi-area]').selectOption('A1');
    await expect(preview).toBeHidden();
    await home.locator('[data-clear]').click();
    for (const need of catalog.needs) {
      await home.locator('[data-need="' + need.id + '"]').click();
      for (const area of catalog.areas) {
        await home.locator('[data-moi-area]').selectOption(area.id);
        const expected = query(catalog, { need: need.id, area: area.id, locale: lang });
        await expect(preview).toBeVisible();
        await expect(home.locator('[data-home-cards] h4')).toHaveText(expected.map((o) => o.title));
        await expect(home.locator('[data-home-cards] details[open]')).toHaveCount(0);
        await expect(home.locator('[data-moi-link]')).toHaveAttribute(
          'href', mapPath + '?need=' + need.id + '&area=' + area.id + '#_top',
        );
      }
    }
    await home.locator('[data-clear]').click();
    await expect(preview).toBeHidden();
    await expect(home.locator('[data-need][aria-pressed=true]')).toHaveCount(0);
    await expect(home.locator('[data-moi-area]')).toHaveValue('');

    await page.goto(mapPath);
    const map = page.locator('[data-moi-map]');
    await expect(map.locator('[data-results] h4 a')).toHaveCount(16);
    for (const need of catalog.needs) {
      await map.locator('[data-need="' + need.id + '"]').click();
      for (const area of catalog.areas) {
        await map.locator('[data-area="' + area.id + '"]').click();
        const expected = query(catalog, { need: need.id, area: area.id, locale: lang });
        await expect(map.locator('[data-results] h4')).toHaveText(expected.map((o) => o.title));
        // Independent approved editorial corpus; asserting only titles would miss a wrong contextual characterization.
        const cards = map.locator('[data-results] article');
        const pending = lang === 'es' ? 'Sin caracterizar' : 'Not characterised';
        const potential: Record<string, string> = lang === 'es' ? { exploratory: 'Exploratorio', complementary: 'Complementario', differential: 'Diferencial', transformative: 'Transformador' } : { exploratory: 'Exploratory', complementary: 'Complementary', differential: 'Differential', transformative: 'Transformative' };
        const maturity: Record<string, string> = lang === 'es' ? { conceptual: 'Conceptual', methodological: 'Metodológica' } : { conceptual: 'Conceptual', methodological: 'Methodological' };
        for (const [index, opportunity] of expected.entries()) {
          const card = cards.nth(index);
          const relation = editorial.matches.find(m => m.op === opportunity.id && m.need === need.id && m.area === area.id);
          expect(relation, 'Missing approved contextual relation').toBeDefined();
          const classification = editorial.characterizations.find(c => c.op === opportunity.id && c.need === need.id && c.area === area.id);
          const context = card.locator('.moi-context');
          await expect(context).toHaveCount(1);
          await expect(context.locator('div').nth(0)).toHaveText((lang === 'es' ? 'Potencial: ' : 'Potential: ') + (classification ? potential[classification.potential] : pending));
          await expect(context.locator('div').nth(1)).toHaveText((lang === 'es' ? 'Madurez específica mínima: ' : 'Minimum specific maturity: ') + (classification ? maturity[classification.maturity] + (classification.partial ? (lang === 'es' ? ' · alcance parcial' : ' · partial scope') : '') : pending));
          expect(await card.locator('.moi-detail p').allTextContents()).toContain(relation!.justification[lang]);
        }
        await expect(map.locator('[data-summary]')).toHaveText(
          (lang === 'en' ? 'Proposed opportunities: ' : 'Oportunidades propuestas: ') + expected.length,
        );
        const familyCounts = catalog.families.map((family) => expected.filter((o) => o.opportunity.family === family.id).length);
        await expect(map.locator('[data-family-count]')).toHaveText(familyCounts.map((count) => count === 0 ? '–' : String(count)));
        await expect(map.locator('[data-family-count-accessible]')).toHaveText(familyCounts.map(String));
        await expect(map.locator('[data-need][aria-pressed=true]')).toHaveCount(1);
        await expect(map.locator('[data-area][aria-pressed=true]')).toHaveCount(1);
      }
    }
    await map.locator('[data-reset]').click();
    await expect(map.locator('[data-results] article')).toHaveCount(16);
    for (const invalid of ['need=INVALID', 'area=INVALID', 'op=INVALID']) {
      await page.goto(mapPath + '?' + invalid);
      await expect(map.locator('[data-results] article')).toHaveCount(0);
    }
    expect(errors).toEqual([]);
  });

  for (const theme of ['light', 'dark'] as const) {
    test('MOI visual geometry and focus: ' + lang + ' ' + theme, async ({ page }, info) => {
      test.setTimeout(90_000);
      const errors: string[] = [];
      page.on('pageerror', (error) => errors.push(error.message));
      await page.emulateMedia({ colorScheme: theme, reducedMotion: 'reduce' });
      await page.addInitScript((value) => localStorage.setItem('starlight-theme', value), theme);
      await page.goto(prefix + '/');
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      await page.evaluate(async () => { await document.fonts.ready; });
      const home = page.locator('[data-moi-constellation]');
      const orbit = home.locator('.moi-orbit');
      const geometry = await orbit.evaluate((el) => {
        const centre = el.querySelector('.moi-centre')!;
        const box = el.getBoundingClientRect();
        const c = centre.getBoundingClientRect();
        const nodes = [...el.querySelectorAll('.moi-node')].map((node) => node.getBoundingClientRect());
        const overlap = (a: DOMRect, b: DOMRect) =>
          Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 &&
          Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1;
        const textClear = matchMedia('(max-width:600px)').matches ||
          (c.left >= box.left + box.width * .34 - 1 &&
           c.right <= box.left + box.width * .66 + 1 &&
           c.top >= box.top + box.height * .36 - 1 &&
           c.bottom <= box.top + box.height * .64 + 1);
        return {
          centreClear: ['transparent', 'rgba(0, 0, 0, 0)'].includes(getComputedStyle(centre).backgroundColor)
            && getComputedStyle(centre).backgroundImage === 'none',
          textClear,
          overlap: nodes.some((node, i) => overlap(node, c) || nodes.slice(i + 1).some((other) => overlap(node, other))),
          targetSize: nodes.every((node) => node.width >= 44 && node.height >= 44),
          overflow: document.documentElement.scrollWidth > innerWidth + 1,
        };
      });
      expect(geometry).toEqual({ centreClear: true, textClear: true, overlap: false, targetSize: true, overflow: false });
      if ((page.viewportSize()?.width ?? 0) > 600) {
        await expect(orbit.locator('svg line[data-connection]')).toHaveCount(6);
        await expect(orbit.locator('svg g[mask]')).toHaveAttribute('mask', 'url(#moi-centre-clear)');
      }
      const node = home.locator('[data-need=N5]');
      await node.focus();
      await node.press('Enter');
      await expect(node).toHaveAttribute('aria-pressed', 'true');
      await expect(node).toBeFocused();
      await expect(node).toHaveCSS('outline-style', 'solid');
      await home.locator('[data-moi-area]').selectOption('A1');
      await home.locator('[data-moi-preview] > summary').press('Enter');
      await expect(home.locator('[data-moi-preview]')).toHaveAttribute('open', '');
      const compact = home.locator('.moi-compact-detail').first();
      await compact.locator('summary').press('Enter');
      await expect(compact).toHaveAttribute('open', '');
      await info.attach('home-orbit-' + lang + '-' + theme + '.png', {
        body: await orbit.screenshot({ animations: 'disabled' }), contentType: 'image/png',
      });
      await info.attach('home-card-' + lang + '-' + theme + '.png', {
        body: await home.locator('.moi-result').first().screenshot({ animations: 'disabled' }), contentType: 'image/png',
      });
      await home.locator('[data-moi-link]').click();
      await expect(page.locator('html')).toHaveAttribute('data-theme', theme);
      const map = page.locator('[data-moi-map]');
      await expect(map.locator('[data-need=N5]')).toHaveAttribute('aria-pressed', 'true');
      await expect(map.locator('[data-area=A1]')).toHaveAttribute('aria-pressed', 'true');
      await expect(map.locator('[data-results] article').first()).toBeVisible();
      const bounds = await map.evaluate((el) => {
        const hub = el.querySelector('.moi-hub')!;
        const box = hub.getBoundingClientRect();
        const arrows = [...hub.querySelectorAll(':scope > span[aria-hidden=true]')];
        return {
          documentOverflow: document.documentElement.scrollWidth > innerWidth + 1,
          internalOverflow: el.scrollWidth > el.clientWidth + 1,
          arrowsContained: arrows.length === 2 && arrows.every((arrow) => {
            const rect = arrow.getBoundingClientRect();
            return rect.left >= box.left - 1 && rect.right <= box.right + 1
              && rect.top >= box.top - 1 && rect.bottom <= box.bottom + 1;
          }),
          arrowsNonInteractive: arrows.every((arrow) => getComputedStyle(arrow).pointerEvents === 'none'),
        };
      });
      expect(bounds).toEqual({
        documentOverflow: false, internalOverflow: false,
        arrowsContained: true, arrowsNonInteractive: true,
      });
      await info.attach('starlight-map-' + lang + '-' + theme + '.png', {
        body: await map.locator('.moi-connections').screenshot({ animations: 'disabled' }), contentType: 'image/png',
      });
      const firstLink = map.locator('[data-results] h4 a').first();
      await firstLink.focus();
      await firstLink.press('Enter');
      await expect(map.locator('[data-results] article')).toHaveCount(1);
      await expect(map.locator('[data-results] article > details').last()).toHaveAttribute('open', '');
      await expect(map.locator('[data-results]')).not.toContainText(/\bFC\d{2}\b|\bEXEC-\d+\b|06_WEB\//);
      await map.locator('[data-return]').press('Enter');
      await expect(map.locator('[data-reset]')).toBeFocused();
      expect(errors).toEqual([]);
    });
  }
}
