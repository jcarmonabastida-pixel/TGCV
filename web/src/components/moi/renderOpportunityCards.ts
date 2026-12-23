import catalog from '../../lib/moi/moi-public-catalog.json';
import publicAssets from '../../lib/moi/moi-public-assets.json';
import {query,selectionUrl,type Selection} from '../../lib/moi/moi-query.mjs';
export function renderOpportunityCards(list:Element,lang:'es'|'en',selection:Selection,mode:'compact'|'full'='full'){
 const results=query(catalog,{...selection,locale:lang});
    const en=lang==='en';
    const make=(tag:string,value?:string,cls?:string)=>{const e=document.createElement(tag);if(value)e.textContent=value;if(cls)e.className=cls;return e};
    const potential:Record<string,string>=en?{exploratory:'Exploratory',complementary:'Complementary',differential:'Differential',transformative:'Transformative'}:{exploratory:'Exploratorio',complementary:'Complementario',differential:'Diferencial',transformative:'Transformador'};
    const maturity:Record<string,string>=en?{conceptual:'Conceptual',methodological:'Methodological'}:{conceptual:'Conceptual',methodological:'Metodológica'};
    const pending=en?'Not characterised':'Sin caracterizar';
    list.replaceChildren(...results.map(o=>{
     const card=make('article',undefined,'moi-result');
     const title=make('h4',o.title);
     if(mode==='full'&&!selection.op){
      const direct=make('a',o.title) as HTMLAnchorElement;
      direct.href=selectionUrl(new URL(location.pathname+'#_top',location.origin),{...selection,op:o.id}).href;
      title.replaceChildren(direct);
     }
     const context=selection.need&&selection.area&&o.contexts.length===1?o.contexts[0]:undefined;
     card.append(title);
     if(context){
      const applicability=make('p',context.justification[lang],'moi-applicability');
      applicability.setAttribute('data-moi-applicability','');
      const relationship=make('small',context.kind==='direct'?(en?'Direct relationship':'Relación directa'):(en?'Complementary relationship':'Relación complementaria'),'moi-relationship');
      card.append(applicability,relationship);
     }else card.append(make('p',o.opportunity.contribution[lang]));
     if(mode==='compact'){
      const compact=document.createElement('details');
      compact.className='moi-compact-detail';
      compact.append(make('summary',en?'Problem and TGCV perspective':'Problema y perspectiva TGCV'));
      compact.addEventListener('toggle',()=>{if(compact.open)for(const other of list.querySelectorAll<HTMLDetailsElement>('details.moi-compact-detail[open]'))if(other!==compact)other.open=false;});
      for(const [label,value] of [[en?'Problem':'Problema',o.opportunity.problem[lang]],[en?'TGCV perspective':'Perspectiva TGCV',o.opportunity.perspective[lang]],[en?'General contribution':'Contribución general',o.opportunity.contribution[lang]]]){
       const block=make('section',undefined,'moi-detail');
       block.append(make('h5',label),make('p',value));compact.append(block);
      }
      card.append(compact);
      return card;
     }
     const details=document.createElement('details');details.open=Boolean(selection.need&&selection.area);
     details.append(make('summary',(en?'Contexts':'Contextos')+' ('+o.contexts.length+')'));
     for(const c of o.contexts){
      const ctx=make('div',undefined,'moi-context'),ch=c.characterization;
      ctx.append(make('strong',(catalog.needs.find(n=>n.id===c.need)?.label[lang]??c.need)+' · '+(catalog.areas.find(a=>a.id===c.area)?.label[lang]??c.area)),make('small',(c.kind==='direct'?(en?'Direct':'Directa'):(en?'Complementary':'Complementaria'))+' · '+(ch?(en?'Proposed':'Propuesto'):pending)),make('div',(en?'Potential: ':'Potencial: ')+(ch?potential[ch.potential]:pending)),make('div',(en?'Minimum specific maturity: ':'Madurez específica mínima: ')+(ch?maturity[ch.maturity]+(ch.partial?(en?' · partial scope':' · alcance parcial'):''):pending)));details.append(ctx);
     }
     card.append(details);
     const full=document.createElement('details');full.open=selection.op===o.id;
     full.append(make('summary',en?'Explore opportunity in depth':'Profundiza en la oportunidad'));
     const section=(title:string,value:string)=>{const block=make('section',undefined,'moi-detail');block.append(make('h5',title),make('p',value));full.append(block)};
     section(en?'Problem':'Problema',o.opportunity.problem[lang]);
     section(en?'TGCV perspective':'Perspectiva TGCV',o.opportunity.perspective[lang]);
     if(context)section(en?'General contribution':'Contribución general',o.opportunity.contribution[lang]);
     section(en?'Specific development (provisional)':'Desarrollo específico (provisional)',maturity[o.opportunity.development.minimum]+(o.opportunity.development.partial?(en?' · partial scope':' · alcance parcial'):''));
     section(en?'Scientific perspective (candidate)':'Perspectiva científica (candidata)',o.opportunity.science[lang]);
     const scope:Record<string,string>=en?{'method-defined':'Method defined, application not established','historical-synthetic':'Explored in synthetic scenarios','fictional-walkthrough':'Illustrated through a fictional scenario','bounded-research':'Explored in a bounded research setting','proposed-new':'Capability proposed for development'}:{'method-defined':'Método definido, aplicación no acreditada','historical-synthetic':'Explorada mediante escenarios sintéticos','fictional-walkthrough':'Ilustrada mediante un escenario ficticio','bounded-research':'Explorada en un contexto de investigación acotado','proposed-new':'Capacidad propuesta para desarrollo'};
     for(const kind of ['methodology','technology'] as const){
      const block=make('section',undefined,'moi-detail');
      block.append(make('h5',kind==='methodology'?(en?'Methodological assets':'Activos metodológicos'):(en?'TGCV computational capabilities':'Capacidades computacionales de TGCV')));
      const editorial=publicAssets[o.id as keyof typeof publicAssets];
      const assets=editorial.assets[kind];
      if(!assets.length)block.append(make('p',en?'No asset identified':'Sin activo identificado'));
      for(const a of assets){
       const p=make('p',a[lang]+' · '+(scope[a.scope]??a.scope)+(a.status==='not-available'?' · '+(en?'Not available':'No disponible'):''));
       block.append(p);
      }
      full.append(block);
     }
     section(en?'Asset scope and limitations':'Alcance y límites de los activos',publicAssets[o.id as keyof typeof publicAssets].summary[lang]);
     section(en?'What remains to be developed?':'¿Qué queda por desarrollar?',o.opportunity.gap[lang]);
     for(const c of o.contexts){
      const block=make('section',undefined,'moi-detail');
      block.append(make('h5',(catalog.needs.find(n=>n.id===c.need)?.label[lang]??c.need)+' · '+(catalog.areas.find(a=>a.id===c.area)?.label[lang]??c.area)),...(context===c?[]:[make('p',c.justification[lang])]));
      if(c.characterization){const d=c.characterization.dimensions;for(const [label,value] of [[en?'Relevance':'Relevancia',d.relevance[lang]],[en?'Differential capability':'Capacidad diferencial',d.differentialCapability[lang]],[en?'Scope':'Alcance',d.scope[lang]],[en?'Possible value':'Posible valor',d.possibleValue[lang]]])block.append(make('p',label+': '+value));}
      else block.append(make('p',pending));
      full.append(block);
     }
     card.append(full);return card;
    }));
    if(!results.length)list.append(make('p',en?'No matching opportunities.':'No hay oportunidades relacionadas.'));
}
