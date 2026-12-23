import { expect, test } from '@playwright/test';
import catalog from '../../src/components/playground/catalog.json' with { type: 'json' };
for (const path of ['/', '/en/'])
  test('Playground ' + path, async ({ page }) => {
    await page.goto(path);
    const pg = page.locator('.pg');
    const control = (id: string) => pg.locator('#pg-' + id);
    const neutral = async (es: boolean) => {
      await expect(pg.locator('.row [aria-pressed=false]')).toHaveCount(3);
      await expect(pg.locator('.pair b').last()).toHaveText(
        es ? 'Pendiente de intervención' : 'Awaiting intervention',
      );
      await expect(pg.locator('[data-pg-process]')).not.toHaveAttribute('open', '');
      await expect(pg.locator('.process li')).toHaveCount(6);
      await expect(pg.locator('.process button')).toHaveCount(0);
    };
    await neutral(path === '/');
    for (let j = 0; j < 2; j++) {
      await control('p0').press('Enter');
      await expect(pg).toContainText('+1');
      await control('p0').press('Space');
      await expect(pg.locator('.axis')).toHaveCount(0);
    }
    await control('m1').click();
    await pg.locator('[data-pg-method] > summary').click();
    for (const [j, row] of catalog.rows.entries()) {
      await control(j < 9 ? 'profile' : 'contrast').selectOption(String(j % 9));
      await expect(pg).not.toContainText(/P1-L|C10-S|Z_T|K7|V_CONT|PT4\.1/);
      for (const x of [row.estimate, row.lower, row.upper])
        await expect(pg.locator('table')).toContainText(
          x
            .toFixed(6)
            .replace('-', '−')
            .replace('.', path === '/' ? ',' : '.'),
        );
    }
    await pg.locator('[data-pg-process] > summary').click();
    await expect(pg.locator('[data-pg-process]')).toHaveAttribute('open', '');
    await expect(pg.locator('[data-pg-method]')).toHaveAttribute('open', '');
    await control('compare').click();
    await expect(pg.locator('.mini')).toHaveCount(3);
    await expect(pg.locator('[data-pg-process]')).toHaveAttribute('open', '');
    await page.locator('header a[hreflang]').first().click();
    await expect(pg.locator('.mini')).toHaveCount(3);
    await expect(control('profile')).toHaveValue('8');
    await expect(pg.locator('[data-pg-process]')).toHaveAttribute('open', '');
    await expect(pg.locator('[data-pg-method]')).toHaveAttribute('open', '');
    await control('m2').click();
    for (let k = 0; k < 3; k++)
      for (let b = 0; b < 6; b++) {
        await control('k').selectOption(String(k));
        await control('bar').selectOption(String(b));
        await expect(pg.locator('.process li').first()).toContainText(
          await pg.locator('.pair b').last().innerText(),
        );
        await expect(pg.locator('.result')).toContainText(/valor|value/);
        await expect(pg.locator('.axis,table')).toHaveCount(0);
        expect(await pg.ariaSnapshot()).not.toMatch(/[.,]\d{6}/);
      }
    await control('restore').click();
    await expect(control('profile')).toBeFocused();
    await expect(control('profile')).toHaveValue('8');
    await control('reset').press('Enter');
    await neutral(path !== '/');
    await expect(pg.locator('[data-pg-method]')).not.toHaveAttribute('open', '');
    await expect(control('p0')).toBeFocused();
  });
test('static fallback', async ({ browser, baseURL }) => {
  const p = await browser.newPage({ javaScriptEnabled: false, baseURL });
  await p.goto('/');
  await expect(p.locator('.pg p')).toBeVisible();
  await expect(p.locator('.pg button')).toHaveCount(0);
  await p.close();
});
for (const [path, label] of [
  ['/', 'Sin intento de despliegue'],
  ['/en/', 'No deployment attempt'],
])
  test('OBS-01/02 · ' + path, async ({ page }) => {
    await page.goto(path);
    const pg = page.locator('.pg');
    await expect(pg.locator('#pg-p1')).toHaveText(label);
    await pg.locator('#pg-p1').click();
    await pg.locator('#pg-compare').click();
    await expect(pg.locator('.mini').nth(1)).toContainText(label);
    await pg.locator('#pg-m1').click();
    const profile = pg.locator('#pg-profile');
    await expect(profile.locator('option:checked')).toHaveText(label);
    await pg.locator('[data-pg-method] > summary').click();
    await expect(pg.locator('[data-pg-method]')).toContainText(label);
    await profile.evaluate((el) => {
      const s = el as HTMLSelectElement;
      s.selectedIndex = -1;
      s.dispatchEvent(new Event('change', { bubbles: true }));
    });
    await expect(pg.locator('.pair')).toBeVisible();
    await expect(pg.locator('table,.axis,.mini')).toHaveCount(0);
    expect(await pg.ariaSnapshot()).not.toMatch(/[.,]\d{6}/);
    await pg.locator('#pg-retry').press('Enter');
    await expect(pg.locator('table')).toBeVisible();
    await pg.locator('#pg-m2').click();
    await expect(pg.locator('#pg-restore')).toContainText(label);
    await expect(pg.locator('.pair')).toBeVisible();
    await expect(pg.locator('.result')).toContainText(/Sin evidencia|No evidence/);
    await pg.locator('#pg-restore').click();
    await expect(profile).toHaveValue('1');
  });
test('OBS-01 · corrupted draft permission suppresses structural claims', async ({ page }) => {
  await page.goto('/');
  await page.locator('#pg-m2').click();
  const permission = page.locator('#pg-k');
  await permission.evaluate((el) => {
    (el as HTMLSelectElement).selectedIndex = -1;
    el.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await expect(page.locator('.pg .pair')).toHaveCount(0);
  await expect(page.locator('.pg [role=alert]')).toBeVisible();
  await permission.selectOption('0');
  await expect(page.locator('.pg .pair')).toBeVisible();
  await expect(page.locator('.pg .axis')).toHaveCount(0);
});

for (const path of ['/', '/en/'])
  test('PT5.1 · simplified Home playground ' + path, async ({ page }) => {
    await page.goto(path);
    const pg = page.locator('.pg');
    const es = path === '/';
    await expect(pg.locator('.pg-title')).toHaveText(es ? 'Playground TGCV - Continuidad de admisión de un despliegue de servicio' : 'TGCV Playground - Admission continuity in a service deployment');
    await expect(pg.locator('.pg-intro')).toContainText(es ? 'Más opciones no garantizan mayor Valor.' : 'More options do not guarantee greater Value.');
    await expect(pg.locator('.pg-title')).toHaveCSS('font-weight', '700');
    await pg.locator('#pg-p1').click();
    const result = pg.locator('.pg-consequences');
    await expect(result.locator('.pg-consequence-plot')).toBeVisible();
    await expect(result.locator('.pg-interpretation')).toBeVisible();
    await expect(result).not.toContainText(es ? 'Descubre qué resultados pueden producirse' : 'Discover what outcomes are possible');
    await pg.locator('[data-pg-method] > summary').click();
    const table = pg.locator('[data-pg-method] table');
    await expect(table.locator('tr')).toHaveCount(10);
    await expect(table.locator('tr').first()).toContainText(es ? 'Sin error' : 'No error');
    for (const row of catalog.rows.slice(0, 9))
      await expect(table).toContainText(row.estimate.toFixed(6).replace('-', '−').replace('.', es ? ',' : '.'));
    await pg.locator('#pg-m2').click();
    await expect(pg.locator('table,.axis')).toHaveCount(0);
  });
