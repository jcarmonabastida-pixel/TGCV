import { describe, expect, it } from 'vitest';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const forbidden = /\b(?:NEXT[234]|V011|V012|C10-S|C10C[-_]\d+|TI[-_]001|B\d{3,4}|REL-\d+|V_CONT|C0[1-9]|C1[0-6]|FX-C\d+|E1-R|E2-R)\b/i;
const bareNext = /\bNEXT\b/;
function files(dir: string): string[] {
  return readdirSync(dir, { withFileTypes: true }).flatMap(e =>
    e.isDirectory() ? files(join(dir, e.name)) : [join(dir, e.name)]);
}
function visible(source: string, svg: boolean): string {
  if (svg) return source.replace(/<!--[\s\S]*?-->/g, '').replace(/<[^>]*>/g, ' ');
  return source.replace(/<!--[\s\S]*?-->/g, '')
    .replace(/^import .*$/gm, '')
    .replace(/\b(?:light|dark|src|href)="[^"]*"/g, '')
    .replace(/\]\([^)]*\)/g, ']');
}
describe('scientific reader copy', () => {
  it('detects internal codes while excluding technical image paths', () => {
    expect(forbidden.test(visible('NEXT2 result', false))).toBe(true);
    expect(bareNext.test('NEXT result')).toBe(true);
    expect(forbidden.test('The next scientific problem')).toBe(false);
    expect(bareNext.test('The next scientific problem')).toBe(false);
    expect(forbidden.test(visible('<text>C10-S</text>', true))).toBe(true);
    expect(forbidden.test(visible('<ScientificFigure light="/NEXT2.svg" alt={"Study"} />', false))).toBe(false);
  });
  it('checks accumulated bilingual pages and scientific SVG text', () => {
    const pages = ['src/content/docs/library/research/evidence', 'src/content/docs/en/library/research/evidence'].flatMap(files).filter(p => /\.mdx?$/.test(p));
    const images = files('public/images/research').filter(p => /\.svg$/.test(p));
    expect(pages.length).toBeGreaterThanOrEqual(26);
    expect(images.length).toBeGreaterThanOrEqual(152);
    const hits = [...pages, ...images].flatMap(p => {
      const copy = visible(readFileSync(p, 'utf8'), p.endsWith('.svg'));
      const match = copy.match(forbidden) ?? copy.match(bareNext);
      return match ? [p + ': ' + match[0]] : [];
    });
    expect(hits).toEqual([]);
  });
});
