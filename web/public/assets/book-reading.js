// Progressive enhancement; original content remains readable without JavaScript.
if (/^\/(en\/)?library\/book(?:\/|$)/.test(location.pathname)) {
 const es=!location.pathname.startsWith('/en/');
 const main=document.querySelector('.sl-markdown-content');
 if(main){
  const headings=[...main.querySelectorAll('h2,h3,h4,h5,h6')];
  for(const h of headings){
   const label=h.textContent.trim();
   const kind=/^(Objetivos de aprendizaje|Learning objectives)$/i.test(label)?'objectives':/^(Idea clave|Key idea)$/i.test(label)?'idea':/^(Preguntas? (?:de|para la) reflexión|Reflection(?: questions)?)$/i.test(label)?'reflection':/^(Una definición operativa|A working definition)$/i.test(label)?'definition':/^(Ejemplo|Example):/i.test(label)?'example':/^(Ejercicio (?:de aplicación|integrador)|Application exercise|Integrative exercise)/i.test(label)?'exercise':null;
   if(kind) h.classList.add('book-didactic','book-'+kind);
  }
  for(const h of headings){
   if(!/^(Solución razonada del ejercicio|Resolución razonada del ejercicio|Guía razonada de resolución|Worked solution)$/i.test(h.textContent.trim()))continue;
   const details=document.createElement('details'),summary=document.createElement('summary');
   details.className='book-solution';summary.textContent=h.textContent.trim();
   h.before(details);details.append(summary,h);
   h.classList.add('book-solution-heading');
   while(details.nextElementSibling){const n=details.nextElementSibling;if(/^H[1-6]$/.test(n.tagName)&&Number(n.tagName[1])<=Number(h.tagName[1]))break;details.append(n);}
  }
  // Search only existing editorial entries, without rewriting or inventing synonyms.
  const collection=location.pathname.match(/\/(glossary|references)\/?$/)?.[1];
  if(collection){
   const anchors=[...main.querySelectorAll('a[id]')].filter(a=>collection==='references'?/^tv-ref-\d+$/.test(a.id):!!a.nextElementSibling?.matches('h2'));
   const groups=anchors.map((a,i)=>{const nodes=[a];let n=a.nextElementSibling;while(n&&n!==anchors[i+1]){nodes.push(n);n=n.nextElementSibling;}return {anchor:a,nodes,text:nodes.map(n=>n.textContent).join(' ')};});
   const normalize=s=>s.normalize('NFD').replace(/\p{M}/gu,'').toLocaleLowerCase(es?'es':'en');
   if(groups.length){
    const label=document.createElement('label'),input=document.createElement('input'),status=document.createElement('p');
    label.className='book-search';label.textContent=collection==='glossary'?(es?'Buscar conceptos':'Search concepts'):(es?'Buscar referencias':'Search references');
    input.type='search';label.append(input);status.setAttribute('role','status');main.prepend(label,status);
    const apply=()=>{const q=normalize(input.value.trim());let count=0;for(const g of groups){const show=normalize(g.text).includes(q);g.nodes.forEach(n=>n.hidden=!show);if(show)count++;}status.textContent=count+' / '+groups.length;};
    input.addEventListener('input',apply);apply();
    const reveal=()=>{if(!location.hash)return;let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}if(groups.some(g=>g.anchor.id===id)){input.value='';apply();document.getElementById(id)?.scrollIntoView();}};
    window.addEventListener('hashchange',reveal);
   }
  }
  const index=main.querySelector('.book-index');
  if(index){
   const button=document.createElement('button');button.type='button';button.className='book-control';
   const items=[...index.querySelectorAll('details')];
   const update=()=>button.textContent=items.every(d=>d.open)?(es?'Contraer todos':'Collapse all'):(es?'Expandir todos':'Expand all');
   button.onclick=()=>{const open=!items.every(d=>d.open);items.forEach(d=>d.open=open);update();};
   items.forEach(d=>d.addEventListener('toggle',update));update();index.before(button);
  }
  for(const img of main.querySelectorAll('img[src*="/assets/book/"]')){
   img.loading='lazy';
   const original=img.getAttribute('src');
   const theme=()=>{img.src=document.documentElement.dataset.theme==='dark'?original.replace(/\.svg$/,'.dark.svg'):original;};
   new MutationObserver(theme).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});theme();
   const button=document.createElement('button');button.type='button';button.className='book-control book-zoom';button.textContent=es?'Ampliar ilustración':'Enlarge illustration';
   img.after(button);
   button.onclick=()=>{
    const dialog=document.createElement('dialog');dialog.className='book-viewer';dialog.setAttribute('aria-label',img.alt||button.textContent);
    const toolbar=document.createElement('div'),viewport=document.createElement('div'),large=img.cloneNode();viewport.className='book-viewport';large.loading='eager';let zoom=1;
    const set=n=>{zoom=Math.max(1,Math.min(4,n));large.style.width=(zoom*100)+'%';large.style.maxWidth='none';};
    for(const [label,action] of [[es?'Reducir':'Zoom out',()=>set(zoom-.25)],[es?'Ampliar':'Zoom in',()=>set(zoom+.25)],[es?'Ajustar':'Fit',()=>set(1)],[es?'Cerrar':'Close',()=>dialog.close()]]){
     const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=action;toolbar.append(b);
    }
    viewport.tabIndex=0;viewport.append(large);dialog.append(toolbar,viewport);document.body.append(dialog);dialog.addEventListener('close',()=>{dialog.remove();button.focus();},{once:true});dialog.showModal();set(1);
   };
  }
 }
}
