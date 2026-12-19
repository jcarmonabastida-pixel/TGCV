import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createCoordinator } from '../../web/src/lib/demonstrator/coordinator.mjs';
import { createStore, exportCase, inspectCase, newCase } from '../../web/src/lib/demonstrator/store.mjs';
import { hash } from '../../web/src/lib/demonstrator/full-chain/identity.mjs';
import { importRunPackage } from '../../web/src/lib/demonstrator/full-chain/packages.mjs';

const diamond = JSON.parse(readFileSync(new URL('../../web/src/lib/demonstrator/fixtures/diamond-reference.json',import.meta.url)));
const fresh = async template => {
  const store = createStore({save:async snapshot=>snapshot.token});
  await store.addCase(newCase({ id:template,name:template,nature:template==='clinic'?'fiction':'calculation',
    source:{description:'Fixture local derivado'}, ...(template==='diamond'?{model:{...diamond,model_id:'toy-diamond-001'}}:{}) }));
  const coordinator = createCoordinator(store);
  const op = async (id,input={}) => (await coordinator.execute(id,input)).output;
  return {store,op};
};

{
  const {store,op} = await fresh('diamond');
  const catalogue = {schema:'tgcv-target-catalogue-001',version:'conflict-001',
    transformations:[
      {id:'T-a',source_state:'A',target_state:'B'},
      {id:'T-b',source_state:'A',target_state:'B'},
    ]};
  const proposed = await op('FCAPI03',{catalogue});
  for (const candidate of proposed.candidates) {
    await op('FCAPI04',{id:candidate.candidate_id,decision:'ACCEPTED',chosenCandidateId:candidate.candidate_id});
  }
  const before = store.state();
  const result = await op('FCAPI05');
  assert.equal(result.conflicts.length,2);
  assert.equal(store.state(),before);
  console.log('Q04 · conflicto declarado de candidatas aceptadas sin mutación · PASS');
}

{
  const {store,op} = await fresh('clinic');
  const alternative = await op('VAPI05',{title:'Probar revisión diaria',description:'Revisar solicitudes pendientes'});
  const hypothesis = await op('VAPI06',{alternativeId:alternative.id,statement:'Podría mejorar seguimiento',
    mechanism:'Revisión y escalado',test:'Contrastar pendientes y carga'});
  const base = {hypothesisId:hypothesis.id,nature:'fiction',context:'CLINIC-001',method:'Ejemplo',
    source:'Caso ficticio',limitations:'Datos inventados'};
  const evidence = [
    {...base,statement:'Posible reducción del retraso',direction:'supports'},
    {...base,statement:'Aumento de carga declarado',direction:'contradicts'},
  ];
  const records = [];
  for (const entry of evidence) records.push(await op('VAPI07',entry));
  const cycle = store.state().cycles[0];
  assert.equal(Object.keys(cycle.artifacts).length,8);
  assert.deepEqual(cycle.artifacts.A5.references,records.map(item=>item.id));
  assert.equal(new Set(cycle.artifacts.A5.references).size,2);
  assert.deepEqual(store.state().evidence.map(item=>item.direction),['supports','contradicts']);
  const decision=await op('VAPI09',{authority:'Dirección operativa',rationale:'Contrastar carga',scope:'Piloto',conclusion:'test',alternativeId:alternative.id,
    evidenceIds:records.map(item=>item.id)});
  const criteria=[{criterion:'Demora',observation:'Insuficiente',unit:'días',context:'CLINIC',observer:'Coordinación'}];
  assert.equal((await op('VAPI08',{alternativeId:alternative.id,criteria,rationale:'Evidencia insuficiente',abstain:true})).status,'ABSTAINED');
  const plan=await op('VAPI11',{scope:'Piloto',actions:'Revisión',responsible:'Coordinación',safeguards:'Reglas vigentes',
    resources:'Equipo asignado',decisionId:decision.id});
  const auth=await op('VAPI10',{authority:'Dirección operativa',scope:'Piloto',permission:'execute',
    resources:'Equipo asignado',safeguards:'Reglas vigentes',validUntil:'2026-12-31',decisionId:decision.id});
  const actual={planId:plan.id,authorizationId:auth.id,scope:'Piloto',description:'Registro de prueba',
    executionDate:'2026-12-29',responsible:'Coordinación'};
  await assert.rejects(op('VAPI12',{...actual,scope:'Toda la clínica'}),/REALIZATION_NOT_AUTHORIZED/);
  assert.equal((await op('VAPI12',actual)).status,'COMPLETED');
  await op('VAPI10',{authority:'Dirección operativa',scope:'Piloto',permission:'revoke',
    resources:'Equipo asignado',safeguards:'Reglas vigentes',validUntil:'2026-12-31',decisionId:decision.id,revokesId:auth.id});
  await assert.rejects(op('VAPI12',actual),/REALIZATION_NOT_AUTHORIZED/);
  const pkg=await exportCase(store);
  assert.equal((await inspectCase(pkg)).case.realizations.length,1);
  console.log('Q11 · abstención explícita sin puntuación · PASS');
  console.log('Q13 · A1–A8 estables, dos evidencias contrapuestas ligadas por A5 · PASS');
  console.log('Q15 · ejecución registrada solo con autorización exacta, revocación y alcance · PASS');
}

{
  const {store,op} = await fresh('diamond');
  const trace = await op('FCAPI13',{sequence:['t_ab','t_bd']});
  const original=store.state().model.scenarios;
  await op('FCAPI09',{scenarioId:'baseline'});
  const baselineComputation=Object.values(store.state().computations).at(-1);
  await op('FCAPI06',{id:'A',parentId:'baseline',changes:{disabled_transitions:['t_ab']}});
  await op('FCAPI06',{id:'B',parentId:'baseline',changes:{disabled_transitions:['t_bd']}});
  await op('FCAPI09',{scenarioId:'A'});
  const a=Object.values(store.state().computations).at(-1);
  const before=store.state().model;
  const updated={...before,scenarios:before.scenarios.map(item=>item.id==='A'?{...item,disabled_transitions:['t_cd']}:item)};
  await store.command('variant',{model:updated,id:'A',parentId:'baseline'});
  assert.equal(store.state().validity[a.id],'STALE');
  assert.equal(store.state().validity[baselineComputation.id],undefined);
  assert.deepEqual(store.state().model.scenarios.slice(0,2),original);
  assert.deepEqual(store.state().model.scenarios.find(s=>s.id==='B'),before.scenarios.find(s=>s.id==='B'));
  const historical=await op('FCAPI16',{executionId:trace.execution_id});
  assert.equal((await importRunPackage(historical)).status,'REPLAY_VERIFIED');
  assert.deepEqual(historical.input.scenarios,original);
  const {sha256, ...payload} = await exportCase(store);
  assert.equal(typeof sha256,'string');
  const corrupted = structuredClone(payload);
  corrupted.case.outcomes.push({id:'invalid',execution_id:'not-in-package'});
  corrupted.manifest.case_sha256=await hash(corrupted.case);
  await assert.rejects(inspectCase({...corrupted,sha256:await hash(corrupted)}),/OUTCOME_REQUIRES_COMPLETED/);
  console.log('Q18/Q19 · dos variantes, invalidación selectiva y replay de revisión anterior · PASS');
  console.log('Q23 · referencia inválida con integridad recalculada rechazada · PASS');
}

{
  const fixture = JSON.parse(readFileSync(new URL('../../web/src/lib/demonstrator/fixtures/browser-v002.json',import.meta.url)));
  const {package_sha256,...body} = fixture;
  assert.equal(typeof package_sha256,'string');
  body.package_version='collective-toy-browser-run-unknown';
  await assert.rejects(importRunPackage({...body, package_sha256: await hash(body)}),/PACKAGE_VERSION_UNSUPPORTED/);
  console.log('Q24 · esquema histórico desconocido con integridad recalculada · PASS');
}
