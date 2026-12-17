import { execFileSync } from 'node:child_process';
import { readFileSync,writeFileSync } from 'node:fs';
import { darkAsset } from './dark-assets.mjs';
const admission=JSON.parse(readFileSync(new URL('./admission.json',import.meta.url),'utf8'));
const root=execFileSync('git',['rev-parse','--show-toplevel'],{encoding:'utf8'}).trim();
const rows=[],palette=new Map();
const paint=/\b(fill|stroke|stop-color|flood-color|background(?:-color)?)\s*(?:=\s*["']([^"']+)["']|:\s*([^;}"']+))/gi;
function colors(s){return [...s.matchAll(paint)].map(m=>({attribute:m[1].toLowerCase(),color:(m[2]??m[3]).trim().toLowerCase()}));}
function luminance(c){if(c==='white')return 1;if(c==='black')return 0;if(/^#[0-9a-f]{3}$/.test(c))c='#'+[...c.slice(1)].map(x=>x+x).join('');if(!/^#[0-9a-f]{6}$/.test(c))return null;const a=[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*a[0]+.7152*a[1]+.0722*a[2];}
for(const e of admission.entries.filter(e=>e.path.endsWith('.svg'))){
 const bytes=execFileSync('git',['cat-file','blob',e.blob],{cwd:root,maxBuffer:16*1024*1024});
 const original=bytes.toString('utf8'),dark=darkAsset(bytes).toString('utf8');
 const before=colors(original),after=colors(dark);
 const residual=[...new Set([...dark.matchAll(/<(rect|circle|ellipse|polygon|path|polyline)\b[^>]*>/gi)].flatMap(m=>colors(m[0])).filter(x=>x.attribute==='fill'&&(luminance(x.color)??-1)>.55).map(x=>x.color))].sort();
 for(const x of before){const k=x.attribute+' '+x.color;palette.set(k,(palette.get(k)??0)+1);}
 rows.push({path:e.path,blob:e.blob,originalPaint:before.length,darkPaint:after.length,residualLightFills:residual,stylePresent:/<style\b|\bstyle\s*=/.test(original),gradientPresent:/<(?:linearGradient|radialGradient)\b/.test(original)});
}
if(rows.length!==178)throw Error('Unexpected SVG count '+rows.length);
const report={editorial_commit:admission.editorial_commit,illustrations:rows.length,withResidualLightFills:rows.filter(r=>r.residualLightFills.length).length,palette:Object.fromEntries([...palette].sort()),rows,limitations:'Paint inventory only; no rendered contrast or semantic acceptance.'};
const output=process.argv[2]??'/tmp/PT24-SVG-AUDIT.json';
writeFileSync(output,JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({output,illustrations:report.illustrations,withResidualLightFills:report.withResidualLightFills,palette:report.palette},null,2));
