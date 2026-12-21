import { diamondActivities } from './case-activities.mjs';
import { createCoordinator } from './coordinator.mjs';
import { caseTemplate } from './fixtures/cases.mjs';
import { parseGraphText, parseNaturalLanguageSystem } from './graph-import.mjs';
import { indexedPersistence } from './persistence.mjs';
import { displaysResult, resultContext } from './result-context.mjs';
import { presenter } from './presentation.mjs';
import { createStore, newCase } from './store.mjs';
import { newId } from './value.mjs';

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
  'traceStep',
  'outcomeReference',
  'outcomeAlternative',
  'clinicHypothesis',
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
  const panelMode = globalThis.matchMedia('(min-width: 1280px)');
  const narrowMode = globalThis.matchMedia('(max-width: 767px)');
  const local = {
    results: {},
    imported: null,
    draft: null,
    graph: null,
    wide: panelMode.matches,
    narrow: narrowMode.matches,
  };
  const observations = new Map();
  let activeRequest = 0;
  let showEntrance = true;
  const store = createStore(indexedPersistence(globalThis.indexedDB));
  const coordinator = createCoordinator(store);
  const formDrafts = new Map();
  const openDetails = new Map();
  const graphViews = new Map();
  let activeCase = null;
  let recovering = true;
  const interactionKey = 'tgcv-integrated-interaction';
  let priorInteraction = null;
  try {
    priorInteraction = JSON.parse(globalThis.sessionStorage.getItem(interactionKey));
  } catch {
    /* Interaction preferences are optional. */
  }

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
      : 'baseline';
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

  function display(context = store.current()) {
    const focus = globalThis.document.activeElement;
    const hadFocus = panel.contains(focus);
    const focusForm = hadFocus ? focus.closest('form') : null;
    const key = focus?.name;
    const data = focus?.dataset;
    const region = focus?.closest('[data-region]')?.dataset.region;
    const caseId = context.state?.id ?? '';
    const recoveryFile =
      activeCase === caseId && !showEntrance && !local.imported
        ? panel.querySelector('form[data-command="import"] input[type="file"]')
        : null;
    const forms = [...panel.querySelectorAll('form')];
    const focusFormKey = focusForm ? formKeys(forms)[forms.indexOf(focusForm)] : null;
    const previousDetails = [...panel.querySelectorAll('details')];
    const focusDetailKey = focus?.matches('summary')
      ? detailKeys(previousDetails)[previousDetails.indexOf(focus.parentElement)]
      : null;

    if (activeCase === caseId) {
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
    }
    activeCase = caseId;
    if (!recovering && caseId) {
      try {
        globalThis.sessionStorage.setItem(
          interactionKey,
          JSON.stringify({ caseId, interaction: context.interaction }),
        );
      } catch {
        /* Session preferences may be unavailable. */
      }
    }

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
    panel.innerHTML = render(context, local);
    const nextRecovery = panel.querySelector('form[data-command="import"]');
    if (
      recoveryFile?.files.length &&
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
      if (!draft) return;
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
      if (openDetails.has(nextDetails[i])) entry.open = openDetails.get(nextDetails[i]);
    });
    if (hadFocus) {
      const restoredForm = next[nextKeys.indexOf(focusFormKey)];
      const target = restoredForm
        ? [...restoredForm.elements].find((item) =>
            key
              ? item.name === key && (focus.type !== 'checkbox' || item.value === focus.value)
              : item.type === 'submit',
          )
        : focusDetailKey
          ? details[nextDetails.indexOf(focusDetailKey)]?.querySelector(':scope > summary')
          : [...panel.querySelectorAll('select,button,[data-graph-item],[data-vsm-node]')].find(
              (item) =>
                item.closest('[data-region]')?.dataset.region === region &&
                ((key && item.name === key) ||
                  (data.action &&
                    item.dataset.action === data.action &&
                    item.dataset.index === data.index &&
                    item.dataset.view === data.view &&
                    item.dataset.code === data.code) ||
                  (data.graphItem && item.dataset.graphItem === data.graphItem) ||
                  (data.vsmNode && item.dataset.vsmNode === data.vsmNode)),
            );
      const fallback = panel.querySelector('[data-region="work"] h4');
      (target?.getClientRects().length ? target : fallback)?.focus({ preventScroll: true });
    }
  }

  function resetResults() {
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
  async function create(id, name) {
    resetResults();
    showEntrance = false;
    local.entryMode = null;
    local.imported = null;
    await store.addCase(newCase(caseTemplate(id, lang, name)));
    if (id === 'diamond') {
      store.navigate({ phase: 2, instrument: 2, caseActivity: 0 });
      await operation('FCAPI08');
    }
    if (id === 'clinic') store.navigate({ phase: 0, instrument: 0 });
    panel.focus();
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
    (target ?? panel).focus();
  }

  async function submit(action, data) {
    const state = store.state();
    const model = state?.model;
    const current = store.current().interaction;
    switch (action) {
      case 'createOwn':
        return create('own', data.name.trim());
      case 'resumeCase':
        if (state?.id !== data.activeCase) {
          resetResults();
          await store.activate(data.activeCase);
        }
        local.entryMode = null;
        display();
        panel.focus();
        return;
      case 'import':
        local.imported = await coordinator.inspectImport(await readFile(data.file));
        return display();
      case 'artifact':
        return store.command('editArtifact', {
          code: data.code,
          patch: { text: data.text, status: data.status },
        });
      case 'vsmElement': {
        const vsm = clone(state.vsm);
        const item = {
          id: data.id || newId(),
          label: data.label,
          type: data.type,
          nature: data.nature,
          mode: data.mode,
        };
        vsm.elements = vsm.elements.some((element) => element.id === item.id)
          ? vsm.elements.map((element) => (element.id === item.id ? item : element))
          : [...vsm.elements, item];
        return operation('VAPI03', vsm);
      }
      case 'vsmLink': {
        const vsm = clone(state.vsm);
        vsm.relations.push({ ...data, id: newId() });
        return operation('VAPI03', vsm);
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
        'Registra y revisa una formalización antes de calcular en CLINIC-001.',
        'Record and review a formalisation before computing in CLINIC-001.',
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

  panel.addEventListener('input', (event) => {
    const form = event.target.closest('form');
    if (form) form.dataset.dirty = 'true';
  });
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
    if (name === 'file' && event.target.form?.dataset.command === 'import') {
      event.target.form.querySelector('[data-recovery-file-name]').textContent =
        event.target.files[0]?.name ?? '';
      return;
    }
    if (name === 'id' && event.target.form?.dataset.command === 'vsmElement') {
      selectNode(value, false);
      return;
    }
    if (name === 'vsmSelection') return selectNode(value, false);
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
        store.navigate({
          [name]: name === 'view' ? Number(value) : value,
          ...(name === 'sequenceSource' ? { sequenceSteps: [] } : {}),
          ...(name === 'representation' ? representationChoice(value) : {}),
        });
      }
    } catch (error) {
      failure(error);
    }
  });

  function selectNode(id, focusInput) {
    for (const form of panel.querySelectorAll('form[data-command="vsmElement"]'))
      form.dataset.dirty = 'false';
    for (const key of formDrafts.keys()) if (key.startsWith('vsmElement:')) formDrafts.delete(key);
    store.navigate({ selected: id || null });
    const form = panel.querySelector('form[data-command="vsmElement"]');
    if (!form || !focusInput) return;
    form.closest('details').open = true;
    form.elements.namedItem('label')?.focus();
  }
  panel.addEventListener('keydown', (event) => {
    const node = event.target.closest('[data-vsm-node], [data-graph-item]');
    if (event.key === 'Escape' && event.target.closest('form[data-command="vsmElement"]')) {
      const selection = panel.querySelector('select[name="vsmSelection"]');
      if (selection?.getClientRects().length) {
        event.preventDefault();
        selection.focus();
      }
    }
    if (node && ['Enter', ' '].includes(event.key)) {
      event.preventDefault();
      if (node.dataset.vsmNode) selectNode(node.dataset.vsmNode, true);
      else store.navigate({ graphItem: node.dataset.graphItem });
    }
  });

  root.addEventListener('click', async (event) => {
    const node = event.target.closest('[data-vsm-node], [data-graph-item]');
    if (node?.dataset.vsmNode) {
      node.focus({ preventScroll: true });
      return selectNode(node.dataset.vsmNode, false);
    }
    if (node?.dataset.graphItem) return store.navigate({ graphItem: node.dataset.graphItem });
    const button = event.target.closest('button');
    if (!button) return;
    try {
      switch (button.dataset.action) {
        case 'activity': {
          local.artifactOpen = null;
          const index = Number(button.dataset.index);
          const activity = diamondActivities[index];
          store.navigate({
            caseActivity: index,
            phase: activity.phase,
            instrument: activity.instrument,
            ...(activity.representation ? representationChoice(activity.representation) : {}),
            ...(activity.exploreView ? { exploreView: activity.exploreView } : {}),
          });
          panel.querySelector('[data-diamond-guide] h5')?.focus();
          return;
        }
        case 'guideWork':
          store.navigate({ instrument: Number(button.dataset.index) });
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
        case 'clinicPlan': {
          store.navigate({ instrument: 4 });
          const form = panel.querySelector('form[data-command="VAPI11"]');
          form.closest('details').open = true;
          form.elements.namedItem('scope').focus();
          return;
        }
        case 'temporalFixture': {
          const { default: fixture } = await import('./fixtures/temporal.json');
          return fileDownload('prep-temporal-001.json', fixture);
        }
        case 'diamondToggle': {
          const state = store.state();
          const source = state.model.scenarios.find((scenario) => scenario.id === 'block_ac');
          const id = 'diamond-restored';
          if (!state.model.scenarios.some((scenario) => scenario.id === id)) {
            await operation('FCAPI06', {
              id,
              parentId: source.id,
              changes: {
                disabled_transitions: source.disabled_transitions.filter(
                  (transition) => transition !== 't_ac',
                ),
              },
            });
          }
          store.navigate({
            scenario: id,
            instrument: 1,
            compareView: 'parallel',
            referenceId: source.id,
            referenceCase: state.id,
          });
          return await operation('FCAPI10', { referenceId: source.id });
        }
        case 'chain':
          local.artifactOpen = null;
          return store.navigate({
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
          local.artifactOpen = button.dataset.code;
          display();
          panel.querySelector('[data-region="work"] h4')?.focus();
          return;
        case 'closeArtifact': {
          const code = local.artifactOpen;
          local.artifactOpen = null;
          display();
          const source = [...panel.querySelectorAll('button[data-action="artifactOpen"]')].find(
            (item) => item.dataset.code === code && item.getClientRects().length,
          );
          (source ?? panel.querySelector('[data-region="work"] h4'))?.focus();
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
          display();
          root.querySelector('.pt4-entrance button')?.focus();
          return;
        case 'phase':
          return store.navigate({ phase: Number(button.dataset.index) });
        case 'instrument':
          local.artifactOpen = null;
          return store.navigate({ instrument: Number(button.dataset.index) });
        case 'inspect':
          return await operation('FCAPI08');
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
          local.imported = null;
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
          return display();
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
      node.open = local.wide;
    display();
  });
  narrowMode.addEventListener('change', (event) => {
    local.narrow = event.matches;
    const orientation = panel.querySelector('details[data-region="value-instructions"]');
    if (orientation) orientation.open = !local.narrow;
    display();
  });
  store.subscribe(display);
  await store.load();
  recovering = false;
  if (priorInteraction && priorInteraction.caseId === store.state()?.id) {
    const { interaction } = priorInteraction;
    if (
      interaction &&
      ['free', 'guided'].includes(interaction.mode) &&
      ['essential', 'expanded', 'detail'].includes(interaction.depth)
    ) {
      try {
        store.navigate({
          ...interaction,
          scenario: store.state().model?.scenarios.some((item) => item.id === interaction.scenario)
            ? interaction.scenario
            : 'baseline',
        });
      } catch {
        /* Ignore unusable restored preferences. */
      }
    }
  }
  return { openEntry, store };
}
