import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve, dirname, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const inventory = JSON.parse(readFileSync(resolve(root, 'licensing/inventory.json'), 'utf8'));
const errors = [];
if (inventory.status !== 'approved') errors.push('Inventory not approved');
if (!Array.isArray(inventory.components) || !inventory.components.length) errors.push('Missing component inventory');
for (const item of inventory.components ?? []) {
  const notice = item.noticePath && resolve(root, item.noticePath);
  if (notice && notice.startsWith(resolve(root, 'LICENSES') + sep) && existsSync(notice)) {
    if (!item.noticeVerified || createHash('sha256').update(readFileSync(notice)).digest('hex') !== item.noticeSha256) errors.push('Notice integrity: ' + item.name);
  }
  if (item.review !== 'approved' || !notice || !notice.startsWith(resolve(root, 'LICENSES') + sep) || !existsSync(notice)) errors.push('Unverified notice: ' + item.name);
}
if (inventory.releaseConditions?.length) errors.push('Outstanding release conditions: ' + inventory.releaseConditions.join('; '));
if (errors.length) { console.error(errors.join('\n')); process.exitCode = 1; }
else console.log('Recorded licensing release checks passed; not a legal certification.');
