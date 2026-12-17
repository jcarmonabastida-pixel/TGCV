import { readFile, readdir, mkdir, writeFile } from 'node:fs/promises';
import { resolve, relative, dirname } from 'node:path';
// Derived assets only. Preserve original SVG bytes.
const root = resolve('public');
const output = resolve('public/visual-derived');
const fonts = resolve('node_modules/@fontsource/ibm-plex-sans');
const weights = [400, 500, 600, 700];
const faces = [];
for (const weight of weights) {
  const css = await readFile(resolve(fonts, weight + '.css'), 'utf8');
  for (const match of css.matchAll(/@font-face\s*\{[^}]+\}/g)) {
    const face = match[0];
    const url = face.match(/url\(\.\/files\/([^)]*\.woff2)\)/);
    if (!url) throw new Error('Missing WOFF2 in font declaration');
    const data = await readFile(resolve(fonts, 'files', url[1]));
    if (!url[1].includes('-latin-') && !url[1].includes('-latin-ext-')) continue;
    faces.push(face.replace(/src:[^;]+;/, 'src:url(data:font/woff2;base64,' + data.toString('base64') + ') format("woff2");'));
  }
}
async function walk(dir) {
  for (const e of await readdir(dir, {withFileTypes:true})) {
    const path = resolve(dir,e.name);
    if (e.isDirectory()) await walk(path);
    else if (e.name.endsWith('.svg')) {
      const svg = await readFile(path,'utf8');
      if (!/<text\b/.test(svg)) continue;
      if (!/<svg\b[^>]*>/.test(svg)) throw new Error('Invalid SVG '+path);
      const style = '<style><![CDATA[' + faces.join('\n') + '\ntext,tspan {font-family:"IBM Plex Sans",sans-serif !important;}]]></style>';
      const dest = resolve(output,relative(root,path));
      await mkdir(dirname(dest),{recursive:true});
      const derived = svg.replace(/<svg\b[^>]*>/,m=>m+style);
      await writeFile(dest,derived);
      if (relative(root,path).startsWith('images/research/') && !relative(root,path).startsWith('images/research/editorial/') && !e.name.endsWith('.dark.svg')) {
        const palette = {'#f8faf9':'#171b20','#24343b':'#e6e9ec','#176b78':'#83c9d0','#9c542f':'#e6ad89','#62747b':'#c4cbd1'};
        const dark = svg.replace(/#[0-9a-f]{6}\b/gi, color => {
          const replacement = palette[color.toLowerCase()];
          if (!replacement) throw new Error('Unmapped research color '+color+' in '+path);
          return replacement;
        }).replace(/<svg\b[^>]*>/,m=>m+style);
        await writeFile(dest.replace(/\.svg$/,'.dark.svg'),dark);
      }
      console.log(relative(root,dest));
    }
  }
}
await walk(resolve(root,'images'));
await walk(resolve(root,'icons'));
