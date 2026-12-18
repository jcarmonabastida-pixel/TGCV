// Progressive enhancement; original content remains readable without JavaScript.
if (/^\/(en\/)?library\/book(?:\/|$)/.test(location.pathname)) {
 const es=!location.pathname.startsWith('/en/');
 const main=document.querySelector('.sl-markdown-content');
 if(main){
  const resourceIcons={"objectives":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"9\"/><circle cx=\"12\" cy=\"12\" r=\"5\"/><circle cx=\"12\" cy=\"12\" r=\"1\"/></svg>","definition":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 5v15M3 4h5l4 2 4-2h5v15h-5l-4 2-4-2H3z\"/></svg>","idea":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M9 18h6m-5 3h4M8 15a7 7 0 1 1 8 0l-1 3H9z\"/></svg>","reflection":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 4h16v12H9l-5 5z\"/><path d=\"M9 8a3 3 0 0 1 6 0c0 2-3 2-3 4m0 2h.01\"/></svg>","example":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"4\" y=\"4\" width=\"16\" height=\"16\" rx=\"2\"/><path d=\"M8 9h8m-8 4h8m-8 4h4\"/></svg>","exercise":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M5 19l4-1L20 7l-4-4L5 14zM13 6l4 4M4 21h16\"/></svg>","search":"<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"10\" cy=\"10\" r=\"6\"/><path d=\"m15 15 6 6\"/></svg>"};
  const headings=[...main.querySelectorAll('h2,h3,h4,h5,h6')];
  for(const h of headings){
   const label=h.textContent.trim();
   const kind=/^(Objetivos de aprendizaje|Learning objectives)$/i.test(label)?'objectives':/^(Idea clave|Key idea)$/i.test(label)?'idea':/^(Preguntas? (?:de|para la) reflexión|Reflection(?: questions)?)$/i.test(label)?'reflection':/^(Una definición operativa|A working definition)$/i.test(label)?'definition':/^(Ejemplo|Example):/i.test(label)?'example':/^(Ejercicio (?:de aplicación|integrador)|Application exercise|Integrative exercise)/i.test(label)?'exercise':null;
   if(kind){h.classList.add('book-didactic','book-'+kind);h.insertAdjacentHTML('afterbegin',resourceIcons[kind]);}
  }
  // Move complete Starlight heading wrappers, not headings inside them.
  for(const h of headings){
   if(!/^(Solución razonada del ejercicio|Resolución razonada del ejercicio|Guía razonada de resolución|Worked solution)$/i.test(h.textContent.trim()))continue;
   const unit=h.closest('.sl-heading-wrapper')||h;
   if(unit.parentElement!==main)continue;
   const level=Number(h.tagName[1]),nodes=[];
   for(let n=unit.nextElementSibling;n;n=n.nextElementSibling){
    const next=n.matches('h1,h2,h3,h4,h5,h6')?n:n.matches('.sl-heading-wrapper')?n.querySelector('h1,h2,h3,h4,h5,h6'):null;
    if(next&&Number(next.tagName[1])<=level)break;
    // Leave an explicit anchor for the next peer section outside the disclosure.
    if(n.matches('a[id]')){const following=n.nextElementSibling;const nh=following?.matches('.sl-heading-wrapper')?following.querySelector('h1,h2,h3,h4,h5,h6'):following;if(nh&&/^H[1-6]$/.test(nh.tagName)&&Number(nh.tagName[1])<=level)break;}
    nodes.push(n);
   }
   if(!nodes.length)continue;
   const details=document.createElement('details'),summary=document.createElement('summary'),body=document.createElement('div'),label=document.createElement('span');
   details.className='book-solution';body.className='book-solution-body';label.textContent=h.textContent.trim();
   summary.insertAdjacentHTML('afterbegin',resourceIcons.exercise);summary.append(label);
   unit.before(details);details.append(summary,body);body.append(unit,...nodes);
   // Preserve the original heading and anchor for TOC and deep links.
   unit.classList.add('book-solution-original-heading');
  }
  const revealSolution=()=>{let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{return;}if(!id)return;const target=document.getElementById(id);const d=target?.closest('details.book-solution');if(d){d.open=true;target.scrollIntoView();}};
  window.addEventListener('hashchange',revealSolution);revealSolution();
  // Search only existing editorial entries, without rewriting or inventing synonyms.
  const collection=location.pathname.match(/\/(glossary|references)\/?$/)?.[1];
  if(collection){
   // Markdown can place anchors in paragraphs and Starlight wraps headings.
   // Explicit generation markers identify entries independently of that markup.
   const anchors=[...main.querySelectorAll('a[data-book-entry="'+collection+'"]')];
   const entryUnits=anchors.map(anchor=>{
    let unit=anchor;
    while(unit.parentElement&&unit.parentElement!==main)unit=unit.parentElement;
    return {anchor,unit};
   }).filter(({unit})=>unit.parentElement===main);
   const boundaries=new Set(entryUnits.map(({unit})=>unit));
   const groups=entryUnits.map(({anchor,unit})=>{
    const nodes=[unit];
    for(let n=unit.nextElementSibling;n&&!boundaries.has(n);n=n.nextElementSibling){
     // Bibliographic section headings and editorial notes are not citations.
     if(collection==='references'&&n.matches('h1,h2,h3,h4,h5,h6,.sl-heading-wrapper,hr'))break;
     nodes.push(n);
    }
    const indexLinks=collection==='glossary'?[...main.querySelectorAll('li > a[href^="#"]')].filter(a=>a.getAttribute('href')==='#'+anchor.id).map(a=>a.closest('li')).filter(li=>!nodes.some(n=>n.contains(li))):[];
    [...nodes,...indexLinks].forEach(n=>n.setAttribute('data-book-filter-item',''));
    return {anchor,nodes:[...nodes,...indexLinks],text:nodes.map(n=>n.textContent).join(' ')};
   });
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
  // A genuinely scrollable table must enter the keyboard tab order.
  // Recheck after fonts, resizing, and opening a previously hidden solution.
  const tables=[...main.querySelectorAll('table')].filter(t=>!t.hasAttribute('tabindex'));
  if(tables.length){
   const refreshTables=()=>{for(const t of tables){
    if(t.clientWidth>0&&t.scrollWidth>t.clientWidth)t.tabIndex=0;
    else t.removeAttribute('tabindex');
   }};
   const observer=new ResizeObserver(refreshTables);
   tables.forEach(t=>observer.observe(t));
   refreshTables();document.fonts.ready.then(refreshTables);
   window.addEventListener('resize',refreshTables,{passive:true});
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
