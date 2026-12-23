import {test,expect} from '@playwright/test';
import catalog from '../../src/lib/moi/moi-public-catalog.json' with { type: 'json' };
import {query} from '../../src/lib/moi/moi-query.mjs';

for (const lang of ['es','en'] as const) {
 const prefix=lang==='en'?'/en':'';
 const other=lang==='en'?'es':'en';
 const mapPath=prefix+'/library/research/opportunities/';
 const selection={need:'N5',area:'A1'};
 const titles=(locale:'es'|'en')=>query(catalog,{...selection,locale}).map(o=>o.title);
 test('MOI Home, bilingual selection, Starlight and direct access '+lang,async({page})=>{
  test.setTimeout(90000);
  await page.goto(prefix+'/');
  const home=page.locator('[data-moi-constellation]');
  await home.locator('[data-need=N5]').click();
  await home.locator('[data-moi-area]').selectOption('A1');
  await expect(home.locator('[data-moi-preview]')).toBeVisible();
  await page.goBack();
  await expect(home.locator('[data-need=N5]')).toHaveAttribute('aria-pressed','true');
  await expect(home.locator('[data-moi-area]')).toHaveValue('');
  await expect(home.locator('[data-moi-preview]')).toBeHidden();
  await page.goForward();
  await expect(home.locator('[data-moi-area]')).toHaveValue('A1');
  await home.locator('[data-moi-preview] > summary').click();
  await expect(home.locator('[data-home-cards] h4')).toHaveText(titles(lang));
  await expect(home.locator('[data-moi-preview] .moi-compact-detail[open]')).toHaveCount(0);
  await home.locator('.moi-compact-detail > summary').first().click();
  await expect(home.locator('.moi-compact-detail[open]')).toHaveCount(1);
  if(titles(lang).length>1){
   await home.locator('.moi-compact-detail > summary').nth(1).click();
   await expect(home.locator('.moi-compact-detail[open]')).toHaveCount(1);
  }
  await expect(home.locator('[data-moi-link]')).toHaveAttribute('href',mapPath+'?need=N5&area=A1#_top');
  const switcher=page.locator('.header__languages a[hreflang]');
  await switcher.click();
  await expect(home.locator('[data-need=N5]')).toHaveAttribute('aria-pressed','true');
  await expect(home.locator('[data-moi-area]')).toHaveValue('A1');
  await expect(home.locator('[data-home-cards] h4')).toHaveText(titles(other));
  await home.locator('[data-moi-link]').click();
  const map=page.locator('[data-moi-map]');
  await expect(map.locator('[data-need=N5]')).toHaveAttribute('aria-pressed','true');
  await expect(map.locator('[data-area=A1]')).toHaveAttribute('aria-pressed','true');
  await expect(map.locator('[data-results] h4')).toHaveText(titles(other));
  await map.locator('[data-results] h4 a').first().click();
  const id=query(catalog,{...selection,locale:other})[0].id;
  await expect(page).toHaveURL(new RegExp('op='+id));
  await expect(map.locator('[data-results] article')).toHaveCount(1);
  await expect(map.locator('[data-results] article > details').last()).toHaveAttribute('open','');
  await switcher.click();
  await expect(page).toHaveURL(new RegExp('op='+id));
  await expect(map.locator('[data-results] h4')).toHaveText([titles(lang)[0]]);
  await page.reload();
  await expect(map.locator('[data-results] article')).toHaveCount(1);
  await map.locator('[data-return]').click();
  await expect(map.locator('[data-results] h4')).toHaveText(titles(lang));
  await page.goBack();
  await expect(map.locator('[data-results] article')).toHaveCount(1);
  await page.goForward();
  await expect(map.locator('[data-results] h4')).toHaveText(titles(lang));
  await map.locator('[data-reset]').click();
  await expect(map.locator('[data-results] article')).toHaveCount(16);
 });
 test('MOI invalid and direct-only references '+lang,async({page})=>{
  await page.goto(mapPath+'?op=invalid');
  const map=page.locator('[data-moi-map]');
  await expect(map.locator('[data-results] article')).toHaveCount(0);
  await map.locator('[data-reset]').click();
  await expect(map.locator('[data-results] article')).toHaveCount(16);
  await page.goto(mapPath+'?op=OP-07');
  await expect(map.locator('[data-results] article')).toHaveCount(1);
  await expect(map.locator('[data-results] h4')).toHaveText(query(catalog,{locale:lang,op:'OP-07'})[0].title);
 });
}

for(const lang of ['es','en'] as const){
 test('PT5.1 MOI contextual cards, all 30 selections '+lang,async({page})=>{
  test.setTimeout(90000);
  const prefix=lang==='en'?'/en':'';
  await page.goto(prefix+'/');
  const home=page.locator('[data-moi-constellation]');
  for(const need of catalog.needs){
   await home.locator('[data-need='+need.id+']').click();
   for(const area of catalog.areas){
    await home.locator('[data-moi-area]').selectOption(area.id);
    const preview=home.locator('[data-moi-preview]');
    if(!await preview.evaluate(e=>(e as HTMLDetailsElement).open))await preview.locator('summary').first().click();
    const expected=query(catalog,{need:need.id,area:area.id,locale:lang});
    await expect(home.locator('[data-home-cards] h4')).toHaveText(expected.map(o=>o.title));
    await expect(home.locator('[data-moi-applicability]')).toHaveText(expected.map(o=>o.contexts[0].justification[lang]));
    await expect(home.locator('.moi-relationship')).toHaveText(expected.map(o=>o.contexts[0].kind==='direct'?(lang==='es'?'Relación directa':'Direct relationship'):(lang==='es'?'Relación complementaria':'Complementary relationship')));
   }
  }
  await home.locator('[data-need=N6]').click();await home.locator('[data-moi-area]').selectOption('A4');
  await home.locator('[data-moi-link]').click();
  const expected=query(catalog,{need:'N6',area:'A4',locale:lang});
  await expect(page.locator('[data-results] [data-moi-applicability]')).toHaveText(expected.map(o=>o.contexts[0].justification[lang]));
 });
}
