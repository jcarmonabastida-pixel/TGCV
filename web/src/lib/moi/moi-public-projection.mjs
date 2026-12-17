// Build-time projection only. Never import this or the technical catalogue from a browser entry point.
const bilingual = ({es,en}) => ({es,en});
const label = ({id,label}) => ({id,label:bilingual(label)});
export function projectPublicCatalog(catalog) {
 return {
  needs:catalog.needs.map(label),
  areas:catalog.areas.map(label),
  families:catalog.families.map(label),
  opportunities:catalog.opportunities.map(o=>({
   id:o.id,family:o.family,title:bilingual(o.title),problem:bilingual(o.problem),
   perspective:bilingual(o.perspective),contribution:bilingual(o.contribution),
   science:bilingual(o.science),gap:bilingual(o.gap),
   development:{minimum:o.development.minimum,partial:o.development.partial}
  })),
  matches:catalog.matches.map(m=>({
   op:m.op,need:m.need,area:m.area,kind:m.kind,justification:bilingual(m.justification)
  })),
  characterizations:catalog.characterizations.map(c=>({
   op:c.op,need:c.need,area:c.area,potential:c.potential,maturity:c.maturity,partial:c.partial,
   dimensions:{
    relevance:bilingual(c.dimensions.relevance),
    differentialCapability:bilingual(c.dimensions.differentialCapability),
    scope:bilingual(c.dimensions.scope),possibleValue:bilingual(c.dimensions.possibleValue)
   }
  }))
 };
}
