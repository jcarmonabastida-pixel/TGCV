import fs from 'node:fs';
import assert from 'node:assert/strict';
const dir='public/images/research/lot04';
const files=fs.readdirSync(dir).filter(x=>x.endsWith('.svg'));
const pattern=/\b(?:NEXT[234]?|V011|V012|C10-S|C10C[-_]\d+|TI[-_]001|B\d{3,4}|REL-\d+|V_CONT|C0[1-9]|C1[0-6]|FX-C\d+|E1-R|E2-R)\b/gi;
const results=[];
for(const file of files){
 const text=fs.readFileSync(dir+'/'+file,'utf8').replace(/<!--[\s\S]*?-->/g,'').replace(/<[^>]+>/g,' ');
 results.push({file,hits:text.match(pattern)||[]});
}
const pages=[];
for(const lang of ['','en/']) for(const name of ['egypt','urban-mexico','india-solar','morocco','electricity-transitions','street-paving']){
 const path='src/content/docs/'+lang+'library/research/evidence/'+name+'.mdx';
 const s=fs.readFileSync(path,'utf8');
 const refs=s.match(/## (?:Referencias científicas|Scientific references)\n([\s\S]*)$/)?.[1]?.trim()||'';
 const clean=s.replace(/^import .*$/gm,'').replace(/(?:light|dark)="[^"]*"/g,'').replace(/\]\([^)]*\)/g,']');
 pages.push({path,hits:clean.match(pattern)||[],figures:(s.match(/<ScientificFigure/g)||[]).length,referenceParagraphs:refs.split(/\n\s*\n/).length,hasReferences:!!refs});
}
fs.writeFileSync('lot04-static-qa.json',JSON.stringify({results,pages},null,2));
assert.equal(files.length,72);
assert.equal(pages.length,12);
assert.ok(results.every(x=>!x.hits.length));
assert.ok(pages.every(x=>!x.hits.length&&x.figures===3&&x.hasReferences&&x.referenceParagraphs===1));
console.log('PASS: 72 SVG, 12 pages, 36 figures, consolidated references');
