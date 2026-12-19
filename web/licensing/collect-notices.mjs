import { readFileSync, readdirSync, mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const lock = JSON.parse(readFileSync(join(root,'package-lock.json'),'utf8'));
const out = resolve(process.argv[2] || join(root,'licensing','notice-evidence'));
mkdirSync(out,{recursive:true});
const entries = [];
for (const [location, meta] of Object.entries(lock.packages || {})) {
  if (!location || !location.startsWith('node_modules/')) continue;
  const dir = join(root,location);
  const notices = [];
  if (existsSync(dir)) {
    for (const item of readdirSync(dir,{withFileTypes:true})) {
      if (!item.isFile() || !/^(licen[cs]e|notice|copying|copyright|ofl)([._-].*)?$/i.test(item.name)) continue;
      const bytes = readFileSync(join(dir,item.name));
      const sha256 = createHash('sha256').update(bytes).digest('hex');
      const filename = sha256 + '.txt';
      writeFileSync(join(out,filename),bytes);
      notices.push({original:item.name,filename,sha256,bytes:bytes.length});
    }
  }
  entries.push({location,version:meta.version,license:meta.license,installed:existsSync(dir),notices});
}
writeFileSync(join(out,'manifest.json'),JSON.stringify({schemaVersion:1,lockSha256:createHash('sha256').update(readFileSync(join(root,'package-lock.json'))).digest('hex'),entries},null,2)+'\n');
console.log(JSON.stringify({entries:entries.length,withNotices:entries.filter(e=>e.notices.length).length,output:out}));
