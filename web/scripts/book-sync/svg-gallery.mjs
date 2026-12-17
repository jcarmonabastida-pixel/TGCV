import {execFileSync} from 'node:child_process';
import {readFileSync,writeFileSync} from 'node:fs';
import {darkAsset} from './dark-assets.mjs';
const admission=JSON.parse(readFileSync(new URL('./admission.json',import.meta.url),'utf8'));
const entries=admission.entries.filter(e=>e.path.endsWith('.svg'));
if(entries.length!==178)throw Error('Unexpected corpus');
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
const uri=b=>'data:image/svg+xml;base64,'+b.toString('base64');
const rows=entries.map(e=>{
 const b=execFileSync('git',['cat-file','blob',e.blob],{maxBuffer:16*1024*1024});
 const id=e.path.match(/TV-DIA-\d+/)[0],lang=e.path.endsWith('.es.svg')?'es':'en';
 return {id,lang,html:'<article data-lang="'+lang+'" data-priority="'+(/^TV-DIA-0(4[6-9]|5[0-6])$/.test(id)?'yes':'no')+'"><h2>'+esc(id+' · '+lang+' · '+e.path.split('/').pop())+'</h2><div class="pair"><figure class="light"><figcaption>Claro</figcaption><img loading="lazy" alt="'+id+' claro" src="'+uri(b)+'"></figure><figure class="dark"><figcaption>Oscuro</figcaption><img loading="lazy" alt="'+id+' oscuro" src="'+uri(darkAsset(b))+'"></figure></div></article>'};
});
rows.sort((a,b)=>a.id.localeCompare(b.id)||b.lang.localeCompare(a.lang));
const html='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>TGCV · QA BE07</title><style>body{font:16px system-ui;margin:24px;background:#eef4f3;color:#242b31}header{position:sticky;top:0;background:#eef4f3;padding:12px;z-index:1}article{margin:24px 0;border-top:1px solid #176b78}h2{font-size:16px;overflow-wrap:anywhere}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0;padding:12px;border:1px solid #52616b;border-radius:6px;min-width:0}img{width:100%;height:auto;display:block}figcaption{margin-bottom:8px}.light{background:white}.dark{background:#171b20;color:#e6e9ec}[hidden]{display:none!important}@media(max-width:760px){.pair{grid-template-columns:1fr}}</style><header><h1>Galería de control BE07</h1><label>Idioma <select id="lang"><option value="es">Español</option><option value="en">English</option><option value="all">Ambos</option></select></label> <label><input id="priority" type="checkbox" checked> Solo capítulo 1 (alertas)</label> <output id="count"></output></header><main>'+rows.map(r=>r.html).join('')+'</main><script>const lang=document.querySelector("#lang"),priority=document.querySelector("#priority");function filter(){let n=0;document.querySelectorAll("article").forEach(a=>{a.hidden=(lang.value!=="all"&&a.dataset.lang!==lang.value)||(priority.checked&&a.dataset.priority!=="yes");if(!a.hidden)n++});document.querySelector("#count").textContent=n+" ilustraciones"}lang.addEventListener("change",filter);priority.addEventListener("change",filter);filter();</script></html>';
const output=process.argv[2]??'/tmp/PT24-SVG-GALLERY.html';
writeFileSync(output,html,{flag:'wx'});console.log(output);
