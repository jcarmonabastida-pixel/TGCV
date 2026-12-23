import { diamondActivities } from './case-activities.mjs';
import { diamondComparison, diamondPathsToGoal } from './diamond-experiment.mjs';
import { clinicChecks, clinicPlan, clinicPrompts, diamondPrompts } from './journey-copy.mjs';
import { graphLayout } from './graph-layout.mjs';
import {
  artifactSegments,
  clinicIndicator,
  reachableOptions,
  routeThrough,
  routesToIntermediateState,
  syntheticOutcome,
} from './instrument-drafts.mjs';
import { clinicInstruments, orientation } from './value-orientation.mjs';
import { resultContext } from './result-context.mjs';
import { artifactIds, epistemic, phases, primaryArtifacts, views, vsmView } from './value.mjs';

// The repository identifier remains unchanged for persistence and evidence.
export const caseDisplayName = (state, lang) =>
  state.templateId === 'CLINIC-001' && state.name === 'CLINIC-001'
    ? (lang === 'es' ? 'Acceso a citas clínicas' : 'Access to clinical appointments')
    : state.name;

// Reader labels are presentation-only. Never use them as record identifiers.
const clinicalReferenceLabels = Object.freeze({
  'VALUE-CASE-CLINIC-001 · v1.1': ['Caso clínico ficticio · versión 1.1', 'Fictional clinical case · version 1.1'],
  'SIM-CLINIC-001-EXEC-v0.1': ['Secuencia contrafactual ilustrativa · v0.1', 'Illustrative counterfactual sequence · v0.1'],
  'SIM-CLINIC-001-DATA-v0.1': ['Datos de simulación clínica · v0.1', 'Clinical simulation data · v0.1'],
  'EV-DELAY': ['Evidencia sobre demoras', 'Evidence on delays'],
  'EV-PRIORITY': ['Evidencia sobre prioridad', 'Evidence on priority'],
  'EV-RETURN': ['Evidencia sobre devoluciones', 'Evidence on returns'],
  'EV-LOAD': ['Evidencia sobre carga de trabajo', 'Evidence on workload'],
  'CLINIC-001': ['Acceso a citas clínicas', 'Access to clinical appointments'],
});
export const clinicalReferenceName = (value, lang) =>
  typeof value === 'string' && Object.hasOwn(clinicalReferenceLabels, value)
    ? clinicalReferenceLabels[value][lang === 'es' ? 0 : 1]
    : value;
const clinicalReferencePattern = /(?<![\w-])(?:VALUE-CASE-CLINIC-001 · v1\.1|SIM-CLINIC-001-(?:EXEC|DATA)-v0\.1|EV-(?:DELAY|PRIORITY|RETURN|LOAD)|CLINIC-001)(?![\w-])/g;
export const clinicalReferenceText = (value, lang) =>
  typeof value === 'string' ? value.replace(clinicalReferencePattern, (id) => clinicalReferenceName(id, lang)) : value;

export const escape = (value) =>
  String(value ?? '').replace(
    /[&<>"']/g,
    (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char],
  );
const options = (values, selected) =>
  values
    .map((value) => {
      const [id, label] = Array.isArray(value) ? value : [value, value];
      return `<option value="${escape(id)}"${id === selected ? ' selected' : ''}>${escape(label)}</option>`;
    })
    .join('');
const field = (name, label, value = '', type = 'text', required = false) =>
  `<label>${escape(label)}<input name="${name}" type="${type}" value="${escape(value)}"${required ? ' required' : ''}></label>`;
const text = (name, label, value = '', required = false) =>
  `<label>${escape(label)}<textarea name="${name}" rows="3"${required ? ' required' : ''}>${escape(value)}</textarea></label>`;
const select = (name, label, values, selected) =>
  `<label>${escape(label)}<select name="${name}">${options(values, selected)}</select></label>`;
const button = (label, action, attrs = '') =>
  `<button type="button" data-action="${action}" ${attrs}>${escape(label)}</button>`;
const list = (entries) =>
  entries.length ? `<ul>${entries.map((item) => `<li>${escape(item)}</li>`).join('')}</ul>` : '';
const form = (action, body, label, enabled = true) =>
  `<form data-command="${action}">${body}<button type="submit"${enabled ? '' : ' disabled'}>${escape(label)}</button></form>`;
const table = (heads, rows) =>
  rows.length
    ? `<div class="table-wrap pt4-record-table"><table role="table"><thead role="rowgroup"><tr role="row">${heads.map((head) => `<th scope="col" role="columnheader">${escape(head)}</th>`).join('')}</tr></thead><tbody role="rowgroup">${rows.map((row) => `<tr role="row">${row.map((cell, index) => `<td role="cell" data-column="${escape(heads[index])}">${escape(cell)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`
    : '';
const detail = (title, body, open = false) =>
  `<details${open ? ' open' : ''}><summary>${escape(title)}</summary>${body}</details>`;
const dump = (value) => `<pre tabindex="0">${escape(JSON.stringify(value, null, 2))}</pre>`;
const phaseQuestions = [
  ['¿Qué queremos conseguir y para quién?', 'What are we trying to achieve, and for whom?'],
  ['¿Qué oportunidad merece atención?', 'Which opportunity needs attention?'],
  ['¿Cómo funciona el sistema?', 'How does the system work?'],
  ['¿Qué posibilidades podemos abrir?', 'Which possibilities can we open up?'],
  ['¿Qué alternativa o prueba está justificada?', 'Which option or test is justified?'],
  [
    '¿Cómo llevar una decisión autorizada a la práctica?',
    'How can an authorised decision be put into practice?',
  ],
  ['¿Qué hemos aprendido y qué debe cambiar?', 'What have we learned, and what should change?'],
];
const phaseTitles = [
  ['Alinear valor', 'Align value'],
  ['Percibir y descubrir', 'Sense and discover'],
  ['Comprender e integrar', 'Understand and connect'],
  ['Diseñar alternativas', 'Design alternatives'],
  ['Decidir con evidencia', 'Decide with evidence'],
  ['Ejecutar y adoptar', 'Act and adopt'],
  ['Aprender y renovar', 'Learn and renew'],
];
const gateTitles = [
  ['Encargo aceptado', 'Mandate agreed'],
  ['Oportunidad entendible', 'Opportunity understood'],
  ['Sistema suficientemente comprendido', 'System sufficiently understood'],
  ['Alternativas contrastables', 'Testable alternatives'],
  ['Decisión justificada', 'Justified decision'],
  ['Ejecución registrada', 'Execution recorded'],
  ['Aprendizaje convertido en acción', 'Learning translated into action'],
];
const artifactTitles = [
  ['Intención de valor', 'Value intent'],
  ['Oportunidad de valor', 'Value opportunity'],
  ['Modelo del sistema de valor', 'Value system model'],
  ['Hipótesis y alternativas', 'Hypotheses and alternatives'],
  ['Registro de evidencia', 'Evidence record'],
  ['Decisión de valor', 'Value decision'],
  ['Plan y registro de realización', 'Delivery plan and record'],
  ['Registro de aprendizaje', 'Learning record'],
];
const instruments = [
  ['Modelizar', 'Model'],
  ['Experimentar', 'Experiment'],
  ['Explorar', 'Explore'],
  ['Evaluar', 'Evaluate'],
  ['Realizar', 'Realize'],
  ['Valorar', 'Assess value'],
];
const instrumentPurposes = [
  [
    'Edita el modelo contextual y los grafos. Registra una formalización antes de usarla.',
    'Edit the contextual model and graphs. Record a formalisation before using it.',
  ],
  [
    'Crea una variante y compara qué cambia respecto a la referencia.',
    'Create a variant and compare what changes from the reference.',
  ],
  [
    'Inspecciona posibilidades operativas, estados alcanzables y trayectorias acotadas.',
    'Inspect operational possibilities, reachable states and bounded trajectories.',
  ],
  [
    'Compara criterios y evidencia, y registra la justificación de una decisión.',
    'Compare criteria and evidence, and record the rationale for a decision.',
  ],
  [
    'Simula una secuencia y examina el primer bloqueo. Registra por separado una realización efectiva autorizada.',
    'Simulate a sequence and inspect its first blockage. Record authorised real-world delivery separately.',
  ],
  [
    'Registra resultados observados o sintéticos y su valoración por observador, criterio y contexto.',
    'Record observed or synthetic outcomes and assess them by observer, criterion and context.',
  ],
];
const graphTypes = [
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
];
const graphLabels = [
  ['Actor', 'Actor'],
  ['Necesidad', 'Need'],
  ['Recurso', 'Resource'],
  ['Propósito', 'Purpose'],
  ['Fricción', 'Friction'],
  ['Restricción', 'Restriction'],
  ['Flujo', 'Flow'],
  ['Conocimiento', 'Knowledge'],
  ['Capacidad', 'Capability'],
  ['Hipótesis', 'Hypothesis'],
  ['Resultado', 'Outcome'],
];

function renderGraph(elements, links, layout, title, legend, kind, selected, graph) {
  if (!elements.length) return '';
  const { nodes, edges, width, height } = graphLayout(elements, links, layout, graph);
  const marker = 'pt4-arrow-' + title.replace(/[^a-zA-Z0-9]/g, '');
  const lines = (rows, x, middle, spacing) =>
    rows
      .map(
        (line, index) =>
          `<tspan x="${x}" y="${middle + (index - (rows.length - 1) / 2) * spacing}">${escape(line)}</tspan>`,
      )
      .join('');
  return `<figure class="pt4-graph" data-graph-key="${escape(title)}" data-zoom="fit">
    <div class="pt4-graph-tools">
    ${graph.description ? `<p class="pt4-v00-caption" data-graph-scenario>${escape(graph.description)}</p>` : ''}
    <div class="pt4-graph-controls" role="group" aria-label="${escape(graph.caption)}">
      ${button(graph.fit, 'graphZoom', 'data-view="fit" aria-pressed="true"')}
      ${button(graph.zoom, 'graphZoom', 'data-view="zoom" aria-pressed="false"')}
    </div></div>
    <div class="pt4-graph-scroll" tabindex="0" role="region" aria-label="${escape(title)}">
    <div class="pt4-graph-canvas" style="--pt4-natural:${Math.ceil(width)}px">
    <svg role="${kind || graph.editEdge || graph.editTransition ? 'group' : 'img'}" aria-label="${escape(title)}" viewBox="0 0 ${width} ${height}">
    <defs><marker id="${marker}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z"/></marker></defs>
    ${edges
      .map((link) => {
        const { x, y } = link.labelBox;
        const status = link.status ?? '';
        const shift = Math.hypot(x - link.labelPoint.x, y - link.labelPoint.y);
        const note = [
          link.type,
          link.from + (link.bidirectional ? ' ↔ ' : ' → ') + link.to,
          link.diagnostic,
        ]
          .filter(Boolean)
          .join(' · ');
        const edit =
          graph.editEdge && graph.editEdge.id === link.id
            ? graph.editEdge
            : graph.editTransition?.(link);
        const inspect = link.id && graph.inspectEdge;
        const control = edit
          ? ` role="button" tabindex="0" data-action="${edit.action ?? 'diamondToggle'}" data-editor-key="${escape(edit.key ?? 'diamond-edge')}" data-code="${escape(link.id)}" aria-haspopup="dialog" aria-label="${escape(edit.label)}"`
          : inspect
            ? ` role="button" tabindex="0" ${inspect}="${escape(link.id)}" aria-label="${escape(note)}" aria-pressed="${graph.selectedEdge === link.id}"`
            : '';
        return `<g${control} data-edge-state="${status}" data-link-id="${escape(link.id ?? '')}"><title>${escape(note)}</title>
        <path d="${link.path}" marker-end="url(#${marker})" ${link.bidirectional ? `marker-start="url(#${marker})"` : ''}/>
        ${control ? `<path class="pt4-edge-hit" d="${link.path}" aria-hidden="true"/>` : ''}
        ${shift > 39 ? `<path class="pt4-edge-leader" d="M${link.labelPoint.x},${link.labelPoint.y} L${x},${y}"/>` : ''}
        <text class="pt4-edge-label" text-anchor="middle">${lines(link.lines, x, y, 15)}</text></g>`;
      })
      .join('')}
    ${[...nodes.values()]
      .map((node) => {
        const { x, y, width: w, height: h, radius, label } = node;
        const attr = kind === 'vsm' ? 'data-vsm-node' : 'data-graph-item';
        const control = kind
          ? ` ${attr}="${escape(node.id)}" data-graph-kind="${kind}" role="button" tabindex="0" aria-label="${escape(label)}"${node.typeLabel ? ` aria-description="${escape(node.typeLabel)}"` : ''} aria-pressed="${selected === node.id}"`
          : '';
        const secondary = !radius && (node.typeLabel || node.id !== label);
        const annotation = node.typeLabel ?? node.id;
        const description = node.typeLabel ? label + ' · ' + node.typeLabel : label;
        const shape = radius
          ? `<circle cx="${x}" cy="${y}" r="${radius}"/>`
          : `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="9"/>`;
        return `<g${control} data-node-id="${escape(node.id)}" data-node-kind="${escape(node.type)}" data-selected="${selected === node.id}" data-reached="${node.reached === true}" data-unreachable="${node.reached === false}" data-initial="${node.initial === true}" data-delta="${escape(node.delta ?? '')}" data-isolated="${node.isolated === true}"><title>${escape(description)}</title>${shape}
        <text class="pt4-node-label" text-anchor="middle">${lines(node.lines, x, y + (secondary ? -3 : 5), 18)}</text>
        ${secondary ? `<text class="pt4-node-id" x="${x}" y="${y + h / 2 - 9}" text-anchor="middle">${escape(annotation)}</text>` : ''}
        ${node.delta ? `<text class="pt4-node-status" x="${x + w / 2 - 16}" y="${y - h / 2 + 19}" text-anchor="middle">${node.delta === 'added' ? '+' : '−'}</text>` : ''}
      </g>`;
      })
      .join('')}</svg>
    </div></div>${legend ? `<figcaption>${escape(legend)}</figcaption>` : ''}</figure>`;
}

export function presenter(lang) {
  const languageIndex = lang === 'es' ? 0 : 1;
  const instrumentEditor = (label, command, key, attrs = '') =>
    button(
      label,
      'editInstrument',
      `class="pt4-secondary-action" aria-haspopup="dialog" data-command="${command}" data-editor-key="${key}" ${attrs}`,
    );
  const t = (es, en) => (lang === 'es' ? es : en);
  const svgGraph = (
    elements,
    links,
    layout,
    title,
    legend,
    kind = '',
    selected = null,
    graph = {},
  ) =>
    renderGraph(elements, links, layout, title, legend, kind, selected, {
      ...graph,
      caption: t('Escala del grafo', 'Graph scale'),
      fit: t('Ajustar', 'Fit'),
      zoom: t('Ampliar', 'Zoom in'),
    });
  const vocabulary = {
    canonical: ['Canónica', 'Canonical'],
    projection: ['Proyección', 'Projection'],
    extension: ['Extensión', 'Extension'],
    flow: ['Flujo', 'Flow'],
    information: ['Información', 'Information'],
    coordination: ['Coordinación', 'Coordination'],
    referral: ['Derivación', 'Referral'],
    communication: ['Comunicación', 'Communication'],
    resources: ['Recursos', 'Resources'],
    resource: ['Recurso', 'Resource'],
    capacity: ['Capacidad', 'Capacity'],
    capability: ['Capacidad', 'Capability'],
    knowledge: ['Conocimiento', 'Knowledge'],
    friction: ['Fricción', 'Friction'],
    restriction: ['Restricción', 'Restriction'],
    proposal: ['Propuesta', 'Proposal'],
    actor: ['Actor', 'Actor'],

    calculation: ['Cálculo sintético', 'Synthetic calculation'],
    fiction: ['Ficción', 'Fiction'],
    reported: ['Información aportada', 'Reported information'],
    observation: ['Observación', 'Observation'],
    observed: ['Observado', 'Observed'],
    synthetic: ['Sintético', 'Synthetic'],
    inference: ['Inferencia', 'Inference'],
    assumption: ['Supuesto', 'Assumption'],
    hypothesis: ['Hipótesis', 'Hypothesis'],
    decision: ['Decisión', 'Decision'],
    DRAFT: ['Borrador', 'Draft'],
    REVIEWED: ['Revisado', 'Reviewed'],
    NOT_REVIEWED: ['Pendiente de revisión', 'Awaiting review'],
    NOT_ASSESSED: ['Sin valorar', 'Not assessed'],
    NOT_RUN: ['Sin ejecutar', 'Not run'],
    AVAILABLE: ['Disponible', 'Available'],
    HISTORICAL: ['Histórica', 'Historical'],
    EXPORTED: ['Exportado', 'Exported'],
    REPLAY_VERIFIED: ['Replay verificado', 'Replay verified'],
    INSPECT_ONLY: ['Solo inspección', 'Inspection only'],
    ACCESSIBLE: ['Accesible', 'Accessible'],
    BLOCKED: ['Bloqueado', 'Blocked'],
    COMPLETED: ['Completado', 'Completed'],
    TRUNCATED: ['Truncado', 'Truncated'],
    PROPOSED: ['Propuesto', 'Proposed'],
    ACCEPTED: ['Aceptada', 'Accepted'],
    NEEDS_REVIEW: ['Requiere revisión', 'Needs review'],
    current: ['Actual', 'Current'],
    desired: ['Deseada', 'Desired'],
    both: ['Ambas configuraciones', 'Both configurations'],
    declared: ['Declarada', 'Declared'],
    illustrative: ['Ilustrativa', 'Illustrative'],
    effective: ['Efectiva', 'Effective'],
    design: ['Diseñar', 'Design'],
    prepare: ['Preparar', 'Prepare'],
    execute: ['Ejecutar', 'Execute'],
    revoke: ['Revocación', 'Revocation'],
    advance: ['Avanzar con fundamento', 'Advance with rationale'],
    revise: ['Revisar', 'Review'],
    insufficient: ['Evidencia insuficiente', 'Insufficient evidence'],
    defer: ['Aplazar', 'Defer'],
    stop: ['No continuar', 'Stop'],
    reported_deployment: ['Realización registrada', 'Recorded delivery'],
    'not-required': ['No requerida', 'Not required'],
    NOT_REQUIRED: ['No requerida', 'Not required'],
    provisional: ['Provisional', 'Provisional'],
    'derived-and-accepted': ['Derivada y aceptada', 'Derived and accepted'],
    supports: ['Respalda', 'Supports'],
    contradicts: ['Contradice', 'Contradicts'],
    uncertain: ['Incierta', 'Uncertain'],
    CONFIRMED: ['Confirmado', 'Confirmed'],
    REJECTED: ['Rechazado', 'Rejected'],
    MAPPED: ['Correspondencia válida', 'Valid mapping'],
    MISSING_OR_AMBIGUOUS: ['Correspondencia ausente o ambigua', 'Missing or ambiguous mapping'],
    ELIGIBLE: ['Admisible', 'Eligible'],
    INELIGIBLE: ['No admisible', 'Ineligible'],
    ASSESSED: ['Valorado', 'Assessed'],
    ABSTAINED: ['Abstención', 'Abstained'],
    INCOMPARABLE: ['Incomparable', 'Incomparable'],
    STALE: ['Revisión requerida', 'Review required'],
    ABSENT: ['Sin evaluación', 'No evaluation'],
    UNKNOWN: ['Desconocida', 'Unknown'],
    FALSE: ['Falsa', 'False'],
    TRUE: ['Verdadera', 'True'],
    transition_source_mismatch: [
      'El origen no coincide con el estado actual',
      'Source differs from current state',
    ],
    transition_disabled_by_scenario: [
      'Deshabilitada en este escenario',
      'Disabled in this scenario',
    ],
    temporal_prerequisite_not_satisfied: [
      'Falta un prerrequisito anterior',
      'Earlier prerequisite missing',
    ],
    condition_not_evaluated: ['La condición requiere evaluación', 'Condition requires evaluation'],
    condition_not_true: ['La condición no es verdadera', 'Condition is not true'],
    unknown_transition: ['Transición desconocida', 'Unknown transition'],
    unreachable_in_transformation_graph: [
      'Sin ruta en el grafo TGCV',
      'No route in the TGCV graph',
    ],
  };
  const clinicalName = t('Acceso a citas clínicas', 'Access to clinical appointments');
  const caseName = (state) => caseDisplayName(state, lang);
  const sourceName = (source) => clinicalReferenceName(source, lang);
  const readerText = (value) => clinicalReferenceText(value, lang);
  const technicalReferences = (value) => {
    const ids = [...new Set(String(value ?? '').match(clinicalReferencePattern) ?? [])];
    return ids.length ? detail(t('Referencias técnicas', 'Technical references'), list(ids)) : '';
  };
  const displayCode = (code) => vocabulary[code]?.[languageIndex] ?? sourceName(code);
  const scenarioName = (id, state) => {
    if (id === 'baseline') return t('Escenario inicial', 'Initial scenario');
    if (state.templateId !== 'Diamond') return id;
    if (id === 'block_ac') return t('Paso A → C deshabilitado', 'A → C disabled');
    const variant = /^diamond-(restored|restricted)(?:-(\d+))?$/.exec(id);
    if (!variant) return id;
    const label =
      variant[1] === 'restored'
        ? t('Paso A → C restaurado', 'A → C restored')
        : t('Variante con A → C deshabilitado', 'Variant with A → C disabled');
    return variant[2] ? label + ' · ' + variant[2] : label;
  };
  const graphTransitionName = (transition, state) =>
    state.templateId === 'Diamond' ? transition.source + ' → ' + transition.target : transition.id;
  const graphValueName = (id, state) => {
    if (state.templateId !== 'Diamond') return id;
    const transition = state.model?.transitions.find(
      (item) => item.id === id || 'tau_' + item.id === id,
    );
    return transition ? graphTransitionName(transition, state) : id;
  };
  const modelingRepresentation = (state, i) =>
    i.representations?.[state.id] ??
    (state.templateId === 'Diamond' && state.model && !state.vsm.elements.length ? 'state' : 'vsm');
  const technical = (content) => `<div data-technical>${content}</div>`;
  const l = (value) =>
    typeof value === 'object' && value !== null
      ? (value[lang] ?? value.es ?? value.en ?? '')
      : value;
  const refOptions = (items, label = 'title') =>
    items.map((item) => [item.id, l(item[label]) ?? item.id]);
  const localized = (pairs) => pairs.map((pair) => pair[languageIndex]);
  const save = t('Guardar', 'Save');
  const modelRequired = t(
    'Se requiere un modelo válido. La formalización del caso clínico sigue pendiente.',
    'A valid model is required. The clinical case remains unformalised.',
  );
  const resultOr = (result, label) =>
    result ? `<div data-technical>${detail(label, dump(result))}</div>` : '';
  const recordList = (collection, fields) =>
    table(
      fields.map(([, label]) => label),
      collection.map((record) =>
        fields.map(([key]) => {
          const value = l(record[key]) ?? '';
          return ['id', 'context'].includes(key)
            ? sourceName(value)
            : ['nature', 'direction', 'status', 'permission', 'conclusion', 'source'].includes(key)
              ? displayCode(value)
              : value;
        }),
      ),
    );
  const currentCycle = (state) => state.cycles.find((item) => item.id === state.activeCycle);
  const titleOfArtifact = (code) => artifactTitles[artifactIds.indexOf(code)][languageIndex];
  const noCase = t(
    'Selecciona o recupera un caso para comenzar.',
    'Choose or recover a case to begin.',
  );

  const learningFields = [
    ['finding', t('Aprendizaje', 'Learning')],
    ['uncertainty', t('Preguntas abiertas', 'Open questions')],
    ['nextAction', t('Siguiente actuación', 'Next action')],
  ];
  const learningForm = () =>
    form(
      'VAPI15',
      learningFields.map(([key, title]) => text(key, title, '', true)).join(''),
      t('Formalizar aprendizaje', 'Formalise learning'),
    );

  function learningSections(state, cycle, prefix, detailed) {
    const recorded = state.learning.findLast(
      (item) => item.cycleId === cycle.id && state.validity[item.id] !== 'STALE',
    );
    const draft = cycle.artifacts.A8.learningDraft ?? {};
    return (
      learningFields
        .map(([key, title]) => {
          const pending = Object.hasOwn(draft, key);
          const body = draft[key] ?? recorded?.[key];
          return `<section class="pt4-v00-segment" data-learning-section="${key}">
        <${detailed ? 'h5' : 'h6'}>${title}</${detailed ? 'h5' : 'h6'}>
        ${pending ? `<span class="pt4-v00-tag">${t('Borrador', 'Draft')}</span>` : ''}
        <p>${escape(body) || t('Pendiente de registrar.', 'Awaiting a record.')}</p>
        ${instrumentEditor(
          t('Editar ', 'Edit ') + title.toLocaleLowerCase(lang),
          'learningSection',
          prefix + key,
          `data-field="${key}"`,
        )}
      </section>`;
        })
        .join('') +
      instrumentEditor(
        t('Formalizar aprendizaje', 'Formalise learning'),
        'VAPI15',
        prefix + 'formal',
      )
    );
  }

  function evidenceCard(record) {
    return `<article class="pt4-evidence-card" id="pt4-evidence-${escape(record.id)}">
      <header><span class="pt4-v00-tag">${escape(displayCode(record.direction))}</span>
        <span>${escape(displayCode(record.nature))} · ${escape(sourceName(record.id))}</span></header>
      <h5>${escape(l(record.statement))}</h5>
      <p>${escape(l(record.limitations))}</p>
      ${detail(
        t('Fuente, contexto y método', 'Source, context and method'),
        `<dl class="pt4-outcome-facts">
        ${[
          ['id', t('Identificador', 'Identifier')],
          ['source', t('Fuente', 'Source')],
          ['context', t('Contexto', 'Context')],
          ['method', t('Método', 'Method')],
        ]
          .map(([key, title]) => `<div><dt>${title}</dt><dd>${escape(l(record[key]))}</dd></div>`)
          .join('')}
      </dl>`,
      )}
    </article>`;
  }

  function documentRecords(state, cycle, code, artifact) {
    const records =
      {
        A3: state.formalizations.map((item) => [item, item.selection]),
        A4: [
          ...state.alternatives.map((item) => [item, item.title]),
          ...state.hypotheses.map((item) => [item, item.statement]),
        ],
        A6: [
          ...state.decisions.map((item) => [
            item,
            displayCode(item.conclusion) + ' · ' + item.scope,
          ]),
          ...state.authorizations.map((item) => [
            item,
            displayCode(item.permission) + ' · ' + item.scope,
          ]),
        ],
        A7: [
          ...state.plans.map((item) => [item, item.scope]),
          ...state.realizations.map((item) => [item, item.description]),
          ...state.outcomes.map((item) => [item, item.value + ' · ' + item.unit]),
        ],
        A8: state.assessments.map((item) => [item, item.criterion + ' · ' + item.observer]),
      }[code] ?? [];
    return records.filter(
      ([item]) => item.cycleId === cycle.id && artifact.references.includes(item.id),
    );
  }

  function artifactEditor(state, cycle, code, draft, edit, recordsHistory) {
    const artifact = cycle.artifacts[code];
    const records =
      code === 'A5' ? state.evidence.filter(({ cycleId }) => cycleId === cycle.id) : [];
    const staleDraft = draft && draft.revision !== artifact.revision;
    const source = sourceName(state.source?.description ?? caseName(state));
    const paragraphs = artifactSegments(draft?.text ?? l(artifact.text));
    const history = new Map();
    for (const record of recordsHistory) {
      if (record.caseId !== state.id) continue;
      const previous = record.snapshot.cycles.find(({ id }) => id === cycle.id)?.artifacts[code];
      if (previous && previous.revision < artifact.revision)
        history.set(previous.revision, previous);
    }
    const segments = paragraphs
      .map((body, index) => {
        if (index % 2) return '';
        const label = index ? t('Sección ', 'Section ') + (index / 2 + 1) : titleOfArtifact(code);
        const target = `data-index="${index}"`;
        return `<section class="pt4-v00-segment">
        <h5>${escape(label)}</h5>
        ${
          edit?.index === index
            ? form(
                'artifact',
                `<input type="hidden" name="code" value="${escape(code)}">` +
                  text('text', t('Contenido de la sección', 'Section content'), body) +
                  '<input type="hidden" name="status" value="DRAFT">' +
                  button(t('Cancelar edición', 'Cancel editing'), 'cancelArtifactSegment', target),
                t('Guardar sección', 'Save section'),
              )
            : `<p class="pt4-v00-document-text">${escape(readerText(body)) || t('Sin contenido registrado.', 'No content recorded.')}</p>
            ${technicalReferences(body)}
            ${button(
              t('Editar sección', 'Edit section'),
              'editArtifactSegment',
              target + ` aria-label="${escape(t('Editar ', 'Edit ') + label)}"`,
            )}`
        }
      </section>`;
      })
      .join('');
    const references = documentRecords(state, cycle, code, artifact);
    return `
      <p class="pt4-artifact-state">${escape(displayCode(artifact.status))} · ${t('Revisión documental', 'Document revision')} ${escape(artifact.revision)} · ${escape(displayCode(artifact.nature))}</p>
      <p class="pt4-v00-caption">${t('Procedencia', 'Provenance')} · ${escape(source)}</p>
      ${state.source?.description !== source ? technicalReferences(state.source?.description) : ''}
      <p data-unsaved-document role="status"${draft ? '' : ' hidden'}>${
        staleDraft
          ? t(
              'Borrador de una revisión anterior. Contrástalo con la revisión guardada antes de registrar.',
              'Draft from an earlier revision. Compare it with the saved revision before recording.',
            )
          : t(
              'Borrador local pendiente de guardar en el expediente.',
              'Local draft awaiting a save to the case record.',
            )
      }</p>
      ${staleDraft ? detail(t('Consultar revisión guardada', 'Inspect saved revision'), `<p>${escape(l(artifact.text))}</p>`) : ''}
      <article class="pt4-v00-panel" aria-label="${escape(titleOfArtifact(code))}">
        ${segments}
        ${
          code === 'A8'
            ? learningSections(state, cycle, 'artifact-learning-', true) +
              `<div hidden>${learningForm()}</div>`
            : ''
        }
      </article>
      ${records.map(evidenceCard).join('')}
      ${
        references.length
          ? detail(
              t('Registros vinculados', 'Linked records'),
              `<ul>${references
                .map(
                  ([item, title]) =>
                    `<li><strong>${escape(l(title))}</strong> · ${escape(displayCode(state.validity[item.id] ?? item.status ?? item.nature))}</li>`,
                )
                .join('')}</ul>`,
            )
          : ''
      }
      ${
        edit || draft || !l(artifact.text)?.trim()
          ? ''
          : button(
              t('Revisar estado documental', 'Review document status'),
              'reviewArtifact',
              `data-code="${code}" data-editor-key="review-${code}" aria-haspopup="dialog"`,
            )
      }
      ${artifact.references.length ? detail(t('Referencias', 'References'), list(artifact.references)) : ''}
      ${
        history.size
          ? detail(
              t('Historial documental', 'Document history'),
              [...history.values()]
                .reverse()
                .map((entry) =>
                  detail(
                    `${t('Revisión', 'Revision')} ${entry.revision} · ${displayCode(entry.status)}`,
                    `<p class="pt4-v00-document-text">${escape(l(entry.text))}</p>` +
                      (code === 'A8' && entry.learningDraft
                        ? `<dl class="pt4-outcome-facts">${learningFields
                            .filter(([key]) => Object.hasOwn(entry.learningDraft, key))
                            .map(
                              ([key, title]) =>
                                `<div><dt>${title}</dt><dd>${escape(entry.learningDraft[key])}</dd></div>`,
                            )
                            .join('')}</dl>`
                        : ''),
                  ),
                )
                .join(''),
            )
          : ''
      }

    `;
  }

  function modeling(state, i, result, local) {
    const model = state.model;
    const actual = vsmView(state.vsm, i.view, i.filter, 'current');
    const desired = vsmView(state.vsm, i.view, i.filter, 'desired');
    const vsm = i.layer === 'desired' ? desired : actual;
    const named = (items) => items.map((item) => ({ ...item, label: l(item.label) }));
    const typed = (items) => items.map((link) => ({ ...link, type: displayCode(link.type) }));
    const semanticGroups = [
      null,
      [['actor'], ['resource'], ['friction', 'restriction']],
      [['actor'], ['knowledge', 'hypothesis'], ['restriction']],
      [['actor', 'resource'], ['capability'], ['friction', 'restriction']],
      [['actor'], ['flow', 'resource'], ['friction', 'restriction']],
    ][i.view];
    const layout = {
      universe: named([
        ...new Map(
          [...actual.elements, ...desired.elements].map((node) => [node.id, node]),
        ).values(),
      ]),
      universeLinks: [
        ...new Map(
          [...actual.relations, ...desired.relations].map((link) => [link.id, link]),
        ).values(),
      ],
      typeOrder: semanticGroups,
    };
    const differences = (left, right) =>
      left.filter((item) => !right.some((candidate) => candidate.id === item.id));
    const included = differences(desired.elements, actual.elements);
    const removed = differences(actual.elements, desired.elements);
    const includedRelations = differences(desired.relations, actual.relations);
    const removedRelations = differences(actual.relations, desired.relations);
    const selectable = i.layer === 'compare' ? layout.universe : vsm.elements;
    const selected = state.vsm.elements.find(
      (item) => item.id === i.selected && selectable.some((node) => node.id === item.id),
    );
    const selectedRelation = layout.universeLinks.find(
      (link) =>
        link.id === i.vsmRelation &&
        (i.layer === 'compare' || vsm.relations.some(({ id }) => id === link.id)),
    );
    const nameOf = (id) => l(state.vsm.elements.find((node) => node.id === id)?.label) ?? id;
    const inspectedRelations = layout.universeLinks.filter(
      (link) =>
        (i.layer === 'compare' || vsm.relations.some(({ id }) => id === link.id)) &&
        (link.from === selected?.id || link.to === selected?.id),
    );
    const graph = result?.graph ?? local.graph;
    const viewLabels = t(
      [
        'Mapa del sistema',
        'Mapa de red',
        'Mapa de inteligencia colectiva',
        'Mapa de capacidades',
        'Mapa de flujos',
      ],
      views,
    );
    const viewGuidance = t(
      [
        'Elementos del sistema y sus relaciones en contexto.',
        'Actores y recursos conectados, con fricciones y restricciones.',
        'Actores, conocimiento e hipótesis para comprender cómo se comparte información.',
        'Actores y recursos relacionados con capacidades, fricciones y restricciones.',
        'Actores, recursos y flujos que atraviesan el sistema.',
      ],
      [
        'System elements and their relationships in context.',
        'Connected actors and resources, including frictions and constraints.',
        'Actors, knowledge and hypotheses for understanding how information is shared.',
        'Actors and resources associated with capabilities, frictions and constraints.',
        'Actors, resources and flows through the system.',
      ],
    );
    const vsmLegend = t(
      'Cada nodo indica su tipo. Las flechas muestran la relación o su referencia en la tabla. Borde de puntos: sin relación visible en esta vista.',
      'Each node identifies its type. Arrows show the relationship or its reference in the table. Dotted border: no relationship visible in this view.',
    );
    const drawVsm = (projection, title, comparison) => {
      const connected = new Set(projection.relations.flatMap(({ from, to }) => [from, to]));
      const proposed = comparison === 'desired';
      const deltaNodes = proposed ? included : removed;
      const deltaLinks = proposed ? includedRelations : removedRelations;
      const status = proposed ? 'added' : 'removed';
      return svgGraph(
        named(projection.elements).map((node) => ({
          ...node,
          typeLabel:
            graphLabels[graphTypes.indexOf(node.type)]?.[languageIndex] ?? displayCode(node.type),
          isolated: !connected.has(node.id),
          delta: comparison && deltaNodes.some((item) => item.id === node.id) ? status : '',
        })),
        typed(projection.relations).map((link) => {
          const changed = comparison && deltaLinks.some((item) => item.id === link.id);
          const prefix = changed ? (proposed ? '+ ' : '− ') : '';
          return {
            ...link,
            status: changed ? status : '',
            label: prefix + link.type,
            compactLabel: prefix + link.id,
          };
        }),
        state.layout,
        title,
        comparison ? '' : vsmLegend,
        'vsm',
        i.selected,
        { ...layout, inspectEdge: 'data-vsm-relation', selectedEdge: i.vsmRelation },
      );
    };
    const vsmElements = named(vsm.elements);
    const detailSystem = model
      ? stateGraph(state, t('Grafo del sistema', 'System graph'), i.scenario, {
          concise: true,
          interactive: true,
          selected: i.graphItem,
          inspectEdge: 'data-system-transition',
          selectedEdge: i.transition,
          preserveLayout: true,
        }) +
        graphKey() +
        detail(
          t('Tabla de transiciones', 'Transition table'),
          table(
            [
              t('Transición', 'Transition'),
              t('Origen', 'Source'),
              t('Destino', 'Target'),
              t('Condición', 'Condition'),
            ],
            model.transitions.map((tr) => [tr.id, tr.source, tr.target, tr.condition ?? '']),
          ),
        )
      : '';
    const representation = modelingRepresentation(state, i);
    const selectedState = model?.states.find((id) => id === i.graphItem);
    const transition = model?.transitions.find((item) => item.id === i.transition);
    const inspector =
      (representation === 'vsm'
        ? `${
            selectedRelation
              ? `<section class="pt4-graph-inspector" data-vsm-relation-inspector>
      <h5>${escape(nameOf(selectedRelation.from))} ${selectedRelation.bidirectional ? '↔' : '→'} ${escape(nameOf(selectedRelation.to))}</h5>
      <p>${escape(displayCode(selectedRelation.type))} ${selectedRelation.derivation ? '· ' + escape(displayCode(selectedRelation.derivation)) : ''}</p>
      ${instrumentEditor(t('Editar relación', 'Edit relationship'), 'vsmLink', 'edit-relation', `data-code="${escape(selectedRelation.id)}"`)}
      ${detail(t('Identificador', 'Identifier'), `<p>${escape(selectedRelation.id)}</p>`)}
      </section>`
              : ''
          }
      ${
        selected
          ? `<div class="pt4-graph-inspector" role="status"><strong>${escape(l(selected.label))}</strong>
       <p>${escape(displayCode(selected.type))} · ${escape(displayCode(selected.nature))} · ${escape(displayCode(selected.mode))}</p>
       ${instrumentEditor(t('Editar propiedades', 'Edit properties'), 'vsmElement', 'edit-element', `data-code="${escape(selected.id)}"`)}
       ${detail(t('Identificador', 'Identifier'), `<p>${escape(selected.id)}</p>`)}
       ${
         inspectedRelations.length
           ? `<ul class="pt4-vsm-relations">${inspectedRelations
               .map((link) => {
                 const other = link.from === selected.id ? link.to : link.from;
                 const arrow = link.bidirectional ? '↔' : link.from === selected.id ? '→' : '←';
                 return `<li>${button(`${arrow} ${nameOf(other)}`, 'selectVsmRelation', `data-code="${escape(link.id)}"`)}<span>${escape(displayCode(link.type))}</span></li>`;
               })
               .join('')}</ul>`
           : `<p>${t('Este elemento pertenece al modelo. El filtro y la configuración seleccionados no muestran relaciones para él.', 'This element belongs to the model. The selected filter and configuration show no relationships for it.')}</p>`
       }</div>`
          : ''
      }`
        : representation === 'state'
          ? `${
              selectedState
                ? contextCard(
                    t('Estado ', 'State ') + selectedState,
                    `<p role="status">${selectedState === model.initial_state ? t('Estado inicial', 'Initial state') : t('Estado del modelo', 'Model state')} · ${model.transitions.filter((item) => item.source === selectedState).length} ${t('transiciones salientes', 'outgoing transitions')}</p>`,
                    instrumentEditor(
                      t('Editar posición', 'Edit position'),
                      'layout',
                      'edit-state-position',
                      `data-code="${escape(selectedState)}"`,
                    ),
                  )
                : ''
            }
          ${
            transition
              ? contextCard(
                  transition.source + ' → ' + transition.target,
                  `<p>${transition.condition ? escape(transition.condition) : t('Sin condición adicional.', 'No additional condition.')}</p>`,
                  instrumentEditor(
                    t('Editar transición', 'Edit transition'),
                    'transition',
                    'edit-system-transition',
                    `data-code="${escape(transition.id)}"`,
                  ),
                )
              : ''
          }
        `
          : `${
              graph?.mappings
                .filter((m) => m.tgcv_transformation_id === i.graphItem)
                .map(
                  (m) =>
                    `<p class="pt4-graph-inspector" role="status">${escape(m.tgcv_transformation_id)} → ${escape(m.system_transition_id)} · ${escape(displayCode(m.provenance))}${
                      model?.transitions.find((item) => item.id === m.system_transition_id)
                        ?.condition
                        ? ' · ' +
                          escape(
                            model.transitions.find((item) => item.id === m.system_transition_id)
                              .condition,
                          )
                        : ''
                    }</p>`,
                )
                .join('') ?? ''
            }`) ||
      contextCard(
        t('Inspección', 'Inspection'),
        `<p>${t('Selecciona un nodo o una relación en el lienzo para consultar sus propiedades.', 'Select a node or relationship on the canvas to inspect its properties.')}</p>`,
      );
    const guidance =
      representation === 'vsm'
        ? contextCard(t('Configuración', 'Configuration'), `<p>${escape(viewGuidance[i.view])}</p>`)
        : contextCard(
            t('Modelo', 'Model'),
            `<p>${t('La posición en el lienzo no altera la semántica del modelo.', 'Position on the canvas does not alter model semantics.')}</p>`,
          );
    const emptyWorkspace =
      representation === 'vsm' && state.templateId === 'own' && !state.vsm.elements.length;
    const tools = `<div class="pt4-v00-tools">${select(
      'representation',
      t('Representación', 'Representation'),
      [
        ['vsm', 'VSM'],
        ['state', t('Sistema', 'System')],
        ['tgcv', 'TGCV'],
      ],
      representation,
    )}${
      representation === 'vsm'
        ? `${select(
            'view',
            t('Vista VSM', 'VSM view'),
            viewLabels.map((label, j) => [String(j), label]),
            String(i.view),
          )}
      ${select('filter', t('Mostrar elementos', 'Show elements'), [['', t('Todos', 'All')], ...graphTypes.map((key, j) => [key, graphLabels[j][languageIndex]])], i.filter)}
      ${select(
        'layer',
        t('Configuración', 'Configuration'),
        [
          ['current', t('Actual', 'Current')],
          ['desired', t('Deseada', 'Desired')],
          ['compare', t('Comparar actual y deseada', 'Compare current and desired')],
        ],
        i.layer,
      )}${selectable.length ? instrumentEditor(t('Añadir elemento', 'Add element'), 'vsmElement', 'add-element') : ''}
      ${state.vsm.elements.length > 1 ? instrumentEditor(t('Añadir relación', 'Add relationship'), 'vsmLink', 'add-relation') : ''}`
        : representation === 'state' && model
          ? instrumentEditor(t('Añadir estado', 'Add state'), 'systemState', 'add-system-state') +
            instrumentEditor(
              t('Añadir transición', 'Add transition'),
              'transition',
              'add-system-transition',
            )
          : ''
    }
    </div>`;
    const surface = `${emptyWorkspace ? '' : tools}
    <section ${representation === 'vsm' ? '' : 'hidden'} aria-label="VSM">
      ${
        !selectable.length
          ? `<section class="pt4-empty pt4-empty-canvas">
          <h5>${t('Tu modelo empieza aquí', 'Your model starts here')}</h5>
          <p>${
            state.vsm.elements.length
              ? t(
                  'Cambia la vista o el filtro para consultar el modelo.',
                  'Change the view or filter to inspect the model.',
                )
              : t(
                  'Añade un actor, necesidad o recurso para construir tu sistema.',
                  'Add an actor, need or resource to build your system.',
                )
          }</p>
          ${!state.vsm.elements.length ? instrumentEditor(t('Añadir primer actor', 'Add first actor'), 'vsmElement', 'first-actor') : ''}
          </section>`
          : ''
      }
      ${emptyWorkspace ? detail(t('Configurar la representación', 'Configure the representation'), tools) : ''}
      ${
        i.layer === 'compare'
          ? `<div class="pt4-pair" data-vsm-pair>
        <section><h5>${t('Actual', 'Current')}</h5>${drawVsm(actual, t('Configuración actual', 'Current configuration'), 'current')}</section>
        <section><h5>${t('Deseada', 'Desired')}</h5>${drawVsm(desired, t('Configuración deseada', 'Desired configuration'), 'desired')}</section></div>
        <p>${vsmLegend}</p>
        <p>${t('Las posiciones comunes se conservan. + incorpora; − retira. La configuración deseada describe una propuesta.', 'Shared positions are retained. + adds; − removes. The desired configuration describes a proposal.')}</p>
        ${detail(
          t('Diferencias por elemento', 'Differences by element'),
          table(
            [t('Cambio', 'Change'), t('Elementos', 'Elements'), t('Relaciones', 'Relationships')],
            [
              [
                t('Incorporado', 'Added'),
                included.map((item) => l(item.label)).join(', ') || '—',
                includedRelations
                  .map((item) => item.id + ' · ' + displayCode(item.type))
                  .join(', ') || '—',
              ],
              [
                t('Retirado', 'Removed'),
                removed.map((item) => l(item.label)).join(', ') || '—',
                removedRelations
                  .map((item) => item.id + ' · ' + displayCode(item.type))
                  .join(', ') || '—',
              ],
            ],
          ),
        )}`
          : drawVsm(vsm, viewLabels[i.view], i.layer === 'desired' ? 'desired' : '')
      }
      <details class="pt4-v00-tech"><summary>${t('Representación estructurada del VSM', 'Structured VSM representation')}</summary>
      <div class="pt4-v00-tools">
      ${
        selectable.length
          ? select(
              'vsmSelection',
              t('Inspeccionar elemento', 'Inspect element'),
              [['', '—'], ...named(selectable).map((item) => [item.id, item.label])],
              i.selected,
            )
          : ''
      }
      ${
        vsm.relations.length
          ? select(
              'vsmRelation',
              t('Inspeccionar relación', 'Inspect relationship'),
              [
                ['', '—'],
                ...(i.layer === 'compare' ? layout.universeLinks : vsm.relations).map((link) => [
                  link.id,
                  `${nameOf(link.from)} ${link.bidirectional ? '↔' : '→'} ${nameOf(link.to)} · ${displayCode(link.type)}`,
                ]),
              ],
              i.vsmRelation,
            )
          : ''
      }
      </div>
      ${table(
        [t('Elemento', 'Element'), t('Tipo', 'Type'), t('Nombre', 'Name')],
        vsmElements.map((item) => [item.id, displayCode(item.type), item.label]),
      )}
      ${
        vsm.relations.length
          ? table(
              [
                t('Origen', 'Source'),
                t('Relación', 'Relationship'),
                t('Destino', 'Target'),
                t('Referencia', 'Reference'),
              ],
              vsm.relations.map((link) => [
                link.from,
                (link.bidirectional ? '↔ ' : '→ ') + displayCode(link.type),
                link.to,
                [
                  link.id,
                  link.reference !== link.id ? link.reference : null,
                  link.derivation ? displayCode(link.derivation) : null,
                ]
                  .filter(Boolean)
                  .join(' · '),
              ]),
            )
          : ''
      }
      </details>
      ${detail(
        t('Edición estructurada del VSM', 'Structured VSM editing'),
        form(
          'vsmElement',
          select(
            'id',
            t('Elemento', 'Element'),
            [
              ['', t('Nuevo', 'New')],
              ...state.vsm.elements.map((item) => [item.id, l(item.label)]),
            ],
            selected?.id ?? '',
          ) +
            field('label', t('Nombre', 'Name'), l(selected?.label) ?? '', 'text', true) +
            select(
              'type',
              t('Tipo', 'Type'),
              graphTypes.map((key, j) => [key, graphLabels[j][languageIndex]]),
              selected?.type,
            ) +
            select(
              'nature',
              t('Procedencia', 'Provenance'),
              epistemic,
              selected?.nature ?? 'reported',
            ) +
            select(
              'mode',
              t('Configuración', 'Configuration'),
              [
                ['both', t('Ambas', 'Both')],
                ['current', t('Actual', 'Current')],
                ['desired', t('Deseada', 'Desired')],
              ],
              selected?.mode ?? 'both',
            ),
          save,
        ) +
          form(
            'vsmLink',
            '<input type="hidden" name="id" value="">' +
              select(
                'from',
                t('Origen', 'Source'),
                state.vsm.elements.map((item) => [item.id, l(item.label)]),
                selected?.id,
              ) +
              select(
                'to',
                t('Destino', 'Target'),
                state.vsm.elements.map((item) => [item.id, l(item.label)]),
              ) +
              field('type', t('Relación', 'Relationship'), '', 'text', true),
            t('Añadir relación', 'Add relationship'),
          ) +
          form(
            'layout',
            field('id', t('ID de nodo', 'Node ID'), selected?.id ?? '', 'text', true) +
              field('x', 'X', '90', 'number', true) +
              field('y', 'Y', '55', 'number', true),
            t('Colocar nodo', 'Position node'),
          ),
      )}
      </section>
      <section ${representation === 'state' ? '' : 'hidden'} aria-label="${t('Grafo del sistema', 'System graph')}">
      ${detailSystem || `<p class="pt4-empty">${modelRequired}</p>`}
      <details class="pt4-v00-tech"><summary>${t('Representación estructurada del sistema', 'Structured system representation')}</summary>
      ${model ? form('systemState', field('name', t('Nombre del estado', 'State name'), '', 'text', true), t('Guardar estado', 'Save state')) : ''}
      ${model ? select('graphItem', t('Inspeccionar estado', 'Inspect state'), [['', '—'], ...model.states], i.graphItem) : ''}
      ${model ? select('transition', t('Inspeccionar transición', 'Inspect transition'), [['', '—'], ...model.transitions.map((item) => [item.id, `${item.source} → ${item.target} · ${item.id}`])], i.transition) : ''}
      ${detail(
        t('Editar transición', 'Edit transition'),
        form(
          'transition',
          field('id', t('ID de transición', 'Transition ID'), transition?.id ?? '', 'text', true) +
            field(
              'source',
              t('Estado origen', 'Source state'),
              transition?.source ?? selectedState ?? '',
              'text',
              true,
            ) +
            field(
              'target',
              t('Estado destino', 'Target state'),
              transition?.target ?? '',
              'text',
              true,
            ) +
            field('condition', t('Condición', 'Condition'), transition?.condition ?? ''),
          t('Guardar transición', 'Save transition'),
        ),
      )}
      </details>
      </section>
      <section ${representation === 'tgcv' ? '' : 'hidden'}><h4>${t('Grafo de transformaciones TGCV', 'TGCV transformation graph')}</h4>
      ${
        graph
          ? svgGraph(
              graph.mappings.map((m) => ({ id: m.tgcv_transformation_id, type: 'transformation' })),
              graph.relations.map(([from, to]) => ({
                from,
                to,
                type: t('Relación TGCV', 'TGCV relation'),
              })),
              state.layout,
              'TGCV',
              t(
                'Rectángulo redondeado: transformación. Flecha: relación TGCV.',
                'Rounded rectangle: transformation. Arrow: TGCV relation.',
              ),
              'transformation',
              i.graphItem,
            )
          : ''
      }
      <details class="pt4-v00-tech"><summary>${t('Representación estructurada TGCV', 'Structured TGCV representation')}</summary>
      ${
        (graph &&
          select(
            'graphItem',
            t('Inspeccionar transformación', 'Inspect transformation'),
            [
              ['', '—'],
              ...graph.mappings.map((m) => [m.tgcv_transformation_id, m.tgcv_transformation_id]),
            ],
            i.graphItem,
          )) ||
        ''
      }
      ${
        graph
          ? table(
              [
                t('Transformación', 'Transformation'),
                t('Transición', 'Transition'),
                t('Procedencia', 'Provenance'),
              ],
              graph.mappings.map((m) => [
                m.tgcv_transformation_id,
                m.system_transition_id,
                displayCode(m.provenance),
              ]),
            )
          : ''
      }
      ${
        !graph
          ? `<p class="pt4-empty">${
              model
                ? t(
                    'Consulta las transformaciones y relaciones del escenario seleccionado.',
                    'Inspect the transformations and relationships in the selected scenario.',
                  )
                : modelRequired
            }</p>`
          : ''
      }
      ${button(t('Consultar grafo y accesibilidad', 'Inspect graph and accessibility'), 'inspect')}
      ${detail(
        t('Revisar correspondencias', 'Review correspondences'),
        form(
          'derive',
          text(
            'catalogue',
            t('Catálogo versionado (JSON)', 'Versioned catalogue (JSON)'),
            state.correspondence
              ? JSON.stringify(state.correspondence.catalogue, null, 2)
              : JSON.stringify(
                  { schema: 'tgcv-target-catalogue-001', version: '1', transformations: [] },
                  null,
                  2,
                ),
            true,
          ),
          t('Derivar propuestas', 'Derive proposals'),
        ) +
          (state.correspondence?.candidates
            .map((candidate) =>
              form(
                'reviewMapping',
                `<p>${escape(candidate.system_transition_id)} → ${escape(candidate.tgcv_transformation_id)} · ${escape(displayCode(candidate.status))} · ${escape(displayCode(candidate.decision?.status ?? candidate.decision ?? 'NOT_REVIEWED'))}</p>` +
                  `<p>${candidate.status === 'NEEDS_REVIEW' ? t('El catálogo contiene varias transformaciones con los mismos estados de origen y destino.', 'Several catalogue transformations share the source and target states.') : t('Coincidencia exacta de origen y destino con una transformación del catálogo declarado.', 'Exact source and target match with one transformation in the declared catalogue.')} ${t('Versión del catálogo', 'Catalogue version')} ${escape(candidate.catalogue_version)} · ${escape(candidate.evidence.system_source_state)} → ${escape(candidate.evidence.system_target_state)}${candidate.evidence.condition ? ` · ${t('Condición', 'Condition')} ${escape(candidate.evidence.condition)}` : ''}</p><input type="hidden" name="id" value="${escape(candidate.candidate_id)}">` +
                  select('decision', t('Revisión', 'Review'), [
                    ['ACCEPTED', t('Aceptar explícitamente', 'Accept explicitly')],
                    ['REJECTED', t('Rechazar', 'Reject')],
                  ]),
                save,
              ),
            )
            .join('') ?? '') +
          (state.correspondence
            ? button(t('Aplicar solo las aceptadas', 'Apply accepted mappings'), 'applyMappings')
            : ''),
      )}
      </details>
      </section>
      ${technical(
        detail(
          t('Modelo JSON y archivos de grafo', 'JSON model and graph files'),
          form(
            'modelJson',
            text('model', 'JSON', model ? JSON.stringify(model, null, 2) : '', true),
            t('Validar e importar', 'Validate and import'),
          ) +
            form(
              'graphFile',
              `<label>${t('Archivo JSON, DOT, Mermaid o GraphML', 'JSON, DOT, Mermaid or GraphML file')}<input name="file" type="file" accept=".json,.dot,.gv,.mmd,.mermaid,.graphml" required></label>`,
              t('Importar archivo', 'Import file'),
            ) +
            form(
              'transcribe',
              text(
                'description',
                t(
                  'Transiciones o descripción acotada, por ejemplo S0 → S1',
                  'Transitions or bounded description, for example S0 → S1',
                ),
                '',
                true,
              ),
              t('Proponer borrador', 'Propose draft'),
            ) +
            (local.draft
              ? `<p>${t('Borrador por revisar', 'Draft for review')}</p>${list(local.draft.unparsed ?? [])}${dump(local.draft.model)}${button(t('Aplicar borrador', 'Apply draft'), 'applyDraft')}`
              : ''),
        ),
      )}
      ${technical(
        detail(
          t('Formalización contextual', 'Contextual formalisation'),
          form(
            'formalization',
            field('selection', t('Selección', 'Selection'), '', 'text', true) +
              field('abstraction', t('Abstracción', 'Abstraction'), '', 'text', true) +
              text('assumptions', t('Supuestos', 'Assumptions'), '', true) +
              field(
                'basis',
                t('Correspondencias y fundamento', 'Correspondences and rationale'),
                '',
                'text',
                true,
              ) +
              field('reviewer', t('Revisor', 'Reviewer'), '', 'text', true) +
              select('status', t('Estado', 'Status'), [
                ['PROPOSED', t('Proponer', 'Propose')],
                ['CONFIRMED', t('Confirmar', 'Confirm')],
                ['REJECTED', t('Rechazar', 'Reject')],
              ]) +
              select('proposalId', t('Propuesta revisada', 'Proposal under review'), [
                ['', '—'],
                ...refOptions(state.formalizations, 'selection'),
              ]),
            save,
          ) +
            recordList(state.formalizations, [
              ['selection', t('Selección', 'Selection')],
              ['status', t('Estado', 'Status')],
            ]),
        ),
      )}`;
    const ownContext = !['Diamond', 'CLINIC-001'].includes(state.templateId)
      ? contextCard(
          t('Intención de valor', 'Value intent'),
          `<p>${t('Define qué quieres conseguir y para quién.', 'Define what you want to achieve and for whom.')}</p>`,
          button(t('Abrir A1', 'Open A1'), 'artifactOpen', 'data-code="A1"'),
        )
      : '';
    return { surface, inspector: ownContext + inspector + guidance };
  }

  function stateGraph(state, title, scenarioId, options = {}) {
    const model = state.model;
    if (!model) return '';
    const scenario = model.scenarios.find((item) => item.id === scenarioId);
    const reference = model.scenarios.find((item) => item.id === options.referenceId);
    const localStatus = new Map((options.diagnostics ?? []).map((item) => [item.id, item]));
    const staticStatus = (tr, configuration) => {
      if (configuration?.disabled_transitions?.includes(tr.id)) return 'blocked';
      if (!tr.condition) return '';
      const evaluation = configuration?.condition_evaluations?.[tr.id];
      return evaluation?.condition === tr.condition && evaluation.result === 'TRUE'
        ? ''
        : 'condition';
    };
    const status = (tr) => {
      if (localStatus.has(tr.id)) {
        const { reason } = localStatus.get(tr.id);
        if (!reason) return 'accessible';
        if (reason === 'transition_disabled_by_scenario') return 'blocked';
        if (reason === 'condition_not_evaluated' || reason === 'condition_not_true')
          return 'condition';
        return 'not-enabled';
      }
      if (options.blockedTransition === tr.id) return 'blocked';
      if (options.candidate?.includes(tr.id)) return 'candidate';
      if (options.path?.includes(tr.id)) return 'path';
      if (options.changes?.removed.includes(tr.id)) return 'removed';
      if (options.changes?.added.includes(tr.id)) return 'added';
      const current = staticStatus(tr, scenario);
      return reference && !current && staticStatus(tr, reference) ? 'added' : current;
    };
    const emphasis = (id) =>
      options.delta?.added.includes(id)
        ? 'added'
        : options.delta?.removed.includes(id)
          ? 'removed'
          : '';
    const diamond =
      state.templateId === 'Diamond' &&
      model.states.length === 4 &&
      ['A', 'B', 'C', 'D'].every((id) => model.states.includes(id));
    const layout =
      diamond && options.concise
        ? {
            A: { x: 69, y: 145 },
            B: { x: 222, y: 69 },
            C: { x: 222, y: 221 },
            D: { x: 376, y: 145 },
            ...(options.preserveLayout ? state.layout : {}),
          }
        : state.layout;
    return svgGraph(
      model.states.map((id) => ({
        id,
        type: 'state',
        initial: id === (options.origin ?? model.initial_state),
        reached: options.reached?.includes(id),
        delta: emphasis(id),
      })),
      model.transitions.map((tr) => {
        const marker = status(tr);
        const symbol =
          {
            blocked: '× ',
            condition: '? ',
            'not-enabled': '○ ',
            accessible: '✓ ',
            added: '+ ',
            removed: '− ',
            candidate: '◇ ',
          }[marker] ?? '';
        const reason = localStatus.get(tr.id)?.reason;
        return {
          id: tr.id,
          from: tr.source,
          to: tr.target,
          type: tr.id,
          label:
            symbol +
            (diamond && options.concise
              ? tr.source + ' → ' + tr.target
              : graphTransitionName(tr, state)),
          status: marker,
          diagnostic: reason ? displayCode(reason) : tr.condition,
        };
      }),
      layout,
      title,
      options.concise
        ? ''
        : options.diagnostics
          ? t(
              'Contorno grueso: estado de partida del diagnóstico. ✓ Habilitada ahora. ○ No habilitada desde el estado e historial consultados. × Deshabilitada por escenario. ? Condición no satisfecha o sin confirmar.',
              'Thick outline: starting state for diagnostics. ✓ Enabled now. ○ Not enabled from the queried state and history. × Disabled by the scenario. ? Condition unmet or unconfirmed.',
            )
          : t(
              'Contorno grueso: estado inicial. × Deshabilitada por escenario. ? Condición no satisfecha o sin confirmar. + y −: diferencias. ◇ Ruta candidata para inspeccionar, todavía sin ejecución.',
              'Thick outline: initial state. × Disabled by the scenario. ? Condition unmet or unconfirmed. + and −: changes. ◇ Candidate path for inspection, not yet run.',
            ),
      options.interactive ? 'state' : '',
      options.selected,
      {
        editEdge: options.editEdge,
        editTransition: options.editTransition,
        inspectEdge: options.inspectEdge,
        selectedEdge: options.selectedEdge,
        description: options.description,
      },
    );
  }

  const metricCard = (label, value, note, key) =>
    `<div class="pt4-v00-metric"><dt>${escape(label)}</dt><dd data-diamond-metric="${key}">${escape(value)}</dd><dd>${escape(note)}</dd></div>`;
  const contextCard = (title, body, action = '') =>
    `<section class="pt4-v00-sideblock"><h5>${escape(title)}</h5>${body}${action}</section>`;
  const graphKey = () =>
    `<div class="pt4-v00-legend"><span><i></i>${t('Transición disponible / resaltada', 'Available / highlighted transition')}</span><span><i class="pt4-v00-dash"></i>${t('× Deshabilitada', '× Disabled')}</span><span>${t('Contorno gris: estado fuera del alcance', 'Grey outline: state outside reach')}</span></div>`;

  function experiment(state, i, result, reference = 'baseline', draft = null, computed = null) {
    if (!state.model) return `<p>${modelRequired}</p>`;
    const scenario =
      state.model.scenarios.find((s) => s.id === i.scenario) ?? state.model.scenarios[0];
    const diamond =
      state.templateId === 'Diamond' && state.model.transitions.some(({ id }) => id === 't_ac');
    const openEditor = t('Cambiar A → C', 'Change A → C');
    const viewed = draft ? { ...state, model: draft.model } : state;
    const viewedId = draft?.id ?? scenario.id;
    const comparisonValues =
      draft?.comparison ??
      (diamond ? diamondComparison(state.model, reference, scenario.id) : computed);
    const transitionControls = state.model.transitions
      .map((transition) =>
        button(
          graphTransitionName(transition, state),
          'scenarioTransition',
          `data-code="${escape(transition.id)}" data-editor-key="variant-${escape(transition.id)}" aria-haspopup="dialog"`,
        ),
      )
      .join('');
    const editTransition = diamond
      ? undefined
      : (link) => ({
          action: 'scenarioTransition',
          key: 'variant-edge-' + link.id,
          label: t('Cambiar transición ', 'Change transition ') + link.from + ' → ' + link.to,
        });
    const variantLabel = draft?.changed
      ? t('Borrador de variante', 'Variant draft')
      : scenarioName(scenario.id, state);
    const referenceResult = comparisonValues?.reference;
    const variantResult = comparisonValues?.variant;
    const delta =
      referenceResult && variantResult
        ? {
            added: variantResult.reachable_states.filter(
              (id) => !referenceResult.reachable_states.includes(id),
            ),
            removed: referenceResult.reachable_states.filter(
              (id) => !variantResult.reachable_states.includes(id),
            ),
          }
        : result?.reachability;
    const metric = (label, before, after, key) => {
      const difference = after - before;
      const note = difference
        ? `${difference > 0 ? '+' : ''}${difference} ${t('frente a referencia', 'compared with reference')}`
        : t('Sin cambio · referencia ', 'Unchanged · reference ') + before;
      return metricCard(label, after, note, key);
    };
    const conditionTransitions = state.model.transitions.filter((tr) => tr.condition);
    const comparison = i.compareView ?? 'parallel';
    const active = scenario.id;
    const names = (ids) => ids.map((id) => graphValueName(id, state)).join(', ');
    const differences = result?.reachability
      ? `<div data-comparison-detail>
        <p><strong>${t('Comparación calculada', 'Computed comparison')}</strong> · ${escape(scenarioName(reference, state))} → ${escape(scenarioName(active, state))}</p>
        ${table(
          [t('Medida', 'Measure'), t('Añadidos', 'Added'), t('Retirados', 'Removed')],
          [
            [
              t('Transformaciones accesibles', 'Accessible transformations'),
              names(result.accessibility.added),
              names(result.accessibility.removed),
            ],
            [
              t('Estados alcanzables', 'Reachable states'),
              result.reachability.added.join(', '),
              result.reachability.removed.join(', '),
            ],
            [
              t('Transiciones habilitadas al inicio', 'Initially enabled transitions'),
              names(result.initial_transitions.added),
              names(result.initial_transitions.removed),
            ],
          ],
        )}</div>`
      : `<p>${t('Calcula la comparación para obtener los cambios del motor.', 'Run the comparison to obtain the engine deltas.')}</p>`;
    return `
      ${
        referenceResult && variantResult
          ? `<dl class="pt4-metrics" aria-label="${t('Resultados de la comparación', 'Comparison results')}">
      ${metric(t('Estados alcanzables', 'Reachable states'), referenceResult.reachable_states.length, variantResult.reachable_states.length, 'states')}
      ${
        diamond
          ? metric(
              t('Trayectorias hacia D', 'Paths to D'),
              diamondPathsToGoal(referenceResult),
              diamondPathsToGoal(variantResult),
              'paths',
            )
          : metric(
              t('Trayectorias enumeradas', 'Enumerated paths'),
              referenceResult.trajectories.length,
              variantResult.trajectories.length,
              'paths',
            )
      }
      </dl>`
          : ''
      }
      ${
        comparison === 'parallel'
          ? `<div class="pt4-pair" data-compare-pair><section><header class="pt4-v00-graph-head"><h5>${t('Referencia', 'Reference')}</h5><span class="pt4-v00-tag">${t('Preservada', 'Preserved')}</span></header>
      ${stateGraph(state, t('Grafo de referencia', 'Reference graph'), reference, { reached: referenceResult?.reachable_states, concise: true, description: scenarioName(reference, state) })}</section><section>
      <header><div class="pt4-variant-title pt4-v00-graph-head"><h5>${t('Variante', 'Variant')}</h5>
      ${diamond ? button(t('A → C · ', 'A → C · ') + (viewed.model.scenarios.find(({ id }) => id === viewedId)?.disabled_transitions?.includes('t_ac') ? t('Deshabilitada', 'Disabled') : t('Habilitada', 'Enabled')) + ' ▾', 'diamondToggle', `class="pt4-v00-inline" title="${openEditor}" aria-haspopup="dialog" data-editor-trigger="diamond" data-editor-key="diamond-control"`) : ''}</div>
      ${!diamond ? `<div class="pt4-buttons" role="group" aria-label="${t('Editar transiciones', 'Edit transitions')}">${transitionControls}</div>` : ''}</header>
      ${stateGraph(viewed, t('Grafo alternativo', 'Alternative graph'), viewedId, {
        referenceId: reference,
        concise: true,
        reached: variantResult?.reachable_states,
        delta,
        changes: draft ? undefined : result?.initial_transitions,
        editEdge: diamond ? { id: 't_ac', label: openEditor } : undefined,
        editTransition,
        description: variantLabel,
      })}</section></div>`
          : ''
      }
      ${
        comparison !== 'parallel'
          ? diamond
            ? button(
                openEditor,
                'diamondToggle',
                'aria-haspopup="dialog" data-editor-trigger="diamond" data-editor-key="diamond-control"',
              )
            : `<div class="pt4-buttons">${transitionControls}</div>`
          : ''
      }
      ${
        comparison === 'difference'
          ? stateGraph(
              viewed,
              t('Diferencias de intervención', 'Intervention differences'),
              viewedId,
              {
                referenceId: reference,
                delta,
                changes: draft ? undefined : result?.initial_transitions,
              },
            )
          : ''
      }
      ${graphKey()}
      <p class="pt4-v00-callout" role="status"${result?.reachability ? ` data-comparison-reference="${escape(result.scenario_refs[0].id)}" data-comparison-active="${escape(result.scenario_refs[1].id)}"` : ''}>${
        draft?.changed
          ? t(
              'Vista previa. Confirma para guardar una variante independiente.',
              'Preview. Confirm to save an independent variant.',
            )
          : delta?.added.length
            ? t(
                'La variante alcanza estados que la referencia no alcanza. Revisa las trayectorias candidatas en Explorar.',
                'The variant reaches states outside the reference. Review candidate paths in Explore.',
              )
            : diamond
              ? t(
                  'Cambia A → C en la variante para ver la diferencia. La referencia permanece intacta.',
                  'Change A → C in the variant to see the difference. The reference stays intact.',
                )
              : t(
                  'Cambia una transición para comparar su efecto con la referencia.',
                  'Change a transition to compare its effect with the reference.',
                )
      }</p>
      ${detail(
        t('Comparación y configuración técnica', 'Comparison and technical settings'),
        `
      ${select(
        'compareView',
        t('Perspectiva', 'Perspective'),
        [
          ['parallel', t('Simultánea', 'Side by side')],
          ['difference', t('Diferencias', 'Differences')],
          ['table', t('Tabla', 'Table')],
        ],
        comparison,
      )}
      ${detail(
        t('Intervención y condiciones', 'Intervention and conditions'),
        form(
          'variant',
          field('id', t('ID de variante', 'Variant ID'), '', 'text', true) +
            `<fieldset><legend>${t('Transiciones deshabilitadas', 'Disabled transitions')}</legend>${state.model.transitions
              .map(
                (tr) =>
                  `<label class="pt4-inline"><input type="checkbox" name="disabled" value="${escape(tr.id)}" ${scenario.disabled_transitions?.includes(tr.id) ? 'checked' : ''}> ${escape(tr.source + ' → ' + tr.target + ' · ' + tr.id)}</label>`,
              )
              .join('')}</fieldset>` +
            (conditionTransitions.length
              ? select('transition', t('Condición a evaluar', 'Condition to evaluate'), [
                  ['', '—'],
                  ...conditionTransitions.map((tr) => [tr.id, `${tr.id} · ${tr.condition}`]),
                ]) +
                select(
                  'condition',
                  t('Evaluación explícita de la condición', 'Explicit condition evaluation'),
                  [
                    ['TRUE', t('Verdadera', 'True')],
                    ['FALSE', t('Falsa', 'False')],
                    ['UNKNOWN', t('Desconocida', 'Unknown')],
                  ],
                  'UNKNOWN',
                )
              : ''),
          t('Crear variante desde el escenario actual', 'Create variant from current scenario'),
        ),
      )}
      ${form(
        'compare',
        select(
          'referenceId',
          t('Escenario de referencia', 'Reference scenario'),
          state.model.scenarios.map((s) => [s.id, scenarioName(s.id, state)]),
          reference,
        ),
        t('Comparar escenarios', 'Compare scenarios'),
      )}
      ${result?.enumeration_truncated ? `<p>${t('La enumeración está truncada. Los estados alcanzables se calcularon de forma exhaustiva.', 'Enumeration was truncated. Reachable states were computed exhaustively.')}</p>` : ''}
      ${differences}
      ${resultOr(draft?.changed ? null : result, t('Referencias de la comparación', 'Comparison references'))}`,
        i.depth === 'detail',
      )}`;
  }

  function exploration(state, result, i, access, ranked, accessInput, pending) {
    if (!state.model) return { surface: `<p>${modelRequired}</p>`, inspector: '' };
    const view = i.exploreView ?? 'paths';
    const origin = accessInput?.state ?? state.model.initial_state;
    const history = accessInput?.history ?? [];
    const diagnostics = access?.transitions ?? [];
    const activeEdge = state.model.transitions.find(({ id }) => id === i.transition);
    const activeDiagnostic = activeEdge && diagnostics.find(({ id }) => id === activeEdge.id);
    const candidates = reachableOptions(result, i.targetState);
    const selected =
      candidates.find(({ candidate_id }) => candidate_id === i.candidate) ?? candidates[0];
    const intermediate = candidates.length ? [] : routesToIntermediateState(result, i.targetState);
    const selectedIntermediate =
      intermediate.find(({ id }) => id === i.candidate) ?? intermediate[0];
    const route = (candidate) => {
      const states = routeThrough(candidate.steps);
      return (states.every(Boolean) ? states : candidate.transformation_ids).join(' → ');
    };
    const truncated = result?.scenario?.truncated || result?.trajectories?.truncated;
    const historyLabel = history
      .map((id) =>
        graphTransitionName(state.model.transitions.find((tr) => tr.id === id) ?? { id }, state),
      )
      .join(' · ');
    const selectedCard = selectedIntermediate
      ? contextCard(
          t('Ruta hasta el estado intermedio', 'Path to the intermediate state'),
          `<p data-intermediate-route>${escape(selectedIntermediate.states.join(' → '))}</p>
        <p>${t('El estado es alcanzable. La secuencia se detiene aquí antes del final de la trayectoria enumerada.', 'The state is reachable. This sequence stops here before the end of the enumerated path.')}</p>`,
          origin === state.model.initial_state
            ? button(
                t('Abrir Realizar', 'Open Realize'),
                'intermediateTransfer',
                `data-code="${escape(selectedIntermediate.id)}"`,
              )
            : '',
        )
      : contextCard(
          t('Trayectoria seleccionada', 'Selected path'),
          `<p data-selected-route>${selected ? escape(route(selected)) : t('Sin trayectoria para el origen y objetivo elegidos.', 'No path for the selected origin and goal.')}</p>`,
          selected && origin === state.model.initial_state
            ? button(
                t('Abrir Realizar', 'Open Realize'),
                'candidateTransfer',
                `data-code="${escape(selected.candidate_id)}"`,
              )
            : selected
              ? `<p>${t('Para preparar una simulación, vuelve al estado inicial del modelo.', 'To prepare a simulation, return to the initial state of the model.')}</p>`
              : '',
        );
    const diagnosticCard =
      view === 'access'
        ? contextCard(
            t('Diagnóstico local', 'Local diagnostics'),
            `<p>${t('Estado consultado', 'State queried')} · <strong>${escape(origin)}</strong></p>
          <p>${t('Historial', 'History')} · ${history.length ? escape(historyLabel) : t('Sin transiciones anteriores', 'No previous transitions')}</p>
          ${activeEdge ? `<p><strong>${escape(activeEdge.source)} → ${escape(activeEdge.target)}</strong> · ${escape(displayCode(activeDiagnostic?.reason ?? 'ACCESSIBLE'))}${activeDiagnostic?.required_transition_id ? ` · ${escape(graphValueName(activeDiagnostic.required_transition_id, state))}` : ''}</p>` : `<p>${t('Selecciona una arista para inspeccionarla.', 'Select an edge to inspect it.')}</p>`}`,
            `${activeEdge && activeDiagnostic && !activeDiagnostic.reason ? button(t('Seguir transición', 'Follow transition'), 'followDiagnostic', `data-code="${escape(activeEdge.id)}"`) : ''}
          ${origin !== state.model.initial_state || history.length ? button(t('Volver al inicio del modelo', 'Return to the initial state'), 'resetDiagnostic') : ''}`,
          )
        : '';
    const inspector = `${view === 'access' ? diagnosticCard : selectedCard}
      ${contextCard(t('Límites', 'Limits'), `<p>${t('Una candidata expresa una posibilidad del modelo. La secuencia se comprueba en Realizar.', 'A candidate expresses a possibility in the model. The sequence is checked in Realize.')}${truncated ? ` ${t('La enumeración está truncada.', 'Enumeration is truncated.')}` : ''}</p>`)}
      ${contextCard(t('Contexto', 'Context'), `<p>${escape(caseName(state))} · ${escape(scenarioName(i.scenario, state))}</p><p>${t('Las rutas parten del estado elegido sin historial previo. El diagnóstico local muestra la secuencia seguida.', 'Paths start at the selected state without prior history. Local diagnostics show the sequence followed.')}</p>`)}`;
    const surface = `<div class="pt4-v00-tools">
      ${select('localState', t('Origen', 'Origin'), state.model.states, origin)}
      ${select('targetState', t('Objetivo', 'Goal'), [['', t('Todos', 'Any')], ...state.model.states], i.targetState ?? '')}
      ${select(
        'exploreView',
        t('Perspectiva', 'Perspective'),
        [
          ['access', t('Diagnóstico local', 'Local diagnostics')],
          ['reach', t('Alcanzabilidad', 'Reachability')],
          ['paths', t('Trayectorias', 'Paths')],
        ],
        view,
      )}
    </div>
    <div class="pt4-v00-explore-graph">
      ${stateGraph(state, t('Sistema explorado', 'System under exploration'), i.scenario, {
        origin,
        concise: true,
        reached: result?.scenario?.reachable_states,
        candidate:
          view === 'paths'
            ? (selected?.steps.map((step) => step.system_transition_id) ??
              selectedIntermediate?.sequence)
            : undefined,
        diagnostics: view === 'access' ? diagnostics : undefined,
        interactive: true,
        selected: origin,
        inspectEdge: 'data-system-transition',
        selectedEdge: i.transition,
      })}
      ${graphKey()}
    </div>
    ${pending ? `<p role="status">${t('Calculando rutas y alcance…', 'Computing paths and reach…')}</p>` : ''}
    ${
      result?.scenario
        ? `<dl class="pt4-metrics" aria-live="polite">
      ${metricCard(t('Alcanzabilidad', 'Reachability'), result.scenario.reachable_states.length, t('Estados desde ', 'States from ') + origin, 'reach')}
      ${metricCard(i.targetState ? t('Candidatas que terminan en ', 'Candidates ending at ') + i.targetState : t('Trayectorias candidatas', 'Candidate paths'), candidates.length, truncated ? t('Enumeración truncada', 'Bounded enumeration') : t('Enumeración en este escenario', 'Enumerated in this scenario'), 'candidates')}
    </dl>`
        : ''
    }
    ${
      view !== 'access'
        ? `<section class="pt4-v00-panel" aria-labelledby="pt4-candidate-title">
      <h5 id="pt4-candidate-title">${view === 'reach' ? t('Estados alcanzables', 'Reachable states') : intermediate.length ? t('Rutas hasta el estado intermedio', 'Paths to the intermediate state') : t('Trayectorias candidatas', 'Candidate paths')}</h5>
      ${
        view === 'reach'
          ? `<div class="pt4-v00-chips">${(result?.scenario?.reachable_states ?? []).map((id) => `<span>${escape(id)}</span>`).join('')}</div>`
          : candidates.length
            ? candidates
                .map((candidate) =>
                  button(
                    route(candidate),
                    'chooseCandidate',
                    `class="pt4-v00-candidate" aria-pressed="${candidate === selected}" data-code="${escape(candidate.candidate_id)}"`,
                  ),
                )
                .join('')
            : intermediate.length
              ? intermediate
                  .map(({ id, states }) =>
                    button(
                      states.join(' → '),
                      'chooseCandidate',
                      `class="pt4-v00-candidate" aria-pressed="${id === selectedIntermediate.id}" data-code="${escape(id)}"`,
                    ),
                  )
                  .join('')
              : pending
                ? ''
                : `<p>${t('Sin candidatas para este objetivo en la enumeración actual.', 'No candidates for this goal in the current enumeration.')}</p>`
      }
    </section>`
        : ''
    }
    ${detail(
      t(
        'Análisis computacional y controles técnicos',
        'Computational analysis and technical controls',
      ),
      `
      ${button(t('Calcular accesibilidad', 'Compute accessibility'), 'inspect')}
      ${button(t('Explorar trayectorias', 'Explore trajectories'), 'explore')}
      ${form('localAccess', select('state', t('Estado de partida para diagnóstico local', 'State for local diagnostics'), state.model.states, origin) + field('history', t('Historial explícito de transiciones (IDs)', 'Explicit transition history (IDs)'), history.join(', ')), t('Consultar diagnóstico local', 'Inspect local diagnostics'))}
      ${table(
        [t('Transición', 'Transition'), t('Diagnóstico local', 'Local diagnostics')],
        diagnostics.map((item) => [item.id, displayCode(item.reason ?? 'ACCESSIBLE')]),
      )}
      ${table(
        [
          t('Transformación', 'Transformation'),
          t('Accesibilidad operativa', 'Operational accessibility'),
          t('Motivo', 'Reason'),
        ],
        (access?.transformations ?? []).map((item) => [
          item.id,
          displayCode(item.status),
          displayCode(item.reason ?? ''),
        ]),
      )}
      ${
        access?.graph?.mappings.length
          ? detail(
              t('Grafo TGCV del escenario', 'Scenario TGCV graph'),
              svgGraph(
                access.graph.mappings.map((mapping) => ({
                  id: mapping.tgcv_transformation_id,
                  type: 'transformation',
                  reached: access.graph.current.transformations.includes(
                    mapping.tgcv_transformation_id,
                  ),
                })),
                access.graph.relations.map(([from, to]) => ({
                  from,
                  to,
                  type: t('Relación TGCV', 'TGCV relation'),
                })),
                state.layout,
                t(
                  'Accesibilidad operativa del escenario',
                  'Operational accessibility for the scenario',
                ),
                t(
                  'Resaltado: transformación accesible en el escenario.',
                  'Highlight: transformation accessible in the scenario.',
                ),
              ),
            )
          : ''
      }
      ${
        selected
          ? select(
              'candidate',
              t('Inspeccionar candidata', 'Inspect candidate'),
              candidates.map((item) => [item.candidate_id, route(item)]),
              selected.candidate_id,
            ) +
            table(
              [
                t('Transformación', 'Transformation'),
                t('Estado de origen', 'Source state'),
                t('Estado de destino', 'Target state'),
                t('Condición', 'Condition'),
              ],
              selected.steps.map((step) => [
                step.transformation_id,
                step.source_state,
                step.target_state,
                step.condition ?? '',
              ]),
            )
          : ''
      }
      ${result?.scenario ? `<p>${t('Estados alcanzables · cálculo exhaustivo', 'Reachable states · exhaustive calculation')} <strong>${escape(result.scenario.reachable_states.join(', '))}</strong></p><div data-enumerated-state-paths>${list(result.scenario.trajectories.map((path) => path.map((item) => item.state).join(' → ')))}</div>` : ''}
      ${
        result?.snapshot?.candidates.length
          ? detail(
              t('Trayectorias de transformaciones TGCV', 'TGCV transformation trajectories'),
              table(
                [
                  t('Candidata', 'Candidate'),
                  t('Secuencia', 'Sequence'),
                  t('Correspondencia', 'Mapping'),
                ],
                result.snapshot.candidates.map((path) => [
                  path.candidate_id,
                  path.transformation_ids.join(' → '),
                  path.steps.map((step) => displayCode(step.mapping_status)).join(', '),
                ]),
              ),
            )
          : ''
      }
      ${detail(
        t('Límites de enumeración', 'Enumeration bounds'),
        `      ${form(
          'bounds',
          field(
            'max_depth',
            t('Profundidad máxima', 'Maximum depth'),
            state.model.exploration.max_depth,
            'number',
            true,
          ) +
            field(
              'max_trajectories',
              t('Número máximo de trayectorias', 'Maximum trajectories'),
              state.model.exploration.max_trajectories,
              'number',
              true,
            ),
          t('Guardar límites', 'Save limits'),
        )}
`,
      )}
      ${ranking(ranked)}
      ${resultOr(result, t('Datos y procedencia', 'Data and provenance'))}
    `,
      i.depth === 'detail',
    )}`;
    return { surface, inspector };
  }

  function ranking(result, open = false) {
    return detail(
      t(
        'Preferencias y restricciones computacionales',
        'Computational preferences and constraints',
      ),
      form(
        'rank',
        select('criterion', t('Preferencia', 'Preference'), [
          ['minimize_steps', t('Minimizar pasos', 'Minimise steps')],
          ['maximize_steps', t('Maximizar pasos', 'Maximise steps')],
          ['prefer_transformation', t('Preferir transformación', 'Prefer transformation')],
          ['avoid_transformation', t('Evitar transformación', 'Avoid transformation')],
        ]) +
          field(
            'preferred',
            t('ID de transformación para la preferencia', 'Transformation ID for preference'),
          ) +
          select('constraint', t('Restricción', 'Constraint'), [
            ['', '—'],
            ['require_transformation', t('Exigir transformación', 'Require transformation')],
            ['forbid_transformation', t('Excluir transformación', 'Exclude transformation')],
          ]) +
          field(
            'restricted',
            t('ID de transformación restringida', 'Constrained transformation ID'),
          ),
        t('Ordenar candidatas admisibles', 'Rank admissible candidates'),
      ) +
        (result?.results
          ? table(
              [
                t('Candidata', 'Candidate'),
                t('Admisibilidad', 'Eligibility'),
                t('Posición', 'Rank'),
                t('Fundamento', 'Rationale'),
              ],
              result.results.map((item) => [
                item.candidate_id,
                displayCode(item.eligibility),
                item.rank ?? '—',
                item.explanation ?? item.violated_constraints.join(', '),
              ]),
            )
          : '') +
        (result?.ties?.length
          ? list(
              result.ties.map(
                (group) => `${t('Empate', 'Tie')} ${group.rank}: ${group.candidate_ids.join(', ')}`,
              ),
            )
          : '') +
        resultOr(result, t('Configuración y resultados', 'Configuration and results')),
      open,
    );
  }

  function evaluation(state, result, i) {
    const alternatives = refOptions(state.alternatives);
    const current = state.evaluations.filter((row) => row.cycleId === state.activeCycle);
    const optionsInCycle = state.alternatives.filter(
      ({ cycleId }) => cycleId === state.activeCycle,
    );
    const optionEntries = refOptions(optionsInCycle);
    const left = optionsInCycle.find(({ id }) => id === i.evaluationLeft) ?? optionsInCycle[0];
    const right =
      optionsInCycle.find(({ id }) => id === i.evaluationRight) ??
      optionsInCycle.find(({ id }) => id !== left?.id);
    const fictional = state.templateId === 'CLINIC-001';
    const criteria = [
      ...new Set([
        ...(fictional
          ? t(
              ['Demoras', 'Prioridad a tiempo', 'Carga de trabajo', 'Equidad y cobertura'],
              ['Delays', 'Priority on time', 'Workload', 'Equity and coverage'],
            )
          : []),
        ...current.flatMap((record) => record.criteria.map(({ criterion }) => criterion)),
      ]),
    ];
    const inspected = optionsInCycle.find(({ id }) => id === i.evaluationOption) ?? left;
    const compared = [left, right]
      .filter(Boolean)
      .filter((option, index, pair) => index === 0 || option.id !== pair[0].id);
    const designComparison = {
      O0: [
        t('Establecer línea base', 'Establish a baseline'),
        t('Medir la prioridad vigente', 'Measure current priority'),
        t('Sin medición comparable', 'No comparable measure'),
        t('Sin determinar', 'Undetermined'),
      ],
      O1: [
        t('Hipótesis de menos demoras', 'Hypothesis of fewer delays'),
        t('Salvaguarda: mantener la prioridad', 'Safeguard: maintain priority'),
        t('Riesgo de aumento de carga', 'Risk of increased workload'),
        t('Sin determinar', 'Undetermined'),
      ],
    };
    const cell = (option, criterion, rowNumber) => {
      const row = current.findLast(
        (record) =>
          record.alternativeId === option.id &&
          record.criteria.some((item) => item.criterion === criterion),
      );
      const observation = row?.criteria.find((item) => item.criterion === criterion);
      const label = observation
        ? t('Revisar observación', 'Review observation')
        : t('Añadir observación', 'Add observation');
      const design = fictional && designComparison[option.id]?.[rowNumber];
      return `<td>
        ${
          observation
            ? `<strong>${escape(observation.observation)} ${escape(observation.unit)}</strong>
        <p>${escape(observation.observer)} · ${escape(observation.context)}</p>
        <p>${escape(displayCode(state.validity[row.id] ?? row.status))}</p>`
            : `<p>${t('Sin observación', 'No observation')}</p>
            ${design ? `<p class="pt4-matrix-design">${escape(design)}</p>` : ''}`
        }
        ${instrumentEditor(label, 'evaluate', `criterion-${escape(option.id)}-${rowNumber}`, `data-code="${escape(option.id)}" data-criterion="${escape(criterion)}" data-editor-title="${escape(l(option.title) + ' · ' + criterion)}"`)}
      </td>`;
    };
    const matrix = compared.length
      ? `
      ${
        criteria.length
          ? `<div class="table-wrap pt4-evaluation-matrix" tabindex="0" role="region" aria-label="${t('Matriz de observaciones', 'Observation matrix')}"><table>
        <caption>${t('Matriz de observaciones por criterio', 'Observation matrix by criterion')}</caption>
        <thead><tr><th scope="col">${t('Criterio', 'Criterion')}</th>${compared.map((option) => `<th scope="col">${button((fictional && /^O\d$/.test(option.id) ? option.id + ' · ' : '') + l(option.title), 'evaluationOption', `data-code="${escape(option.id)}" aria-pressed="${option === inspected}"`)}</th>`).join('')}</tr></thead>
        <tbody>${criteria.map((criterion, index) => `<tr><th scope="row">${escape(criterion)}</th>${compared.map((option) => cell(option, criterion, index)).join('')}</tr>`).join('')}</tbody>
        </table></div>`
          : `<p>${t('Añade una observación para empezar la comparación por criterio.', 'Add an observation to start the criterion-by-criterion comparison.')}</p>`
      }
       ${fictional ? `<p>${t('Las propuestas O0–O4 se comparan como opciones de diseño. A5 conserva las observaciones ficticias posteriores y sus límites.', 'O0–O4 are compared as design options. A5 keeps the later fictional observations and their limitations.')}</p>` : ''}
    `
      : `<p class="pt4-empty">${t('Registra una alternativa para comparar sus criterios y su evidencia.', 'Record an alternative to compare its criteria and evidence.')}</p>`;
    const actions = `<div class="pt4-v00-tools">
      ${instrumentEditor(t('Añadir alternativa', 'Add alternative'), 'VAPI05', 'alternative')}
      ${inspected ? instrumentEditor(t('Añadir criterio', 'Add criterion'), 'evaluate', 'criterion-add', `data-code="${escape(inspected.id)}"`) : ''}
      ${inspected ? `<span class="pt4-v00-tag">${escape(l(inspected.title))}</span>` : ''}
    </div>`;
    const comparison = state.alternatives.length
      ? `<div class="pt4-alternatives" data-alternative-comparison>${state.alternatives
          .filter((option) => option.id === inspected?.id)
          .map((option) => {
            const assessments = current.filter((row) => row.alternativeId === option.id);
            const hypotheses = state.hypotheses.filter((item) => item.alternativeId === option.id);
            const evidence = hypotheses
              .map((item) => {
                const records = state.evidence.filter((record) => record.hypothesisId === item.id);
                const opposed =
                  records.some((record) => record.direction === 'supports') &&
                  records.some((record) => record.direction === 'contradicts');
                const conflict = opposed
                  ? `<p data-evidence-conflict>${escape(l(item.statement))} · ${t('Evidencias a favor y en contra. Revisa sus contextos y límites.', 'Evidence for and against. Review its contexts and limitations.')}</p>`
                  : '';
                return (
                  conflict +
                  detail(
                    l(item.statement),
                    `<p>${escape(l(item.mechanism))}</p><p>${escape(l(item.test))}</p>` +
                      (records.length
                        ? recordList(records, [
                            ['statement', t('Evidencia A5', 'A5 evidence')],
                            ['direction', t('Relación', 'Relationship')],
                            ['source', t('Fuente', 'Source')],
                            ['context', t('Contexto', 'Context')],
                            ['method', t('Método', 'Method')],
                            ['limitations', t('Límites', 'Limitations')],
                          ])
                        : `<p>${t('Aún sin evidencia vinculada.', 'No linked evidence yet.')}</p>`),
                    opposed,
                  )
                );
              })
              .join('');
            return `<section><h5>${escape(l(option.title))}</h5><p>${escape(l(option.description))}</p>
        ${
          assessments.length
            ? assessments
                .map(
                  (row) =>
                    `<p data-evaluation-status="${escape(state.validity[row.id] ?? row.status)}"><strong>${escape(displayCode(state.validity[row.id] ?? row.status))}</strong> · ${escape(row.rationale)}</p>` +
                    table(
                      [
                        t('Criterio', 'Criterion'),
                        t('Observación', 'Observation'),
                        t('Unidad', 'Unit'),
                        t('Perspectiva', 'Perspective'),
                      ],
                      row.criteria.map((item) => [
                        item.criterion,
                        item.observation,
                        item.unit,
                        `${item.observer} · ${item.context}`,
                      ]),
                    ),
                )
                .join('')
            : `<p>${t('Sin evaluación en el ciclo actual.', 'No assessment in the current cycle.')}</p>`
        }
          ${evidence || `<p>${t('Sin evidencia vinculada a esta alternativa.', 'No evidence is linked to this alternative.')}</p>`}</section>`;
          })
          .join('')}</div>`
      : `<p>${t('Registra criterios y evidencia para comparar alternativas.', 'Record criteria and evidence to compare alternatives.')}</p>`;
    const choices = optionsInCycle.length
      ? `<section class="pt4-v00-panel">
          <h5>${t('Alternativas disponibles', 'Available alternatives')}</h5>
          <div class="pt4-v00-tools">${optionsInCycle
            .map((option) =>
              button(
                l(option.title),
                'evaluationOption',
                `data-code="${escape(option.id)}" aria-pressed="${option === inspected}"`,
              ),
            )
            .join('')}</div>
        </section>`
      : '';
    const inspector =
      contextCard(t('Alternativa en contexto', 'Alternative in context'), comparison) +
      contextCard(
        t('Evidencia transversal', 'Shared evidence'),
        `<p>${t('Consulta el fundamento, la procedencia y la evidencia en contra en A5.', 'Inspect the rationale, provenance and counterevidence in A5.')}</p>`,
        button(t('Evidencias A5', 'A5 evidence'), 'artifactOpen', 'data-code="A5"'),
      ) +
      contextCard(
        t('Decisión', 'Decision'),
        `<p>${t('Registra la elección, el aplazamiento o la renuncia. La decisión de diseño mantiene separados los permisos.', 'Record a choice, deferral or decision to stop. A design decision keeps permissions separate.')}</p>`,
        instrumentEditor(
          t('Registrar decisión', 'Record decision'),
          'VAPI09',
          'decision',
          inspected ? `data-code="${escape(inspected.id)}"` : '',
        ),
      );
    const surface =
      actions +
      matrix +
      choices +
      (left
        ? detail(
            t('Configurar la pareja de comparación', 'Configure the comparison pair'),
            `      <div class="pt4-v00-tools">
        ${select('evaluationLeft', t('Primera alternativa', 'First alternative'), optionEntries, left.id)}
        ${optionsInCycle.length > 1 ? select('evaluationRight', t('Segunda alternativa', 'Second alternative'), optionEntries, right.id) : ''}
      </div>
`,
          )
        : '') +
      `<p>${t('Contrasta las ventajas, los riesgos y los compromisos por criterio. Revisa si coinciden unidad, contexto y observador antes de comparar. La preferencia computacional tampoco concede autorización.', 'Review benefits, risks, and trade-offs criterion by criterion. Check whether unit, context and observer match before comparing. Computational preference does not grant authorisation.')}</p>` +
      (result
        ? detail(
            t('Preferencias computacionales', 'Computational preferences'),
            ranking(result, true),
          )
        : '') +
      detail(
        t('Alternativas, hipótesis y evidencia', 'Alternatives, hypotheses and evidence'),
        form(
          'VAPI05',
          field('title', t('Alternativa', 'Alternative'), '', 'text', true) +
            text('description', t('Propuesta y límites', 'Proposal and limits'), '', true),
          t('Registrar alternativa', 'Record alternative'),
        ) +
          form(
            'VAPI06',
            select(
              'alternativeId',
              t('Alternativa relacionada', 'Related alternative'),
              alternatives,
            ) +
              field('statement', t('Hipótesis', 'Hypothesis'), '', 'text', true) +
              text('mechanism', t('Mecanismo', 'Mechanism'), '', true) +
              text('test', t('Cómo contrastarla', 'How to test it'), '', true),
            t('Registrar hipótesis', 'Record hypothesis'),
          ) +
          form(
            'VAPI07',
            select('hypothesisId', t('Hipótesis relacionada', 'Related hypothesis'), [
              ['', '—'],
              ...refOptions(state.hypotheses, 'statement'),
            ]) +
              field('statement', t('Evidencia', 'Evidence'), '', 'text', true) +
              field('source', t('Fuente', 'Source'), '', 'text', true) +
              field('context', t('Contexto', 'Context'), '', 'text', true) +
              field('method', t('Método', 'Method'), '', 'text', true) +
              text('limitations', t('Limitaciones', 'Limitations'), '', true) +
              select(
                'nature',
                t('Naturaleza', 'Nature'),
                epistemic.map((code) => [code, displayCode(code)]),
                'reported',
              ) +
              select('direction', t('Relación con hipótesis', 'Effect on hypothesis'), [
                ['supports', t('Apoya', 'Supports')],
                ['contradicts', t('Contradice', 'Contradicts')],
                ['uncertain', t('Incierta', 'Uncertain')],
              ]),
            t('Registrar en A5', 'Record in A5'),
          ) +
          recordList(state.alternatives, [
            ['title', t('Alternativa', 'Alternative')],
            ['description', t('Descripción', 'Description')],
          ]) +
          recordList(state.evidence, [
            ['statement', t('Evidencia', 'Evidence')],
            ['direction', t('Relación', 'Relationship')],
            ['source', t('Fuente', 'Source')],
          ]),
      ) +
      detail(
        t('Evaluación multidimensional', 'Multidimensional evaluation'),
        form(
          'evaluate',
          select('alternativeId', t('Alternativa', 'Alternative'), alternatives) +
            [0, 1, 2]
              .map(
                (index) =>
                  `<fieldset><legend>${t('Criterio', 'Criterion')} ${index + 1}</legend>` +
                  field('criterion' + index, t('Criterio', 'Criterion'), '', 'text', index === 0) +
                  field(
                    'observation' + index,
                    t('Observación', 'Observation'),
                    '',
                    'text',
                    index === 0,
                  ) +
                  field('unit' + index, t('Unidad', 'Unit'), '', 'text', index === 0) +
                  field('context' + index, t('Contexto', 'Context'), '', 'text', index === 0) +
                  field('observer' + index, t('Observador', 'Observer'), '', 'text', index === 0) +
                  '</fieldset>',
              )
              .join('') +
            text('rationale', t('Fundamento y límites', 'Rationale and limits'), '', true) +
            `<label class="pt4-inline"><input type="checkbox" name="abstain"> ${t('Abstenerse', 'Abstain')}</label>`,
          t('Registrar evaluación', 'Record evaluation'),
        ) +
          table(
            [
              t('Criterio', 'Criterion'),
              t('Observación', 'Observation'),
              t('Unidad', 'Unit'),
              t('Contexto', 'Context'),
              t('Observador', 'Observer'),
              t('Estado', 'Status'),
            ],
            state.evaluations.flatMap((item) =>
              item.criteria.map((row) => [
                row.criterion,
                row.observation,
                row.unit,
                row.context,
                row.observer,
                displayCode(state.validity[item.id] ?? item.status),
              ]),
            ),
          ),
      ) +
      detail(
        t('Decisión y autorización', 'Decision and authorisation'),
        form(
          'VAPI09',
          select('alternativeId', t('Alternativa', 'Alternative'), [['', '—'], ...alternatives]) +
            select('conclusion', t('Conclusión', 'Conclusion'), [
              ['select', t('Seleccionar', 'Select')],
              ['test', t('Diseñar prueba', 'Design a test')],
              ['investigate', t('Investigar', 'Investigate')],
              ['reformulate', t('Reformular', 'Reframe')],
              ['defer', t('Aplazar', 'Defer')],
              ['stop', t('No continuar', 'Stop')],
            ]) +
            field('authority', t('Quién decide', 'Decision authority'), '', 'text', true) +
            field('scope', t('Alcance', 'Scope'), '', 'text', true) +
            (state.evidence.length
              ? `<fieldset><legend>${t('Evidencias A5 que fundamentan la decisión', 'A5 evidence behind the decision')}</legend>${state.evidence
                  .map(
                    (item) =>
                      `<label class="pt4-inline"><input type="checkbox" name="evidenceIds" value="${escape(item.id)}"> ${escape(l(item.statement))} · ${escape(displayCode(item.direction))}</label>`,
                  )
                  .join('')}</fieldset>`
              : '') +
            text('rationale', t('Fundamento', 'Rationale'), '', true),
          t('Registrar decisión', 'Record decision'),
        ) +
          (fictional
            ? `<p>${t('Autorización de ejecución pendiente. El caso ficticio admite decisiones de diseño.', 'Authorisation to run remains pending. Design decisions can be recorded for this fictional case.')}</p>`
            : form(
                'VAPI10',
                select(
                  'decisionId',
                  t('Decisión', 'Decision'),
                  refOptions(state.decisions, 'scope'),
                ) +
                  select('permission', t('Permiso explícito', 'Explicit permission'), [
                    ['design', t('Diseñar', 'Design')],
                    ['prepare', t('Preparar', 'Prepare')],
                    ['execute', t('Ejecutar', 'Execute')],
                    ['revoke', t('Revocar', 'Revoke')],
                  ]) +
                  select('revokesId', t('Autorización a revocar', 'Authorisation to revoke'), [
                    ['', '—'],
                    ...refOptions(state.authorizations, 'permission'),
                  ]) +
                  field('authority', t('Autoridad', 'Authority'), '', 'text', true) +
                  field('scope', t('Alcance', 'Scope'), '', 'text', true) +
                  field(
                    'resources',
                    t('Recursos y condiciones', 'Resources and conditions'),
                    '',
                    'text',
                    true,
                  ) +
                  field('safeguards', t('Salvaguardas', 'Safeguards'), '', 'text', true) +
                  field('validUntil', t('Válida hasta', 'Valid until'), '', 'date', true),
                t('Registrar autorización', 'Record authorisation'),
              )) +
          recordList(state.decisions, [
            ['id', 'ID'],
            ['scope', t('Alcance', 'Scope')],
            ['conclusion', t('Conclusión', 'Conclusion')],
          ]) +
          recordList(state.authorizations, [
            ['scope', t('Alcance', 'Scope')],
            ['permission', t('Permiso', 'Permission')],
            ['authority', t('Autoridad', 'Authority')],
            ['validUntil', t('Válida hasta', 'Valid until')],
            ['safeguards', t('Salvaguardas', 'Safeguards')],
          ]),
      );
    return { surface, inspector };
  }

  function traceSummary(state, trace, i, interactive = false) {
    const blocked = trace.blocked_step;
    const steps = blocked
      ? [...trace.steps, { ...blocked, state_before: trace.final_state }]
      : trace.steps;
    const key = (step) => trace.execution_id + ':' + step.index;
    const selected = steps.find((step) => key(step) === i.traceStep) ?? steps.at(-1);
    const transformation = (index) => trace.transformation_ids?.[index - 1];
    const label = (step) =>
      step.reason
        ? `${graphValueName(transformation(step.index) ?? step.transition_id, state)} · ×`
        : `${step.state_before} → ${step.state_after}`;
    const detailText = !selected
      ? ''
      : selected.reason
        ? `${displayCode(selected.reason)}${selected.required_transition_id ? ' · ' + graphValueName(selected.required_transition_id, state) : ''}`
        : t(
            'Paso registrado por el motor de simulación.',
            'Step recorded by the simulation engine.',
          );
    return `<section class="pt4-trace" data-trace-status="${escape(trace.status)}">
      <h5${interactive ? ' role="status"' : ''}>${escape(displayCode(trace.status))} · ${t('Estado final', 'Final state')} ${escape(trace.final_state)}</h5>
      <p class="pt4-v00-caption">${escape(scenarioName(trace.scenario_id, state))} · ${t('Estado inicial', 'Initial state')} <strong>${escape(trace.initial_state)}</strong></p>
      <ol class="pt4-trace-steps">${steps
        .map(
          (step) =>
            `<li${step.reason ? ' data-first-blocked' : ''}>${
              interactive
                ? button(
                    label(step),
                    'traceStep',
                    `data-code="${escape(key(step))}" aria-pressed="${selected === step}"`,
                  )
                : escape(label(step))
            }${step.reason ? ` <span>${escape(displayCode(step.reason))}</span>` : ''}</li>`,
        )
        .join('')}</ol>
      ${interactive && selected ? `<p class="pt4-v00-caption" data-trace-selected>${escape(label(selected))} · ${escape(detailText)}</p>` : ''}
      ${
        blocked
          ? `<p>${t('La simulación se detuvo en el primer bloqueo. Los pasos posteriores quedaron sin ejecutar.', 'The simulation stopped at the first blocker. Later steps remain unexecuted.')}</p>
        ${list(
          trace.submitted_transition_ids
            .slice(blocked.index)
            .map((id) => t('Sin ejecutar', 'Not run') + ' · ' + graphValueName(id, state)),
        )}
      `
          : ''
      }
      ${technical(
        detail(
          t('Procedencia de la traza', 'Trace provenance'),
          table(
            [t('Campo', 'Field'), t('Valor', 'Value')],
            [
              [t('Ejecución', 'Execution'), trace.execution_id],
              [t('Escenario', 'Scenario'), trace.scenario_id],
              [t('Motor', 'Engine'), trace.engine_version],
              [t('Huella del modelo', 'Model fingerprint'), trace.input_sha256],
              [t('Huella de la traza', 'Trace fingerprint'), trace.trace_sha256],
            ],
          ),
        ),
      )}
    </section>`;
  }

  function realization(state, result, i, local) {
    const savedTrace = result?.trace_schema ? result : null;
    const trace = local.simulation ?? savedTrace;
    const comparison = Array.isArray(result)
      ? `<div class="pt4-pair" data-trace-comparison>${result
          .map(
            (item) =>
              `<section>${traceSummary(state, item.trace, i)}
      ${
        item.outcomes.length
          ? recordList(item.outcomes, [
              ['value', t('Resultado', 'Outcome')],
              ['unit', t('Unidad', 'Unit')],
              ['source', t('Fuente', 'Source')],
            ])
          : `<p>${t('Sin resultado registrado', 'No outcome recorded')}</p>`
      }
      ${recordList(item.assessments, [
        ['observer', t('Observador', 'Observer')],
        ['context', t('Contexto', 'Context')],
        ['criterion', t('Criterio', 'Criterion')],
      ])}</section>`,
          )
          .join('')}</div>`
      : '';
    const availableSteps =
      i.sequenceSource === 'TGCV_TRANSFORMATION_GRAPH'
        ? (local.graph?.mappings ?? []).map((item) => [
            item.tgcv_transformation_id,
            item.tgcv_transformation_id,
          ])
        : (state.model?.transitions ?? []).map((item) => [
            item.id,
            graphTransitionName(item, state),
          ]);
    const staged = i.sequenceSteps ?? [];
    const fictional = state.templateId === 'CLINIC-001';
    const latestPlan = state.plans.findLast(
      (item) => item.cycleId === state.activeCycle && state.validity[item.id] !== 'STALE',
    );
    const examplePlan =
      latestPlan ??
      (fictional
        ? Object.fromEntries(
            Object.entries(clinicPlan).map(([key, pair]) => [key, pair[languageIndex]]),
          )
        : {});
    const plan = `<section class="pt4-plan-overview" data-plan-overview>
      <header><h5>${fictional ? t('A7 · Propuesta ficticia', 'A7 · Fictional proposal') : t('A7 · Plan', 'A7 · Plan')}</h5>
      ${fictional ? `<p class="pt4-v00-caption">${t('Autorización de ejecución pendiente.', 'Authorisation to run remains pending.')}</p>` : ''}</header>
      ${
        examplePlan.actions
          ? '<div class="pt4-plan-sections">' +
            [
              ['scope', t('Alcance', 'Scope')],
              ['actions', t('Actuaciones', 'Actions')],
              ['responsible', t('Responsable', 'Owner')],
              ['dependencies', t('Dependencias', 'Dependencies')],
              ['resources', t('Recursos', 'Resources')],
              ['safeguards', t('Salvaguardas', 'Safeguards')],
            ]
              .map(
                ([key, title]) => `<section class="pt4-v00-segment">
              <h6>${escape(title)}</h6><p>${escape(examplePlan[key])}</p>
              ${instrumentEditor(t('Editar ', 'Edit ') + title, 'VAPI11', 'plan-' + key, `data-field="${key}"`)}
            </section>`,
              )
              .join('') +
            '</div>'
          : ''
      }
      ${examplePlan.actions ? '' : instrumentEditor(t('Preparar propuesta de plan', 'Prepare a plan proposal'), 'VAPI11', 'plan')}
      </section>`;
    const baseline =
      state.templateId === 'Diamond' && state.model?.scenarios.find(({ id }) => id === 'baseline');
    const presets = baseline
      ? diamondComparison(state.model, 'baseline', 'baseline')
          .reference.trajectories.filter((path) => path.at(-1)?.state === 'D')
          .map((path) =>
            button(
              path.map((step) => step.state).join(' → '),
              'sequencePreset',
              `data-code="${escape(
                path
                  .slice(1)
                  .map(({ transition }) => transition)
                  .join(','),
              )}" aria-pressed="${
                staged.length > 0 &&
                path
                  .slice(1)
                  .map(({ transition }) => transition)
                  .join(',') === staged.join(',')
              }"`,
            ),
          )
          .join('')
      : '';
    const executionPermissions = state.authorizations.filter(
      (item) =>
        item.permission === 'execute' &&
        item.cycleId === state.activeCycle &&
        state.validity[item.id] !== 'STALE' &&
        !state.authorizations.some(({ revokesId }) => revokesId === item.id),
    );
    const focusStep = trace?.steps.find(
      (step) => i.traceStep === trace.execution_id + ':' + step.index,
    );
    const focusBlock =
      trace?.blocked_step &&
      (!i.traceStep?.startsWith(trace.execution_id + ':') ||
        i.traceStep === trace.execution_id + ':' + trace.blocked_step.index);
    const visualization =
      trace && state.model
        ? '<div class="pt4-execution-surface">' +
          (local.simulation
            ? `<p data-trace-preview>${t('Vista previa de simulación. Confirma la secuencia para registrar la traza.', 'Simulation preview. Confirm the sequence to record the trace.')}</p>`
            : '') +
          traceSummary(state, trace, i, true) +
          `<div class="pt4-v00-surface-graph">` +
          stateGraph(state, t('Traza simulada', 'Simulated trace'), trace.scenario_id, {
            path: focusStep
              ? [focusStep.transition_id]
              : trace.steps.map((item) => item.transition_id),
            reached: focusStep
              ? [focusStep.state_before, focusStep.state_after]
              : [trace.initial_state, ...trace.steps.map((item) => item.state_after)],
            blockedTransition: focusBlock ? trace.blocked_step.transition_id : null,
            concise: true,
          }) +
          '</div></div>'
        : '';
    const inspector = trace
      ? contextCard(
          t('Traza', 'Trace'),
          `<p>${escape(displayCode(trace.status))} · ${t('Estado final', 'Final state')} <strong>${escape(trace.final_state)}</strong></p>
          ${focusBlock ? `<p>${escape(displayCode(trace.blocked_step.reason))} · ${escape(graphValueName(trace.blocked_step.transition_id, state))}</p>` : ''}`,
        ) +
        contextCard(
          t('Resultado', 'Outcome'),
          `<p>${t('La simulación aporta una traza sintética. Registrar un resultado y valorarlo son decisiones separadas.', 'The simulation provides a synthetic trace. Recording its outcome and assessing it are separate decisions.')}</p>`,
          button(t('Abrir Valorar', 'Open Assess value'), 'guideWork', 'data-index="5"'),
        ) +
        contextCard(
          t('Plan A7', 'A7 plan'),
          `<p>${t('Actuaciones y condiciones del expediente. Los permisos se registran por separado.', 'Case actions and conditions. Permissions are recorded separately.')}</p>`,
          button(t('Consultar A7', 'Inspect A7'), 'artifactOpen', 'data-code="A7"'),
        )
      : contextCard(
          t('Plan A7', 'A7 plan'),
          `<p>${fictional ? t('Propuesta ficticia. Autorización pendiente.', 'Fictional proposal. Authorisation remains pending.') : t('Consulta las actuaciones y sus condiciones en el expediente.', 'Inspect actions and their conditions in the case records.')}</p>`,
          button(t('Consultar A7', 'Inspect A7'), 'artifactOpen', 'data-code="A7"'),
        );
    const surface =
      (fictional ? plan : '') +
      (state.model && (presets || staged.length)
        ? `<div class="pt4-v00-tools" role="group" aria-label="${t('Secuencias', 'Sequences')}">${presets}
          ${staged.length ? button(t('Simular secuencia', 'Simulate sequence'), 'simulateSteps', 'class="pt4-primary"') : ''}
          </div>`
        : '') +
      (local.computationPending
        ? `<p role="status">${t('Preparando la traza…', 'Preparing the trace…')}</p>`
        : '') +
      visualization +
      (staged.length
        ? detail(
            t('Modificar secuencia preparada', 'Edit prepared sequence'),
            `<ol aria-label="${t('Secuencia preparada', 'Prepared sequence')}">${staged.map((id, index) => `<li>${escape(graphValueName(id, state))} ${button(t('Retirar', 'Remove'), 'removeStep', `data-index="${index}" aria-label="${t('Retirar paso', 'Remove step')} ${index + 1}"`)}</li>`).join('')}</ol>`,
          )
        : '') +
      (comparison
        ? detail(t('Comparar trazas registradas', 'Compare recorded traces'), comparison)
        : '') +
      (availableSteps.length && i.sequenceSource !== 'TGCV_TRANSFORMATION_GRAPH'
        ? `<div class="pt4-v00-tools" aria-label="${t('Añadir pasos desde el modelo', 'Add steps from the model')}">${availableSteps
            .map(([id, label]) => button('+ ' + label, 'sequenceAdd', `data-code="${escape(id)}"`))
            .join('')}</div>`
        : '') +
      detail(
        t('Simulación computacional', 'Computational simulation'),

        `<p>${t('Las secuencias se ejecutan sobre el modelo seleccionado.', 'Sequences run against the selected model.')}</p>` +
          select(
            'sequenceSource',
            t('Origen de la secuencia', 'Sequence source'),
            [
              ['STATE_TRANSITION_GRAPH', t('Estados y transiciones', 'States and transitions')],
              ['TGCV_TRANSFORMATION_GRAPH', t('Transformaciones TGCV', 'TGCV transformations')],
            ],
            i.sequenceSource ?? 'STATE_TRANSITION_GRAPH',
          ) +
          (availableSteps.length
            ? form(
                'appendStep',
                select('step', t('Siguiente paso', 'Next step'), availableSteps),
                t('Añadir paso', 'Add step'),
              )
            : '') +
          (i.sequenceSource === 'TGCV_TRANSFORMATION_GRAPH' && !availableSteps.length
            ? button(t('Consultar transformaciones', 'Inspect transformations'), 'inspect')
            : '') +
          resultOr(result, t('Traza y procedencia', 'Trace and provenance')) +
          (!state.traces.length
            ? `<p class="pt4-empty">${t('Aún no hay ejecuciones. Simula una secuencia sobre un modelo válido para obtener una traza.', 'There are no runs yet. Simulate a sequence on a valid model to obtain a trace.')}</p>`
            : '') +
          form(
            'compareTraces',
            select(
              'left',
              t('Primera ejecución', 'First execution'),
              state.traces.map((item) => [
                item.execution_id,
                `${displayCode(item.status)} · ${item.submitted_transition_ids.join(' → ')}`,
              ]),
            ) +
              select(
                'right',
                t('Segunda ejecución', 'Second execution'),
                state.traces.map((item) => [
                  item.execution_id,
                  `${displayCode(item.status)} · ${item.submitted_transition_ids.join(' → ')}`,
                ]),
                state.traces[1]?.execution_id,
              ),
            t('Comparar ejecuciones', 'Compare executions'),
            state.traces.length >= 2,
          ) +
          form(
            'exportRun',
            select('executionId', t('Ejecución a exportar', 'Execution to export'), [
              ['', '—'],
              ...state.traces.map((item) => [
                item.execution_id,
                `${displayCode(item.status)} · ${item.submitted_transition_ids.join(' → ')}`,
              ]),
            ]),
            t('Exportar paquete de ejecución', 'Export run package'),
          ),
      ) +
      (!fictional ? detail(t('Plan de realización A7', 'A7 delivery plan'), plan) : '') +
      detail(
        fictional
          ? t('Propuesta A7 · piloto ficticio', 'A7 proposal · fictional pilot')
          : t('Plan y realización efectiva', 'Plan and actual delivery'),
        (fictional
          ? `<p>${t('Borrador ilustrativo. La autorización de ejecución está pendiente.', 'Illustrative draft. Authorisation to run remains pending.')}</p>`
          : `<p>${t('El plan se guarda como propuesta A7. Una autorización con el mismo alcance permite documentar una realización efectiva.', 'The plan is saved as an A7 proposal. An authorisation with the same scope permits a record of actual delivery.')}</p>`) +
          form(
            'VAPI11',
            select(
              'decisionId',
              t('Decisión relacionada', 'Related decision'),
              [['', '—'], ...refOptions(state.decisions, 'scope')],
              examplePlan.decisionId,
            ) +
              field('scope', t('Alcance', 'Scope'), examplePlan.scope ?? '', 'text', true) +
              field(
                'responsible',
                t('Responsable', 'Owner'),
                examplePlan.responsible ?? '',
                'text',
                true,
              ) +
              field(
                'resources',
                t('Recursos', 'Resources'),
                examplePlan.resources ?? '',
                'text',
                true,
              ) +
              field(
                'safeguards',
                t('Salvaguardas', 'Safeguards'),
                examplePlan.safeguards ?? '',
                'text',
                true,
              ) +
              text(
                'actions',
                t('Acciones del plan', 'Planned actions'),
                examplePlan.actions ?? '',
                true,
              ) +
              field(
                'dependencies',
                t('Dependencias entre actuaciones', 'Dependencies between actions'),
                examplePlan.dependencies ?? '',
              ),
            t('Guardar propuesta de plan', 'Save proposed plan'),
          ) +
          (!fictional && (!state.plans.length || !executionPermissions.length)
            ? `<p class="pt4-empty">${t('Registra un plan y una autorización explícita de ejecución para documentar una realización efectiva.', 'Record a plan and explicit permission to document actual delivery.')}</p>`
            : '') +
          (fictional
            ? ''
            : form(
                'VAPI12',
                select('planId', t('Plan', 'Plan'), refOptions(state.plans, 'scope')) +
                  select(
                    'authorizationId',
                    t('Autorización de ejecución', 'Execution authorisation'),
                    refOptions(executionPermissions, 'scope'),
                  ) +
                  field('scope', t('Alcance ejecutado', 'Implemented scope'), '', 'text', true) +
                  field('responsible', t('Responsable', 'Owner'), '', 'text', true) +
                  field(
                    'executionDate',
                    t('Fecha de realización', 'Delivery date'),
                    '',
                    'date',
                    true,
                  ) +
                  text(
                    'description',
                    t(
                      'Qué ocurrió y en qué condiciones',
                      'What took place and under which conditions',
                    ),
                    '',
                    true,
                  ),
                t('Registrar realización efectiva', 'Record actual delivery'),
                state.plans.length > 0 && executionPermissions.length > 0,
              )) +
          recordList(state.plans, [
            ['scope', t('Alcance', 'Scope')],
            ['actions', t('Actuaciones', 'Actions')],
            ['responsible', t('Responsable', 'Owner')],
            ['resources', t('Recursos', 'Resources')],
            ['dependencies', t('Dependencias', 'Dependencies')],
            ['safeguards', t('Salvaguardas', 'Safeguards')],
            ['status', t('Estado', 'Status')],
          ]) +
          recordList(state.realizations, [
            ['description', t('Realización', 'Delivery')],
            ['executionDate', t('Fecha', 'Date')],
          ]),
      );
    return { surface, inspector };
  }

  function valuation(state, i, local) {
    const observerNames = [...new Set(state.assessments.map((item) => item.observer))];
    const perspective = i.perspective ?? '';
    const criteria = [...new Set(state.assessments.map((item) => item.criterion))];
    const criterion = i.assessmentCriterion ?? '';
    const assessments = state.assessments.filter(
      (item) =>
        (!perspective || item.observer === perspective) &&
        (!criterion || item.criterion === criterion),
    );
    const executions = [
      ...state.traces
        .filter((item) => item.status === 'COMPLETED')
        .map((item) => [item.execution_id, item.submitted_transition_ids.join(' → ')]),
      ...refOptions(state.realizations, 'description'),
    ];
    const outcomes = refOptions(state.outcomes, 'value');
    const reference =
      state.outcomes.find(({ id }) => id === i.outcomeReference) ?? state.outcomes[0];
    const alternative =
      state.outcomes.find(({ id }) => id === i.outcomeAlternative) ?? state.outcomes[1];
    const describe = (item, title) => {
      const records = assessments.filter(({ outcome_id }) => outcome_id === item.id);
      const related = state.traces.find(({ execution_id }) => execution_id === item.execution_id);
      return `<section><h5>${title}</h5>
      <p><strong>${escape(item.value)} ${escape(item.unit)}</strong> · ${escape(displayCode(item.nature))}${related ? ' · ' + escape(scenarioName(related.scenario_id, state)) : ''}</p>
      ${detail(
        t('Fecha, fuente e incertidumbre', 'Date, source and uncertainty'),
        recordList(
          [item],
          [
            ['observedAt', t('Fecha', 'Date')],
            ['source', t('Fuente', 'Source')],
            ['uncertainty', t('Incertidumbre', 'Uncertainty')],
          ],
        ),
      )}
      ${
        records.length
          ? recordList(records, [
              ['criterion', t('Dimensión o criterio', 'Dimension or criterion')],
              ['observer', t('Observador', 'Observer')],
              ['context', t('Contexto', 'Context')],
              ['rule', t('Regla', 'Rule')],
              ['rationale', t('Interpretación y límites', 'Interpretation and limitations')],
            ])
          : `<p>${t('Sin valoración para la perspectiva seleccionada.', 'No assessment for the selected perspective.')}</p>`
      }
      ${instrumentEditor(t('Valorar resultado', 'Assess outcome'), 'VAPI14', 'assessment-' + escape(item.id), `data-code="${escape(item.id)}"`)}
      </section>`;
    };
    const sharedContext =
      reference &&
      alternative &&
      reference.unit === alternative.unit &&
      assessments.some(
        (left) =>
          left.outcome_id === reference.id &&
          assessments.some(
            (right) =>
              right.outcome_id === alternative.id &&
              right.criterion === left.criterion &&
              right.observer === left.observer &&
              right.context === left.context &&
              right.rule === left.rule,
          ),
      );
    const outcomeComparison = reference
      ? (alternative
          ? `<div class="pt4-graph-toolbar">${select('outcomeReference', t('Resultado de referencia', 'Reference outcome'), outcomes, reference.id)}
          ${select('outcomeAlternative', t('Resultado alternativo', 'Alternative outcome'), outcomes, alternative.id)}</div>`
          : '') +
        `<div class="pt4-pair" data-outcome-comparison>${describe(reference, alternative ? t('Referencia', 'Reference') : t('Resultado registrado', 'Recorded outcome'))}
        ${alternative ? describe(alternative, t('Alternativa', 'Alternative')) : ''}</div>` +
        (alternative && !sharedContext
          ? `<p data-outcomes-incomparable>${t('Falta una base comparable de unidad, criterio, observador, contexto y regla. Conserva las valoraciones por separado.', 'No shared unit, criterion, observer, context and rule has been recorded. Keep the assessments separate.')}</p>`
          : '')
      : '';
    const fictional = state.templateId === 'CLINIC-001';
    const recent = local.currentOutcomes.filter((trace) => trace.scenario_id === i.scenario);
    const syntheticProposal = recent.length
      ? `<section class="pt4-outcome-proposals"><h5>${t('Resultados de simulación', 'Simulation outcomes')}</h5>
        ${recent
          .map((trace) => {
            const outcome = syntheticOutcome(trace, t);
            return `<article data-synthetic-proposal>
        <div class="pt4-outcome-heading"><strong>${escape(outcome.value)}</strong>
          <div>${t('Resultado sintético', 'Synthetic outcome')}<small>${escape(trace.submitted_transition_ids.map((id) => graphValueName(id, state)).join(' · '))}</small></div>
        </div>
        <dl class="pt4-outcome-facts">
        ${[
          [t('Resultado', 'Outcome'), outcome.value],
          [t('Unidad', 'Unit'), outcome.unit],
          [t('Escenario', 'Scenario'), scenarioName(trace.scenario_id, state)],
          [t('Fecha propuesta', 'Proposed date'), outcome.observedAt, 'data-outcome-date'],
          [t('Fuente', 'Source'), outcome.source, 'data-outcome-source'],
          [t('Incertidumbre', 'Uncertainty'), outcome.uncertainty, 'data-outcome-uncertainty'],
        ]
          .map(
            ([label, fact, attr]) =>
              `<div><dt>${label}</dt><dd ${attr ?? ''}>${escape(fact)}</dd></div>`,
          )
          .join('')}
        </dl>
        ${detail(t('Procedencia de la traza', 'Trace provenance'), `<p><code>${escape(trace.trace_sha256)}</code></p>`)}
        ${instrumentEditor(
          t('Revisar y registrar resultado sintético', 'Review and record synthetic outcome'),
          'VAPI13',
          `outcome-${escape(trace.execution_id)}`,
          `data-code="${escape(trace.execution_id)}"`,
        )}</article>`;
          })
          .join('')}</section>`
      : '';
    const learningActions = learningSections(state, currentCycle(state), 'learning-', false);
    const inspector =
      contextCard(
        'A8',
        learningActions,
        button(t('Revisar borrador A8', 'Review A8 draft'), 'artifactOpen', 'data-code="A8"'),
      ) +
      contextCard(
        t('Siguiente actuación', 'Next action'),
        `<p>${t('Revisa la evidencia disponible y conserva las preguntas abiertas.', 'Review available evidence and retain open questions.')}</p>`,
        button(t('Volver a SENSE', 'Return to SENSE'), 'phase', 'data-index="1"'),
      );
    const surface =
      (fictional ? clinicIndicators(true, state, i) : syntheticProposal) +
      (!fictional && !recent.length && !state.outcomes.length
        ? `<p class="pt4-empty">${t('No hay resultados registrados. Registra el resultado de una simulación completada o una realización autorizada para poder valorarlo.', 'There are no recorded outcomes. Record the outcome of a completed simulation or authorised delivery to assess it.')}</p>`
        : '') +
      (observerNames.length
        ? '<div class="pt4-v00-tools">' +
          select(
            'perspective',
            t('Perspectiva', 'Perspective'),
            [['', t('Todos los observadores', 'All observers')], ...observerNames],
            perspective,
          ) +
          select(
            'assessmentCriterion',
            t('Criterio', 'Criterion'),
            [['', t('Todos los criterios', 'All criteria')], ...criteria],
            criterion,
          ) +
          '</div>'
        : '') +
      outcomeComparison +
      (!fictional && !recent.length
        ? button(t('Abrir Realizar', 'Open Realize'), 'guideWork', 'data-index="4"')
        : '') +
      detail(
        t('Resultados y valor contextual', 'Outcomes and contextual value'),
        form(
          'VAPI13',
          select(
            'execution_id',
            t('Ejecución o realización completada', 'Completed run or delivery'),
            executions,
          ) +
            field('value', t('Resultado registrado', 'Recorded outcome'), '', 'text', true) +
            field('unit', t('Unidad', 'Unit'), '', 'text', true) +
            field('observedAt', t('Fecha', 'Date'), '', 'date', true) +
            field('source', t('Fuente', 'Source'), '', 'text', true) +
            text('uncertainty', t('Incertidumbre', 'Uncertainty'), '', true),
          t('Registrar resultado', 'Record outcome'),
          executions.length > 0,
        ) +
          (state.assessments.length
            ? ''
            : `<p>${displayCode('NOT_ASSESSED')} · ${t('La valoración requiere evidencia, contexto y criterio explícito.', 'Assessment requires evidence, context and an explicit criterion.')}</p>`) +
          form(
            'VAPI14',
            select(
              'outcome_id',
              t('Resultado relacionado', 'Related outcome'),
              refOptions(state.outcomes, 'value'),
            ) +
              field('observer', t('Observador', 'Observer'), '', 'text', true) +
              field('criterion', t('Criterio', 'Criterion'), '', 'text', true) +
              field('context', t('Contexto', 'Context'), '', 'text', true) +
              field('rule', t('Regla de valoración', 'Assessment rule'), '', 'text', true) +
              text(
                'rationale',
                t('Justificación y límites', 'Rationale and limitations'),
                '',
                true,
              ),
            t('Registrar valoración', 'Record assessment'),
            state.outcomes.length > 0,
          ) +
          recordList(state.outcomes, [
            ['value', t('Resultado', 'Outcome')],
            ['unit', t('Unidad', 'Unit')],
            ['nature', t('Naturaleza', 'Nature')],
          ]) +
          recordList(state.assessments, [
            ['criterion', t('Criterio', 'Criterion')],
            ['context', t('Contexto', 'Context')],
            ['observer', t('Observador', 'Observer')],
            ['rationale', t('Justificación', 'Rationale')],
          ]),
        i.depth !== 'essential' && state.templateId !== 'CLINIC-001',
      ) +
      detail(
        t('Aprendizaje y renovación', 'Learning and renewal'),
        `<p>${t('Documenta efectos previstos, imprevistos o distribuidos entre observadores junto con lo que queda por comprobar.', 'Record expected, unexpected or distributed effects across observers and what remains to be checked.')}</p>` +
          learningForm() +
          form(
            'renew',
            select(
              'learningId',
              t('Aprendizaje de origen', 'Source learning'),
              refOptions(
                state.learning.filter((item) => item.cycleId === state.activeCycle),
                'finding',
              ),
            ) +
              text(
                'capabilities',
                t('Capacidades a incorporar, una por línea', 'Capabilities to add, one per line'),
              ),
            t('Abrir nuevo ciclo', 'Start a new cycle'),
          ) +
          list(
            state.cycles.map(
              (cycle) =>
                `${cycle.id.slice(0, 8)} · ${cycle.capabilities.map((item) => item.text).join(', ')}`,
            ),
          ),
      );
    return { surface, inspector };
  }

  function chainStages(state, interaction, local) {
    const scenario = interaction.scenario;
    const valid = Object.values(state.computations).filter(
      (item) => item.scenario === scenario && state.validity[item.id] !== 'STALE',
    );
    const data = (id) => valid.findLast((item) => item.kind === id)?.output;
    const exploration = data('FCAPI11');
    const trace = state.traces.findLast(
      (item) =>
        item.scenario_id === scenario &&
        state.traceContexts?.[item.execution_id] === resultContext(state, 'FCAPI13', scenario),
    );
    const historical = state.traces.some((item) => item.scenario_id === scenario);
    const outcome =
      trace && state.outcomes.findLast((item) => item.execution_id === trace.execution_id);
    const assessment =
      outcome && state.assessments.findLast((item) => item.outcome_id === outcome.id);
    const audit = state.packages.findLast(
      (item) =>
        item.status === 'EXPORTED' &&
        item.package?.scenario_id === scenario &&
        item.context === resultContext(state, 'FCAPI16', scenario),
    );
    const evidence = [
      [
        t('Sistema y contexto', 'System and context'),
        state.model && state.modelRevision ? 'AVAILABLE' : 'NOT_RUN',
        0,
      ],
      [
        t('Transformaciones y relaciones', 'Transformations and relations'),
        local.graph?.mappings.length || exploration?.tgcv ? 'AVAILABLE' : 'NOT_RUN',
        0,
        'tgcv',
      ],
      [
        t('Accesibilidad operativa', 'Operational accessibility'),
        local.access ? 'COMPLETED' : 'NOT_RUN',
        2,
        'access',
      ],
      [
        t('Referencia e intervención', 'Baseline and intervention'),
        state.scenarioParents[scenario] ? 'AVAILABLE' : 'NOT_RUN',
        1,
      ],
      [
        t('Cambio de alcanzabilidad', 'Reachability change'),
        data('FCAPI10') ? 'COMPLETED' : 'NOT_RUN',
        1,
      ],
      [
        t('Trayectorias posibles', 'Possible trajectories'),
        exploration?.trajectories
          ? exploration.trajectories.truncated
            ? 'TRUNCATED'
            : 'COMPLETED'
          : 'NOT_RUN',
        2,
        'paths',
      ],
      [
        t('Ejecución de secuencia', 'Sequence execution'),
        trace?.status ?? (historical ? 'HISTORICAL' : 'NOT_RUN'),
        4,
      ],
      [t('Resultados', 'Outcomes'), outcome ? 'AVAILABLE' : 'NOT_RUN', 5],
      [
        t('Valoración por observador y contexto', 'Observer-contextual assessment'),
        assessment ? 'ASSESSED' : 'NOT_ASSESSED',
        5,
      ],
      [t('Auditoría y exportación', 'Audit and export'), audit ? 'EXPORTED' : 'NOT_RUN', 4],
    ];
    return detail(
      t('Etapas de cálculo', 'Calculation stages'),
      `<ol data-chain-stages class="pt4-chain">${evidence
        .map(
          ([label, code, instrument, view]) =>
            `<li>${button(label, 'chain', `data-index="${instrument}" ${view ? `data-view="${view}"` : ''}`)}<span>${escape(displayCode(code))}</span></li>`,
        )
        .join('')}</ol>`,
    );
  }

  function packageSummary(entry) {
    const pkg = entry.package ?? entry;
    return table(
      [t('Campo', 'Field'), t('Valor', 'Value')],
      [
        [t('Estado', 'Status'), displayCode(entry.status ?? 'AVAILABLE')],
        [t('Formato', 'Format'), pkg.package_version ?? '—'],
        [t('Etapa', 'Stage'), displayCode(pkg.package_stage ?? '—')],
        [t('Perfil', 'Profile'), pkg.input?.rule_profile?.type ?? '—'],
        [
          t('Motor o adaptador', 'Engine or adapter'),
          entry.adapter ?? pkg.result?.engine_version ?? '—',
        ],
        [t('Huella del paquete', 'Package fingerprint'), pkg.package_sha256 ?? '—'],
        [t('Diagnóstico', 'Diagnostic'), displayCode(entry.reason ?? entry.diagnostics ?? '—')],
        [t('Fuente histórica', 'Historical source'), entry.reference ?? '—'],
      ],
    );
  }

  function diamondReading(state, i, local) {
    const index = i.caseActivity ?? 0;
    const activity = diamondActivities[index];
    const [question, instruction, reflection] = diamondPrompts[index].map(
      (pair) => pair[languageIndex],
    );
    const artifact = (code) =>
      button(code + ' · ' + titleOfArtifact(code), 'artifactOpen', `data-code="${code}"`);
    const canRestore = state.model?.scenarios.some(({ id }) => id === 'block_ac');
    const actions = [
      () =>
        button(
          t('Abrir el grafo del sistema', 'Open the system graph'),
          'activity',
          'data-index="0"',
        ) + button(t('Consultar el grafo TGCV', 'Inspect the TGCV graph'), 'guideTgcv'),
      () =>
        canRestore
          ? button(
              t('Consultar el escenario bloqueado', 'Inspect the blocked scenario'),
              'guideBlocked',
            )
          : '',
      () =>
        canRestore
          ? button(t('Restaurar A → C y comparar', 'Restore A → C and compare'), 'diamondToggle')
          : '',
      () =>
        button(
          t('Ir a la comparación de escenarios', 'Go to scenario comparison'),
          'guideWork',
          'data-index="1"',
        ),
      () => button(t('Enumerar candidatas', 'Enumerate candidates'), 'guidePaths'),
      () =>
        button(t('Ir a la simulación', 'Go to simulation'), 'guideWork', 'data-index="4"') +
        detail(
          t('Ejemplo separado de prerrequisito', 'Separate prerequisite example'),
          `<p>${t('Importa este modelo temporal autorizado en un caso propio. Simula T3 → T4 desde la referencia y consulta el prerrequisito señalado por el motor. Conserva Diamond como caso separado.', 'Import this authorised temporal model into your own case. Simulate T3 → T4 from the baseline and inspect the prerequisite reported by the engine. Keep Diamond as a separate case.')}</p>` +
            button(
              t('Descargar el modelo temporal', 'Download the temporal model'),
              'temporalFixture',
            ),
        ),
      () => button(t('Ir a Evaluar', 'Go to Evaluate'), 'guideWork', 'data-index="3"'),
      () =>
        button(
          t('Abrir exportación de ejecución', 'Open run export'),
          'guideWork',
          'data-index="4"',
        ) +
        button(t('Exportar expediente', 'Export case'), 'exportCase') +
        button(t('Abrir recuperación', 'Open recovery'), 'casePicker'),
    ];
    const comparison = local.results[1]?.output;
    const exploration = local.results[2]?.output;
    const trace = local.results[4]?.output;
    const diagnosis = local.access?.transitions?.find(({ id }) => id === 't_ac');
    const finding = [
      () =>
        i.instrument === 0 && state.model
          ? t(
              'El grafo del sistema muestra los estados y aristas del modelo abierto.',
              'The system graph shows the states and edges of the open model.',
            )
          : '',
      () =>
        diagnosis
          ? t('Diagnóstico del motor para A → C', 'Engine diagnosis for A → C') +
            ' · ' +
            (diagnosis.reason
              ? displayCode(diagnosis.reason)
              : t('Habilitada ahora', 'Currently enabled'))
          : '',
      () =>
        comparison?.scenario_refs?.[1]
          ? t('Escenario comparado', 'Compared scenario') + ' · ' + scenarioName(i.scenario, state)
          : '',
      () =>
        comparison?.reachability
          ? t('Estados añadidos según el motor', 'States added according to the engine') +
            ' · ' +
            (comparison.reachability.added.join(', ') || '—')
          : '',
      () =>
        exploration?.scenario
          ? t('Alcanzabilidad exhaustiva', 'Exhaustive reachability') +
            ' · ' +
            exploration.scenario.reachable_states.join(', ')
          : '',
      () =>
        trace?.trace_schema
          ? t('Estado final de la simulación', 'Final simulated state') +
            ' · ' +
            trace.final_state +
            ' · ' +
            displayCode(trace.status)
          : '',
      () =>
        state.evaluations.some(({ cycleId }) => cycleId === state.activeCycle)
          ? t(
              'Hay una evaluación registrada para revisar en el ciclo actual.',
              'An evaluation is recorded for review in the current cycle.',
            )
          : '',
      () =>
        state.packages.length
          ? t(
              'El expediente contiene registros de exportación o inspección de paquetes.',
              'The case contains package export or inspection records.',
            )
          : '',
    ][index]();
    return `<section class="pt4-case-guide" data-diamond-guide="${index}" aria-label="Diamond">
      ${detail(
        t('Actividades Diamond', 'Diamond activities'),
        `<ol class="pt4-activities">${diamondActivities
          .map(
            (item, n) =>
              `<li>${button(item.title[languageIndex], 'activity', `data-index="${n}" aria-pressed="${n === index}"`)}</li>`,
          )
          .join('')}</ol>`,
      )}
      ${
        i.mode === 'guided' && i.instrument === activity.instrument && i.phase === activity.phase
          ? `<h5 tabindex="-1">${question}</h5><p>${instruction}</p>
        <div class="pt4-buttons">${actions[index]()}</div>
        ${finding ? `<p data-guide-finding>${escape(finding)}</p>` : ''}
        <p>${reflection}</p>
        <div class="pt4-buttons">${i.depth !== 'essential' ? artifact(activity.artifact) : ''}
        ${
          index + 1 < diamondActivities.length
            ? button(
                t('Siguiente propuesta', 'Suggested next activity') +
                  ' · ' +
                  diamondActivities[index + 1].title[languageIndex],
                'activity',
                `data-index="${index + 1}" data-next-activity`,
              )
            : ''
        }</div>
        ${i.depth === 'detail' ? `<p>${activity.discoveries.join(' · ')} · ${activity.operation} · ${activity.artifact}</p>` : ''}`
          : ''
      }
    </section>`;
  }

  function clinicIndicators(visual, state, interaction) {
    const indicators = [
      ['EV-DELAY', t('Demoras', 'Delays'), [56, 200], [36, 200]],
      ['EV-PRIORITY', t('Prioridad a tiempo', 'Priority on time'), [48, 50], [48, 50]],
      ['EV-RETURN', t('Devoluciones', 'Returns'), [30, 200], [24, 200]],
    ].map(([id, label, reference, followUp]) => {
      const measures = clinicIndicator(reference, followUp);
      const signs = measures.difference < 0 ? '−' : measures.difference > 0 ? '+' : '';
      return {
        id,
        label,
        ...measures,
        reference: reference.join('/') + ' · ' + measures.before + '%',
        followUp: followUp.join('/') + ' · ' + measures.after + '%',
        delta: signs + Math.abs(measures.difference) + ' pp',
      };
    });
    const limits = t(
      'Dos periodos ficticios de cuatro semanas. El denominador de prioridad es supuesto. El aumento de carga es cualitativo y falta una medida comparable. La cobertura y la equidad están sin determinar. Las diferencias no permiten atribuir causalidad, eficacia, seguridad, valor global ni el cambio de devoluciones a O2.',
      'Two fictional four-week periods. The priority denominator is assumed. The workload increase is qualitative and lacks a comparable measure. Coverage and equity remain undetermined. These differences establish neither causation, effectiveness, safety or overall value, nor attribution of the returns change to O2.',
    );
    const title = t('Indicadores ficticios', 'Fictional indicators');
    if (!visual)
      return (
        table(
          [
            title,
            t('Referencia', 'Baseline'),
            t('Seguimiento', 'Follow-up'),
            t('Diferencia', 'Difference'),
          ],
          indicators.map(({ label, reference, followUp, delta }) => [
            label,
            reference,
            followUp,
            delta,
          ]),
        ) + `<p>${limits}</p>`
      );
    const perspectives = {
      patients: [
        t('Pacientes', 'Patients'),
        t(
          '¿Varía la demora según el grupo, la prioridad o el tipo de solicitud?',
          'Do delays vary by group, priority or request type?',
        ),
      ],
      staff: [
        t('Profesionales', 'Staff'),
        t(
          '¿Qué carga añade el seguimiento y cómo se distribuye entre roles?',
          'What workload does follow-up add and how is it distributed across roles?',
        ),
      ],
      organisation: [
        t('Organización', 'Organisation'),
        t(
          '¿Son comparables las ventanas y están contabilizadas las solicitudes abiertas?',
          'Are the periods comparable and have open requests been accounted for?',
        ),
      ],
    };
    const selected = indicators.find(({ id }) => id === interaction.clinicIndicator);
    const evidence = selected && state.evidence.find(({ id }) => id === selected.id);
    const perspective = Object.hasOwn(perspectives, interaction.clinicPerspective)
      ? interaction.clinicPerspective
      : 'organisation';
    return `<section class="pt4-indicators" data-clinic-indicators>
      <h5>${title}</h5>
      <div class="pt4-v00-tools">${select(
        'clinicPerspective',
        t('Perspectiva', 'Perspective'),
        Object.entries(perspectives).map(([id, [label]]) => [id, label]),
        perspective,
      )}</div>
      <dl>${indicators
        .map(
          ({ id, label, reference, followUp, delta, before, after }) => `<div>
        <dt>${button(label, 'clinicIndicator', `data-code="${id}" aria-pressed="${selected?.id === id}"`)}</dt>
        <dd>${t('Referencia', 'Baseline')} · ${reference}<span class="pt4-meter" aria-hidden="true"><span style="--pt4-meter-value:${before}%"></span></span></dd>
        <dd>${t('Seguimiento', 'Follow-up')} · ${followUp}<span class="pt4-meter pt4-meter-followup" aria-hidden="true"><span style="--pt4-meter-value:${after}%"></span></span></dd>
        <dd class="pt4-indicator-delta"><strong>${delta}</strong></dd>
      </div>`,
        )
        .join('')}</dl>
      ${
        selected && evidence
          ? `<section class="pt4-v00-segment pt4-indicator-detail" aria-live="polite">
        <h6>${selected.label} · ${perspectives[perspective][0]}</h6>
        <p>${escape(l(evidence.limitations))} ${perspectives[perspective][1]}</p>
        <p class="pt4-v00-caption">${escape(sourceName(l(evidence.source)))} · ${escape(l(evidence.method))}</p>
        ${technicalReferences(evidence.id + ' ' + l(evidence.source))}
        ${button(t('Consultar evidencia A5', 'Inspect A5 evidence'), 'artifactOpen', 'data-code="A5"')}
      </section>`
          : `<p class="pt4-v00-caption">${perspectives[perspective][1]}</p>`
      }
      <section class="pt4-v00-segment">
        <h6>${t('Dimensiones pendientes', 'Outstanding dimensions')}</h6>
        <div class="pt4-v00-chips">
          <span>${t('Carga sin medida comparable', 'Workload lacks a comparable measure')}</span>
          <span>${t('Cobertura sin determinar', 'Coverage undetermined')}</span>
          <span>${t('Equidad sin determinar', 'Equity undetermined')}</span>
        </div>
      </section>
      <p class="pt4-v00-callout pt4-v00-caution">${limits}</p>
    </section>`;
  }

  function clinicReading(state, i) {
    const artifact = (code) =>
      button(code + ' · ' + titleOfArtifact(code), 'artifactOpen', `data-code="${code}"`);
    const walkthrough = () => {
      switch (i.phase) {
        case 0:
          return list([
            t(
              'Pacientes y cuidadores, recepción, administración, equipo asistencial y operaciones.',
              'Patients and carers, reception, administration, the care team and operations.',
            ),
            t(
              'Reducir solicitudes fuera de plazo, proteger el acceso prioritario y preservar calidad, seguridad y carga sostenible.',
              'Reduce overdue requests, protect timely priority access and safeguard quality, safety and sustainable workloads.',
            ),
            t(
              'Confirmar las reglas de prioridad, la calidad de los datos, la capacidad y la autoridad antes de una prueba.',
              'Confirm priority rules, data quality, capacity and authority before a pilot.',
            ),
          ]);
        case 1: {
          const hypotheses = state.hypotheses.filter((item) => item.phase === 'SENSE');
          const selected = hypotheses.find(({ id }) => id === i.clinicHypothesis) ?? hypotheses[0];
          if (!selected) return '';
          const question = clinicChecks[Number(selected.id.slice(1)) - 1];
          return (
            select(
              'clinicHypothesis',
              t('Hipótesis de descubrimiento', 'Discovery hypothesis'),
              hypotheses.map(({ id, statement }) => [id, id + ' · ' + l(statement)]),
              selected.id,
            ) +
            `<div data-clinic-hypothesis="${escape(selected.id)}"><p>${escape(l(selected.statement))}</p>
            <p>${question?.[languageIndex] ?? ''}</p>
            <p>${t('Hipótesis sin confirmar del caso ficticio v1.1. Documenta qué información falta y qué evidencia sería pertinente en A2 y A5.', 'Unconfirmed hypothesis from the fictional v1.1 case. Record missing information and relevant evidence in A2 and A5.')}</p></div>`
          );
        }
        case 2:
          return (
            `<p>${t('Coteja E01–E07 y R01–R07 en las cinco vistas VSM. R02 y R07 se proyectan en dos aristas cada una. Los elementos K, F, C, FR y RE y sus relaciones posteriores son extensiones del demostrador.', 'Check E01–E07 and R01–R07 across the five VSM views. R02 and R07 each project onto two edges. K, F, C, FR and RE elements and their later relations are demonstrator extensions.')}</p>
          <p>${t('Las aristas indican conexiones funcionales propuestas. El modelo computacional requiere formalización revisada.', 'The edges show proposed functional connections. The computational model requires reviewed formalisation.')}</p>` +
            button(t('Abrir VSM en Modelizar', 'Open VSM in Model'), 'clinicVsm')
          );
        case 3: {
          const options = state.alternatives.filter(
            ({ nature, id }) => nature === 'fiction' && /^O[0-4]$/.test(id),
          );
          const hypothesis = state.hypotheses.find(({ id }) => id === 'H-V1');
          return (
            table(
              [
                t('Alternativa', 'Option'),
                t('Propuesta', 'Proposal'),
                t('Riesgo o límite', 'Risk or limitation'),
              ],
              options.map((item) => [
                item.id + ' · ' + l(item.title),
                l(item.description),
                l(item.risk),
              ]),
            ) +
            (hypothesis
              ? `<p><strong>H-V1</strong> · ${escape(l(hypothesis.statement))}</p>`
              : '') +
            `<p>${t('O0 conserva la referencia. O1 propone un posible piloto de cuatro semanas. Faltan datos de ejecución y carga para estudiar O1 y evidencia específica para O3 y O4.', 'O0 preserves the baseline. O1 proposes a possible four-week pilot. O1 needs implementation and workload data, while O3 and O4 lack specific evidence.')}</p>`
          );
        }
        case 4:
          return (
            `<p>${t('Justifica qué diseñar, investigar o aplazar mediante criterios acordados antes de actuar. A5 contiene observaciones ficticias posteriores de un ejemplo, que no habilitan un piloto. La selección editorial de O1 solo ilustra una decisión de diseño.', 'Use criteria agreed before acting to justify what to design, investigate or defer. The later fictional observations in A5 give no permission to run a pilot. The source selection of O1 illustrates a design decision only.')}</p>` +
            button(
              t(
                'Contrastar criterios y registrar una decisión',
                'Review criteria and record a decision',
              ),
              'clinicPolicy',
            )
          );
        case 5:
          return (
            `<p>${t('Examina la propuesta O1 y ajusta el borrador A7. El seguimiento abarca acceso, prioridad, calidad y carga. La autorización del piloto sigue pendiente.', 'Review proposal O1 and edit the A7 draft. Monitoring covers access, priority, quality and workload. Pilot authorisation remains pending.')}</p>` +
            button(t('Editar la propuesta de plan', 'Edit the proposed plan'), 'clinicPlan')
          );
        case 6:
          return (
            (i.instrument === 5 ? '' : clinicIndicators(false)) +
            button(
              t(
                'Registrar aprendizaje o revisar hipótesis',
                'Record learning or review hypotheses',
              ),
              'clinicLearn',
            ) +
            button(t('Volver a SENSE', 'Return to SENSE'), 'phase', 'data-index="1"')
          );
        default:
          return '';
      }
    };
    return detail(
      t('Recorrido del caso clínico', 'Clinical case walkthrough'),
      `<section class="pt4-case-guide" data-clinic-phase="${phases[i.phase]}">
      <h5>${clinicPrompts[i.phase][languageIndex]}</h5>
      <p>${escape(l(currentCycle(state).artifacts[primaryArtifacts[i.phase]].text))}</p>
      ${walkthrough()}
      <div class="pt4-buttons">${artifact(primaryArtifacts[i.phase])}${artifact('A5')}</div>
      ${i.depth !== 'essential' ? `<p>${t('Fuente', 'Source')} · ${t('Caso clínico ficticio', 'Fictional clinical case')} · v1.1. ${t('Caso ficticio y formalización computacional pendiente.', 'Fictional case with computational formalisation pending.')}</p>` : ''}
      </section>`,
      i.mode === 'guided',
    );
  }

  function caseReading(state, i, local) {
    if (state.templateId === 'Diamond') return diamondReading(state, i, local);
    if (state.templateId === 'CLINIC-001') {
      const instrument = clinicInstruments[i.phase];
      if (instrument === i.instrument) return clinicReading(state, i);
      const phase = phaseTitles[i.phase][languageIndex];
      return detail(
        t('Recorrido del caso clínico', 'Clinical case walkthrough'),
        `<p>${escape(phase)} · ${escape(localized(instruments)[instrument])}</p>` +
          button(
            t('Retomar actividad de la fase', 'Resume phase activity'),
            'phase',
            `data-index="${i.phase}"`,
          ),
      );
    }
    return '';
  }

  function render(context, local) {
    const { state, interaction: i, runtime, snapshot } = context;
    const available = Object.values(snapshot.cases).map((item, index) => {
      const copy = ['Diamond', 'CLINIC-001'].includes(item.templateId);
      const kind = copy ? t('Copia', 'Copy') : t('Caso propio', 'Own case');
      return [
        item.id,
        `${kind} ${String(index + 1).padStart(2, '0')} · ${caseName(item) || t('Sin nombre', 'Unnamed')}`,
      ];
    });
    const createCase = form(
      'createOwn',
      field('name', t('Nombre del caso', 'Case name'), '', 'text', true),
      t('Crear caso propio', 'Create a case'),
    );
    const recoverFile = form(
      'import',
      `<div class="pt4-file-field">
        <label for="pt4-recovery-file">${t('Recuperar paquete JSON', 'Recover JSON package')}</label>
        <div class="pt4-file-control">
          <input id="pt4-recovery-file" type="file" name="file" accept=".json,application/json" aria-describedby="pt4-recovery-filename" required>
          <span aria-hidden="true">${t('Elegir archivo', 'Choose file')}</span>
        </div>
        <span id="pt4-recovery-filename" data-recovery-file-name aria-live="polite"></span>
      </div>`,
      t('Revisar importación', 'Review import'),
    );
    const storedCase = available.length
      ? select('activeCase', t('Casos guardados', 'Saved cases'), available, state?.id) +
        `<p data-saved-case-label>${escape(available.find(([id]) => id === state?.id)?.[1] ?? available[0][1])}</p>
         <p>${t('Las referencias originales están en la entrada. Este selector contiene expedientes de trabajo guardados.', 'The original references are on the start screen. This selector contains saved working cases.')}</p>`
      : '';
    const sessions = `<div class="pt4-session">
      ${createCase}${storedCase ? form('resumeCase', storedCase, t('Abrir caso guardado', 'Open saved case')) : ''}${recoverFile}
      ${state ? button(t('Exportar expediente', 'Export case'), 'exportCase') : ''}</div>`;
    if (local.entryMode) {
      const recover = local.entryMode === 'recover';
      return `<section class="pt4-entry-action">
        <h4>${recover ? t('Recuperar caso o paquete', 'Recover a case or package') : t('Crear caso propio', 'Create a case')}</h4>
        ${
          recover
            ? `<div class="pt4-session">
          ${storedCase ? form('resumeCase', storedCase, t('Abrir caso guardado', 'Open saved case')) : `<p>${t('Aún no hay casos guardados en este navegador.', 'There are no saved cases in this browser yet.')}</p>`}
          ${recoverFile}</div>`
            : createCase
        }
        ${button(t('Volver a la entrada', 'Back to the start'), 'casePicker')}
        </section>${importPrompt(local, state)}`;
    }
    if (!state) return `<p>${noCase}</p>${sessions}${importPrompt(local, state)}`;
    const cycle = currentCycle(state);
    const gate = cycle.gates[i.phase];
    const result = local.results[i.instrument]?.output;
    const experimentDraft = local.experimentDraft;
    const currentDraft =
      experimentDraft?.caseId === state.id &&
      experimentDraft.revision === state.revision &&
      experimentDraft.scenario === i.scenario &&
      experimentDraft.reference === local.referenceId
        ? experimentDraft.data
        : null;
    const experimentInspector =
      i.instrument === 1 && state.model
        ? contextCard(
            t('Intervención', 'Intervention'),
            `<p>${t('Edita una transición en el grafo de la variante. La referencia conserva su configuración.', 'Edit a transition in the variant graph. The reference keeps its configuration.')}</p>`,
            state.templateId === 'Diamond'
              ? button(
                  t('Cambiar A → C ▾', 'Change A → C ▾'),
                  'diamondToggle',
                  'aria-haspopup="dialog" data-editor-key="diamond-inspector"',
                )
              : '',
          ) +
          contextCard(
            t('Interpretación', 'Interpretation'),
            `<p>${t('La comparación se refiere al modelo y escenario elegidos. Las nuevas posibilidades requieren una valoración en contexto.', 'The comparison concerns the selected model and scenario. New possibilities require assessment in context.')}</p>`,
          ) +
          contextCard(
            t('Continuar', 'Continue'),
            `<p>${t('Explora las trayectorias candidatas de este escenario.', 'Explore candidate paths in this scenario.')}</p>`,
            button(t('Abrir Explorar', 'Open Explore'), 'guideWork', 'data-index="2"'),
          )
        : '';
    const artifact = primaryArtifacts[i.phase];
    const openArtifact = local.artifactOpen;
    const surface = openArtifact
      ? null
      : [
          () => modeling(state, i, result, local),
          () => ({
            surface: experiment(
              state,
              i,
              result,
              local.referenceId,
              currentDraft,
              local.comparisonBasics,
            ),
            inspector: experimentInspector,
          }),
          () =>
            exploration(
              state,
              local.exploration,
              i,
              local.access,
              local.exploreRanking,
              local.accessInput,
              local.computationPending,
            ),
          () => evaluation(state, local.evaluationRanking, i),
          () => realization(state, result, i, local),
          () => valuation(state, i, local),
        ][i.instrument]();
    const content = surface?.surface ?? '';
    const composition = openArtifact
      ? 'documentary'
      : ['visual', 'comparison', 'visual', 'comparison', 'visual', 'documentary'][i.instrument];
    const wideGraph =
      !openArtifact &&
      i.instrument === 0 &&
      modelingRepresentation(state, i) === 'vsm' &&
      i.layer === 'compare';
    const isDiamond = state.templateId === 'Diamond';
    const diamondConnect = isDiamond && i.phase === 2;
    const suggested = diamondConnect
      ? [i.instrument === 0 ? 2 : 0]
      : orientation[i.phase].instruments;
    const reading = caseReading(state, i, local);
    const phaseButtons = phases
      .map((phase, index) =>
        button(phase, 'phase', `data-index="${index}" aria-pressed="${index === i.phase}"`),
      )
      .join('');
    const viewingOptions =
      select(
        'mode',
        t('Modo', 'Mode'),
        [
          ['guided', t('Guiado', 'Guided')],
          ['free', t('Libre', 'Free')],
        ],
        i.mode,
      ) +
      select(
        'depth',
        t('Profundidad', 'Detail level'),
        [
          ['essential', t('Esencial', 'Essential')],
          ['expanded', t('Ampliado', 'Expanded')],
          ['detail', t('Técnico', 'Technical')],
        ],
        i.depth,
      );
    const recordButtons = artifactIds
      .map((code) =>
        button(
          `${code} · ${titleOfArtifact(code)}`,
          'artifactOpen',
          `data-code="${code}" aria-pressed="${openArtifact === code}"`,
        ),
      )
      .join('');
    const inspector = openArtifact
      ? contextCard(
          t('Expediente', 'Case records'),
          `<nav class="pt4-record-links" aria-label="${t('Registros del expediente', 'Case records')}">${recordButtons}</nav>`,
        )
      : surface.inspector;
    const railActions = `<div class="pt4-v00-rail-extra">
          ${button(t('Expediente A1–A8', 'Case records A1–A8'), 'openRecords')}
          ${button(t('Sesión y recuperación', 'Session and recovery'), 'openSession')}
          ${button(t('Caso propio', 'Own case'), 'ownEntry')}
        </div>`;
    const railStages = chainStages(state, i, local);
    return `
      <div class="pt4-context" data-region="session" data-r6-bar><div><h3>${escape(caseName(state))}</h3><p>${t('Revisión', 'Revision')} ${escape(state.revision)} · ${escape(displayCode(state.nature))}
      <span class="pt4-save-state">${runtime.persistence === 'SAVED' ? t('Guardado local', 'Saved locally') : t('Cambios en memoria', 'Changes in memory')}</span></p>
      </div>
      <div class="pt4-buttons pt4-session-shortcuts">
        ${button(t('Cambiar caso', 'Switch case'), 'casePicker')}
        ${button(t('Expediente', 'Case records'), 'openRecords')}
        ${button(t('Sesión', 'Session'), 'openSession')}
      </div>
      ${
        state.model
          ? select(
              'scenario',
              t('Escenario', 'Scenario'),
              state.model.scenarios.map((s) => [s.id, scenarioName(s.id, state)]),
              i.scenario,
            )
          : ''
      }
      ${
        local.compactNavigation
          ? `<details class="pt4-viewing-options" data-region="viewing-options"><summary>${t('Modo y detalle', 'Mode and detail')}</summary>
          <div class="pt4-v00-tools">${viewingOptions}</div></details>`
          : viewingOptions
      }
      </div>
      <section class="pt4-journey" data-r6-phase data-region="value" aria-label="VALUE">
        <nav aria-label="${t('Fases VALUE', 'VALUE phases')}">${phaseButtons}</nav>
        ${isDiamond ? `<p class="pt4-diamond-phase-note">${t('Diamond es un recorrido computacional acotado: las fases VALUE orientan la exploración, pero no todas tienen una actividad propia.', 'Diamond is a bounded computational walkthrough: VALUE phases guide exploration, but not every phase has its own activity.')}</p>` : ''}
        <details data-region="value-instructions">
        <summary>${phaseTitles[i.phase][languageIndex]} <span>${phaseQuestions[i.phase][languageIndex]}</span></summary>
        <div class="pt4-phase-task">
        ${isDiamond && !diamondActivities.some((item) => item.phase === i.phase) ? `<p>${t('Esta fase no tiene una actividad Diamond específica. Consulta su orientación o utiliza los instrumentos propuestos; el caso clínico desarrolla el ciclo VALUE completo.', 'This phase has no specific Diamond activity. Read its guidance or use the suggested instruments; the clinical case develops the full VALUE cycle.')}</p>` : ''}
        <p>${
          diamondConnect
            ? t(
                'Relaciona los estados y transiciones del sistema con las transformaciones y el diagnóstico de accesibilidad.',
                'Relate the system states and transitions to transformations and accessibility diagnostics.',
              )
            : orientation[i.phase].activity[languageIndex]
        }</p>
        <div class="pt4-buttons">${suggested
          .slice(0, i.depth === 'essential' ? 1 : undefined)
          .map((index) =>
            button(localized(instruments)[index], 'instrument', `data-index="${index}"`),
          )
          .join('')}</div></div>
        ${i.depth === 'essential' ? '' : `<p>${orientation[i.phase].outcome[languageIndex]}</p>`}
        ${detail(
          `${gate.id} · ${gateTitles[i.phase][languageIndex]} · ${displayCode(gate.status)}`,
          form(
            'VAPI16',
            `<input type="hidden" name="gate" value="${gate.id}" data-gate-status="${escape(gate.status)}">` +
              field('reviewer', t('Revisor', 'Reviewer'), '', 'text', true) +
              select('status', t('Conclusión', 'Conclusion'), [
                ['advance', t('Avanzar con fundamento', 'Advance with rationale')],
                ['revise', t('Revisar', 'Revise')],
                ['insufficient', t('Evidencia insuficiente', 'Insufficient evidence')],
                ['defer', t('Aplazar', 'Defer')],
                ['stop', t('No continuar', 'Stop')],
              ]) +
              text('rationale', t('Fundamento', 'Rationale'), '', true),
            t('Registrar revisión humana', 'Record human review'),
          ),
        )}
        </details>
      </section>
      <div class="pt4-main" data-region="layout" data-r6-layout data-instrument="${i.instrument}" data-composition="${composition}"${wideGraph ? ' data-wide-graph' : ''} data-depth="${escape(i.depth)}" data-mode="${escape(i.mode)}">
      <details class="pt4-instrument-picker" data-region="instruments" open>
      <summary>${t('Instrumentos', 'Instruments')} · ${localized(instruments)[i.instrument]}</summary>
      <div class="pt4-v00-label">${t('Instrumentos', 'Instruments')}</div>
      <nav class="pt4-tools" aria-label="${t('Instrumentos', 'Instruments')}">${localized(
        instruments,
      )
        .map((label, j) =>
          button(label, 'instrument', `data-index="${j}" aria-pressed="${j === i.instrument}"`),
        )
        .join('')}</nav>
      ${
        local.compactNavigation
          ? `<details class="pt4-v00-rail-more"><summary>${t('Expediente, sesión y etapas', 'Case records, session and stages')}</summary>${railActions}${railStages}</details>`
          : railActions + railStages
      }
      </details>
        <section class="pt4-instrument" data-region="work" aria-label="${openArtifact ? t('Expediente', 'Case records') : localized(instruments)[i.instrument]}">
          ${
            openArtifact
              ? `<header class="pt4-work-title" data-region="work-title"><h4 tabindex="-1">${openArtifact} · ${titleOfArtifact(openArtifact)}</h4>${button(t('Volver al instrumento', 'Back to instrument'), 'closeArtifact')}</header><div data-region="work-document">${artifactEditor(state, cycle, openArtifact, local.artifactDraft, local.artifactEdit, snapshot.records)}</div>`
              : `
          <header class="pt4-work-title" data-region="work-title"><h4 tabindex="-1">${localized(instruments)[i.instrument]}</h4><p>${i.instrument === 0 && !['Diamond', 'CLINIC-001'].includes(state.templateId) ? t('Caso propio · crea elementos desde el lienzo.', 'Own case · create elements from the canvas.') : instrumentPurposes[i.instrument][languageIndex]}</p>${reading ? button(t('Ayuda del caso', 'Case help'), 'guideHelp') : ''}</header>
          <div data-region="work-surface">${local.computationError ? `<p role="status">${t('No se pudo calcular para la selección actual.', 'Unable to compute for the current selection.')} · ${escape(displayCode(local.computationError))}</p>` : ''}${content}</div>
          ${reading ? `<div data-region="work-help">${reading}</div>` : ''}`
          }
        </section>
        <details class="pt4-side" data-region="context" open>
        <summary>${t('Contexto y expediente', 'Context and case records')}</summary>
        <aside aria-label="${t('Expediente y contexto', 'Case records and context')}">
          <div class="pt4-v00-label">${t('Contexto e inspector', 'Context and inspector')}</div>${inspector}<details data-region="case-context-extra"><summary>${t('Especialización y expediente', 'Case details and records')}</summary>
          ${i.depth === 'detail' && state.source ? `<p>${t('Procedencia', 'Provenance')} · ${escape(sourceName(state.source.description))} ${escape(String(state.source.revision ?? '').slice(0, 8))}</p>` : ''}
          ${state.templateId === 'CLINIC-001' ? `<p>${t('Caso ficticio. Formalización computacional pendiente de revisión.', 'Fictional case. Computational formalisation is pending review.')}</p>` : ''}
          ${i.mode === 'guided' ? button(`${artifact} · ${titleOfArtifact(artifact)}`, 'artifactOpen', `data-code="${artifact}" aria-pressed="${openArtifact === artifact}"`) : ''}
          ${state.templateId === 'Diamond' || state.templateId === 'CLINIC-001' ? detail(t('De posibilidades a valor', 'From possibilities to value'), `<p>${t('Diamond permite comprobar qué posibilidades abre un cambio. En el caso clínico, el propósito, los criterios, la evidencia y las perspectivas orientan una decisión revisable. Los dos casos permiten examinar qué se aprende al comparar una referencia con una alternativa.', 'Diamond shows which possibilities a change opens. In the clinical case, purpose, criteria, evidence and perspectives guide a decision that can be revisited. Both cases let you examine what you learn by comparing a baseline with an alternative.')}</p>`) : ''}
          <nav aria-label="${t('Continuar en la web integrada', 'Continue in the integrated site')}"><a href="${t('/aprende/', '/en/learn/')}">${t('Aprende', 'Learn')}</a> · <a href="${t('/investiga/', '/en/investigate/')}">${t('Investiga', 'Investigate')}</a> · <a href="${t('/library/foundations/', '/en/library/foundations/')}">${t('Fundamentos', 'Foundations')}</a></nav>
          <details data-region="records"${i.depth !== 'essential' ? ' open' : ''}>
            <summary>${t('Expediente A1–A8', 'Case records A1–A8')}</summary>
            <div class="pt4-record-links">${recordButtons}</div>
          </details>
          ${detail(
            'A5 · ' + t('Evidencia transversal', 'Shared evidence'),
            recordList(state.evidence, [
              ['id', t('Registro', 'Record')],
              ['statement', t('Evidencia', 'Evidence')],
              ['direction', t('Relación', 'Relationship')],
              ['source', t('Fuente', 'Source')],
            ]),
            false,
          )}
          ${i.depth === 'detail' ? detail(t('Historial y vigencia', 'History and validity'), list(snapshot.records.filter((item) => item.caseId === state.id).map((item) => `${item.revision} · ${item.type} · ${item.sha256.slice(0, 10)}`)) + dump(state.validity), true) : ''}
          <details data-region="recovery"><summary>${t('Sesión y recuperación', 'Session and recovery')}</summary>${sessions}</details>
          ${state.packages.length ? detail(t('Paquetes inspeccionados', 'Inspected packages'), state.packages.map(packageSummary).join('')) : ''}
          </details>
        </aside>
        </details>
      </div>${i.depth === 'detail' ? `<p data-region="diagnostic" data-operation-code>${escape(local.diagnostic ?? '')}</p>` : ''}${importPrompt(local, state)}`;
  }

  function importPrompt(local, state) {
    if (!local.imported) return '';
    const status =
      local.imported.type === 'case'
        ? local.imported.evidence.case.name
        : local.imported.evidence.status;
    const canRecord = local.imported.type === 'case' || Boolean(state);
    return `<section class="pt4-import" data-region="import" data-import-review aria-label="${t('Revisión de la importación', 'Import review')}">
      <h4 tabindex="-1">${t('Revisión de la importación', 'Import review')}</h4>
      <p>${escape(displayCode(status))}</p>${local.imported.type === 'run' ? packageSummary(local.imported.evidence) : ''}
      ${
        canRecord
          ? button(t('Confirmar importación', 'Confirm import'), 'confirmImport')
          : `<p>${t('Puedes inspeccionar el paquete ahora. Abre o crea un caso para incorporarlo al expediente.', 'You can inspect the package now. Open or create a case to add it to the case record.')}</p>`
      }
      ${button(canRecord ? t('Cancelar', 'Cancel') : t('Cerrar revisión', 'Close review'), 'cancelImport')}</section>`;
  }
  return { render, t };
}
