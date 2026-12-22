import { resultContext } from './result-context.mjs';
import { assert, canonical, freezeDeep, hash } from './full-chain/identity.mjs';
import { normalizeModel } from './full-chain/operations.mjs';
import { parsePackage } from './full-chain/packages.mjs';
import {
  artifactIds,
  learningSections,
  newCycle,
  newId,
  phases,
  valueOperation,
  vsmView,
} from './value.mjs';

export const CASE_SCHEMA = 'tgcv-value-construction-case-001';
const collections = [
  'formalizations',
  'alternatives',
  'hypotheses',
  'evidence',
  'evaluations',
  'decisions',
  'authorizations',
  'plans',
  'realizations',
  'outcomes',
  'assessments',
  'learning',
  'gateReviews',
];

export function newCase(template) {
  const id = newId();
  const cycle = newCycle(id);
  for (const [code, artifact] of Object.entries(template.artifacts ?? {})) {
    Object.assign(cycle.artifacts[code], artifact, { nature: template.nature });
  }
  const model = template.model ? normalizeModel(template.model) : null;
  return {
    id,
    name: template.name,
    templateId: template.id,
    source: template.source,
    nature: template.nature,
    revision: 1,
    modelRevision: 1,
    vsm: {
      id: newId(),
      revision: 1,
      elements: [],
      relations: [],
      ...clone(template.vsm ?? {}),
    },
    cycles: [cycle],
    activeCycle: cycle.id,
    model,
    scenarioParents: {},
    computations: {},
    validity: {},
    layout: {},
    correspondence: null,
    effectiveMappings: [],
    traces: [],
    packages: [],
    ...Object.fromEntries(collections.map((name) => [name, []])),
    ...Object.fromEntries(
      Object.entries(template.records ?? {}).map(([name, records]) => [
        name,
        clone(records).map((item) => ({ ...item, cycleId: cycle.id, revision: 1 })),
      ]),
    ),
  };
}
const clone = (value) => globalThis.structuredClone(value);

const invalidatedBy = {
  model: [
    'formalizations',
    'alternatives',
    'hypotheses',
    'evaluations',
    'decisions',
    'authorizations',
    'plans',
  ],
  context: ['formalizations', 'hypotheses', 'evaluations', 'decisions', 'authorizations', 'plans'],
  evidence: ['evaluations', 'decisions', 'authorizations', 'plans'],
  criteria: ['evaluations', 'decisions', 'authorizations', 'plans'],
};
function invalidate(state, change, key = null) {
  for (const collection of invalidatedBy[change] ?? []) {
    for (const record of state[collection]) {
      if (record.cycleId === state.activeCycle && state.validity[record.id] !== 'STALE') {
        state.validity[record.id] = 'STALE';
      }
    }
  }
  for (const record of Object.values(state.computations)) {
    if (
      change === 'model' ||
      (change === 'mapping' &&
        ['FCAPI08', 'FCAPI10', 'FCAPI11', 'FCAPI12', 'FCAPI15'].includes(record.kind)) ||
      (record.scenario === key &&
        (change === 'scenario' || (change === 'ranking' && record.kind === 'FCAPI12')))
    ) {
      state.validity[record.id] = 'STALE';
    }
  }
}

function patchArtifact(state, code, patch) {
  const cycle = state.cycles.find((item) => item.id === state.activeCycle);
  const old = cycle.artifacts[code];
  assert(old, 'ARTIFACT_UNKNOWN');
  const next = { ...old, revision: old.revision + 1 };
  for (const field of ['title', 'text', 'status', 'nature']) {
    if (Object.hasOwn(patch, field)) next[field] = patch[field];
  }
  if (code === 'A8' && Object.hasOwn(patch, 'learningDraft')) {
    if (patch.learningDraft === null) delete next.learningDraft;
    else next.learningDraft = patch.learningDraft;
  }
  assert(['DRAFT', 'REVIEWED'].includes(next.status), 'ARTIFACT_STATUS_INVALID');
  if (patch.appendReference)
    next.references = [...new Set([...next.references, patch.appendReference])];
  cycle.artifacts[code] = next;
  return next;
}

function applyCommand(state, type, input) {
  switch (type) {
    case 'saveLearningSection': {
      assert(
        learningSections.includes(input.field) && typeof input.text === 'string',
        'LEARNING_SECTION_INVALID',
      );
      const { artifacts } = state.cycles.find(({ id }) => id === state.activeCycle);
      return patchArtifact(state, 'A8', {
        learningDraft: { ...artifacts.A8.learningDraft, [input.field]: input.text },
      });
    }
    case 'editArtifact':
      if (input.code === 'A1') invalidate(state, 'criteria');
      return patchArtifact(state, input.code, input.patch);
    case 'model': {
      const updated = normalizeModel(input.model);
      if (state.model) {
        const previousBaseline = state.model.scenarios.find((s) => s.id === 'baseline');
        const newBaseline = updated.scenarios.find((s) => s.id === 'baseline');
        assert(
          input.replaceBaseline || canonical(previousBaseline) === canonical(newBaseline),
          'BASELINE_IMMUTABLE',
        );
      }
      state.model = updated;
      state.modelRevision++;
      state.correspondence = null;
      state.effectiveMappings = [];
      invalidate(state, 'model');
      return updated;
    }
    case 'variant': {
      const model = normalizeModel(input.model);
      assert(
        state.model &&
          input.id !== 'baseline' &&
          model.scenarios.some((item) => item.id === input.id) &&
          state.model.scenarios.some((item) => item.id === input.parentId),
        'VARIANT_INVALID',
      );
      const old = state.model.scenarios.filter((item) => item.id !== input.id);
      const next = model.scenarios.filter((item) => item.id !== input.id);
      assert(canonical(old) === canonical(next), 'BASELINE_IMMUTABLE');
      state.model = model;
      if (state.effectiveMappings.length) invalidate(state, 'mapping');
      state.effectiveMappings = [];
      state.correspondence = null;
      Object.defineProperty(state.scenarioParents, input.id, {
        enumerable: true,
        configurable: true,
        writable: true,
        value: Object.hasOwn(state.scenarioParents, input.id)
          ? state.scenarioParents[input.id]
          : {
              id: input.parentId,
              revision: state.revision,
              modelRevision: state.modelRevision,
            },
      });
      invalidate(state, 'scenario', input.id);
      return model;
    }
    case 'layout':
      assert(
        typeof input.id === 'string' && [input.x, input.y].every(Number.isSafeInteger),
        'LAYOUT_INVALID',
      );
      state.layout = { ...state.layout, [input.id]: { x: input.x, y: input.y } };
      return input;
    case 'correspondence':
      state.correspondence = input;
      return input;
    case 'effectiveMappings':
      assert(!input.conflicts.length, 'CORRESPONDENCE_CONFLICT');
      state.effectiveMappings = input.mappings;
      invalidate(state, 'mapping');
      return input;
    case 'computation': {
      const id = newId();
      if (input.kind === 'FCAPI12') invalidate(state, 'ranking', input.scenario);
      const record = { id, ...input, revision: state.revision + 1 };
      state.computations[id] = record;
      return record;
    }
    case 'trace':
      state.traceContexts = {
        ...state.traceContexts,
        [input.execution_id]: resultContext(state, 'FCAPI13', input.scenario_id),
      };
      state.traces.push(input);
      return input;
    case 'package':
      state.packages.push(input);
      return input;
    default:
      assert(/^VAPI(0[1-9]|1[0-7])$/.test(type), 'COMMAND_UNKNOWN');
      if (type === 'VAPI01') invalidate(state, 'criteria');
      if (type === 'VAPI03') invalidate(state, 'context');
      if (type === 'VAPI07') invalidate(state, 'evidence');
      return valueOperation(state, type, input, (code, patch) => patchArtifact(state, code, patch));
  }
}

export function createStore(persistence) {
  let snapshot = freezeDeep({ active: null, cases: {}, records: [], token: null });
  let interaction = freezeDeep({
    instrument: 0,
    phase: 0,
    mode: 'guided',
    depth: 'essential',
    scenario: 'baseline',
    view: 0,
    filter: '',
    layer: 'current',
    selected: null,
    sequenceSteps: [],
  });
  let runtime = { persistence: 'UNSAVED', diagnostic: null };
  let savedToken = null;
  let queue = Promise.resolve();
  const listeners = new Set();

  const state = () => snapshot.cases[snapshot.active] ?? null;
  function notify() {
    for (const listener of listeners) listener({ state: state(), snapshot, interaction, runtime });
  }
  function serialized(action) {
    const next = queue.then(action);
    queue = next.catch(() => {});
    return next;
  }
  async function save(next) {
    next.token = newId();
    snapshot = freezeDeep(next);
    runtime = { ...runtime, persistence: 'SAVING' };
    notify();
    try {
      if (!persistence) throw new Error('PERSISTENCE_UNAVAILABLE');
      savedToken = await persistence.save(snapshot, savedToken);
      runtime = { ...runtime, persistence: 'SAVED' };
    } catch (error) {
      runtime = { persistence: 'UNSAVED', diagnostic: error.message };
    }
    notify();
  }
  function load() {
    return serialized(async () => {
      try {
        const recovered = await persistence?.load();
        if (recovered) {
          snapshot = freezeDeep(recovered);
          savedToken = recovered.token;
          runtime = { persistence: 'SAVED', diagnostic: null };
        }
      } catch (error) {
        runtime = { persistence: 'UNSAVED', diagnostic: error.message };
      }
      notify();
      return state();
    });
  }
  function activate(caseId) {
    return serialized(async () => {
      assert(Object.hasOwn(snapshot.cases, caseId), 'CASE_NOT_FOUND');
      interaction = freezeDeep({
        ...interaction,
        phase: 0,
        instrument: 0,
        scenario: 'baseline',
        selected: null,
        sequenceSteps: [],
        caseActivity: null,
        representation: 'vsm',
        exploreView: 'access',
        targetState: '',
        graphItem: null,
        transition: null,
      });
      await save({ ...snapshot, active: caseId });
      return state();
    });
  }
  function addCase(record, history = []) {
    return serialized(async () => {
      assert(!Object.hasOwn(snapshot.cases, record.id), 'CASE_ID_CONFLICT');
      interaction = freezeDeep({
        ...interaction,
        phase: 0,
        instrument: 0,
        scenario: 'baseline',
        selected: null,
        sequenceSteps: [],
        caseActivity: null,
        representation: 'vsm',
        exploreView: 'access',
        targetState: '',
        graphItem: null,
        transition: null,
      });
      await save({
        ...snapshot,
        active: record.id,
        cases: { ...snapshot.cases, [record.id]: clone(record) },
        records: [...snapshot.records, ...clone(history)],
      });
      return state();
    });
  }
  function command(type, input, expected = null) {
    return serialized(async () => {
      const previous = state();
      assert(previous, 'NO_ACTIVE_CASE');
      if (expected && (expected.id !== previous.id || expected.revision !== previous.revision)) {
        runtime = { ...runtime, diagnostic: 'STALE_RESULT' };
        notify();
        return null;
      }
      const updated = clone(previous);
      const result = applyCommand(updated, type, clone(input));
      updated.revision++;
      runtime = { ...runtime, diagnostic: null };
      await save({
        ...snapshot,
        cases: { ...snapshot.cases, [updated.id]: updated },
        records: [
          ...snapshot.records,
          {
            caseId: updated.id,
            revision: previous.revision,
            type,
            snapshot: previous,
            sha256: await hash(previous),
          },
        ],
      });
      return result;
    });
  }
  function navigate(patch) {
    assert(patch.phase === undefined || phases[patch.phase], 'UNKNOWN_PHASE');
    assert(
      patch.instrument === undefined ||
        (Number.isInteger(patch.instrument) && patch.instrument >= 0 && patch.instrument < 6),
      'UNKNOWN_INSTRUMENT',
    );
    assert(
      patch.view === undefined ||
        (Number.isInteger(patch.view) && patch.view >= 0 && patch.view < 5),
      'UNKNOWN_VSM_VIEW',
    );
    interaction = freezeDeep({ ...interaction, ...patch });
    notify();
  }
  return {
    load,
    activate,
    addCase,
    command,
    navigate,
    state,
    current: () => ({ state: state(), snapshot, interaction, runtime }),
    subscribe(listener) {
      listeners.add(listener);
      notify();
      return () => listeners.delete(listener);
    },
    view(index, filter, mode) {
      return vsmView(state().vsm, index, filter, mode);
    },
  };
}

export async function exportCase(store) {
  const { snapshot, state } = store.current();
  assert(state, 'NO_ACTIVE_CASE');
  const payload = {
    schema: CASE_SCHEMA,
    manifest: { caseId: state.id, revision: state.revision, case_sha256: await hash(state) },
    case: state,
    history: snapshot.records.filter((record) => record.caseId === state.id),
  };
  return freezeDeep({ ...payload, sha256: await hash(payload) });
}

export async function inspectCase(input) {
  const pkg = parsePackage(input);
  const { sha256, ...payload } = pkg;
  assert(pkg.schema === CASE_SCHEMA && (await hash(payload)) === sha256, 'CASE_PACKAGE_INTEGRITY');
  const original = pkg.case;
  assert(
    original.id === pkg.manifest.caseId &&
      original.revision === pkg.manifest.revision &&
      (await hash(original)) === pkg.manifest.case_sha256,
    'CASE_MANIFEST_INVALID',
  );
  assert(
    typeof original.id === 'string' &&
      typeof original.name === 'string' &&
      typeof original.nature === 'string' &&
      Number.isSafeInteger(original.revision) &&
      original.revision >= 1 &&
      original.source &&
      typeof original.source === 'object' &&
      (original.source.url === undefined || typeof original.source.url === 'string') &&
      original.vsm &&
      Array.isArray(original.vsm.elements) &&
      Array.isArray(original.vsm.relations) &&
      collections.every((name) => Array.isArray(original[name])) &&
      ['traces', 'packages'].every((name) => Array.isArray(original[name])) &&
      ['scenarioParents', 'computations', 'validity', 'layout'].every(
        (name) =>
          original[name] && typeof original[name] === 'object' && !Array.isArray(original[name]),
      ),
    'CASE_STRUCTURE_INVALID',
  );
  vsmView(original.vsm, 0);
  if (original.model) normalizeModel(original.model);
  assert(
    Array.isArray(original.cycles) &&
      original.cycles.some((cycle) => cycle.id === original.activeCycle) &&
      Array.isArray(pkg.history),
    'CASE_REFERENCES_INVALID',
  );
  for (const record of pkg.history) {
    assert(
      record.caseId === original.id &&
        record.snapshot.id === original.id &&
        record.snapshot.revision === record.revision &&
        record.revision < original.revision &&
        (await hash(record.snapshot)) === record.sha256,
      'CASE_HISTORY_INVALID',
    );
  }
  const ids = new Set(collections.flatMap((name) => original[name].map((item) => item.id)));
  for (const cycle of original.cycles) {
    assert(
      Array.isArray(cycle.gates) &&
        cycle.gates.length === phases.length &&
        Array.isArray(cycle.capabilities),
      'CYCLE_STRUCTURE_INVALID',
    );
    assert(
      artifactIds.every(
        (code) =>
          cycle.artifacts[code]?.code === code &&
          cycle.artifacts[code].references.every((id) => ids.has(id)),
      ),
      'ARTIFACT_REFERENCE_INVALID',
    );
  }
  for (const item of original.outcomes) {
    const record = [...original.traces, ...original.realizations].find(
      (trace) => (trace.execution_id ?? trace.id) === item.execution_id,
    );
    assert(record?.status === 'COMPLETED', 'OUTCOME_REQUIRES_COMPLETED');
  }
  return pkg;
}
