import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import { runModel } from '../../web/src/lib/demonstrator/full-chain/engine.mjs';
import { executeSequence } from '../../web/src/lib/demonstrator/full-chain/operations.mjs';
import { canonical, semanticResultProjection } from '../../web/src/lib/demonstrator/full-chain/identity.mjs';

const python = execFileSync('git', ['show','0ad65a2f508ce62baec50ea7d48eb83b77f9e3b6'], {encoding:'utf8'});
const fixture = JSON.parse(fs.readFileSync(new URL('../../web/src/lib/demonstrator/fixtures/temporal.json',import.meta.url)));
const cases = [
  ['O01','baseline',['T1','T2']], ['O02','baseline',['T3','T4']],
  ['O03','baseline',['T1','T5','T3','T4']], ['O04','false_T1',['T1']],
  ['O05','unknown_T1',['T1']], ['O06','disable_T2',['T1','T2']],
  ['O07','disable_T2',['T1','T5','T3','T4']],
];
const script = `
import json, sys, types
args = json.load(sys.stdin)
motor = types.ModuleType("history")
sys.modules[motor.__name__] = motor
exec(compile(args["source"], "<blob fijo>", "exec"), motor.__dict__)
model = args["fixture"]
traces = {label: motor.execute_sequence(model, scenario, sequence) for label, scenario, sequence in args["cases"]}
outputs = {}
for depth in (4, 1):
    model["exploration"]["max_depth"] = depth
    outputs[depth] = motor.run_model(model)
print(json.dumps({"outputs": outputs, "traces": traces}))
`;
const reference = JSON.parse(execFileSync('python3',['-c',script],{
  input:JSON.stringify({source:python,fixture,cases}),encoding:'utf8',
}));
for (const depth of [4,1]) {
  const result = runModel({...fixture,exploration:{...fixture.exploration,max_depth:depth}});
  assert.equal(canonical(semanticResultProjection(result)),canonical(semanticResultProjection(reference.outputs[depth])));
  console.log(`Q06/Q07/Q29 · profundidad ${depth} · PASS`);
}
for (const [label,scenario,sequence] of cases) {
  const result = await executeSequence(fixture,scenario,sequence);
  const old = reference.traces[label];
  assert.equal(result.status,old.status==='PASS'?'COMPLETED':old.status);
  assert.equal(result.final_state,old.final_state);
  assert.equal(canonical(result.blocked_step),canonical(old.blocked_step));
  assert.deepEqual(result.steps.map(({prior_transitions,...step})=>{assert.ok(Array.isArray(prior_transitions));return step;}),old.steps);
  console.log(`Q08/Q29 · ${label} · PASS`);
}
