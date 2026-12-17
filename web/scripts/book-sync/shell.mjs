// BE01 v0.3: approved copy and graphic, adapted to Starlight.
const copy={
  "es": [
    "OBRA DE REFERENCIA",
    "Valor Transformacional",
    "Comprender, diseñar y realizar valor en sistemas cambiantes",
    "Una obra para comprender las posibilidades de transformación de los sistemas y explorar cómo descubrir, diseñar y evaluar oportunidades de valor.",
    "Comienza la lectura / Consulta el índice",
    "Acerca del libro",
    "Comprender un sistema implica comprender también sus posibilidades de transformación, las condiciones que las hacen accesibles y las trayectorias que pueden seguirse.",
    "Valor Transformacional conecta esta perspectiva con la práctica de la construcción de valor, integrando fundamentos conceptuales, conocimiento científico y propuestas metodológicas.",
    "La obra distingue entre conocimiento establecido, resultados de investigación, hipótesis y propuestas de aplicación.",
    "Tres partes, una perspectiva integrada",
    "I. Comprendiendo las transformaciones — Sistemas, capacidades, posibilidades accesibles, condiciones y trayectorias. — 6 capítulos · Síntesis y reflexión — Descubre la Parte I",
    "II. Diseñando el valor — Comprender el contexto, identificar oportunidades, diseñar alternativas y actuar. — En preparación",
    "III. Evolucionando el valor — Evaluar resultados, aprender y evolucionar las prácticas de construcción de valor. — En preparación",
    "Cómo utilizar este libro",
    "Lectura progresiva — Sigue la secuencia de capítulos y construye una comprensión integrada.",
    "Consulta selectiva — Accede a conceptos, apartados, glosario y referencias.",
    "Aprendizaje activo — Trabaja con ejemplos, ejercicios y preguntas de reflexión.",
    "Todo comienza por comprender el sistema",
    "Parte I · Capítulo 1 · Pensar en sistemas",
    "Comienza la lectura / Consulta el índice general"
  ],
  "en": [
    "REFERENCE WORK",
    "Transformational Value",
    "Understanding, Designing and Realizing Value in Changing Systems",
    "A work for understanding the transformation possibilities of systems and exploring how to discover, design and evaluate opportunities for value.",
    "Start reading / Explore the contents",
    "About the book",
    "Understanding a system also involves understanding its transformation possibilities, the conditions that make them accessible and the trajectories that may be followed.",
    "Transformational Value connects this perspective with the practice of value construction, integrating conceptual foundations, scientific knowledge and methodological proposals.",
    "The work distinguishes established knowledge, research findings, hypotheses and proposals for application.",
    "Three parts, one integrated perspective",
    "I. Understanding Transformation — Systems, capabilities, accessible possibilities, conditions and trajectories. — 6 chapters · Synthesis and reflection — Explore Part I",
    "II. Designing Value — Understand context, identify opportunities, design alternatives and act. — In preparation",
    "III. Evolving Value — Evaluate outcomes, learn and evolve value construction practices. — In preparation",
    "How to use this book",
    "Progressive reading — Follow the chapter sequence and build an integrated understanding.",
    "Selective consultation — Access concepts, sections, glossary and references.",
    "Active learning — Work with examples, exercises and reflection questions.",
    "It all begins with understanding the system",
    "Part I · Chapter 1 · Thinking in Systems",
    "Start reading / Explore the table of contents"
  ]
};
const graphic="<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 360 260\" role=\"img\" aria-labelledby=\"t\"><title id=\"t\">Transformación y valor — identidad editorial C</title><ellipse cx=\"125\" cy=\"130\" rx=\"105\" ry=\"104\" fill=\"var(--tg)\" fill-opacity=\".06\" stroke=\"var(--tg)\" stroke-width=\"1.5\"/><ellipse cx=\"125\" cy=\"130\" rx=\"86\" ry=\"85\" fill=\"none\" stroke=\"var(--tg)\" stroke-opacity=\".25\" stroke-dasharray=\"2 5\"/><ellipse cx=\"235\" cy=\"130\" rx=\"105\" ry=\"104\" fill=\"var(--cv)\" fill-opacity=\".06\" stroke=\"var(--cv)\" stroke-width=\"1.5\"/><ellipse cx=\"235\" cy=\"130\" rx=\"86\" ry=\"85\" fill=\"none\" stroke=\"var(--cv)\" stroke-opacity=\".25\" stroke-dasharray=\"2 5\"/><g stroke=\"var(--tg)\" stroke-opacity=\".65\" stroke-width=\"1.3\"><path d=\"M50 120 L88 68\"/><path d=\"M50 120 L94 152\"/><path d=\"M88 68 L132 90\"/><path d=\"M88 68 L118 45\"/><path d=\"M132 90 L94 152\"/><path d=\"M94 152 L120 196\"/><path d=\"M132 90 L167 136\"/><path d=\"M120 196 L167 136\"/><path d=\"M94 152 L167 136\"/><path d=\"M118 45 L158 62\"/></g><g fill=\"var(--tg)\"><circle cx=\"50\" cy=\"120\" r=\"3.8\"/><circle cx=\"88\" cy=\"68\" r=\"3.8\"/><circle cx=\"132\" cy=\"90\" r=\"6\"/><circle cx=\"94\" cy=\"152\" r=\"3.8\"/><circle cx=\"120\" cy=\"196\" r=\"3.8\"/><circle cx=\"118\" cy=\"45\" r=\"3.8\"/><circle cx=\"158\" cy=\"62\" r=\"3.8\"/><circle cx=\"167\" cy=\"136\" r=\"6\"/></g><g stroke=\"var(--cv)\" stroke-opacity=\".65\" stroke-width=\"1.3\"><path d=\"M194 83 L238 58\"/><path d=\"M194 83 L220 138\"/><path d=\"M238 58 L284 97\"/><path d=\"M220 138 L284 97\"/><path d=\"M220 138 L262 190\"/><path d=\"M262 190 L306 151\"/><path d=\"M284 97 L306 151\"/><path d=\"M220 138 L306 151\"/><path d=\"M262 190 L221 210\"/></g><g fill=\"var(--cv)\"><circle cx=\"194\" cy=\"83\" r=\"3.8\"/><circle cx=\"238\" cy=\"58\" r=\"3.8\"/><circle cx=\"220\" cy=\"138\" r=\"6\"/><circle cx=\"284\" cy=\"97\" r=\"3.8\"/><circle cx=\"262\" cy=\"190\" r=\"6\"/><circle cx=\"306\" cy=\"151\" r=\"3.8\"/><circle cx=\"221\" cy=\"210\" r=\"3.8\"/></g><path d=\"M132 90 Q180 46 194 83 M167 136 Q190 115 220 138 M120 196 Q173 225 221 210\" fill=\"none\" stroke=\"var(--tg)\" stroke-opacity=\".6\" stroke-dasharray=\"4 4\" stroke-width=\"1.4\"/></svg>";
const front=(title,cover=false)=>'---\ntitle: '+JSON.stringify(title)+'\n'+(cover?'template: splash\n':'')+'---\n\n';
export function shellPages(lang){
 const a=copy[lang],es=lang==='es',base=(es?'':'/en')+'/library/book/',part=base+'part-01/',chapter=part+'ch-01/';
 const link=(url,label,cls='')=>'<a class="'+(cls||'tgcv-editorial-link')+'" href="'+url+'"><span class="tgcv-link-label">'+label+'</span> <span class="tgcv-link-arrow" aria-hidden="true">→</span></a>';
 const actions=(s)=>{const [x,y]=s.split(' / ');return link(chapter,x,'book-cta')+' '+link(base+'contents/',y);};
 const useIcons=["<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 5v15M3 4h5l4 2 4-2h5v15h-5l-4 2-4-2H3z\"/></svg>","<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"10\" cy=\"10\" r=\"6\"/><path d=\"m15 15 6 6\"/></svg>","<svg class=\"book-resource-icon\" aria-hidden=\"true\" focusable=\"false\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M5 19l4-1L20 7l-4-4L5 14zM13 6l4 4M4 21h16\"/></svg>"];
 const tiles=(items,parts=false)=>items.map((s,i)=>{const p=s.split(' — ');return '<article class="book-tile">'+(parts?'':useIcons[i])+'<h3>'+p[0]+'</h3><p>'+p[1]+'</p>'+(parts?'<p>'+p.slice(2, i===0?3:undefined).join(' · ')+'</p>'+(i===0?link(part,p[3]):''):'')+'</article>';}).join('');
 const title=es?'<span class="book-cv">Valor</span><br><span class="book-tg">Transformacional</span>':'<span class="book-tg">Transformational</span><br><span class="book-cv">Value</span>';
 const cover=front(a[1],true)+'<div class="book-cover"><section class="book-hero"><div><small>'+a[0]+'</small><h1>'+title+'</h1><p class="book-subtitle">'+a[2]+'</p><p>'+a[3]+'</p><p>'+actions(a[4])+'</p></div>'+graphic.replace('Transformación y valor — identidad editorial C',es?'Transformación y valor':'Transformation and value')+'</section><section class="book-mist"><h2>'+a[5]+'</h2>'+a.slice(6,9).map(x=>'<p>'+x+'</p>').join('')+'</section><section><h2>'+a[9]+'</h2><div class="book-cards">'+tiles(a.slice(10,13),true)+'</div></section><section class="book-sand"><h2>'+a[13]+'</h2><div class="book-cards">'+tiles(a.slice(14,17))+'</div></section><section class="book-close"><h2>'+a[17]+'</h2><p>'+a[18]+'</p><p>'+actions(a[19])+'</p></section></div>\n';
 const p=a[10].split(' — ');
 return [[base,cover],[part,front(es?'Introducción':'Introduction')+'<p class="book-part-context">'+p[0]+'</p>\n\n'+p[1]+'\n\n'+p[2]+'\n\n'+link(chapter,a[4].split(' / ')[0])+'\n\n'+link(base+'contents/',a[4].split(' / ')[1])+'\n']];
}
