import {readdirSync,readFileSync} from 'node:fs';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
const dist=fileURLToPath(new URL('../dist/',import.meta.url));
const technical=JSON.parse(readFileSync(new URL('../src/lib/moi/moi-catalog.json',import.meta.url),'utf8'));
function* walk(dir){for(const e of readdirSync(dir,{withFileTypes:true})){const p=join(dir,e.name);if(e.isDirectory())yield* walk(p);else yield p}}
const files=[...walk(dist)].filter(p=>/\.(?:m?js|js\.map)$/.test(p));
const forbidden=[technical.sourceCommit,'contextual-editorial-review-pending','groupedJustificationRequiresReview','assetClassificationProvisional',...Object.values(technical.sources).map(s=>s.path)];
let observed=false;
for(const file of files){
 const contents=readFileSync(file,'utf8');
 if(contents.includes('Discover latent capabilities'))observed=true;
 for(const marker of forbidden)if(contents.includes(marker))throw new Error('Technical MOI data in browser asset: '+file+' / '+marker);
}
if(!observed)throw new Error('Public MOI catalogue not observed in built JavaScript; check is inconclusive.');
console.log('MOI built browser assets: PASS ('+files.length+' files scanned)');
