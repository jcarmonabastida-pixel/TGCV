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
    return '<a id="'+anchor+'"></a>\n\n## '+title+'\n\n'+rendered.replace(/^\s*# [^\n]+\n/,'');
  });
  return front(lang==='es'?'Glosario':'Glossary')+index+'\n\n'+entries.join('\n\n');
}

export function renderContents(lang, docs, catalog, originals) {
  const chapters=docs.filter(d=>d.metadata.language===lang && /^TV-CH-\d+$/.test(d.metadata.content_id)).sort((a,b)=>a.metadata.content_id.localeCompare(b.metadata.content_id,'en'));
  if(chapters.length!==6 || chapters.reduce((n,d)=>n+d.sections.length,0)!==56) throw new Error('Unexpected Part I chapter inventory');
  const prefix=lang==='en'?'/en':'';
  const lines=chapters.map(d=>{
    const title=editorialTitle({...d,tree:parseEditorial(originals.get(d.path)).tree});
    const route=catalog.get(d.path).route;
    return '## ['+escapeLabel(title)+']('+route+')\n\n'+d.sections.map(s=>'- ['+escapeLabel(s.title)+']('+route+'#'+s.anchor+')').join('\n');
  });
  return front(lang==='es'?'Índice general':'Contents')+'## '+(lang==='es'?'Parte I':'Part I')+'\n\n'+lines.map(x=>x.replace(/^## /,'### ')).join('\n\n')+'\n\n- ['+(lang==='es'?'Síntesis y reflexión':'Synthesis and reflection')+']('+prefix+'/library/book/part-01/synthesis/)\n';
}
