import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { runInNewContext } from 'node:vm';

const sourceRevision = 'd717c36831c7a203ec7cdc15c79bc23351f36e63';
const fixtureRevision = '53e8e6adc6172dc70573c81d82649d169f310f37';
const oracleRevision = 'ec3feba9f07bea19a1fa02dc34b1ef9d204f927d';
const prep = '06_WEB/development/work-packages/EXEC-003/PT4.8';
const browserPath = 'prototypes/collective_toy/web/index.html';
const engineBlob = '0ad65a2f508ce62baec50ea7d48eb83b77f9e3b6';

function show(ref) {
  return execFileSync('git', ['show', ref], { encoding: 'utf8' });
}

const fixture = JSON.parse(show(`${fixtureRevision}:${prep}/PREP-001-FIXTURE-TEMPORAL.json`));
const html = show(`${sourceRevision}:${browserPath}`);
const start = html.indexOf('function compareCodePoints(');
const end = html.indexOf('function node(tag,cls,txt)');
assert.ok(start >= 0 && end > start, 'No se localizó el tramo computacional histórico');
const historicalBrowser = runInNewContext(
  `${html.slice(start, end)}\n({execute});`,
  Object.create(null),
  { filename: `${sourceRevision}:${browserPath}`, timeout: 5000 },
);

const pythonOracle = show(`${oracleRevision}:${prep}/PREP-001-TEST-TEMPORAL-v02.py`);
process.stdout.write(execFileSync('python3', ['-'], { input: pythonOracle, encoding: 'utf8' }));

const pythonReference = show(engineBlob);
const pythonRunner = [
  'import json, sys, types',
  'test = json.load(sys.stdin)',
  'engine = types.ModuleType("historical_engine")',
  'sys.modules[engine.__name__] = engine',
  'exec(compile(test["source"], "<blob histórico>", "exec"), engine.__dict__)',
  'try:',
  '    result = engine.run_model(test["model"])',
  '    print(json.dumps({"result": result}))',
  'except engine.ModelValidationError as error:',
  '    print(json.dumps({"rejected": str(error)}))',
].join('\n');

function python(model) {
  return JSON.parse(execFileSync('python3', ['-c', pythonRunner], {
    input: JSON.stringify({source: pythonReference, model}),
    encoding: 'utf8',
  }));
}

for (const depth of [4, 1]) {
  const model = structuredClone(fixture);
  model.exploration.max_depth = depth;
  const js = historicalBrowser.execute(model);
  const py = python(model).result;
  assert.equal(js.engine_version, py.engine_version);
  for (const id of Object.keys(py.scenario_results)) {
    const expected = py.scenario_results[id].reachable_states;
    const observed = Array.from(js.scenario_results[id].reachable_states);
    const matches = JSON.stringify(expected) === JSON.stringify(observed);
    console.log(JSON.stringify({
      check: 'Q06/Q29-historical',
      depth,
      scenario: id,
      engineVersion: js.engine_version,
      profile: js.rule_profile,
      expected,
      observed,
      result: matches ? 'PASS' : 'FAIL',
    }));
    assert.equal(matches, depth === 4 || !expected.includes('S3'));
  }
  if (depth === 1) {
    assert.equal(js.scenario_results.baseline.truncated, true);
    assert.equal(py.scenario_results.baseline.truncated, true);
  }
}

for (const type of ['finite_deterministic_graph', 'relation_guarded_graph']) {
  const model = structuredClone(fixture);
  model.rule_profile = { type, version: '1' };
  model.relations = [];
  assert.throws(() => historicalBrowser.execute(model), /Perfil retirado o no compatible/);
  const { rejected } = python(model);
  assert.match(rejected, /only temporal_prerequisite_graph/);
  console.log(JSON.stringify({check: 'Q24-historical', retiredProfile: type, rejectedBy: ['JS', 'Python']}));
}
