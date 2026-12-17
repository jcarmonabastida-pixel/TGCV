import {readFileSync,writeFileSync} from 'node:fs';
import {projectPublicCatalog} from '../src/lib/moi/moi-public-projection.mjs';
const source=new URL('../src/lib/moi/moi-catalog.json',import.meta.url);
const target=new URL('../src/lib/moi/moi-public-catalog.json',import.meta.url);
const generated=JSON.stringify(projectPublicCatalog(JSON.parse(readFileSync(source,'utf8'))),null,2)+'\n';
if(process.argv.includes('--check')){
 if(readFileSync(target,'utf8')!==generated)throw new Error('Public MOI catalogue is stale. Run node scripts/prepare-moi-public.mjs and review the diff.');
 console.log('MOI public catalogue projection: PASS');
}else writeFileSync(target,generated);
