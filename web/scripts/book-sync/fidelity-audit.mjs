import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';
import remarkGfm from 'remark-gfm';
import { parse as parseHtml } from 'parse5';
import { parseEditorial, editorialTitle, walk, plainText } from './parser.mjs';
import { verifyAdmission } from './admission.mjs';
import { inventoryDocument } from './inventory.mjs';
import { originalAsset, sha256 } from './assets.mjs';
import { buildCatalog } from './catalog.mjs';
import { approvedResearchDisposition, applyApprovedReferences } from './approved-references.mjs';
import { resolveReference } from './resolver.mjs';
import { palette } from './dark-assets.mjs';

// Independent verification of emitted bytes: never call generateBook,
// renderManuscript, transformDocument, renderGlossary or darkAsset.
const read = p => readFileSync(p, 'utf8');
const load = name => JSON.parse(read(new URL(name, import.meta.url)));
const equal = (actual, expected, label) => {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) throw new Error('Fidelity: ' + label);
};
const require = (condition, label) => { if (!condition) throw new Error('Fidelity: ' + label); };
const body = value => {
  const match = /^---\r?\n[\s\S]*?\r?\n---\r?\n/.exec(value);
  require(match, 'frontmatter missing');
  return value.slice(match[0].length);
};
const webBody = value => {
  require(value.startsWith('---\n') && /^---\n[\s\S]*?\n---\n\n/.test(value), 'derived frontmatter');
  return value.replace(/^---\n[\s\S]*?\n---\n\n/, '');
};
const frontTitle = content => JSON.parse(/^---\ntitle: (.+)\n---\n\n/.exec(content)?.[1] ?? 'null');
const digest = value => sha256(Buffer.from(value));
const normalize = s => s.replace(/\s+/gu, ' ').trim();

function expectedBody(doc, source, catalog, mappings, stats) {
  const parsed = parseEditorial(source);
  const patches = [];
  for (const section of doc.sections) patches.push({
    start: section.offset, end: section.offset, value: '<a id="' + section.anchor + '"></a>\n\n',
  });
  for (const node of walk(parsed.tree)) {
    if (!['link', 'image', 'definition'].includes(node.type)) continue;
    const target = node.url;
    const record = approvedResearchDisposition(doc, { target }, mappings) ?? resolveReference(doc.path, target, catalog);
    const start = node.position.start.offset, end = node.position.end.offset;
    const raw = parsed.body.slice(start, end);
    if (record.status === 'external') { stats.external++; continue; }
    if (record.status === 'narrative_preserved') {
      require(node.type === 'link' && raw.startsWith('[') && raw.endsWith(')') && raw.lastIndexOf('](') > 0, 'narrative syntax');
      patches.push({ start, end, value: raw.slice(1, raw.lastIndexOf('](')) });
      stats.narrative++;
    } else {
      require(record.status === 'resolved' && record.href.startsWith('/'), 'unapproved reference ' + doc.path);
      const at = raw.lastIndexOf(target);
      require(at >= 0, 'original destination missing');
      patches.push({ start: start + at, end: start + at + target.length, value: record.href });
      stats.resolved++;
    }
  }
  // Forward-only partition of the original: every byte outside these
  // explicit spans must survive, including markup, whitespace and Unicode.
  let cursor = 0, expected = '';
  for (const p of patches.sort((a,b) => a.start-b.start || a.end-b.end)) {
    require(p.start >= cursor && p.end >= p.start && p.end <= parsed.body.length, 'overlapping allowed spans');
    expected += parsed.body.slice(cursor,p.start) + p.value;
    cursor = p.end;
  }
  return expected + parsed.body.slice(cursor);
}

const md = s => unified().use(remarkParse).use(remarkGfm).use(remarkMath).parse(s);
function cells(tree) {
  return [...walk(tree)].filter(n=>n.type==='table').map(t=>t.children.map(row=>row.children.map(c=>normalize(plainText(c)))));
}
function expectations(content) {
  const raw = webBody(content), tree = md(raw), nodes=[...walk(tree)];
  return {
    math: nodes.filter(n=>['math','inlineMath'].includes(n.type)).map(n=>n.value.trim()),
    tables: cells(tree),
    figures: nodes.filter(n=>n.type==='image' && n.url.startsWith('/assets/book/')).map(n=>({src:n.url,alt:n.alt})),
    anchors: [...raw.matchAll(/<a id="([^"]+)"(?: data-book-entry="[^"]+")?><\/a>/g)].map(m=>m[1]),
  };
}

function stageAudit(stage, expectationsFile) {
  const spec = load('./admission.json'), blobs = new Map(), stats={external:0,narrative:0,resolved:0};
  const source = (revision,path) => execFileSync('git',['cat-file','blob',revision+':'+path],{maxBuffer:16*1024*1024});
  const entries = verifyAdmission(spec,(revision,path)=>{const bytes=source(revision,path);blobs.set(path,bytes);return bytes;});
  const docs = entries.filter(e=>e.path.endsWith('.md')).map(e=>inventoryDocument(e.path,blobs.get(e.path).toString('utf8')));
  const assets = entries.filter(e=>e.path.endsWith('.svg')).map(e=>originalAsset(e,blobs.get(e.path)));
  const catalog=buildCatalog(docs,assets), bib=load('./bibliography-candidate.json');
  const mappings=applyApprovedReferences(catalog,load('./DEC-WEB-PT2.4-REF-001.json'),bib,load('./research-mapping-candidate.json'),spec);
  const manifest=JSON.parse(read(join(stage,'manifest.json')));
  const technical=execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim();
  equal(manifest.editorial_commit,spec.editorial_commit,'editorial commit');
  equal(manifest.technical_commit,technical,'technical commit');
  const checked=new Set(), expectedPages={}, pairs=new Map(), reports=[], figures=[];
  const file=path=>{const bytes=readFileSync(join(stage,path));const rows=manifest.entries.filter(e=>e.output_path===path);
    require(rows.length>0&&rows.every(e=>e.output_sha256===sha256(bytes)),'output hash '+path);checked.add(path);return bytes;};
  const route=path=>'web/src/content/docs'+path.slice(0,-1)+'.md';
  const register=(url,content)=>{require(!expectedPages[url],'duplicate page '+url);expectedPages[url]=expectations(content);};
  const termData=[];
  for(const doc of docs) {
    const raw=blobs.get(doc.path).toString('utf8'), parsed=parseEditorial(raw);
    equal(parsed.metadata.language_pair_id,doc.metadata.content_id,'pair identity '+doc.path);
    const group=pairs.get(doc.metadata.content_id)??{};
    require(!group[doc.metadata.language],'duplicate language '+doc.path);
    group[doc.metadata.language]=doc;pairs.set(doc.metadata.content_id,group);
    const text=expectedBody(doc,raw,catalog,mappings,stats);
    const title=editorialTitle({...doc,tree:parsed.tree});
    const dest=catalog.get(doc.path);
    const row={id:doc.metadata.content_id,lang:doc.metadata.language,source:doc.path,sourceSha:sha256(blobs.get(doc.path)),sections:doc.sections.map(s=>s.anchor),bodySha:digest(text)};
    if(doc.metadata.content_id.startsWith('TV-TERM-')) {
      // Only the standalone first H1 is replaced by the collection H2.
      const content=text.replace(/^\s*# [^\n]+\n/,'');
      require(content!==text,'glossary H1 '+doc.path);
      termData.push({doc,title,anchor:dest.defaultAnchor,content});
    } else {
      const actual=file(route(dest.route)).toString('utf8');
      equal(webBody(actual),text,'all chapter/synthesis bytes '+doc.path);
      equal(frontTitle(actual),(/^TV-CH-\d+$/.test(row.id)?Number(row.id.slice(-2))+'. ':'')+title,'title '+doc.path);
      register(dest.route,actual);
    }
    reports.push(row);
  }
  equal(docs.length,100,'100 manuscripts and terms');
  equal(pairs.size,50,'50 language pairs');
  for(const [id,p] of pairs) {
    require(p.es&&p.en,'missing language '+id);
    equal(p.es.sections.map(x=>x.anchor),p.en.sections.map(x=>x.anchor),'numbered sections '+id);
    if(id.startsWith('TV-TERM-')) equal(catalog.get(p.es.path).defaultAnchor,catalog.get(p.en.path).defaultAnchor,'term anchor '+id);
  }
  for(const lang of ['es','en']) {
    const root=(lang==='en'?'/en':'')+'/library/book/';
    const terms=termData.filter(x=>x.doc.metadata.language===lang).sort((a,b)=>a.title.localeCompare(b.title,lang)||a.anchor.localeCompare(b.anchor,'en'));
    equal(terms.length,43,'terms '+lang);
    const glossary=file(route(root+'glossary/')).toString('utf8'), gbody=webBody(glossary);
    const index=terms.map(t=>'- ['+t.title.replace(/[\\\[\]]/g,'\\$&')+'](#'+t.anchor+')').join('\n');
    const entries=terms.map(t=>'<a id="'+t.anchor+'" data-book-entry="glossary"></a>\n\n## '+t.title+'\n\n'+t.content).join('\n\n');
    equal(gbody,index+'\n\n'+entries,'86 glossary full entries '+lang);
    equal(frontTitle(glossary),lang==='es'?'Glosario':'Glossary','glossary title');
    register(root+'glossary/',glossary);
    const contents=file(route(root+'contents/')).toString('utf8');
    const chapters=docs.filter(d=>d.metadata.language===lang&&/^TV-CH-\d+$/.test(d.metadata.content_id));
    equal(frontTitle(contents),lang==='es'?'Índice general':'Contents','contents title');
    const links=[...webBody(contents).matchAll(/href="([^"]+#section-\d+-\d+)"/g)].map(m=>m[1]);
    equal(links,chapters.sort((a,b)=>a.metadata.content_id.localeCompare(b.metadata.content_id)).flatMap(d=>d.sections.map(s=>catalog.get(d.path).route+'#'+s.anchor)),'56 contents links '+lang);
    equal(links.length,56,'contents count');
    register(root+'contents/',contents);
    const b=bib.sources.find(s=>s.lang===lang), original=source(spec.editorial_commit,b.appendix.path).toString('utf8');
    equal(body(original).trim(),b.appendix.body.trim(),'bibliography source body '+lang);
    const ch=blobs.get(b.chapter.path).toString('utf8');
    for(const entry of b.chapter.entries) require(ch.includes(entry.citation),'chapter citation provenance '+entry.anchor);
    const appendix=b.appendix.body.replace(/^\s*# [^\n]+\n/,'')
      .replaceAll('[references/references.yml](../../../references/references.yml)','references/references.yml')
      .replace(/<a id="(tv-ref-\d+)"><\/a>/g,'<a id="$1" data-book-entry="references"></a>');
    const refs=file(route(root+'references/')).toString('utf8');
    equal(frontTitle(refs),lang==='es'?'Referencias y lecturas adicionales':'References and further reading','bibliography title');
    equal(webBody(refs),appendix+'\n\n## '+(lang==='es'?'Referencias del capítulo 6':'Chapter 6 references')+'\n\n'+b.chapter.entries.map(e=>'<a id="'+e.registry_ids[0].toLowerCase()+'" data-book-entry="references"></a>\n\n'+e.citation).join('\n\n')+'\n','full authorized bibliography '+lang);
    register(root+'references/',refs);
  }
  const bibAnchors=lang=>expectedPages[(lang==='en'?'/en':'')+'/library/book/references/'].anchors.filter(x=>/^tv-ref-\d+$/.test(x)).sort();
  equal(bibAnchors('es'),bibAnchors('en'),'parallel bibliography IDs');equal(bibAnchors('es').length,35,'35 references per language');
  const svgPairs=new Map();
  for(const asset of assets) {
    const light=file(asset.output_path), dark=file(asset.output_path.replace(/\.svg$/,'.dark.svg'));
    require(light.equals(asset.bytes),'original SVG bytes '+asset.source_path);
    // Compare exact non-paint spans plus each approved explicit token.
    const input=light.toString('utf8'), output=dark.toString('utf8');
    const paint=/\b(fill|stroke)\s*=\s*(["'])(white|#[0-9a-f]{6}|#[0-9a-f]{3})\2/gi;
    let pos=0, expected='', changes=0;
    for(const m of input.matchAll(paint)){
      const color=palette.get(m[3].toUpperCase());
      expected+=input.slice(pos,m.index)+(color?m[1]+'='+m[2]+color+m[2]:m[0]);pos=m.index+m[0].length;if(color)changes++;
    }
    equal(output,expected+input.slice(pos),'SVG paint-only '+asset.source_path);
    const key=asset.source_path.replace(/\.(es|en)\.svg$/,'.svg');
    const langs=svgPairs.get(key)??[];langs.push(asset.language);svgPairs.set(key,langs);
    figures.push({source:asset.source_path,lightSha:sha256(light),darkSha:sha256(dark),mappedPaint:changes});
  }
  equal(figures.length,178,'178 SVG sources');equal(svgPairs.size,89,'89 SVG pairs');
  for(const [key,langs] of svgPairs) equal(langs.sort(),['en','es'],'SVG language pair '+key);
  equal(checked.size,376,'376 generated outputs');
  equal([...checked].sort(),[...new Set(manifest.entries.map(e=>e.output_path))].sort(),'complete manifest coverage');
  equal(stats,{external:36,narrative:20,resolved:604},'reference dispositions');
  writeFileSync(expectationsFile,JSON.stringify(expectedPages));
  return {status:'PASS_STATIC',scope:'PREVIEW_ONLY',technical,editorial:spec.editorial_commit,documents:reports,figures,pairs:pairs.size,svgPairs:svgPairs.size,checked:checked.size,stats,
    pages:Object.entries(expectedPages).map(([url,e])=>({url,math:e.math.length,tables:e.tables.length,figures:e.figures.length,anchors:e.anchors.length})),
    limitations:'Exact representational preservation; no translation quality, rendered contrast, or publication certification'};
}

function* htmlWalk(node){yield node;for(const c of node.childNodes??[])yield* htmlWalk(c);}
const attr=(n,k)=>n.attrs?.find(a=>a.name===k)?.value;
const hasClass=(n,k)=>(attr(n,'class')??'').split(/\s+/).includes(k);
const textContent=n=>n.nodeName==='#text'?n.value:(n.childNodes??[]).map(textContent).join('');
function cellText(node){
  if(hasClass(node,'katex')) return [...htmlWalk(node)].find(n=>n.tagName==='annotation'&&attr(n,'encoding')==='application/x-tex')?.childNodes?.map(textContent).join('')??'';
  if(node.nodeName==='#text') return node.value;
  return (node.childNodes??[]).map(cellText).join('');
}
// A failed check must not hide the rest of the corpus. Report only
// structural indices, hashes, sizes and first differing codepoint: never
// upload the textual expectations or the generated HTML.
function delta(actual, expected) {
  const x=String(actual??''),y=String(expected??'');
  let i=0;
  while(i<Math.min(x.length,y.length)&&x[i]===y[i])i++;
  return {actualLength:x.length,expectedLength:y.length,
    actualSha:digest(x),expectedSha:digest(y),firstOffset:i,
    actualCode:x.codePointAt(i)??null,expectedCode:y.codePointAt(i)??null,
    whitespaceEqual:normalize(x)===normalize(y),nfcEqual:x.normalize('NFC')===y.normalize('NFC')};
}
function htmlAudit(dist,expectationsFile){
  const expected=JSON.parse(read(expectationsFile)), rows=[],failures=[];
  const fail=(url,control,details)=>failures.push({url,control,...details});
  const compare=(url,control,actual,wanted,details={})=>{
    if(JSON.stringify(actual)!==JSON.stringify(wanted))fail(url,control,{...details,delta:delta(JSON.stringify(actual),JSON.stringify(wanted))});
  };
  for(const [url,e] of Object.entries(expected)){
    try {
      const tree=parseHtml(read(join(dist,url.slice(1),'index.html')));
      const main=[...htmlWalk(tree)].find(n=>hasClass(n,'sl-markdown-content'));
      require(main,'rendered main '+url);
      const nodes=[...htmlWalk(main)], all=[...htmlWalk(tree)];
      const math=nodes.filter(n=>n.tagName==='annotation'&&attr(n,'encoding')==='application/x-tex').map(n=>textContent(n).trim());
      compare(url,'MathML count',math.length,e.math.length);
      for(let i=0;i<Math.min(math.length,e.math.length);i++)
        if(math[i]!==e.math[i])fail(url,'MathML TeX',{index:i,delta:delta(math[i],e.math[i])});
      compare(url,'KaTeX errors',nodes.filter(n=>hasClass(n,'katex-error')).length,0);
      const tables=nodes.filter(n=>n.tagName==='table').map((t,index)=>{
        const r=[...htmlWalk(t)].filter(n=>n.tagName==='tr');
        if(!(r.length&&r[0].childNodes.some(n=>n.tagName==='th')))fail(url,'semantic table header',{index});
        return r.map(tr=>tr.childNodes.filter(n=>['th','td'].includes(n.tagName)).map(n=>normalize(cellText(n))));
      });
      compare(url,'table count',tables.length,e.tables.length);
      for(let i=0;i<Math.min(tables.length,e.tables.length);i++){
        const a=tables[i],b=e.tables[i];
        compare(url,'table row count',a.length,b.length,{table:i});
        for(let j=0;j<Math.min(a.length,b.length);j++){
          compare(url,'table cell count',a[j].length,b[j].length,{table:i,row:j});
          for(let k=0;k<Math.min(a[j].length,b[j].length);k++)
            if(a[j][k]!==b[j][k])fail(url,'table cell text',{table:i,row:j,cell:k,delta:delta(a[j][k],b[j][k])});
        }
      }
      const figures=nodes.filter(n=>n.tagName==='img'&&(attr(n,'src')??'').startsWith('/assets/book/')).map(n=>({src:attr(n,'src'),alt:attr(n,'alt')}));
      compare(url,'figure count',figures.length,e.figures.length);
      for(let i=0;i<Math.min(figures.length,e.figures.length);i++){
        const a=figures[i],b=e.figures[i];
        if(a.src!==b.src)fail(url,'figure destination',{index:i,actual:a.src,expected:b.src});
        if(a.alt!==b.alt)fail(url,'figure alternative text',{index:i,src:b.src,delta:delta(a.alt,b.alt),actualMissing:a.alt==null,expectedMissing:b.alt==null});
      }
      for(const id of e.anchors)compare(url,'unique rendered anchor',all.filter(n=>attr(n,'id')===id).length,1,{id});
      rows.push({url,math:math.length,tables:tables.length,figures:figures.length,anchors:e.anchors.length});
    } catch(error) {
      fail(url,'page inspection',{reason:error.message});
    }
  }
  return {status:failures.length?'STOP':'PASS_HTML',scope:'PREVIEW_ONLY',pages:rows,failures,limitations:'Static HTML structure and formulas; not visual contrast or translation quality'};
}
const [mode,dir,expectationsFile,reportFile]=process.argv.slice(2);
require(['stage','html'].includes(mode)&&dir&&expectationsFile&&reportFile,'usage: stage|html DIR EXPECTATIONS REPORT');
try{
  const result=mode==='stage'?stageAudit(dir,expectationsFile):htmlAudit(dir,expectationsFile);
  writeFileSync(reportFile,JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify({status:result.status,pages:result.pages.length,checked:result.checked??null,failures:result.failures?.length??0}));
  if(result.status==='STOP')process.exitCode=1;
}catch(error){
  // Do not leak original or derived text in workflow logs or artifacts.
  writeFileSync(reportFile,JSON.stringify({status:'STOP',reason:error.message},null,2)+'\n');
  throw error;
}
