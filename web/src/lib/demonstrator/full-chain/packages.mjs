import { ENGINE_VERSION, addDeltaReach, runModel } from './engine.mjs';
import { assert, canonical, freezeDeep, hash, semanticResultProjection } from './identity.mjs';
import { executeSequence, executeTransformationSequence, normalizeModel } from './operations.mjs';

export const RUN_SCHEMA = 'tgcv-integrated-run-001';
const PYTHON_PACKAGE = 'collective-toy-run-package-001';
const BROWSER_PACKAGES = ['collective-toy-browser-run-001', 'collective-toy-browser-run-002'];
const OLD_PROFILES = ['finite_deterministic_graph', 'relation_guarded_graph'];
const HISTORICAL_ENGINE = 'collective-toy-engine-001';

export function parsePackage(input) {
  if (typeof input === 'string') {
    assert(input.length <= 8 * 1024 * 1024, 'PACKAGE_SIZE_LIMIT');
    input = JSON.parse(input);
  }
  assert(input && typeof input === 'object' && !Array.isArray(input), 'PACKAGE_OBJECT_REQUIRED');
  assert(canonical(input).length <= 8 * 1024 * 1024, 'PACKAGE_SIZE_LIMIT');
  return globalThis.structuredClone(input);
}

export async function exportRunPackage(model, scenarioId, records = {}) {
  model = normalizeModel(model);
  const result = runModel(model);
  assert(Object.hasOwn(result.scenario_results, scenarioId), 'SCENARIO_NOT_FOUND');
  await addDeltaReach(model, result);
  const { trace = null, outcome = null, assessment = null } = records;
  await verifyLifecycle(model, scenarioId, trace, outcome, assessment);
  const payload = {
    package_version: RUN_SCHEMA,
    package_stage: assessment
      ? 'ASSESSMENT'
      : outcome
        ? 'OUTCOME'
        : trace
          ? 'EXECUTION'
          : 'EXPLORATION',
    input: model,
    scenario_id: scenarioId,
    result,
    trace,
    outcome,
    assessment,
  };
  return freezeDeep({ ...payload, package_sha256: await hash(payload) });
}

async function verifyLifecycle(model, scenarioId, trace, outcome, assessment) {
  if (trace) {
    const replay =
      trace.trajectory_source === 'TGCV_TRANSFORMATION_GRAPH'
        ? await executeTransformationSequence(
            model,
            scenarioId,
            trace.transformation_ids,
            trace.effective_mappings,
            trace.execution_id,
          )
        : await executeSequence(model, scenarioId, trace.submitted_transition_ids, {
            executionId: trace.execution_id,
          });
    assert(canonical(trace) === canonical(replay), 'TRACE_REPLAY_MISMATCH');
  }
  if (outcome) {
    assert(
      trace?.status === 'COMPLETED' &&
        outcome.execution_id === trace.execution_id &&
        outcome.trace_sha256 === trace.trace_sha256 &&
        outcome.id &&
        outcome.nature === 'synthetic',
      'OUTCOME_LINK_INVALID',
    );
  }
  if (assessment) {
    assert(
      outcome &&
        assessment.outcome_id === outcome.id &&
        assessment.context &&
        assessment.observer &&
        assessment.criterion &&
        assessment.rule &&
        assessment.rationale,
      'ASSESSMENT_LINK_INVALID',
    );
  }
}

async function assessLegacyGraph(pkg) {
  const { input, result } = pkg;
  const { input_sha256, result_sha256, ...resultPayload } = result;
  assert(
    (await hash(input)) === input_sha256 && (await hash(resultPayload)) === result_sha256,
    'LEGACY_RESULT_INTEGRITY',
  );
  const projection = semanticResultProjection(result);
  assert(
    result.semantic_identity_version === undefined
      ? result.semantic_sha256 === undefined
      : result.semantic_identity_version === 'collective-toy-semantic-identity-001' &&
          result.semantic_sha256 === (await hash(projection)),
    'LEGACY_SEMANTIC_INTEGRITY',
  );
  if (
    result.engine_version !== HISTORICAL_ENGINE ||
    (pkg.engine_version && pkg.engine_version !== HISTORICAL_ENGINE)
  ) {
    return { status: 'INSPECT_ONLY', reason: 'UNSUPPORTED_ENGINE' };
  }

  const { replayLegacyGraph } = await import('./legacy-graph-replay.mjs');
  const replay = replayLegacyGraph(input);
  const observed = semanticResultProjection(replay);
  if (canonical(observed) !== canonical(projection)) {
    return { status: 'INSPECT_ONLY', reason: 'HISTORICAL_SEMANTICS_NOT_ESTABLISHED' };
  }
  if (pkg.concrete_execution_trace || pkg.outcome_record || pkg.value_assessment) {
    return { status: 'INSPECT_ONLY', reason: 'UNVERIFIED_LEGACY_LIFECYCLE' };
  }
  return {
    status: 'REPLAY_VERIFIED',
    adapter: 'tgcv-legacy-graph-replay-001',
    reference: '8978258645836082f1eaebe41c18824f7c2221c5',
    profile: input.rule_profile,
    result: replay,
  };
}

export async function importRunPackage(input) {
  const pkg = parsePackage(input);
  const { package_sha256, ...payload } = pkg;
  assert(
    [RUN_SCHEMA, PYTHON_PACKAGE, ...BROWSER_PACKAGES].includes(pkg.package_version),
    'PACKAGE_VERSION_UNSUPPORTED',
  );
  assert(
    typeof package_sha256 === 'string' && (await hash(payload)) === package_sha256,
    'PACKAGE_INTEGRITY',
  );

  if (pkg.package_version === RUN_SCHEMA) {
    assert(pkg.result?.engine_version === ENGINE_VERSION, 'PACKAGE_ENGINE_UNSUPPORTED');
    const produced = await exportRunPackage(pkg.input, pkg.scenario_id, pkg);
    assert(canonical(produced) === canonical(pkg), 'PACKAGE_REPLAY_MISMATCH');
    return { status: 'REPLAY_VERIFIED', adapter: ENGINE_VERSION, package: produced };
  }
  assert(
    pkg.input?.rule_profile &&
      pkg.result?.rule_profile &&
      canonical(pkg.input.rule_profile) === canonical(pkg.result.rule_profile),
    'PACKAGE_PROFILE_MISMATCH',
  );
  if (OLD_PROFILES.includes(pkg.input.rule_profile.type)) {
    return { ...(await assessLegacyGraph(pkg)), package: freezeDeep(pkg) };
  }
  if (BROWSER_PACKAGES.includes(pkg.package_version)) {
    const { assessImportedBrowserPackage } = await import('./historical-browser-replay.mjs');
    const observation = await assessImportedBrowserPackage(pkg);
    return {
      status: observation.replay ? 'REPLAY_VERIFIED' : 'INSPECT_ONLY',
      adapter: 'tgcv-historical-browser-replay-001',
      reference: 'd717c36831c7a203ec7cdc15c79bc23351f36e63',
      diagnostics: observation.message,
      package: freezeDeep(pkg),
    };
  }
  const { input_sha256, result_sha256, ...rest } = pkg.result;
  assert(
    (await hash(pkg.input)) === input_sha256 && (await hash(rest)) === result_sha256,
    'LEGACY_RESULT_INTEGRITY',
  );
  if (pkg.engine_version !== HISTORICAL_ENGINE || pkg.result.engine_version !== HISTORICAL_ENGINE) {
    return { status: 'INSPECT_ONLY', reason: 'UNSUPPORTED_ENGINE', package: freezeDeep(pkg) };
  }
  const replay = runModel(normalizeModel(pkg.input));
  await addDeltaReach(pkg.input, replay);
  if (
    canonical(semanticResultProjection(replay)) !== canonical(semanticResultProjection(pkg.result))
  ) {
    return {
      status: 'INSPECT_ONLY',
      reason: 'HISTORICAL_SEMANTICS_NOT_ESTABLISHED',
      package: freezeDeep(pkg),
    };
  }
  return {
    status: 'REPLAY_VERIFIED',
    adapter: 'tgcv-historical-python-temporal-replay-001',
    reference: '0ad65a2f508ce62baec50ea7d48eb83b77f9e3b6',
    package: freezeDeep(pkg),
  };
}
