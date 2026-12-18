import { editorialTitle, parseEditorial } from './parser.mjs';
import { renderManuscript } from './render.mjs';

const front = title => '---\ntitle: '+JSON.stringify(title)+'\n---\n\n';
const body = text => text.replace(/^---\n[\s\S]*?\n---\n\n/,'');
const escapeLabel = text => text.replace(/[\\\[\]]/g,'\\$&');

export function renderGlossary(lang, docs, catalog, originals, dispositions) {
  const terms = docs.filter(d=>d.metadata.language===lang && /^TV-TERM-\d+$/.test(d.metadata.content_id));
  if (terms.length!==43) throw new Error('Unexpected Part I glossary count');
  const items = terms.map(d=>({d,title:editorialTitle({...d,tree:parseEditorial(originals.get(d.path)).tree}),anchor:catalog.get(d.path).defaultAnchor}));
  items.sort((a,b)=>a.title.localeCompare(b.title,lang)||a.anchor.localeCompare(b.anchor,'en'));
  const index = items.map(x=>'- ['+escapeLabel(x.title)+'](#'+x.anchor+')').join('\n');
  const entries = items.map(({d,title,anchor})=>{
    const rendered=body(renderManuscript(d,originals.get(d.path),dispositions.get(d.path)));
    return '<a id="'+anchor+'" data-book-entry="glossary"></a>\n\n## '+title+'\n\n'+rendered.replace(/^\s*# [^\n]+\n/,'');
  });
  return front(lang==='es'?'Glosario':'Glossary')+index+'\n\n'+entries.join('\n\n');
}

export function renderContents(lang, docs, catalog, originals) {
  const chapters=docs.filter(d=>d.metadata.language===lang && /^TV-CH-\d+$/.test(d.metadata.content_id)).sort((a,b)=>a.metadata.content_id.localeCompare(b.metadata.content_id,'en'));
  if(chapters.length!==6 || chapters.reduce((n,d)=>n+d.sections.length,0)!==56) throw new Error('Unexpected Part I chapter inventory');
  const es=lang==='es',prefix=es?'':'/en',base=prefix+'/library/book/';
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const lines=chapters.map(d=>{
    const title=editorialTitle({...d,tree:parseEditorial(originals.get(d.path)).tree});
    const route=catalog.get(d.path).route;
    return '<details class="book-chapter-index"><summary>'+esc(Number(d.metadata.content_id.slice(-2))+'. '+title)+'</summary><p><a href="'+esc(route)+'">'+(es?'Leer capítulo completo':'Read full chapter')+' →</a></p><ul>'+d.sections.map(s=>'<li><a href="'+esc(route+'#'+s.anchor)+'">'+esc(s.title)+'</a></li>').join('')+'</ul></details>';
  });
  return front(es?'Índice general':'Contents')+'## '+(es?'Parte I · Comprendiendo las transformaciones':'Part I · Understanding Transformation')+'\n\n'+
    '['+(es?'Introducción a la Parte I':'Introduction to Part I')+']('+base+'part-01/)\n\n'+
    '<div class="book-index">'+lines.join('')+'</div>\n\n- ['+(es?'Síntesis y reflexión':'Synthesis and reflection')+']('+base+'part-01/synthesis/)\n\n## '+(es?'Parte II · Diseñando el valor':'Part II · Designing Value')+'\n\n'+(es?'En preparación':'In preparation')+'\n\n## '+(es?'Parte III · Evolucionando el valor':'Part III · Evolving Value')+'\n\n'+(es?'En preparación':'In preparation')+'\n';
}
