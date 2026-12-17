export function query(catalog, {need, area, op, locale = 'es'} = {}) {
 if (!['es','en'].includes(locale)) return [];
 if (need != null && !catalog.needs.some(n=>n.id===need)) return [];
 if (area != null && !catalog.areas.some(a=>a.id===area)) return [];
 if (op != null && !catalog.opportunities.some(o=>o.id===op)) return [];
 const groups = new Map();
 for (const m of catalog.matches) {
  if ((op != null && m.op!==op)||(need != null && m.need!==need)||(area != null && m.area!==area)) continue;
  if (!groups.has(m.op)) groups.set(m.op, []);
  groups.get(m.op).push({...m, characterization:catalog.characterizations.find(c=>c.op===m.op&&c.need===m.need&&c.area===m.area)??null});
 }
 return catalog.opportunities.filter(o=>groups.has(o.id)).map(o=>({id:o.id,title:o.title[locale],opportunity:o,contexts:groups.get(o.id)}));
}
export function readSelection(params) {
 return {need:params.get('need')??undefined,area:params.get('area')??undefined,op:params.get('op')??undefined};
}
export function writeSelection(selection) {
 const p=new URLSearchParams();
 for(const k of ['need','area','op']) if(selection[k]!=null) p.set(k,selection[k]);
 return p.toString();
}

// Set only MOI parameters on a copy; callers choose the base route and hash.
export function selectionUrl(base, selection) {
 const url=new URL(base);
 for(const k of ['need','area','op'])url.searchParams.delete(k);
 new URLSearchParams(writeSelection(selection)).forEach((value,key)=>url.searchParams.set(key,value));
 return url;
}
export function validSelection(catalog, selection) {
 const {need,area,op}=selection;
 return {
  need:catalog.needs.some(n=>n.id===need)?need:undefined,
  area:catalog.areas.some(a=>a.id===area)?area:undefined,
  op:catalog.opportunities.some(o=>o.id===op)?op:undefined
 };
}
