import assert from 'node:assert/strict';
import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
const routes = ['', 'en/'].flatMap(locale => ['terms','privacy','storage','licensing'].map(page => '/' + locale + 'library/legal/' + page + '/'));
async function walk(dir) {
  const entries = await readdir(dir, {withFileTypes:true});
  return (await Promise.all(entries.map(e => e.isDirectory() ? walk(join(dir,e.name)) : join(dir,e.name)))).flat();
}
const files = (await walk('dist')).filter(p => p.endsWith('.html'));
assert.ok(files.length > 0, 'No HTML in dist');
const violations = [];
for (const file of files) {
  const route = '/' + file.replace(/^dist\//,'').replace(/index\.html$/,'');
  if (routes.includes(route)) violations.push({file, reason:'draft emitted'});
  const html = await readFile(file,'utf8');
  for (const match of html.matchAll(/\bhref\s*=\s*["']([^"']+)["']/gi)) {
    const target = new URL(match[1], 'https://tgcv.invalid'+route);
    if (target.origin === 'https://tgcv.invalid' && /^\/(?:en\/)?library\/legal(?:\/|$)/.test(target.pathname)) violations.push({file,href:match[1]});
  }
}
console.log(JSON.stringify({htmlFiles:files.length,routes,violations},null,2));
assert.equal(violations.length,0,'Legal drafts or links leaked into ordinary build');
