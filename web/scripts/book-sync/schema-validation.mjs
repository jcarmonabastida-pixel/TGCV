import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require=createRequire(import.meta.url);
export function validateManifestSchema(manifest) {
  // Resolve the already locked Ajv 8 from its owning dependency, not Ajv 6.
  const owner=createRequire(require.resolve('yaml-language-server/package.json'));
  const Ajv=owner('ajv/dist/2020').default;
  const schema=JSON.parse(readFileSync(new URL('./manifest.schema.json',import.meta.url),'utf8'));
  const validate=new Ajv({allErrors:true,strict:true}).compile(schema);
  if(!validate(manifest)) throw new Error('BE-12 schema: '+JSON.stringify(validate.errors));
  return true;
}
