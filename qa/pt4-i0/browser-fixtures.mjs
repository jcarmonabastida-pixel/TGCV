import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import { runInNewContext } from 'node:vm';
import { canonical, hash } from '../../web/src/lib/demonstrator/full-chain/identity.mjs';

const commit = 'd717c36831c7a203ec7cdc15c79bc23351f36e63';
const path = 'prototypes/collective_toy/web/index.html';
const html = execFileSync('git',['show',commit+':'+path],{encoding:'utf8'});
const start = html.indexOf('function example(');
const end = html.indexOf('function node(tag,cls,txt)');
const reference = runInNewContext(html.slice(start,end)+'\n({example,execute,addDeltaReach,semanticResultProjection,hash});', {
  performance, TextEncoder, crypto,
});
for (const generation of [1,2]) {
  const input = reference.example();
  const result = reference.execute(input);
  if (generation === 2) {
    await reference.addDeltaReach(input,result);
    result.semantic_identity_version = 'collective-toy-semantic-identity-001';
    result.semantic_sha256 = await reference.hash(reference.semanticResultProjection(result));
  }
  const input_sha256 = await reference.hash(input);
  const pkg = {
    package_version:'collective-toy-browser-run-00'+generation,
    ...(generation===2?{package_stage:'EXPLORATION'}:{}),
    input, result: {...result,input_sha256,result_sha256: await reference.hash(result)},
    value_assessment_status:'NOT_ASSESSED',
  };
  const expected = { ...pkg,package_sha256:await reference.hash(pkg) };
  const fixture = new URL('../../web/src/lib/demonstrator/fixtures/browser-v00'+generation+'.json',import.meta.url);
  if (process.argv.includes('--write')) fs.writeFileSync(fixture,JSON.stringify(expected,null,2)+'\n');
  else if (canonical(JSON.parse(fs.readFileSync(fixture))) !== canonical(expected)) throw new Error('Divergent fixture '+generation);
  if (await hash(pkg) !== expected.package_sha256) throw new Error('Divergent canonicalisation '+generation);
  console.log('Q24 · browser v00'+generation+' · '+expected.package_sha256);
}
