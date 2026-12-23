import { diamondActivities } from './case-activities.mjs';
import { createCoordinator } from './coordinator.mjs';
import { createContextEditor } from './context-editor.mjs';
import {
  diamondComparison,
  diamondPathsToGoal,
  draftDiamondIntervention,
} from './diamond-experiment.mjs';
import { canonical, hash } from './full-chain/identity.mjs';
import {
  computeAccessibility,
  executeSequence,
  executeTransformationSequence,
  explore,
} from './full-chain/operations.mjs';
import {
  artifactSegments,
  candidateSteps,
  currentTrace,
  previewVariant,
  reachableOptions,
  routesToIntermediateState,
  syntheticOutcome,
  transitionDraft,
} from './instrument-drafts.mjs';
import { caseTemplate } from './fixtures/cases.mjs';
import { parseGraphText, parseNaturalLanguageSystem } from './graph-import.mjs';
import { indexedPersistence } from './persistence.mjs';
import { displaysResult, resultContext } from './result-context.mjs';
import { caseDisplayName, clinicalReferenceName, presenter } from './presentation.mjs';
import { createStore, newCase } from './store.mjs';
import { learningSections, newId } from './value.mjs';
import { clinicInstruments } from './value-orientation.mjs';
import { restorableInteraction, workspaceSession } from './workspace-session.mjs';
import { workspaceRenderer } from './workspace-dom.mjs';

const mapInputs = new Set([
  'scenario',
  'mode',
  'depth',
  'view',
  'filter',
  'layer',
  'activeCase',
  'representation',
  'transition',
  'graphItem',
  'exploreView',
  'candidate',
  'localState',
  'compareView',
  'targetState',
  'sequenceSource',
  'perspective',
  'assessmentCriterion',
  'clinicPerspective',
  'traceStep',
  'outcomeReference',
  'outcomeAlternative',
  'clinicHypothesis',
  'vsmRelation',
  'evaluationLeft',
  'evaluationRight',
]);
const split = (value) =>
  String(value ?? '')
    .split(',')
    .map((part) => part.trim())
    .filter(Boolean);
const fieldLines = (value) =>
  String(value ?? '')
    .split('\n')
    .map((part) => part.trim())
    .filter(Boolean);
const clone = (value) => globalThis.structuredClone(value);

export async function mountDemo(root, lang) {
  const panel = root.querySelector('[data-workspace]');
  const status = root.querySelector('[data-demo-status]');
  const { render, t } = presenter(lang);
  const updateWorkspace = workspaceRenderer(panel);
  const editor = createContextEditor(root, {
    confirmLabel: t('Crear variante', 'Create variant'),
    cancelLabel: t('Cancelar', 'Cancel'),
  });
  const panelMode = globalThis.matchMedia('(min-width: 1280px)');
  const compactNavigation = globalThis.matchMedia('(max-width: 767px)');
  const local = {
    results: {},
    imported: null,
    draft: null,
    graph: null,
    wide: panelMode.matches,
    compactNavigation: compactNavigation.matches,
  };
  const observations = new Map();
  const previews = new Map();
  let accessPreview;
  let activeRequest = 0;
  let showEntrance = true;
  const store = createStore(indexedPersistence(globalThis.indexedDB));
  const coordinator = createCoordinator(store);
  const formDrafts = new Map();
  const openDetails = new Map();
  const graphViews = new Map();
  let activeCase = null;
  let recovering = true;
  const session = workspaceSession(() => globalThis.sessionStorage);
  let artifactOrigin;

  function message(value, error = false, code = '') {
    local.diagnostic = code;
    status.dataset.error = String(error);
    status.textContent = value;
    panel.querySelector('[data-operation-code]')?.replaceChildren(code);
  }
  function statusText(operation) {
    const labels = {
      PASS: t('Operación completada.', 'Operation complete.'),
      TRUNCATED: t(
        'Enumeración truncada. Consulta los límites.',
        'Enumeration was truncated. Review the limits.',
      ),
      BLOCKED: t(
        'Operación bloqueada. Consulta el diagnóstico.',
        'Operation blocked. Review the diagnostic.',
      ),
      NOT_RUN: t(
        'La operación corresponde a una revisión anterior.',
        'The operation belongs to an earlier revision.',
      ),
      NOT_ASSESSED: t(
        'Evidencia insuficiente para concluir.',
        'Insufficient evidence to reach a conclusion.',
      ),
    };
    return labels[operation.status] ?? operation.status;
  }

  function keys(elements, key) {
    const counts = new Map();
    return elements.map((item) => {
      const type = key(item);
      const occurrence = (counts.get(type) ?? 0) + 1;
      counts.set(type, occurrence);
      return type + ':' + occurrence;
    });
  }
  const formKeys = (values) =>
    keys(values, (entry) => {
      const command = entry.dataset.command;
      return command === 'artifact'
        ? command + ':' + entry.elements.namedItem('code').value
        : command;
    });
  const detailKeys = (values) =>
    keys(values, (entry) => entry.dataset.region ?? entry.querySelector('summary').textContent);

  function representationChoice(value) {
    return {
      representation: value,
      representations: {
        ...store.current().interaction.representations,
        [store.state().id]: value,
      },
    };
  }

  function referenceScenario({ state, interaction }) {
    return interaction.referenceCase === state?.id &&
      state?.model?.scenarios.some(({ id }) => id === interaction.referenceId)
      ? interaction.referenceId
      : state?.templateId === 'Diamond' &&
          state.model?.scenarios.some(({ id }) => id === 'block_ac')
        ? 'block_ac'
        : 'baseline';
  }

  function navigateToInstrument(patch) {
    const { state, interaction } = store.current();
    if (
      patch.instrument !== undefined &&
      patch.instrument !== interaction.instrument &&
      status.textContent === t('Operación completada.', 'Operation complete.')
    ) {
      message('');
    }
    if (
      patch.instrument === 1 &&
      state?.templateId === 'Diamond' &&
      interaction.referenceCase !== state.id &&
      state.model?.scenarios.some(({ id }) => id === 'block_ac')
    ) {
      patch = {
        ...(interaction.scenario === 'baseline' && interaction.scenarioPickedCase !== state.id
          ? { scenario: 'block_ac' }
          : {}),
        referenceId: 'block_ac',
        referenceCase: state.id,
        ...patch,
      };
    }
    store.navigate(patch);
  }

  function resultIsCurrent(entry, context) {
    return (
      displaysResult(entry, context.state, context.interaction.scenario) &&
      (entry.result.operationId !== 'FCAPI10' ||
        entry.input.referenceId === referenceScenario(context))
    );
  }

  function setGraphView(figure, view) {
    figure.dataset.zoom = view;
    for (const control of figure.querySelectorAll('button[data-action="graphZoom"]'))
      control.setAttribute('aria-pressed', String(control.dataset.view === view));
  }

  function prepared(key, identity, compute) {
    const previous = previews.get(key);
    if (previous?.identity === identity) return previous;
    const job = { identity, pending: true };
    previews.set(key, job);
    Promise.resolve()
      .then(compute)
      .then(
        (output) => settle({ output }),
        (error) => settle({ error: error.message }),
      );
    function settle(result) {
      if (previews.get(key) !== job) return;
      Object.assign(job, result, { pending: false });
      display();
    }
    return job;
  }

  function prepareSurface({ state, interaction }) {
    local.exploration = null;
    local.simulation = null;
    local.comparisonBasics = null;
    local.currentOutcomes = [];
    local.computationPending = false;
    local.computationError = '';
    if (!state?.model || ![0, 1, 2, 4, 5].includes(interaction.instrument)) return;
    if (
      state.templateId === 'CLINIC-001' &&
      !state.formalizations.some(
        (record) =>
          record.status === 'CONFIRMED' &&
          record.modelRevision === state.modelRevision &&
          record.vsmRevision === state.vsm.revision &&
          state.validity[record.id] !== 'STALE',
      )
    )
      return;
    const { model, effectiveMappings } = state;
    const scenario = model.scenarios.some(({ id }) => id === interaction.scenario)
      ? interaction.scenario
      : 'baseline';
    const identity = resultContext(state, 'FCAPI11', scenario);
    if (
      interaction.instrument === 2 ||
      (interaction.instrument === 0 && interaction.representation === 'tgcv')
    ) {
      const origin = model.states.includes(interaction.localState)
        ? interaction.localState
        : model.initial_state;
      const history = local.accessInput?.state === origin ? local.accessInput.history : [];
      if (local.accessInput?.state !== origin || !local.access) {
        local.accessInput = { state: origin, history };
        const key = canonical([identity, origin, history]);
        if (accessPreview?.key !== key) {
          accessPreview = {
            key,
            output: computeAccessibility(model, scenario, origin, history, effectiveMappings),
          };
        }
        local.access = accessPreview.output;
      }
      local.graph = local.access.graph;
      if (interaction.instrument === 2) {
        const fromInitial = origin === model.initial_state;
        const recorded = fromInitial && local.results[2]?.output;
        if (recorded?.scenario) local.exploration = recorded;
        else {
          const job = prepared('explore', canonical([identity, origin]), () =>
            explore(
              fromInitial ? model : { ...model, initial_state: origin },
              scenario,
              effectiveMappings,
            ),
          );
          local.exploration = job.output;
          local.computationPending = job.pending;
          local.computationError = job.error;
        }
      }
    }
    if (interaction.instrument === 1 && state.templateId !== 'Diamond') {
      const reference = referenceScenario({ state, interaction });
      const job = prepared('comparison', canonical([identity, reference]), () =>
        diamondComparison(model, reference, scenario),
      );
      local.comparisonBasics = job.output;
      local.computationPending = job.pending;
      local.computationError = job.error;
    }
    if (interaction.instrument === 4) {
      const source = interaction.sequenceSource ?? 'STATE_TRANSITION_GRAPH';
      const steps = interaction.sequenceSteps?.length
        ? interaction.sequenceSteps
        : state.templateId === 'Diamond' && source === 'STATE_TRANSITION_GRAPH'
          ? diamondComparison(model, scenario, scenario)
              .variant.trajectories[0]?.slice(1)
              .map(({ transition }) => transition)
          : null;
      const recorded = local.results[4]?.output;
      const sameTrace =
        recorded?.scenario_id === scenario &&
        recorded.trajectory_source === source &&
        canonical(
          source === 'TGCV_TRANSFORMATION_GRAPH'
            ? recorded.transformation_ids
            : recorded.submitted_transition_ids,
        ) === canonical(steps);
      if (steps?.length && !sameTrace) {
        const job = prepared('simulation', canonical([identity, source, steps]), () =>
          source === 'TGCV_TRANSFORMATION_GRAPH'
            ? executeTransformationSequence(model, scenario, steps, effectiveMappings)
            : executeSequence(model, scenario, steps),
        );
        local.simulation = job.output;
        local.computationPending = job.pending;
        local.computationError = job.error;
      }
    }
    if (interaction.instrument === 5 && state.traces.length) {
      const job = prepared('traceModel', identity, () => hash(model));
      local.currentOutcomes = state.traces.filter((trace) =>
        currentTrace(state, trace, job.output),
      );
      local.computationPending = job.pending;
      local.computationError = job.error;
    }
  }

  function display(context = store.current()) {
    const focus = globalThis.document.activeElement;
    const hadFocus = panel.contains(focus);
    const focusForm = hadFocus ? focus.closest('form') : null;
    const key = focus?.name;
    const data = focus?.dataset;
    const region = focus?.closest('[data-region]')?.dataset.region;
    const caseId = context.state?.id ?? '';
    const recoveryFile =
      activeCase === caseId && !showEntrance
        ? panel.querySelector('form[data-command="import"] input[type="file"]')
        : null;
    const forms = [...panel.querySelectorAll('form')];
    const focusFormKey = focusForm ? formKeys(forms)[forms.indexOf(focusForm)] : null;
    const previousDetails = [...panel.querySelectorAll('details')];
    const focusDetailKey = focus?.matches('summary')
      ? detailKeys(previousDetails)[previousDetails.indexOf(focus.parentElement)]
      : null;

    const sameCase = activeCase === caseId;
    if (sameCase) {
      for (const figure of panel.querySelectorAll('[data-graph-key]')) {
        const surface = figure.querySelector('.pt4-graph-scroll');
        if (figure.getClientRects().length)
          graphViews.set(figure.dataset.graphKey, {
            view: figure.dataset.zoom,
            left: surface.scrollLeft,
            top: surface.scrollTop,
          });
      }
      const previous = formKeys(forms);
      forms.forEach((entry, i) => {
        if (entry.dataset.dirty !== 'true') return;
        formDrafts.set(
          previous[i],
          [...entry.elements]
            .filter((input) => input.name && input.type !== 'file' && input.type !== 'hidden')
            .map((input) => ({
              name: input.name,
              type: input.type,
              value: input.value,
              checked: input.checked,
            })),
        );
      });
      const details = [...panel.querySelectorAll('details')];
      const previousDetails = detailKeys(details);
      details.forEach((entry, i) => openDetails.set(previousDetails[i], entry.open));
    } else {
      formDrafts.clear();
      openDetails.clear();
      graphViews.clear();
      local.artifactOpen = null;
      artifactOrigin = null;
    }
    activeCase = caseId;
    if (!recovering && caseId && !showEntrance && !local.entryMode)
      session.saveInteraction(caseId, context.interaction);

    panel.hidden = showEntrance;
    root.dataset.entryOpen = String(!showEntrance);
    const workspaceActive = Boolean(context.state) && !showEntrance && !local.entryMode;
    root.dataset.activeCase = String(workspaceActive);
    root.closest('.demo-section')?.classList.toggle('pt4-active', workspaceActive);
    const visibleObservations = [...observations.values()].filter((entry) =>
      resultIsCurrent(entry, context),
    );
    local.referenceId = referenceScenario(context);
    local.results = Object.fromEntries(
      visibleObservations
        .filter(
          (entry) =>
            entry.instrument !== 2 || !['FCAPI08', 'FCAPI12'].includes(entry.result.operationId),
        )
        .map((entry) => [entry.instrument, entry.result]),
    );
    if (context.state && context.interaction.instrument === 1 && !local.results[1]) {
      const state = context.state;
      const comparison = Object.values(state.computations).findLast(
        (record) =>
          record.kind === 'FCAPI10' &&
          state.validity[record.id] !== 'STALE' &&
          record.output?.scenario_refs?.[0]?.id === local.referenceId &&
          record.output?.scenario_refs?.[1]?.id === context.interaction.scenario,
      );
      if (comparison) local.results[1] = { output: comparison.output };
    }
    const accessObservation = visibleObservations.findLast(
      (entry) => entry.result.operationId === 'FCAPI08',
    );
    local.access = accessObservation?.result.output;
    local.accessInput = accessObservation?.input;
    local.graph = local.access?.graph ?? null;
    local.exploreRanking = visibleObservations.findLast(
      (entry) => entry.instrument === 2 && entry.result.operationId === 'FCAPI12',
    )?.result.output;
    local.evaluationRanking = visibleObservations.findLast(
      (entry) => entry.instrument === 3 && entry.result.operationId === 'FCAPI12',
    )?.result.output;
    prepareSurface(context);
    const open = local.artifactOpen && artifactDocument(context.state, local.artifactOpen);
    local.artifactDraft = open ? session.draft(caseId, open) : null;
    updateWorkspace(render(context, local), sameCase);
    const nextRecovery = panel.querySelector('form[data-command="import"]');
    if (
      recoveryFile?.files.length &&
      !recoveryFile.isConnected &&
      nextRecovery &&
      Boolean(recoveryFile.closest('.pt4-entry-action')) ===
        Boolean(nextRecovery.closest('.pt4-entry-action'))
    ) {
      nextRecovery.querySelector('input[type="file"]').replaceWith(recoveryFile);
      nextRecovery.querySelector('[data-recovery-file-name]').textContent =
        recoveryFile.files[0].name;
    }
    for (const figure of panel.querySelectorAll('[data-graph-key]')) {
      const previous = graphViews.get(figure.dataset.graphKey);
      if (!previous) continue;
      setGraphView(figure, previous.view);
      if (figure.getClientRects().length)
        figure.querySelector('.pt4-graph-scroll').scrollTo(previous.left, previous.top);
    }
    const next = [...panel.querySelectorAll('form')];
    const nextKeys = formKeys(next);
    next.forEach((entry, i) => {
      const draft = formDrafts.get(nextKeys[i]);
      if (!draft || entry.dataset.dirty === 'true' || entry.dataset.command === 'artifact') return;
      entry.dataset.dirty = 'true';
      for (const field of draft) {
        const node = [...entry.elements].find(
          (input) =>
            input.name === field.name && (field.type !== 'checkbox' || input.value === field.value),
        );
        if (!node) continue;
        if (field.type === 'checkbox') node.checked = field.checked;
        else node.value = field.value;
      }
    });
    const details = [...panel.querySelectorAll('details')];
    const nextDetails = detailKeys(details);
    details.forEach((entry, i) => {
      if (
        entry.parentElement.matches('[data-r6-layout]') &&
        entry.matches('[data-region="instruments"], [data-region="context"]')
      ) {
        entry.open = true;
        return;
      }
      if (openDetails.has(nextDetails[i])) entry.open = openDetails.get(nextDetails[i]);
    });
    if (hadFocus && !focus.isConnected) {
      const restoredForm = next[nextKeys.indexOf(focusFormKey)];
      const target = restoredForm
        ? [...restoredForm.elements].find((item) =>
            key
              ? item.name === key && (focus.type !== 'checkbox' || item.value === focus.value)
              : item.type === 'submit',
          )
        : focusDetailKey
          ? details[nextDetails.indexOf(focusDetailKey)]?.querySelector(':scope > summary')
          : [...panel.querySelectorAll('select,button,svg [role="button"]')].find(
              (item) =>
                item.closest('[data-region]')?.dataset.region === region &&
                ((key && item.name === key) ||
                  (data.action &&
                    item.dataset.action === data.action &&
                    item.dataset.index === data.index &&
                    item.dataset.view === data.view &&
                    item.dataset.code === data.code) ||
                  (data.graphItem && item.dataset.graphItem === data.graphItem) ||
                  (data.vsmNode && item.dataset.vsmNode === data.vsmNode) ||
                  (data.vsmRelation && item.dataset.vsmRelation === data.vsmRelation) ||
                  (data.systemTransition &&
                    item.dataset.systemTransition === data.systemTransition)),
            );
      const fallback = panel.querySelector('[data-region="work"] h4');
      (target?.getClientRects().length ? target : fallback)?.focus({ preventScroll: true });
    }
  }

  function resetResults() {
    previews.clear();
    accessPreview = undefined;
    local.results = {};
    local.graph = null;
    local.draft = null;
  }

  async function operation(id, input = {}) {
    const requested = store.current();
    const scenario = input.scenarioId ?? requested.interaction.scenario;
    const context = resultContext(requested.state, id, scenario, input);
    const request = ++activeRequest;
    if (['FCAPI08', 'FCAPI09', 'FCAPI10', 'FCAPI11', 'FCAPI12', 'FCAPI16'].includes(id)) {
      message(t('Procesando la operación…', 'Processing the operation…'));
    }
    const result = await coordinator.execute(id, input);
    const current = store.current();
    const mutates =
      /^VAPI/.test(id) || ['FCAPI03', 'FCAPI04', 'FCAPI05', 'FCAPI06', 'FCAPI13'].includes(id);
    const entry = {
      result,
      input,
      instrument: requested.interaction.instrument,
      context: mutates ? resultContext(current.state, id, scenario, input) : context,
    };
    const accepted = resultIsCurrent(entry, current);
    if (accepted && request === activeRequest) {
      const cacheKey = JSON.stringify([result.caseId, scenario, id, input.referenceId]);
      observations.delete(cacheKey);
      observations.set(cacheKey, entry);
      display();
    }
    if (request === activeRequest) {
      message(
        accepted || mutates
          ? statusText(result)
          : t(
              'Resultado de una revisión anterior. Vuelve a calcular para el contexto actual.',
              'Result for an earlier revision. Recalculate for the current context.',
            ),
      );
    }
    return result;
  }

  function contextScope() {
    const { state, interaction } = store.current();
    return {
      caseId: state.id,
      revision: state.revision,
      instrument: interaction.instrument,
      scenario: interaction.scenario,
    };
  }

  function scopeMatches(scope) {
    const current = store.current();
    return (
      current.state?.id === scope.caseId &&
      current.state.revision === scope.revision &&
      current.interaction.instrument === scope.instrument &&
      current.interaction.scenario === scope.scenario
    );
  }

  function contextualError(error) {
    const labels = {
      STALE_RESULT: t(
        'El contexto cambió. Cierra el editor y vuelve a abrirlo.',
        'The context changed. Close the editor and reopen it.',
      ),
      CRITERIA_REQUIRED: t(
        'Completa criterio, observación, unidad, contexto y observador.',
        'Enter the criterion, observation, unit, context and observer.',
      ),
      VSM_ELEMENT_INVALID: t(
        'Introduce un nombre y un tipo de elemento válido.',
        'Enter a name and a valid element type.',
      ),
      VSM_RELATION_INVALID: t(
        'Revisa el origen, el destino y el tipo de relación.',
        'Review the source, target and relationship type.',
      ),
      ALTERNATIVE_REQUIRED: t(
        'Elige una alternativa para esta conclusión.',
        'Choose an alternative for this conclusion.',
      ),
    };
    return (
      labels[error.message] ??
      t(
        'Revisa los campos y las referencias antes de guardar.',
        'Review the fields and references before saving.',
      )
    );
  }

  function editorAnchor(trigger) {
    const key = trigger.dataset.editorKey;
    return () =>
      trigger.isConnected
        ? trigger
        : [...panel.querySelectorAll('[data-editor-key]')].find(
            (target) => target.dataset.editorKey === key,
          );
  }

  function openInstrumentForm(trigger, options = {}) {
    const command = options.command ?? trigger.dataset.command;
    const original = panel.querySelector(`form[data-command="${command}"]`);
    if (!original) return;
    const cloned = original.cloneNode(true);
    const submitButton = cloned.querySelector('button[type="submit"]');
    const confirmLabel = submitButton.textContent.trim();
    submitButton.remove();
    options.prepare?.(cloned);
    const fields = panel.ownerDocument.createDocumentFragment();
    fields.append(...cloned.childNodes);
    const scope = contextScope();
    editor.open({
      title: options.title ?? trigger.textContent.trim(),
      confirmLabel,
      anchor: editorAnchor(trigger),
      fields,
      collect(input) {
        return {
          ...Object.fromEntries(input),
          ...(command === 'VAPI09' ? { evidenceIds: input.getAll('evidenceIds') } : {}),
        };
      },
      preview: () => ({ message: options.help ?? '', canConfirm: scopeMatches(scope) }),
      async commit(data) {
        if (!scopeMatches(scope)) throw new Error('STALE_RESULT');
        if (
          command === 'VAPI13' &&
          !local.currentOutcomes.some(({ execution_id }) => execution_id === data.execution_id)
        )
          throw new Error('STALE_RESULT');
        const result = await submit(command, data);
        if (result?.status === 'NOT_RUN') throw new Error('STALE_RESULT');
        const { runtime } = store.current();
        if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
          failure(new Error(runtime.diagnostic));
      },
      closed() {},
      error: contextualError,
    });
  }

  function editScenarioTransition(trigger) {
    const { state, interaction } = store.current();
    const transition = state.model.transitions.find(({ id }) => id === trigger.dataset.code);
    const parent = state.model.scenarios.find(({ id }) => id === interaction.scenario);
    if (!transition || !parent) return;
    const reference = referenceScenario(store.current());
    const scope = contextScope();
    const variantId = 'variant-' + newId();
    const enabled = !parent.disabled_transitions?.includes(transition.id);
    const condition = transition.condition;
    const fields = panel.ownerDocument.createElement('template');
    const safeText = panel.ownerDocument.createElement('span');
    safeText.textContent = condition ?? '';
    fields.innerHTML = `<label>${t('Transición en la variante', 'Transition in the variant')}
      <select name="enabled"><option value="yes"${enabled ? ' selected' : ''}>${t('Habilitada', 'Enabled')}</option>
      <option value="no"${enabled ? '' : ' selected'}>${t('Deshabilitada', 'Disabled')}</option></select></label>
      ${
        condition
          ? `<label>${t('Evaluación de la condición', 'Condition evaluation')} · ${safeText.innerHTML}
      <select name="condition"><option value="keep">${t('Conservar evaluación', 'Keep evaluation')}</option>
      <option value="TRUE">${t('Verdadera (TRUE)', 'True (TRUE)')}</option>
      <option value="FALSE">${t('Falsa (FALSE)', 'False (FALSE)')}</option>
      <option value="UNKNOWN">${t('Desconocida (UNKNOWN)', 'Unknown (UNKNOWN)')}</option></select></label>`
          : ''
      }`;
    let draft;
    const input = (values) => ({ enabled: values.enabled === 'yes', condition: values.condition });
    const stillCurrent = () =>
      scopeMatches(scope) && referenceScenario(store.current()) === reference;
    editor.open({
      title: transition.source + ' → ' + transition.target,
      fields: fields.content,
      anchor: editorAnchor(trigger),
      preview(values) {
        if (!stillCurrent()) throw new Error('STALE_RESULT');
        draft = transitionDraft(parent, transition, input(values));
        if (!draft.changed) {
          local.experimentDraft = null;
          display();
          return {
            message: t(
              'Ajusta el estado o la condición para crear una variante.',
              'Change the setting or condition to create a variant.',
            ),
            canConfirm: false,
          };
        }
        const data = previewVariant(state.model, reference, parent.id, variantId, draft.changes);
        local.experimentDraft = {
          ...scope,
          reference,
          data: {
            id: variantId,
            model: data.model,
            changed: true,
            comparison: { reference: data.reference, variant: data.variant },
          },
        };
        display();
        return {
          message: t(
            `Vista previa · ${data.variant.reachable_states.length} estados alcanzables.`,
            `Preview · ${data.variant.reachable_states.length} reachable states.`,
          ),
          canConfirm: true,
        };
      },
      async commit(values) {
        if (!stillCurrent()) throw new Error('STALE_RESULT');
        const change = transitionDraft(parent, transition, input(values));
        if (!change.changed) return;
        const result = await coordinator.execute('FCAPI06', {
          id: variantId,
          parentId: parent.id,
          changes: change.changes,
        });
        if (result.status === 'NOT_RUN') throw new Error('STALE_RESULT');
        local.experimentDraft = null;
        if (store.state()?.id !== state.id) return;
        store.navigate({ scenario: variantId });
        await operation('FCAPI10', { referenceId: reference });
      },
      closed() {
        local.experimentDraft = null;
        display();
      },
      error: contextualError,
    });
  }

  function editInstrument(trigger) {
    if (!trigger) return;
    const { state, interaction } = store.current();
    const command = trigger.dataset.command;
    const title = trigger.dataset.editorTitle;
    if (command === 'learningSection') return editLearningSection(trigger, state);
    if (command === 'VAPI13' && trigger.dataset.code) return reviewSyntheticOutcome(trigger);
    const prepare = (form) => {
      const field = (name) => form.elements.namedItem(name);
      const put = (name, value) => {
        if (field(name) && value !== undefined) field(name).value = value;
      };
      if (command === 'vsmElement') {
        if (!trigger.dataset.code) {
          put('id', '');
          put('label', '');
          put('type', 'actor');
          put('nature', 'reported');
          put('mode', interaction.layer === 'desired' ? 'desired' : 'both');
        }
        field('id').closest('label').hidden = true;
      }
      if (command === 'vsmLink' && trigger.dataset.code) {
        const link = state.vsm.relations.find(({ id }) => id === trigger.dataset.code);
        put('id', link?.id);
        put('from', link?.from);
        put('to', link?.to);
        put('type', link?.type);
      }
      if (command === 'transition') {
        const transition = state.model.transitions.find(({ id }) => id === trigger.dataset.code);
        put('id', transition?.id ?? newId());
        put('source', transition?.source ?? interaction.graphItem ?? state.model.initial_state);
        put('target', transition?.target ?? '');
        put('condition', transition?.condition ?? '');
        field('id').closest('label').hidden = true;
      }
      if (command === 'layout' && trigger.dataset.code) {
        const id = trigger.dataset.code;
        const position = state.layout[id];
        put('id', id);
        put('x', position?.x);
        put('y', position?.y);
        field('id').closest('label').hidden = true;
      }
      if (command === 'VAPI09' && trigger.dataset.code) put('alternativeId', trigger.dataset.code);
      if (command === 'evaluate') {
        [...form.querySelectorAll('fieldset')].slice(1).forEach((group) => group.remove());
        put('alternativeId', trigger.dataset.code);
        field('alternativeId').closest('label').hidden = true;
        const criterion = trigger.dataset.criterion;
        if (criterion) {
          put('criterion0', criterion);
          const evaluation = state.evaluations.findLast(
            (entry) =>
              entry.cycleId === state.activeCycle &&
              state.validity[entry.id] !== 'STALE' &&
              entry.alternativeId === trigger.dataset.code &&
              entry.criteria.some((row) => row.criterion === criterion),
          );
          const row = evaluation?.criteria.find((item) => item.criterion === criterion);
          for (const name of ['observation', 'unit', 'context', 'observer'])
            put(name + '0', row?.[name]);
          put('rationale', evaluation?.rationale);
          field('criterion0').readOnly = true;
          field('criterion0').closest('label').hidden = true;
        }
        if (!field('context0').value) put('context0', caseDisplayName(state, lang));
        const doc = form.ownerDocument;
        const main = form.querySelector('fieldset');
        main.querySelector('legend').remove();
        field('observation0').setAttribute('data-editor-focus', '');
        const details = doc.createElement('details');
        const summary = doc.createElement('summary');
        summary.textContent = t('Unidad, contexto y fundamento', 'Unit, context and rationale');
        details.append(
          summary,
          ...['unit0', 'context0', 'observer0', 'rationale'].map((name) =>
            field(name).closest('label'),
          ),
        );
        form.append(details);
        const linked = state.hypotheses.filter(
          ({ alternativeId }) => alternativeId === trigger.dataset.code,
        );
        const evidence = state.evidence.filter(({ hypothesisId }) =>
          linked.some(({ id }) => id === hypothesisId),
        );
        if (evidence.length) {
          const evidenceDetails = doc.createElement('details');
          const heading = doc.createElement('summary');
          heading.textContent = t('Evidencias A5 y sus límites', 'A5 evidence and limitations');
          evidenceDetails.append(heading);
          for (const item of evidence) {
            const note = doc.createElement('p');
            const statement = item.statement?.[lang] ?? item.statement;
            const limit = item.limitations?.[lang] ?? item.limitations;
            note.textContent = [clinicalReferenceName(item.id, lang), statement, limit].filter(Boolean).join(' · ');
            evidenceDetails.append(note);
          }
          form.append(evidenceDetails);
        }
      }
      if (command === 'VAPI11' || command === 'VAPI15') {
        const previous = (command === 'VAPI11' ? state.plans : state.learning).findLast(
          (item) => item.cycleId === state.activeCycle && state.validity[item.id] !== 'STALE',
        );
        if (previous)
          for (const control of form.elements) put(control.name, previous[control.name]);
        if (command === 'VAPI15') {
          const draft = state.cycles.find(({ id }) => id === state.activeCycle).artifacts.A8
            .learningDraft;
          for (const [key, value] of Object.entries(draft ?? {})) put(key, value);
        }
        const name = trigger.dataset.field ?? (command === 'VAPI11' ? 'scope' : 'finding');
        field(name)?.setAttribute('data-editor-focus', '');
        if (trigger.dataset.field) {
          for (const label of form.querySelectorAll('label')) {
            const control = label.querySelector('[name]');
            if (control?.name !== name && (control?.value || !control?.required))
              label.hidden = true;
          }
        }
      }
      if (command === 'VAPI14') {
        put('outcome_id', trigger.dataset.code);
        field('outcome_id').closest('label').hidden = true;
        const previous = state.assessments.findLast(
          (item) =>
            item.outcome_id === trigger.dataset.code &&
            (!interaction.perspective || item.observer === interaction.perspective) &&
            (!interaction.assessmentCriterion ||
              item.criterion === interaction.assessmentCriterion),
        );
        for (const name of ['observer', 'criterion', 'context', 'rule', 'rationale'])
          put(name, previous?.[name]);
        if (!previous) {
          put('observer', interaction.perspective);
          put('criterion', interaction.assessmentCriterion);
          put('context', caseDisplayName(state, lang));
        }
      }
    };
    return openInstrumentForm(trigger, { title, prepare });
  }

  function reviewSyntheticOutcome(trigger) {
    const trace = local.currentOutcomes.find(
      ({ execution_id }) => execution_id === trigger.dataset.code,
    );
    const proposal = trigger.closest('[data-synthetic-proposal]');
    if (!trace || !proposal) return;
    const defaults = syntheticOutcome(trace, t);
    const fields = panel.ownerDocument.createDocumentFragment();
    const facts = proposal.querySelector('dl').cloneNode(true);
    fields.append(facts);
    const form = panel.querySelector('form[data-command="VAPI13"]');
    const details = panel.ownerDocument.createElement('details');
    const summary = panel.ownerDocument.createElement('summary');
    summary.textContent = t('Ajustar fecha e incertidumbre', 'Adjust date and uncertainty');
    details.append(summary);
    for (const name of ['observedAt', 'uncertainty']) {
      const label = form.elements.namedItem(name).closest('label').cloneNode(true);
      label.querySelector('[name]').value = defaults[name];
      details.append(label);
    }
    fields.append(details);
    const scope = contextScope();
    editor.open({
      title: t('Revisar resultado sintético', 'Review synthetic outcome'),
      confirmLabel: t('Confirmar registro', 'Confirm record'),
      anchor: editorAnchor(trigger),
      fields,
      preview({ observedAt, uncertainty }) {
        facts.querySelector('[data-outcome-date]').textContent = observedAt;
        facts.querySelector('[data-outcome-uncertainty]').textContent = uncertainty;
        return { message: '', canConfirm: scopeMatches(scope) };
      },
      async commit({ observedAt, uncertainty }) {
        if (
          !scopeMatches(scope) ||
          !local.currentOutcomes.some(
            (item) =>
              item.execution_id === trace.execution_id && item.trace_sha256 === trace.trace_sha256,
          )
        )
          throw new Error('STALE_RESULT');
        const result = await submit('VAPI13', { ...defaults, observedAt, uncertainty });
        if (result?.status === 'NOT_RUN') throw new Error('STALE_RESULT');
        const { runtime } = store.current();
        if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
          failure(new Error(runtime.diagnostic));
      },
      closed() {},
      error: contextualError,
    });
  }

  function editLearningSection(trigger, state) {
    const name = trigger.dataset.field;
    if (!learningSections.includes(name)) return;
    const original = panel.querySelector(`form[data-command="VAPI15"] textarea[name="${name}"]`);
    if (!original) return;
    const label = original.closest('label').cloneNode(true);
    const input = label.querySelector('textarea');
    const cycle = state.cycles.find(({ id }) => id === state.activeCycle);
    const previous = state.learning.findLast(
      (item) => item.cycleId === cycle.id && state.validity[item.id] !== 'STALE',
    );
    input.required = false;
    input.value = cycle.artifacts.A8.learningDraft?.[name] ?? previous?.[name] ?? '';
    const fields = panel.ownerDocument.createDocumentFragment();
    fields.append(label);
    const scope = contextScope();
    editor.open({
      title: trigger.textContent.trim(),
      confirmLabel: t('Guardar borrador', 'Save draft'),
      anchor: editorAnchor(trigger),
      fields,
      preview: () => ({ message: '', canConfirm: scopeMatches(scope) }),
      async commit(values) {
        if (!scopeMatches(scope)) throw new Error('STALE_RESULT');
        const result = await store.command(
          'saveLearningSection',
          { field: name, text: values[name] },
          { id: scope.caseId, revision: scope.revision },
        );
        if (!result) throw new Error('STALE_RESULT');
        const { runtime } = store.current();
        if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
          failure(new Error(runtime.diagnostic));
      },
      closed() {},
      error: contextualError,
    });
  }

  function editDiamondTransition(trigger) {
    const { state, interaction } = store.current();
    const scenario = state?.model?.scenarios.find(({ id }) => id === interaction.scenario);
    if (!scenario || !state.model.transitions.some(({ id }) => id === 't_ac')) {
      message(
        t('El modelo no contiene la transición A → C.', 'The model has no A → C transition.'),
        true,
      );
      return;
    }
    const reference = referenceScenario(store.current());
    const resolveAnchor = editorAnchor(trigger);
    const fromGuide = trigger.closest('[data-diamond-guide]');
    const anchor = () => {
      return (
        resolveAnchor() ??
        (fromGuide && panel.querySelector('[data-diamond-guide] [data-action="diamondToggle"]')) ??
        panel.querySelector('[data-editor-trigger="diamond"]')
      );
    };
    const scope = {
      caseId: state.id,
      revision: state.revision,
      scenario: scenario.id,
      reference,
    };
    const isCurrent = () => {
      const current = store.current();
      return (
        current.state?.id === scope.caseId &&
        current.state.revision === scope.revision &&
        current.interaction.instrument === 1 &&
        current.interaction.scenario === scope.scenario &&
        referenceScenario(current) === scope.reference
      );
    };
    const enabled = scenario.disabled_transitions?.includes('t_ac');
    editor.open({
      title: t('Transición A → C', 'A → C transition'),
      anchor,
      fields: `<label>${t('Estado en la variante', 'Setting in the variant')}
        <select name="enabled">
          <option value="yes"${enabled ? ' selected' : ''}>${t('Habilitada', 'Enabled')}</option>
          <option value="no"${enabled ? '' : ' selected'}>${t('Deshabilitada', 'Disabled')}</option>
        </select>
      </label>`,
      preview(values) {
        if (!isCurrent()) throw new Error('STALE_RESULT');
        const draft = draftDiamondIntervention(
          state.model,
          scenario.id,
          reference,
          values.enabled === 'yes',
        );
        local.experimentDraft = { ...scope, data: draft };
        display();
        const { variant } = draft.comparison;
        const metrics = t(
          `Vista previa · ${variant.reachable_states.length} estados alcanzables · ${diamondPathsToGoal(variant)} trayectorias hacia D.`,
          `Preview · ${variant.reachable_states.length} reachable states · ${diamondPathsToGoal(variant)} paths to D.`,
        );
        return {
          message: draft.changed
            ? metrics
            : t(
                'Elige un estado distinto para crear una variante.',
                'Choose a different setting to create a variant.',
              ),
          canConfirm: draft.changed,
        };
      },
      async commit() {
        const draft = local.experimentDraft?.data;
        if (!isCurrent() || !draft?.changed) throw new Error('STALE_RESULT');
        const result = await coordinator.execute('FCAPI06', {
          id: draft.id,
          parentId: scenario.id,
          changes: draft.changes,
        });
        if (result.status === 'NOT_RUN') throw new Error('STALE_RESULT');
        local.experimentDraft = null;
        if (store.state()?.id !== state.id) return;
        store.navigate({ scenario: draft.id, referenceId: reference, referenceCase: state.id });
        try {
          await operation('FCAPI10', { referenceId: reference });
          const { runtime } = store.current();
          if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
            failure(new Error(runtime.diagnostic));
        } catch (error) {
          failure(error);
        }
      },
      closed() {
        local.experimentDraft = null;
        display();
      },
      error(error) {
        return error.message === 'STALE_RESULT'
          ? t(
              'El contexto cambió. Cierra el editor y vuelve a abrir la transición.',
              'The context changed. Close the editor and reopen the transition.',
            )
          : t(
              'No se pudo preparar la variante. Revisa la intervención.',
              'The variant could not be prepared. Review the change.',
            );
      },
    });
  }

  async function updateModel(model, archiveBaseline = false) {
    const current = store.state();
    const validated = (await coordinator.execute('FCAPI02', { model })).output;
    const result = await store.command(
      'model',
      {
        model: validated,
        replaceBaseline: archiveBaseline,
      },
      { id: current.id, revision: current.revision },
    );
    if (!result) throw new Error('STALE_RESULT');
    resetResults();
    store.navigate({
      scenario: result.scenarios.some((s) => s.id === store.current().interaction.scenario)
        ? store.current().interaction.scenario
        : 'baseline',
    });
  }

  function fileDownload(name, data) {
    const link = globalThis.document.createElement('a');
    const href = globalThis.URL.createObjectURL(
      new globalThis.Blob([JSON.stringify(data, null, 2)], { type: 'application/json' }),
    );
    link.href = href;
    link.download = name;
    link.click();
    globalThis.setTimeout(() => globalThis.URL.revokeObjectURL(href), 1000);
  }

  async function readFile(file) {
    if (!file?.text || file.size > 8 * 1024 * 1024) throw new Error('PACKAGE_SIZE_LIMIT');
    return file.text();
  }
  function artifactDocument(state, code) {
    const cycle = state?.cycles.find(({ id }) => id === state.activeCycle);
    const artifact = cycle?.artifacts[code];
    return cycle && artifact
      ? { cycle: cycle.id, code, locale: lang, revision: artifact.revision }
      : null;
  }

  function restoreInteraction(state, preferred = session.interaction(state?.id)) {
    const restored = restorableInteraction(state, preferred);
    if (!restored) return;
    try {
      store.navigate(restored);
    } catch {
      // An older session can contain a view or navigation value unsupported in this version.
    }
  }

  function revealFocus(target) {
    if (!target) return;
    target.focus({ preventScroll: true });
    target.scrollIntoView({ block: 'nearest', behavior: 'instant' });
  }

  function focusWorkspace() {
    revealFocus(panel.querySelector('[data-region="work"] h4') ?? panel);
  }

  function openArtifact(code, trigger) {
    const state = store.state();
    if (!artifactDocument(state, code)) return;
    if (!local.artifactOpen) {
      const region = trigger.closest('[data-region]')?.dataset.region;
      const triggers = [...panel.querySelectorAll('button[data-action]')].filter(
        (button) =>
          button.dataset.action === trigger.dataset.action &&
          button.dataset.code === trigger.dataset.code &&
          button.closest('[data-region]')?.dataset.region === region,
      );
      artifactOrigin = {
        caseId: state.id,
        interaction: store.current().interaction,
        region,
        action: trigger.dataset.action,
        code: trigger.dataset.code,
        index: triggers.indexOf(trigger),
        left: globalThis.scrollX,
        top: globalThis.scrollY,
      };
    }
    local.artifactOpen = code;
    local.artifactEdit = null;
    display();
    focusWorkspace();
  }

  function closeArtifact() {
    const origin = artifactOrigin;
    artifactOrigin = null;
    local.artifactOpen = null;
    local.artifactEdit = null;
    if (origin && origin.caseId === store.state()?.id) {
      restoreInteraction(store.state(), origin.interaction);
      const triggers = [...panel.querySelectorAll('button[data-action]')].filter(
        (button) =>
          button.dataset.action === origin.action &&
          button.dataset.code === origin.code &&
          button.closest('[data-region]')?.dataset.region === origin.region,
      );
      const target = triggers[origin.index];
      (target?.getClientRects().length
        ? target
        : panel.querySelector('[data-region="work"] h4')
      )?.focus({ preventScroll: true });
      globalThis.scrollTo({ left: origin.left, top: origin.top, behavior: 'instant' });
    } else {
      display();
      focusWorkspace();
    }
  }

  function reviewArtifact(trigger) {
    const state = store.state();
    const code = trigger.dataset.code;
    const document = artifactDocument(state, code);
    if (!document || local.artifactOpen !== code || session.draft(state.id, document)) return;
    const scope = contextScope();
    const { status } = state.cycles.find(({ id }) => id === document.cycle).artifacts[code];
    editor.open({
      title: trigger.textContent.trim(),
      anchor: editorAnchor(trigger),
      confirmLabel: t('Confirmar revisión', 'Confirm revision'),
      fields: `<label>${t('Estado documental', 'Document status')}
        <select name="status"><option value="DRAFT"${status === 'DRAFT' ? ' selected' : ''}>${t('Borrador', 'Draft')}</option>
        <option value="REVIEWED"${status === 'REVIEWED' ? ' selected' : ''}>${t('Revisado', 'Reviewed')}</option></select>
      </label>`,
      preview: (values) => ({
        message: '',
        canConfirm: values.status !== status && scopeMatches(scope),
      }),
      async commit(values) {
        if (!scopeMatches(scope) || local.artifactOpen !== code) throw new Error('STALE_RESULT');
        const result = await store.command(
          'editArtifact',
          { code, patch: { status: values.status } },
          { id: scope.caseId, revision: scope.revision },
        );
        if (!result) throw new Error('STALE_RESULT');
        const { runtime } = store.current();
        if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
          failure(new Error(runtime.diagnostic));
      },
      closed() {},
      error: contextualError,
    });
  }

  async function create(id, name) {
    if (id === 'own' && !name) throw new Error('CASE_NAME_REQUIRED');
    resetResults();
    local.imported = null;
    await store.addCase(newCase(caseTemplate(id, lang, name)));
    showEntrance = false;
    local.entryMode = null;
    if (id === 'diamond') {
      navigateToInstrument({
        phase: 3,
        instrument: 1,
        caseActivity: 0,
        targetState: 'D',
        exploreView: 'paths',
      });
    } else {
      store.navigate({ phase: 0, instrument: 0 });
    }
    revealFocus(panel);
  }

  async function openEntry(kind) {
    if (kind === 'diamond' || kind === 'clinic') return create(kind);
    showEntrance = false;
    local.entryMode = kind === 'recover' ? 'recover' : 'create';
    local.imported = null;
    display();
    const target =
      kind === 'recover'
        ? panel.querySelector('[name="activeCase"], form[data-command="import"] input')
        : panel.querySelector('form[data-command="createOwn"] input');
    for (let node = target?.parentElement; node && node !== panel; node = node.parentElement) {
      if (node.matches('details')) node.open = true;
    }
    revealFocus(target ?? panel);
  }

  async function submit(action, data) {
    const state = store.state();
    const model = state?.model;
    const current = store.current().interaction;
    switch (action) {
      case 'createOwn':
        return create('own', data.name.trim());
      case 'resumeCase': {
        const previous = session.interaction(data.activeCase);
        if (state?.id !== data.activeCase) {
          resetResults();
          await store.activate(data.activeCase);
        }
        local.entryMode = null;
        showEntrance = false;
        restoreInteraction(store.state(), previous);
        display();
        focusWorkspace();
        return;
      }
      case 'import':
        local.imported = await coordinator.inspectImport(await readFile(data.file));
        display();
        panel.querySelector('[data-import-review] h4')?.focus();
        return;
      case 'artifact': {
        const document = artifactDocument(state, data.code);
        const edit = local.artifactEdit;
        if (!document || !edit || local.artifactOpen !== data.code) throw new Error('STALE_RESULT');
        const prior = state.cycles.find(({ id }) => id === document.cycle).artifacts[data.code];
        const sections = [...edit.sections];
        sections[edit.index] = data.text;
        const updatedText = sections.join('');
        const text =
          prior.text && typeof prior.text === 'object'
            ? { ...prior.text, [lang]: updatedText }
            : updatedText;
        const result = await store.command(
          'editArtifact',
          {
            code: data.code,
            patch: { text, status: data.status },
          },
          { id: state.id, revision: state.revision },
        );
        if (!result) throw new Error('STALE_RESULT');
        if (store.current().runtime.persistence === 'SAVED')
          session.saveDraft(state.id, document, null);
        const editor = panel.querySelector('form[data-command="artifact"]');
        if (editor) editor.dataset.dirty = 'false';
        local.artifactEdit = null;
        display();
        panel
          .querySelector(`[data-action="editArtifactSegment"][data-index="${edit.index}"]`)
          ?.focus();
        return;
      }
      case 'vsmElement': {
        const vsm = clone(state.vsm);
        vsm.summary = state.cycles.find(({ id }) => id === state.activeCycle).artifacts.A3.text;
        const previous = vsm.elements.find(({ id }) => id === data.id);
        const label = data.label?.trim();
        if (!label) throw new Error('VSM_ELEMENT_INVALID');
        const item = {
          ...previous,
          id: data.id || newId(),
          label:
            previous?.label && typeof previous.label === 'object'
              ? { ...previous.label, [lang]: label }
              : label,
          type: data.type,
          nature: data.nature,
          mode: data.mode,
        };
        vsm.elements = vsm.elements.some((element) => element.id === item.id)
          ? vsm.elements.map((element) => (element.id === item.id ? item : element))
          : [...vsm.elements, item];
        const result = await operation('VAPI03', vsm);
        if (result.status === 'PASS' && !data.id)
          store.navigate({ selected: item.id, filter: '', view: 0 });
        return result;
      }
      case 'vsmLink': {
        const vsm = clone(state.vsm);
        vsm.summary = state.cycles.find(({ id }) => id === state.activeCycle).artifacts.A3.text;
        const previous = vsm.relations.find(({ id }) => id === data.id);
        const type = data.type?.trim();
        if (!type) throw new Error('VSM_RELATION_INVALID');
        const link = {
          ...previous,
          id: previous?.id ?? newId(),
          from: data.from,
          to: data.to,
          type,
        };
        vsm.relations = previous
          ? vsm.relations.map((entry) => (entry.id === link.id ? link : entry))
          : [...vsm.relations, link];
        const result = await operation('VAPI03', vsm);
        if (result.status === 'PASS') store.navigate({ vsmRelation: link.id });
        return result;
      }
      case 'layout':
        if (
          Number(data.x) < 50 ||
          Number(data.y) < 15 ||
          Number(data.x) > 2000 ||
          Number(data.y) > 2000
        )
          throw new Error('LAYOUT_INVALID');
        return store.command('layout', { id: data.id, x: Number(data.x), y: Number(data.y) });
      case 'modelJson':
        return updateModel(data.model, true);
      case 'graphFile': {
        const text = await readFile(data.file);
        return updateModel(
          data.file.name.toLowerCase().endsWith('.json')
            ? text
            : parseGraphText(text, data.file.name),
          true,
        );
      }
      case 'transcribe':
        local.draft = parseNaturalLanguageSystem(data.description);
        return display();
      case 'systemState': {
        const name = data.name?.trim();
        if (!model || !name || model.states.includes(name)) throw new Error('SYSTEM_STATE_INVALID');
        await updateModel({ ...model, states: [...model.states, name] }, true);
        return store.navigate({ graphItem: name, transition: null });
      }
      case 'transition': {
        const next = clone(model ?? caseTemplate('own', lang, state.name).model);
        const transition = {
          id: data.id,
          source: data.source,
          target: data.target,
          ...(data.condition ? { condition: data.condition } : {}),
        };
        next.states = [...new Set([...next.states, data.source, data.target])];
        next.transitions = next.transitions.some((item) => item.id === data.id)
          ? next.transitions.map((item) => (item.id === data.id ? transition : item))
          : [...next.transitions, transition];
        if (data.condition) next.schema_version = 'collective-toy-input-002';
        for (const scenario of next.scenarios) {
          if (
            scenario.condition_evaluations?.[data.id]?.condition !== data.condition &&
            scenario.condition_evaluations
          ) {
            delete scenario.condition_evaluations[data.id];
          }
        }
        return updateModel(next, true);
      }
      case 'formalization':
        return operation('VAPI04', {
          ...data,
          vsmRevision: state.vsm.revision,
          modelRevision: state.modelRevision,
        });
      case 'derive':
        return operation('FCAPI03', { catalogue: JSON.parse(data.catalogue) });
      case 'reviewMapping':
        return operation('FCAPI04', {
          ...data,
          chosenCandidateId: data.decision === 'ACCEPTED' ? data.id : null,
        });
      case 'variant': {
        const parent = model.scenarios.find((s) => s.id === current.scenario);
        const changes = { disabled_transitions: data.disabled ?? [] };
        if (data.transition) {
          const transition = model.transitions.find((item) => item.id === data.transition);
          changes.condition_evaluations = {
            ...(parent.condition_evaluations ?? {}),
            [transition.id]: { condition: transition.condition, result: data.condition },
          };
        }
        await operation('FCAPI06', { id: data.id, parentId: parent.id, changes });
        resetResults();
        return store.navigate({ scenario: data.id });
      }
      case 'localAccess':
        store.navigate({ localState: data.state, exploreView: 'access' });
        return operation('FCAPI08', { state: data.state, history: split(data.history) });
      case 'compare':
        return operation('FCAPI10', { referenceId: referenceScenario(store.current()) });
      case 'bounds':
        return updateModel({
          ...model,
          exploration: {
            max_depth: Number(data.max_depth),
            max_trajectories: Number(data.max_trajectories),
          },
        });
      case 'rank':
        return operation('FCAPI12', {
          configuration: {
            contract_version: 'tgcv-heuristic-config-001',
            criteria: [
              {
                id: 'P1',
                type: data.criterion,
                ...(data.preferred ? { transformation_id: data.preferred } : {}),
              },
            ],
            constraints: data.constraint
              ? [{ id: 'R1', type: data.constraint, transformation_id: data.restricted }]
              : [],
          },
        });
      case 'evaluate':
        return operation('VAPI08', {
          alternativeId: data.alternativeId,
          rationale: data.rationale,
          abstain: data.abstain === 'on',
          criteria: [0, 1, 2]
            .filter((index) => data['criterion' + index]?.trim())
            .map((index) =>
              Object.fromEntries(
                ['criterion', 'observation', 'unit', 'context', 'observer'].map((key) => [
                  key,
                  data[key + index]?.trim() ?? '',
                ]),
              ),
            ),
        });
      case 'VAPI13': {
        const trace = state.traces.find(({ execution_id }) => execution_id === data.execution_id);
        if (!trace) return operation('VAPI13', data);
        if (!local.currentOutcomes.includes(trace)) throw new Error('STALE_RESULT');
        return operation('VAPI13', {
          ...syntheticOutcome(trace, t),
          observedAt: data.observedAt,
          uncertainty: data.uncertainty,
        });
      }
      case 'appendStep':
        return store.navigate({ sequenceSteps: [...(current.sequenceSteps ?? []), data.step] });
      case 'sequence':
        return operation('FCAPI13', { ...data, sequence: split(data.sequence) });
      case 'compareTraces':
        return operation('FCAPI14', { ids: [data.left, data.right] });
      case 'exportRun': {
        const trace = state.traces.find((item) => item.execution_id === data.executionId);
        const result = await operation('FCAPI16', {
          ...data,
          scenarioId: trace?.scenario_id ?? current.scenario,
        });
        if (!result.output) return;
        await store.command('package', {
          status: 'EXPORTED',
          adapter: result.engineVersion,
          package: result.output,
          context: resultContext(store.state(), 'FCAPI16', result.output.scenario_id),
        });
        return fileDownload('tgcv-full-chain.json', result.output);
      }
      case 'renew':
        return operation('VAPI17', {
          learningId: data.learningId,
          capabilities: fieldLines(data.capabilities),
        });
      default:
        return operation(action, data);
    }
  }

  function failure(error) {
    const messages = {
      FORMALIZATION_REQUIRED: t(
        'Registra y revisa una formalización antes de calcular en el caso clínico.',
        'Record and review a formalisation before computing in the clinical case.',
      ),
      COMPUTATIONAL_MODEL_REQUIRED: t(
        'Importa o define un modelo computacional antes de calcular.',
        'Import or define a computational model before computing.',
      ),
      REALIZATION_NOT_AUTHORIZED: t(
        'La realización necesita una autorización vigente y con el mismo alcance.',
        'Actual delivery requires a current authorisation covering the same scope.',
      ),
      REFERENCE_NOT_FOUND: t(
        'La referencia seleccionada no existe. Revisa los datos del formulario.',
        'The selected reference was not found. Review the form.',
      ),
      REVISION_CONFLICT: t(
        'Otra sesión guardó una revisión. Puedes exportar los cambios en memoria.',
        'Another session saved a revision. You can export your in-memory changes.',
      ),
      PACKAGE_INTEGRITY: t(
        'La huella del paquete no coincide.',
        'The package fingerprint does not match.',
      ),
      CASE_NAME_REQUIRED: t('Escribe un nombre para tu caso.', 'Enter a name for your case.'),
      CASE_NOT_FOUND: t('No se encontró el caso guardado.', 'The saved case could not be found.'),
      CASE_ID_CONFLICT: t(
        'Ya existe un caso con esa identidad.',
        'A case with that identity already exists.',
      ),
      PACKAGE_SIZE_LIMIT: t(
        'Selecciona un archivo JSON de hasta 8 MB.',
        'Choose a JSON file up to 8 MB.',
      ),
      LAYOUT_INVALID: t('Revisa las coordenadas del nodo.', 'Review the node coordinates.'),
      SYSTEM_STATE_INVALID: t('Escribe un nombre nuevo para el estado.', 'Enter a new state name.'),
      SEQUENCE_INVALID: t(
        'Revisa los pasos seleccionados de la secuencia.',
        'Review the selected sequence steps.',
      ),
      STALE_RESULT: t(
        'El contexto cambió. Vuelve a ejecutar la operación.',
        'The context changed. Run the operation again.',
      ),
    };
    const code = error.message;
    message(
      messages[code] ??
        t(
          'No se pudo completar la operación. Revisa los datos o recupera el último expediente guardado.',
          'The operation could not be completed. Review the inputs or recover the last saved case.',
        ),
      true,
      code,
    );
    display();
  }

  function rememberFormDraft(event) {
    const form = event.target.closest('form');
    if (!form) return;
    form.dataset.dirty = 'true';
    if (form.dataset.command !== 'artifact') return;
    const state = store.state();
    const { code, text, status } = Object.fromEntries(new globalThis.FormData(form));
    const document = artifactDocument(state, code);
    const edit = local.artifactEdit;
    if (!document || !edit) return;
    const draft = session.draft(state.id, document);
    const sections = [...edit.sections];
    sections[edit.index] = text;
    session.saveDraft(state.id, document, {
      text: sections.join(''),
      status,
      revision: draft?.revision ?? document.revision,
    });
    const flag = form
      .closest('[data-region="work-document"]')
      .querySelector('[data-unsaved-document]');
    if (flag) flag.hidden = false;
  }
  panel.addEventListener('input', rememberFormDraft);
  panel.addEventListener('submit', async (event) => {
    const form = event.target.closest('form[data-command]');
    if (!form) return;
    event.preventDefault();
    const fields = new globalThis.FormData(form);
    const data = Object.fromEntries(fields);
    if (form.dataset.command === 'variant') data.disabled = fields.getAll('disabled');
    if (form.dataset.command === 'VAPI09') data.evidenceIds = fields.getAll('evidenceIds');
    form.dataset.dirty = 'false';
    const key = formKeys([...panel.querySelectorAll('form')])[
      [...panel.querySelectorAll('form')].indexOf(form)
    ];
    const draft = [...form.elements]
      .filter((input) => input.name && input.type !== 'file' && input.type !== 'hidden')
      .map((input) => ({
        name: input.name,
        type: input.type,
        value: input.value,
        checked: input.checked,
      }));
    formDrafts.delete(key);
    try {
      await submit(form.dataset.command, data);
      const { runtime } = store.current();
      if (runtime.persistence === 'UNSAVED' && runtime.diagnostic)
        failure(new Error(runtime.diagnostic));
      else if (
        !form.dataset.command.startsWith('VAPI') &&
        !['compare', 'sequence', 'evaluate', 'rank', 'exportRun', 'renew'].includes(
          form.dataset.command,
        )
      ) {
        message(t('Operación completada.', 'Operation complete.'));
      }
    } catch (error) {
      if (draft) formDrafts.set(key, draft);
      form.dataset.dirty = 'true';
      failure(error);
    }
  });

  panel.addEventListener('change', async (event) => {
    const { name, value } = event.target;
    if (event.target.form?.dataset.command === 'artifact') rememberFormDraft(event);
    if (name === 'file' && event.target.form?.dataset.command === 'import') {
      event.target.form.querySelector('[data-recovery-file-name]').textContent =
        event.target.files[0]?.name ?? '';
      return;
    }
    if (name === 'id' && event.target.form?.dataset.command === 'vsmElement') {
      selectNode(value);
      return;
    }
    if (name === 'vsmSelection') return selectNode(value);
    if (name === 'referenceId' && event.target.form?.dataset.command === 'compare') {
      event.target.form.dataset.dirty = 'false';
      store.navigate({ referenceId: value, referenceCase: store.state().id });
      return;
    }
    if (name === 'activeCase' && event.target.form?.dataset.command === 'resumeCase') {
      event.target.form.querySelector('[data-saved-case-label]').textContent =
        event.target.selectedOptions[0]?.textContent ?? '';
      return;
    }
    if (event.target.form || !mapInputs.has(name)) return;
    try {
      if (name === 'activeCase') {
        resetResults();
        await store.activate(value);
      } else {
        if (name === 'scenario') resetResults();
        if (name === 'localState') accessPreview = undefined;
        store.navigate({
          [name]: name === 'view' ? Number(value) : value,
          ...(name === 'scenario' ? { scenarioPickedCase: store.state()?.id } : {}),
          ...(['scenario', 'targetState', 'localState'].includes(name) ? { candidate: null } : {}),
          ...(name === 'localState' ? { transition: null, graphItem: null } : {}),
          ...(name === 'sequenceSource' ? { sequenceSteps: [] } : {}),
          ...(name === 'representation' ? representationChoice(value) : {}),
        });
      }
    } catch (error) {
      failure(error);
    }
  });

  function selectGraphObject(node) {
    if (node.dataset.vsmRelation)
      return store.navigate({ vsmRelation: node.dataset.vsmRelation, selected: null });
    if (node.dataset.systemTransition)
      return store.navigate({ transition: node.dataset.systemTransition, graphItem: null });
    const id = node.dataset.graphItem;
    return store.navigate({
      graphItem: id,
      transition: null,
      ...(store.current().interaction.instrument === 2 && store.state()?.model?.states.includes(id)
        ? { localState: id, transition: null, candidate: null }
        : {}),
    });
  }

  function selectNode(id) {
    for (const form of panel.querySelectorAll('form[data-command="vsmElement"]'))
      form.dataset.dirty = 'false';
    for (const key of formDrafts.keys()) if (key.startsWith('vsmElement:')) formDrafts.delete(key);
    store.navigate({ selected: id || null, vsmRelation: null });
  }
  panel.addEventListener('keydown', (event) => {
    const node = event.target.closest(
      '[data-vsm-node], [data-graph-item], [data-vsm-relation], [data-system-transition]',
    );
    if (event.key === 'Escape' && event.target.closest('form[data-command="vsmElement"]')) {
      const selection = panel.querySelector('select[name="vsmSelection"]');
      if (selection?.getClientRects().length) {
        event.preventDefault();
        selection.focus();
      }
    }
    const edge = event.target.closest('svg [data-action]');
    if (edge && ['Enter', ' '].includes(event.key)) {
      event.preventDefault();
      if (edge.dataset.action === 'diamondToggle') editDiamondTransition(edge);
      else editScenarioTransition(edge);
      return;
    }
    if (node && ['Enter', ' '].includes(event.key)) {
      event.preventDefault();
      if (node.dataset.vsmNode) selectNode(node.dataset.vsmNode);
      else selectGraphObject(node);
    }
  });

  root.addEventListener('click', async (event) => {
    const node = event.target.closest(
      '[data-vsm-node], [data-graph-item], [data-vsm-relation], [data-system-transition]',
    );
    if (node?.dataset.vsmNode) {
      node.focus({ preventScroll: true });
      return selectNode(node.dataset.vsmNode);
    }
    if (node) return selectGraphObject(node);
    const button = event.target.closest('button, svg [data-action]');
    if (!button) return;
    try {
      switch (button.dataset.action) {
        case 'activity': {
          local.artifactOpen = null;
          const index = Number(button.dataset.index);
          const activity = diamondActivities[index];
          navigateToInstrument({
            caseActivity: index,
            phase: activity.phase,
            instrument: activity.instrument,
            ...(activity.representation ? representationChoice(activity.representation) : {}),
            ...(activity.exploreView ? { exploreView: activity.exploreView } : {}),
          });
          const guide = panel.querySelector('[data-diamond-guide]');
          const target = guide?.querySelector('h5') ??
            guide?.querySelector('button[data-action="activity"][aria-pressed="true"]');
          if (target) {
            if (target.closest('details')) target.closest('details').open = true;
            target.focus({ preventScroll: true });
            target.scrollIntoView({ block: 'center', behavior: 'instant' });
          }
          return;
        }
        case 'guideHelp': {
          const help = panel.querySelector('[data-region="work-help"] details');
          if (help) {
            help.open = true;
            help.querySelector('summary').focus();
          }
          return;
        }
        case 'guideWork':
          navigateToInstrument({ instrument: Number(button.dataset.index) });
          panel.querySelector('[data-region="work"] h4')?.focus();
          return;
        case 'guideTgcv':
          store.navigate({ instrument: 0, ...representationChoice('tgcv') });
          return await operation('FCAPI08');
        case 'guideBlocked': {
          const state = store.state();
          store.navigate({
            instrument: 2,
            exploreView: 'access',
            scenario: 'block_ac',
            localState: state.model.initial_state,
          });
          return await operation('FCAPI08', { state: state.model.initial_state, history: [] });
        }
        case 'guidePaths':
          store.navigate({ instrument: 2, exploreView: 'paths' });
          return await operation('FCAPI11');
        case 'clinicVsm':
          store.navigate({ instrument: 0, ...representationChoice('vsm') });
          panel.querySelector('select[name="representation"]')?.focus();
          return;
        case 'editInstrument':
          return editInstrument(button);
        case 'clinicPolicy':
          navigateToInstrument({ instrument: 3 });
          return editInstrument(panel.querySelector('[data-editor-key="decision"]'));
        case 'clinicPlan':
          navigateToInstrument({ instrument: 4 });
          return editInstrument(
            panel.querySelector('[data-editor-key="plan-actions"], [data-editor-key="plan"]'),
          );
        case 'clinicLearn':
          return openArtifact('A8', button);
        case 'scenarioTransition':
          return editScenarioTransition(button);
        case 'chooseCandidate':
          return store.navigate({ candidate: button.dataset.code });
        case 'clinicIndicator':
          return store.navigate({ clinicIndicator: button.dataset.code });
        case 'selectVsmRelation':
          return store.navigate({ vsmRelation: button.dataset.code, selected: null });
        case 'followDiagnostic': {
          const model = store.state().model;
          const step = model.transitions.find(({ id }) => id === button.dataset.code);
          const diagnosis = local.access?.transitions.find(({ id }) => id === step?.id);
          if (!step || !diagnosis || diagnosis.reason) return;
          const history = [...(local.accessInput?.history ?? []), step.id];
          store.navigate({
            localState: step.target,
            graphItem: step.target,
            transition: null,
            candidate: null,
          });
          return await operation('FCAPI08', { state: step.target, history });
        }
        case 'resetDiagnostic': {
          const origin = store.state().model.initial_state;
          store.navigate({
            localState: origin,
            graphItem: origin,
            transition: null,
            candidate: null,
          });
          return await operation('FCAPI08', { state: origin, history: [] });
        }
        case 'intermediateTransfer':
        case 'candidateTransfer': {
          const { state, interaction } = store.current();
          if (local.accessInput?.state !== state.model.initial_state) return;
          const target = interaction.targetState;
          const chosen = reachableOptions(local.exploration, target).find(
            (item) => item.candidate_id === button.dataset.code,
          );
          const intermediate = routesToIntermediateState(local.exploration, target).find(
            ({ id }) => id === button.dataset.code,
          );
          const steps =
            button.dataset.action === 'intermediateTransfer'
              ? intermediate && {
                  source: 'STATE_TRANSITION_GRAPH',
                  sequence: intermediate.sequence,
                }
              : chosen && candidateSteps(chosen);
          if (!steps) return;
          navigateToInstrument({
            instrument: 4,
            sequenceSource: steps.source,
            sequenceSteps: steps.sequence,
            traceStep: null,
          });
          focusWorkspace();
          return;
        }
        case 'sequencePreset': {
          store.navigate({
            sequenceSource: 'STATE_TRANSITION_GRAPH',
            sequenceSteps: split(button.dataset.code),
            traceStep: null,
          });
          return;
        }
        case 'sequenceAdd': {
          const ui = store.current().interaction;
          return store.navigate({ sequenceSteps: [...ui.sequenceSteps, button.dataset.code] });
        }
        case 'temporalFixture': {
          const { default: fixture } = await import('./fixtures/temporal.json');
          return fileDownload('prep-temporal-001.json', fixture);
        }
        case 'diamondToggle':
          return editDiamondTransition(button);
        case 'chain':
          local.artifactOpen = null;
          return navigateToInstrument({
            ...(Number(button.dataset.index) === 0 && button.dataset.view === 'tgcv'
              ? representationChoice('tgcv')
              : {}),
            instrument: Number(button.dataset.index),
            ...(button.dataset.view ? { exploreView: button.dataset.view } : {}),
          });
        case 'traceStep':
          return store.navigate({ traceStep: button.dataset.code });
        case 'removeStep':
          return store.navigate({
            sequenceSteps: store
              .current()
              .interaction.sequenceSteps.filter(
                (_, index) => index !== Number(button.dataset.index),
              ),
          });
        case 'simulateSteps': {
          const ui = store.current().interaction;
          return await operation('FCAPI13', {
            source: ui.sequenceSource ?? 'STATE_TRANSITION_GRAPH',
            sequence: ui.sequenceSteps,
          });
        }
        case 'artifactOpen':
          return openArtifact(button.dataset.code, button);
        case 'reviewArtifact':
          return reviewArtifact(button);
        case 'closeArtifact':
          return closeArtifact();
        case 'openRecords': {
          const sidebar = panel.querySelector('details[data-region="context"]');
          const records = sidebar.querySelector('details[data-region="records"]');
          sidebar.open = true;
          const extra = sidebar.querySelector('[data-region=case-context-extra]');
          if (extra) extra.open = true;
          records.open = true;
          records.querySelector('summary').focus();
          return;
        }
        case 'openSession': {
          const sidebar = panel.querySelector('details[data-region="context"]');
          const recovery = sidebar.querySelector('details[data-region="recovery"]');
          sidebar.open = true;
          const extra = sidebar.querySelector('[data-region=case-context-extra]');
          if (extra) extra.open = true;
          recovery.open = true;
          recovery.querySelector('summary').focus();
          return;
        }
        case 'graphZoom': {
          const figure = button.closest('[data-zoom]');
          setGraphView(figure, button.dataset.view);
          if (button.dataset.view === 'fit')
            figure.querySelector('.pt4-graph-scroll').scrollTo(0, 0);
          return;
        }
        case 'casePicker':
          showEntrance = true;
          local.entryMode = null;
          local.imported = null;
          local.artifactOpen = null;
          artifactOrigin = null;
          message('');
          display();
          revealFocus(root.querySelector('.pt4-entrance button'));
          return;
        case 'ownEntry':
          return await openEntry('workspace');
        case 'evaluationOption': {
          const { state, interaction } = store.current();
          const first = state.alternatives.find(({ cycleId }) => cycleId === state.activeCycle);
          const left = interaction.evaluationLeft ?? first?.id;
          const id = button.dataset.code;
          return store.navigate({
            evaluationOption: id,
            ...(id === left ? {} : { evaluationRight: id }),
          });
        }
        case 'editArtifactSegment': {
          const state = store.state();
          const code = local.artifactOpen;
          const document = artifactDocument(state, code);
          if (!document) return;
          const prior = state.cycles.find(({ id }) => id === document.cycle).artifacts[code].text;
          const draft = session.draft(state.id, document);
          const text =
            typeof prior === 'object' && prior ? (prior[lang] ?? prior.es ?? prior.en) : prior;
          const sections = artifactSegments(draft?.text ?? text);
          const index = Number(button.dataset.index);
          if (!Number.isInteger(index) || index < 0 || index % 2 || index >= sections.length)
            return;
          local.artifactEdit = { sections, index, draft };
          display();
          revealFocus(panel.querySelector('form[data-command="artifact"] textarea'));
          return;
        }
        case 'cancelArtifactSegment': {
          const state = store.state();
          const document = artifactDocument(state, local.artifactOpen);
          const edit = local.artifactEdit;
          if (!document || !edit) return;
          session.saveDraft(state.id, document, edit.draft);
          local.artifactEdit = null;
          display();
          panel
            .querySelector(`[data-action="editArtifactSegment"][data-index="${edit.index}"]`)
            ?.focus();
          return;
        }
        case 'phase': {
          const phase = Number(button.dataset.index);
          if (store.state().templateId === 'Diamond') {
            local.artifactOpen = null;
            artifactOrigin = null;
            const current = store.current().interaction.caseActivity;
            const index = diamondActivities[current]?.phase === phase
              ? current
              : diamondActivities.findIndex((item) => item.phase === phase);
            if (index >= 0) {
              const activity = diamondActivities[index];
              navigateToInstrument({
                phase, caseActivity: index, instrument: activity.instrument,
                ...(activity.representation ? representationChoice(activity.representation) : {}),
                ...(activity.exploreView ? { exploreView: activity.exploreView } : {}),
              });
            } else {
              store.navigate({ phase });
            }
            const instructions = panel.querySelector('[data-region="value-instructions"]');
            if (instructions) {
              instructions.open = true;
              revealFocus(instructions.querySelector('summary'));
            }
            return;
          }
          if (store.state().templateId !== 'CLINIC-001') return store.navigate({ phase });
          local.artifactOpen = null;
          artifactOrigin = null;
          navigateToInstrument({ phase, instrument: clinicInstruments[phase] });
          if (button.closest('[data-region="work"]')) focusWorkspace();
          return;
        }
        case 'instrument':
          local.artifactOpen = null;
          return navigateToInstrument({ instrument: Number(button.dataset.index) });
        case 'inspect':
          return await operation('FCAPI08');
        case 'viewPaths':
          return store.navigate({ exploreView: 'paths' });
        case 'explore':
          if (store.current().interaction.exploreView !== 'paths')
            store.navigate({ exploreView: 'reach' });
          return await operation('FCAPI11');
        case 'applyMappings': {
          const result = await operation('FCAPI05');
          if (result.output && !result.output.conflicts?.length) {
            resetResults();
            await operation('FCAPI08');
          }
          return;
        }
        case 'applyDraft':
          return await updateModel(local.draft.model, true);
        case 'exportCase':
          return fileDownload('tgcv-expediente.json', await coordinator.exportCase());
        case 'confirmImport': {
          const preview = local.imported;
          if (!preview) return;
          local.imported = null;
          display();
          resetResults();
          const restored = await coordinator.confirmImport(preview);
          if (preview.type === 'case' && restored) {
            local.entryMode = null;
            display();
            panel.focus();
          }
          return;
        }
        case 'cancelImport':
          local.imported = null;
          display();
          panel.querySelector('form[data-command="import"] button')?.focus();
          return;
        default:
          break;
      }
    } catch (error) {
      failure(error);
    }
  });

  panelMode.addEventListener('change', (event) => {
    local.wide = event.matches;
    for (const node of panel.querySelectorAll(
      'details[data-region=instruments], details[data-region=context]',
    ))
      if (!node.parentElement.matches('[data-r6-layout]')) node.open = local.wide;
    display();
  });
  compactNavigation.addEventListener('change', (event) => {
    local.compactNavigation = event.matches;
    display();
  });
  store.subscribe(display);
  await store.load();
  restoreInteraction(store.state());
  recovering = false;
  return { openEntry, store };
}
