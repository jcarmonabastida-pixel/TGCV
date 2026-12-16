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
        const layout = await header.evaluate(el => {
          const brand = el.querySelector('.header__identity')!.getBoundingClientRect();
          const tools = el.querySelector('.tgcv-document-tools')!.getBoundingClientRect();
          const globalHeader = el.querySelector('.site-header')!.getBoundingClientRect();
          const overlap = Math.min(brand.right, tools.right) - Math.max(brand.left, tools.left) > 1 &&
            Math.min(brand.bottom, tools.bottom) - Math.max(brand.top, tools.top) > 1;
          return { overlap, headerIntrusion: globalHeader.bottom > tools.top + 1, rowIntrusion: brand.bottom > tools.top + 1, overflow: document.documentElement.scrollWidth > innerWidth + 1 };
        });
        expect(layout).toEqual({ overlap: false, headerIntrusion: false, rowIntrusion: false, overflow: false });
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

// COR-007: real production-preview search, keyboard dismissal and result navigation.
for (const lang of ['es', 'en']) {
  test(`COR-007 search and focus ${lang}`, async ({ page }) => {
    test.setTimeout(45000);
    const prefix = lang === 'en' ? '/en' : '';
    await page.goto(`${prefix}/library/foundations/systems-thinking/`);
    const trigger = page.locator('.tgcv-document-tools button[data-open-modal]');
    await trigger.focus();
    await trigger.press('Enter');
    const dialog = page.locator('dialog[open]');
    await expect(dialog).toBeVisible();
    await page.keyboard.press('Escape');
    await expect(dialog).toHaveCount(0);
    await expect(trigger).toBeFocused();
    await page.keyboard.press('Control+k');
    await expect(dialog).toBeVisible();
    const input = dialog.locator('input').first();
    await input.fill(lang === 'es' ? 'Pensamiento Sistémico' : 'Systems Thinking');
    await expect(dialog.locator('a[href*="/library/foundations/systems-thinking/"]').first()).toBeVisible({ timeout: 10000 }).catch(async (error) => {
      await test.info().attach('search-dialog-diagnostic', { body: await dialog.innerText(), contentType: 'text/plain' });
      await test.info().attach('search-result-links', { body: JSON.stringify(await dialog.locator('a').evaluateAll(links => links.map(a => ({ href: a.getAttribute('href'), text: a.textContent })))), contentType: 'application/json' });
      throw error;
    });
    const result = dialog.locator('a[href*="/library/foundations/systems-thinking/"]').first();
    await expect(result).toBeVisible({ timeout: 10000 });
    const href = await result.getAttribute('href');
    expect(href).toBeTruthy();
    expect(new URL(href!, page.url()).pathname.startsWith(prefix + '/library/foundations/')).toBeTruthy();
    await result.click();
    await expect(page).toHaveURL(new URL(href!, page.url()).href);
  });
  test(`COR-007 responsive visual evidence ${lang}`, async ({ page }, testInfo) => {
    test.setTimeout(90000);
    for (const [width,height] of [[1440,900],[1152,900],[900,1152],[390,844],[360,800]]) {
      await page.setViewportSize({width,height});
      await page.goto(`/${lang === 'en' ? 'en/' : ''}library/foundations/systems-thinking/`);
      for (const theme of ['light','dark']) {
        await page.locator('.tgcv-starlight-header starlight-theme-select select').selectOption(theme);
        await expect(page.locator('html')).toHaveAttribute('data-theme',theme);
        await page.evaluate(() => document.fonts.ready);
        const layout = await page.locator('.tgcv-starlight-header').evaluate(el => {
          const brand = el.querySelector('.header__identity')!.getBoundingClientRect();
          const tools = el.querySelector('.tgcv-document-tools')!.getBoundingClientRect();
          const descriptor = el.querySelector('.header__descriptor')!;
          const range = document.createRange();
          const lines = new Set<number>();
          for (const span of descriptor.querySelectorAll('span')) {
            range.selectNodeContents(span);
            for (const r of range.getClientRects()) if (r.width > 0) lines.add(Math.round(r.top));
          }
          return {intrusion:brand.bottom>tools.top+1, overflow:document.documentElement.scrollWidth>innerWidth+1, lines:lines.size};
        });
        expect(layout.intrusion).toBe(false);
        expect(layout.overflow).toBe(false);
        expect(layout.lines).toBe(2);
        await testInfo.attach(`COR007-${lang}-${width}x${height}-${theme}`,{body:await page.screenshot(),contentType:'image/png'});
      }
    }
  });
}

 // COR-008: verify actual shortcut geometry, automatic theme and dark TOC contrast.
for (const lang of ['es','en']) {
  test(`COR-008 header acceptance ${lang}`, async ({page},testInfo) => {
    test.setTimeout(90000);
    for (const [width,height] of [[1440,900],[1152,900],[900,1152],[390,844],[360,800]]) {
      await page.setViewportSize({width,height});
      await page.goto(`/${lang === 'en' ? 'en/' : ''}library/foundations/systems-thinking/`);
      const header = page.locator('.tgcv-starlight-header');
      const select = header.locator('starlight-theme-select select');
      await select.selectOption('auto');
      await expect(select).toHaveValue('auto');
      await page.evaluate(() => document.fonts.ready);
      const geometry = await header.evaluate(el => {
        const rect = (s:string) => el.querySelector(s)!.getBoundingClientRect();
        const b=rect('button[data-open-modal]'), k=rect('.tgcv-search-shortcut'), g=rect('.tgcv-global .site-header'), h=el.getBoundingClientRect();
        return {shortcutInside: k.width===0 || (k.left>=b.left-1 && k.right<=b.right+1 && k.top>=b.top-1 && k.bottom<=b.bottom+1), fullWidth: Math.abs(g.width-h.width)<=1, overflow:document.documentElement.scrollWidth>innerWidth+1};
      });
      expect(geometry).toEqual({shortcutInside:true,fullWidth:true,overflow:false});
      const residual = await header.evaluate(el => {
        const button=el.querySelector('button[data-open-modal]')!;
        const icon=button.querySelector('svg')!.getBoundingClientRect();
        const label=button.querySelector('span')!.getBoundingClientRect();
        const global=el.querySelector('.tgcv-global')!;
        const shadow=getComputedStyle(global).boxShadow;
        return {labelGap:label.width>0?label.left-icon.right:0,shadow,globalRight:global.getBoundingClientRect().right,viewport:document.documentElement.clientWidth};
      });
      if(width>=900) expect(residual.labelGap).toBeLessThanOrEqual(16);
      if(width<800) {
        expect(residual.shadow).not.toBe('none');
        const offset=Number(residual.shadow.match(/(-?[\d.]+)px/)?.[1]??0);
        expect(residual.globalRight+offset).toBeGreaterThanOrEqual(residual.viewport-24);
      }
      await testInfo.attach(`COR008-${lang}-${width}-auto`,{body:await page.screenshot(),contentType:'image/png'});
      await select.selectOption('dark');
      await expect(page.locator('html')).toHaveAttribute('data-theme','dark');
      if(width>=1152) {
        const ratios = await page.locator('starlight-toc a:visible').evaluateAll(links => {
          const rgb=(s:string)=>s.match(/[\d.]+/g)!.map(Number);
          const lum=(v:number[])=>v.slice(0,3).map(x=>x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0);
          return links.map(a=>{
            let p:Element|null=a; let bg='rgba(0, 0, 0, 0)';
            while(p){bg=getComputedStyle(p).backgroundColor;const v=rgb(bg);if(v.length===3||v[3]===1)break;p=p.parentElement;}
            const f=lum(rgb(getComputedStyle(a).color)), b=lum(rgb(bg));
            return {text:a.textContent,ratio:(Math.max(f,b)+.05)/(Math.min(f,b)+.05)};
          });
        });
        expect(ratios.length).toBeGreaterThan(0);
        await testInfo.attach(`contrast-${lang}-${width}`,{body:JSON.stringify(ratios),contentType:'application/json'});
        for(const item of ratios) expect(item.ratio,item.text??'TOC').toBeGreaterThanOrEqual(4.5);
      }
    }
  });
}
