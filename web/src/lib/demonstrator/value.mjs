import { assert } from './full-chain/identity.mjs';

export const phases = ['ALIGN', 'SENSE', 'CONNECT', 'DESIGN', 'DECIDE', 'ACT', 'LEARN'];
export const primaryArtifacts = ['A1', 'A2', 'A3', 'A4', 'A6', 'A7', 'A8'];
export const artifactIds = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8'];
export const learningSections = ['finding', 'uncertainty', 'nextAction'];
export const views = [
  'System Map',
  'Network Map',
  'Collective Intelligence Map',
  'Capability Map',
  'Flow Map',
];
export const epistemic = [
  'observation',
  'reported',
  'inference',
  'assumption',
  'hypothesis',
  'calculation',
  'fiction',
  'decision',
];
const viewTypes = [
  [
    'actor',
    'need',
    'resource',
    'purpose',
    'friction',
    'restriction',
    'flow',
    'knowledge',
    'capability',
    'hypothesis',
    'result',
  ],
  ['actor', 'resource', 'friction', 'restriction'],
  ['actor', 'knowledge', 'hypothesis', 'restriction'],
  ['actor', 'resource', 'capability', 'friction', 'restriction'],
  ['actor', 'flow', 'resource', 'friction', 'restriction'],
];
const validTypes = new Set(viewTypes.flat());
const reviewConclusions = ['advance', 'revise', 'insufficient', 'defer', 'stop'];

export const newId = () => globalThis.crypto.randomUUID();

export function textValue(input) {
  return typeof input === 'string' && input.trim().length > 0;
}
function required(input, ...keys) {
  assert(
    keys.every((key) => textValue(input[key])),
    'REQUIRED_FIELDS',
  );
}

function entity(collection, id) {
  const result = collection.find((item) => item.id === id);
  assert(result, 'REFERENCE_NOT_FOUND');
  return result;
}

export function newCycle(caseId, previousId = null, learningRef = null, inherited = []) {
  const id = newId();
  return {
    id,
    previousId,
    learningRef,
    createdAt: new Date().toISOString(),
    artifacts: Object.fromEntries(
      artifactIds.map((code) => [
        code,
        {
          id: `${caseId}:${id}:${code}`,
          code,
          revision: 1,
          title: '',
          text: '',
          references: [],
          status: 'DRAFT',
          nature: 'reported',
        },
      ]),
    ),
    gates: phases.map((phase, index) => ({ id: `G${index}`, phase, status: 'NOT_REVIEWED' })),
    capabilities: globalThis.structuredClone(inherited),
  };
}

export function vsmView(model, index, filter = '', mode = 'current') {
  assert(viewTypes[index], 'UNKNOWN_VSM_VIEW');
  const elements = model.elements.filter(
    (item) =>
      viewTypes[index].includes(item.type) &&
      (!filter || item.type === filter) &&
      (!item.mode || item.mode === 'both' || item.mode === mode),
  );
  const ids = new Set(elements.map((item) => item.id));
  return { elements, relations: model.relations.filter((r) => ids.has(r.from) && ids.has(r.to)) };
}

function validSystem(model) {
  assert(Array.isArray(model.elements) && Array.isArray(model.relations), 'VSM_INPUT_INVALID');
  const ids = new Set();
  for (const element of model.elements) {
    required(element, 'id');
    assert(
      (textValue(element.label) ||
        (textValue(element.label?.es) && textValue(element.label?.en))) &&
        validTypes.has(element.type) &&
        !ids.has(element.id) &&
        epistemic.includes(element.nature),
      'VSM_ELEMENT_INVALID',
    );
    ids.add(element.id);
  }
  const relations = new Set();
  for (const link of model.relations) {
    required(link, 'id', 'type');
    assert(
      ids.has(link.from) && ids.has(link.to) && !relations.has(link.id),
      'VSM_RELATION_INVALID',
    );
    relations.add(link.id);
  }
}

export function valueOperation(state, operation, input, patchArtifact) {
  const cycle = entity(state.cycles, state.activeCycle);
  const event = (collection, fields) => {
    const record = { id: newId(), cycleId: cycle.id, revision: state.revision + 1, ...fields };
    state[collection].push(record);
    return record;
  };
  const relate = (code, record) => patchArtifact(code, { appendReference: record.id });
  switch (operation) {
    case 'VAPI01':
    case 'VAPI02': {
      required(input, 'text');
      return patchArtifact(operation === 'VAPI01' ? 'A1' : 'A2', input);
    }
    case 'VAPI03':
      validSystem(input);
      state.vsm = { ...input, id: state.vsm.id, revision: state.vsm.revision + 1 };
      patchArtifact('A3', { text: input.summary ?? '' });
      return state.vsm;
    case 'VAPI04': {
      required(input, 'selection', 'abstraction', 'assumptions', 'basis', 'reviewer');
      assert(
        ['PROPOSED', 'REJECTED', 'CONFIRMED'].includes(input.status),
        'FORMALIZATION_STATUS_INVALID',
      );
      assert(
        input.vsmRevision === state.vsm.revision &&
          input.modelRevision === state.modelRevision &&
          state.model,
        'FORMALIZATION_REFERENCES_STALE',
      );
      if (input.status !== 'PROPOSED') {
        const previous = entity(state.formalizations, input.proposalId);
        assert(
          previous.status === 'PROPOSED' &&
            previous.vsmRevision === input.vsmRevision &&
            previous.modelRevision === input.modelRevision,
          'FORMALIZATION_REVIEW_REQUIRED',
        );
      }
      const record = event('formalizations', input);
      relate('A3', record);
      return record;
    }
    case 'VAPI05': {
      required(input, 'title', 'description');
      const record = event('alternatives', input);
      relate('A4', record);
      return record;
    }
    case 'VAPI06': {
      required(input, 'statement', 'mechanism', 'test');
      entity(state.alternatives, input.alternativeId);
      const record = event('hypotheses', input);
      relate('A4', record);
      return record;
    }
    case 'VAPI07': {
      required(input, 'statement', 'source', 'context', 'method', 'limitations');
      assert(
        epistemic.includes(input.nature) &&
          ['supports', 'contradicts', 'uncertain'].includes(input.direction),
        'EVIDENCE_INVALID',
      );
      if (input.hypothesisId) entity(state.hypotheses, input.hypothesisId);
      const record = event('evidence', input);
      relate('A5', record);
      return record;
    }
    case 'VAPI08': {
      entity(state.alternatives, input.alternativeId);
      required(input, 'rationale');
      assert(
        Array.isArray(input.criteria) &&
          input.criteria.length &&
          input.criteria.every((row) =>
            ['criterion', 'observation', 'unit', 'context', 'observer'].every((key) =>
              textValue(row[key]),
            ),
          ),
        'CRITERIA_REQUIRED',
      );
      const status = input.abstain
        ? 'ABSTAINED'
        : input.criteria.some((item) =>
              state.evaluations.some(
                (evaluation) =>
                  evaluation.cycleId === cycle.id &&
                  evaluation.criteria.some(
                    (previous) =>
                      previous.criterion === item.criterion &&
                      (previous.unit !== item.unit ||
                        previous.context !== item.context ||
                        previous.observer !== item.observer),
                  ),
              ),
            )
          ? 'INCOMPARABLE'
          : 'ASSESSED';
      const record = event('evaluations', { ...input, status });
      relate('A4', record);
      return record;
    }
    case 'VAPI09': {
      required(input, 'authority', 'rationale', 'scope');
      assert(
        ['select', 'test', 'investigate', 'reformulate', 'defer', 'stop'].includes(
          input.conclusion,
        ),
        'DECISION_INVALID',
      );
      if (input.alternativeId) entity(state.alternatives, input.alternativeId);
      assert(
        input.alternativeId || !['select', 'test'].includes(input.conclusion),
        'ALTERNATIVE_REQUIRED',
      );
      for (const id of input.evidenceIds ?? []) entity(state.evidence, id);
      const record = event('decisions', input);
      relate('A6', record);
      return record;
    }
    case 'VAPI10': {
      required(input, 'authority', 'scope', 'resources', 'safeguards', 'validUntil');
      const decision = entity(state.decisions, input.decisionId);
      assert(
        decision.cycleId === cycle.id &&
          ['design', 'prepare', 'execute', 'revoke'].includes(input.permission) &&
          state.validity[decision.id] !== 'STALE',
        'AUTHORIZATION_INVALID',
      );
      assert(Number.isFinite(Date.parse(input.validUntil)), 'AUTHORIZATION_DATE_INVALID');
      if (input.permission === 'revoke') {
        const previous = entity(state.authorizations, input.revokesId);
        assert(
          previous.decisionId === input.decisionId && previous.authority === input.authority,
          'AUTHORIZATION_REVOKE_INVALID',
        );
      }
      const record = event('authorizations', input);
      relate('A6', record);
      return record;
    }
    case 'VAPI11': {
      required(input, 'scope', 'actions', 'responsible', 'safeguards', 'resources');
      if (input.decisionId) entity(state.decisions, input.decisionId);
      const record = event('plans', { ...input, status: 'PROPOSED' });
      relate('A7', record);
      return record;
    }
    case 'VAPI12': {
      const plan = entity(state.plans, input.planId);
      const auth = entity(state.authorizations, input.authorizationId);
      required(input, 'executionDate', 'scope', 'description', 'responsible');
      const executionDate = Date.parse(input.executionDate);
      assert(
        plan.cycleId === cycle.id &&
          auth.cycleId === cycle.id &&
          auth.permission === 'execute' &&
          auth.decisionId === plan.decisionId &&
          plan.scope === auth.scope &&
          input.scope === auth.scope &&
          input.responsible === plan.responsible &&
          Number.isFinite(executionDate) &&
          executionDate <= Date.parse(auth.validUntil) &&
          !state.authorizations.some((item) => item.revokesId === auth.id) &&
          state.validity[plan.id] !== 'STALE' &&
          state.validity[auth.id] !== 'STALE',
        'REALIZATION_NOT_AUTHORIZED',
      );
      const record = event('realizations', { ...input, status: 'COMPLETED', nature: 'reported' });
      relate('A7', record);
      return record;
    }
    case 'VAPI13': {
      required(input, 'value', 'unit', 'observedAt', 'source', 'uncertainty');
      const realization = [...state.traces, ...state.realizations].find(
        (item) => (item.execution_id ?? item.id) === input.execution_id,
      );
      assert(realization?.status === 'COMPLETED', 'OUTCOME_REQUIRES_COMPLETED');
      const record = event('outcomes', {
        ...input,
        nature: realization.trace_sha256 ? 'synthetic' : 'observed',
        trace_sha256: realization.trace_sha256 ?? null,
      });
      relate('A7', record);
      return record;
    }
    case 'VAPI14': {
      entity(state.outcomes, input.outcome_id);
      required(input, 'criterion', 'observer', 'context', 'rule', 'rationale');
      const record = event('assessments', { ...input, status: 'ASSESSED' });
      relate('A8', record);
      return record;
    }
    case 'VAPI15': {
      required(input, ...learningSections);
      const record = event('learning', input);
      patchArtifact('A8', { appendReference: record.id, learningDraft: null });
      return record;
    }
    case 'VAPI16': {
      const gate = entity(cycle.gates, input.gate);
      required(input, 'reviewer', 'rationale');
      assert(reviewConclusions.includes(input.status), 'GATE_CONCLUSION_INVALID');
      const record = event('gateReviews', {
        ...input,
        artifact: primaryArtifacts[cycle.gates.indexOf(gate)],
        phase: gate.phase,
      });
      Object.assign(gate, { status: record.status, reviewId: record.id });
      return record;
    }
    case 'VAPI17': {
      const learning = entity(state.learning, input.learningId);
      assert(learning.cycleId === cycle.id, 'LEARNING_CYCLE_INVALID');
      assert(
        Array.isArray(input.capabilities) && input.capabilities.every(textValue),
        'CAPABILITIES_INVALID',
      );
      const capabilities = input.capabilities.map((text) => ({
        id: newId(),
        text,
        source: learning.id,
      }));
      const updated = newCycle(state.id, cycle.id, learning.id, [
        ...cycle.capabilities,
        ...capabilities,
      ]);
      state.cycles.push(updated);
      state.activeCycle = updated.id;
      return updated;
    }
    default:
      throw new Error('OPERATION_UNKNOWN');
  }
}
