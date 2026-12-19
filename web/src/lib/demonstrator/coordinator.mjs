import { ENGINE_VERSION, runModel } from './full-chain/engine.mjs';
import { assert, hash } from './full-chain/identity.mjs';
import { exportRunPackage, importRunPackage, parsePackage } from './full-chain/packages.mjs';
import {
  applyCorrespondences,
  compareScenarios,
  computeAccessibility,
  createScenario,
  deriveCorrespondences,
  evaluateConditions,
  executeSequence,
  executeTransformationSequence,
  explore,
  normalizeModel,
  rankTgcvCandidates,
  reviewCorrespondence,
} from './full-chain/operations.mjs';
import { exportCase, inspectCase } from './store.mjs';
import { newId } from './value.mjs';

export const contractVersion = 'tgcv-integrated-operations-001';

export const operationNames = [
  'validateModel',
  'normalizeModel',
  'deriveCorrespondences',
  'reviewCorrespondence',
  'applyCorrespondences',
  'createScenario',
  'evaluateConditions',
  'computeAccessibility',
  'computeReachability',
  'compareScenarios',
  'enumerateTrajectories',
  'rankCandidates',
  'executeSequence',
  'compareExecutions',
  'createSnapshot',
  'exportRunPackage',
  'importRunPackage',
  'replayRunPackage',
  'defineValueIntent',
  'characterizeOpportunity',
  'updateSystemModel',
  'registerFormalization',
  'defineAlternative',
  'registerHypothesis',
  'registerEvidence',
  'assessAlternative',
  'recordDecision',
  'recordAuthorization',
  'prepareDeliveryPlan',
  'recordRealization',
  'recordOutcome',
  'assessContextualValue',
  'recordLearning',
  'reviewGate',
  'renewValueCycle',
];

export function createCoordinator(store) {
  async function perform(operation, input, captured) {
    const { state, interaction } = captured;
    const expected = state ? { id: state.id, revision: state.revision } : null;
    const scenario = input.scenarioId ?? interaction.scenario;
    const model = state?.model;
    const effective = state?.effectiveMappings ?? [];
    const submit = (type, payload) => store.command(type, payload, expected);
    const compute = async (calculation) => {
      const result = await calculation;
      const record = await submit('computation', {
        kind: operation,
        scenario,
        inputHash: await hash({ model, scenario, input }),
        output: result,
      });
      return record ? result : null;
    };
    if (/^VAPI(0[1-9]|1[0-7])$/.test(operation)) {
      assert(state, 'NO_ACTIVE_CASE');
      return submit(operation, input);
    }
    switch (operation) {
      case 'FCAPI01':
        normalizeModel(input.model);
        return { validation: 'PASS' };
      case 'FCAPI02':
        return normalizeModel(input.model);
      case 'FCAPI17':
      case 'FCAPI18':
        return importRunPackage(input.package);
      default:
        assert(model, 'COMPUTATIONAL_MODEL_REQUIRED');
    }
    assert(
      operation === 'FCAPI16' || model.scenarios.some((item) => item.id === scenario),
      'SCENARIO_NOT_FOUND',
    );
    const modelAdmitted =
      state.templateId !== 'CLINIC-001' ||
      state.formalizations.some(
        (item) =>
          item.status === 'CONFIRMED' &&
          item.modelRevision === state.modelRevision &&
          item.vsmRevision === state.vsm.revision &&
          state.validity[item.id] !== 'STALE',
      );
    if (!['FCAPI03', 'FCAPI04', 'FCAPI05', 'FCAPI06', 'FCAPI07'].includes(operation)) {
      assert(modelAdmitted, 'FORMALIZATION_REQUIRED');
    }
    switch (operation) {
      case 'FCAPI03': {
        const review = await deriveCorrespondences(model, input.catalogue);
        return submit('correspondence', { ...review, catalogue: input.catalogue });
      }
      case 'FCAPI04': {
        const reviewed = reviewCorrespondence(
          state.correspondence,
          input.id,
          input.decision,
          input.chosenCandidateId,
        );
        return submit('correspondence', reviewed);
      }
      case 'FCAPI05': {
        const result = await applyCorrespondences(
          model,
          state.correspondence.catalogue,
          state.correspondence,
          effective,
        );
        if (!result.conflicts.length && !(await submit('effectiveMappings', result))) return null;
        return result;
      }
      case 'FCAPI06': {
        const parentId = input.parentId ?? scenario;
        const variant = createScenario(model, input.id, parentId, input.changes);
        return submit('variant', { model: variant, id: input.id, parentId });
      }
      case 'FCAPI07':
        return evaluateConditions(model, scenario);
      case 'FCAPI08':
        return computeAccessibility(model, scenario, input.state, input.history, effective);
      case 'FCAPI09':
        return compute(runModel(model).scenario_results[scenario]);
      case 'FCAPI10':
        return compute(
          compareScenarios(model, input.referenceId ?? 'baseline', scenario, effective),
        );
      case 'FCAPI11':
        return compute(explore(model, scenario, effective));
      case 'FCAPI12': {
        const { snapshot } = await explore(model, scenario, effective);
        return compute(rankTgcvCandidates(snapshot, input.configuration));
      }
      case 'FCAPI13': {
        const trace =
          input.source === 'TGCV_TRANSFORMATION_GRAPH'
            ? await executeTransformationSequence(model, scenario, input.sequence, effective)
            : await executeSequence(model, scenario, input.sequence);
        return submit('trace', trace);
      }
      case 'FCAPI14': {
        const compared = input.ids.map((id) =>
          state.traces.find((trace) => trace.execution_id === id),
        );
        assert(
          compared.length === 2 && compared.every(Boolean) && input.ids[0] !== input.ids[1],
          'EXECUTION_COMPARISON_INVALID',
        );
        return compared.map((trace) => ({
          trace,
          outcomes: state.outcomes.filter((item) => item.execution_id === trace.execution_id),
          assessments: state.assessments.filter((item) =>
            state.outcomes.some(
              (outcome) =>
                outcome.execution_id === trace.execution_id && outcome.id === item.outcome_id,
            ),
          ),
        }));
      }
      case 'FCAPI15':
        return compute(explore(model, scenario, effective).then((result) => result.snapshot));
      case 'FCAPI16': {
        const trace = state.traces.find((item) => item.execution_id === input.executionId);
        const outcome = state.outcomes.find((item) => item.execution_id === input.executionId);
        const assessment = state.assessments.find((item) => item.outcome_id === outcome?.id);
        let source = model;
        if (trace && trace.input_sha256 !== (await hash(model))) {
          source = null;
          for (const record of captured.snapshot.records) {
            if (
              record.caseId === state.id &&
              record.snapshot.model &&
              (await hash(record.snapshot.model)) === trace.input_sha256
            ) {
              source = record.snapshot.model;
              break;
            }
          }
          assert(source, 'TRACE_SOURCE_REVISION_NOT_FOUND');
        }
        return exportRunPackage(source, trace?.scenario_id ?? scenario, {
          trace,
          outcome,
          assessment,
        });
      }
      default:
        throw new Error('OPERATION_UNKNOWN');
    }
  }

  return {
    async execute(operationId, input = {}) {
      const captured = store.current();
      const model = captured.state?.model;
      const inputHash = await hash(input);
      const output = await perform(operationId, input, captured);
      const status =
        output === null
          ? 'NOT_RUN'
          : output.status === 'BLOCKED' || output.conflicts?.length
            ? 'BLOCKED'
            : ['ABSTAIN', 'ABSTAINED', 'INCOMPARABLE', 'INSPECT_ONLY'].includes(output.status)
              ? 'NOT_ASSESSED'
              : output.trajectories?.truncated ||
                  output.scenario?.truncated ||
                  output.truncated ||
                  output.exploration?.truncated
                ? 'TRUNCATED'
                : 'PASS';
      return {
        operationId,
        contractVersion,
        engineVersion: ENGINE_VERSION,
        inputHash,
        profile: model?.rule_profile ?? null,
        caseId: captured.state?.id ?? null,
        revision: captured.state?.revision ?? null,
        scenarioId: input.scenarioId ?? captured.interaction.scenario,
        status,
        output,
        diagnostics: output === null ? ['STALE_RESULT'] : [],
        semanticHash: await hash(output),
        completeness:
          status === 'TRUNCATED'
            ? 'PARTIAL'
            : ['NOT_RUN', 'NOT_ASSESSED'].includes(status)
              ? 'NONE'
              : 'COMPLETE',
      };
    },
    exportCase: () => exportCase(store),
    inspectImport: async (input) => {
      const raw = parsePackage(input);
      return raw.schema
        ? { type: 'case', evidence: await inspectCase(raw) }
        : { type: 'run', evidence: await importRunPackage(raw) };
    },
    async confirmImport(preview) {
      if (preview.type === 'run') return store.command('package', preview.evidence);
      const verified = await inspectCase(preview.evidence);
      const original = verified.case;
      if (!Object.hasOwn(store.current().snapshot.cases, original.id)) {
        return store.addCase(original, verified.history);
      }
      const id = newId();
      const record = { ...original, id, importedFrom: original.id };
      const history = await Promise.all(
        verified.history.map(async (item) => {
          const previous = { ...item.snapshot, id };
          return { ...item, caseId: id, snapshot: previous, sha256: await hash(previous) };
        }),
      );
      return store.addCase(record, history);
    },
  };
}
