import fs from 'node:fs';
import assert from 'node:assert/strict';
const slugs=["","rust-dynamics","kgfs","c10-s","next2","urban-mexico","software-accessibility","comparative-evidence","transformational-intelligence-programme","empirical-identification","measurement-traceability","possibilities-value","applications-demonstrators"];
const routes=['','en/'].flatMap(l=>slugs.map(s=>'/'+l+'library/research/evidence/'+(s?s+'/':'')));

for(const route of routes){const html=fs.readFileSync('dist'+route+'index.html','utf8');for(const m of html.matchAll(/(?:href|src)="(\/(?:en\/)?library\/research\/evidence\/[^"#?]*|\/images\/research\/editorial\/[^"#?]+)"/g)){const p=m[1];assert(fs.existsSync('dist'+p)||fs.existsSync('dist'+p+'/index.html'),route+' missing '+p)}}
console.log('26 routes and local evidence links/assets checked');
