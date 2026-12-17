export function query(catalog, {need, area, locale = 'es'} = {}) {
 if (!['es','en'].includes(locale)) return [];
 if (need != null && !catalog.needs.some(n=>n.id===need)) return [];
 if (area != null && !catalog.areas.some(a=>a.id===area)) return [];
 const groups = new Map();
 for (const m of catalog.matches) {
  if ((need != null && m.need!==need)||(area != null && m.area!==area)) continue;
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
