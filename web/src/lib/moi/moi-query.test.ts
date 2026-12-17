import {describe,it,expect} from 'vitest';
import catalog from './moi-catalog.json';
import {query,readSelection,writeSelection} from './moi-query.mjs';
describe('MOI explicit matching',()=>{
 it('groups all relations without loss',()=>{const r=query(catalog);expect(r).toHaveLength(16);expect(r.flatMap(x=>x.contexts)).toHaveLength(83);expect(r.flatMap(x=>x.contexts).filter(x=>x.characterization)).toHaveLength(16)});
 it('checks all contexts and languages',()=>{for(const n of catalog.needs)for(const a of catalog.areas){const es=query(catalog,{need:n.id,area:a.id}),en=query(catalog,{need:n.id,area:a.id,locale:'en'});expect(es.length).toBeGreaterThan(0);expect(es.map(x=>x.id)).toEqual(en.map(x=>x.id));for(const x of es)for(const m of x.contexts){expect(m.need).toBe(n.id);expect(m.area).toBe(a.id);if(m.characterization){expect(m.characterization.op).toBe(x.id);expect(m.characterization.need).toBe(n.id);expect(m.characterization.area).toBe(a.id)}}}});
 it('filters independently',()=>{for(const n of catalog.needs)expect(query(catalog,{need:n.id}).flatMap(x=>x.contexts).every(m=>m.need===n.id)).toBe(true);for(const a of catalog.areas)expect(query(catalog,{area:a.id}).flatMap(x=>x.contexts).every(m=>m.area===a.id)).toBe(true)});
 it('rejects invalid IDs',()=>{expect(query(catalog,{need:'invalid'})).toEqual([]);expect(query(catalog,{area:'invalid'})).toEqual([])});
 it('round trips selection',()=>{const s={need:'N4',area:'A5',op:'OP-07'};expect(readSelection(new URLSearchParams(writeSelection(s)))).toEqual(s)});
});
