// Structured readings of VALUE_FICTIONAL_CASE_CLINIC_001_v1.1 at d717c368.
const text = (es, en) => ({ es, en });
export const clinicOptions = [
  [
    'O0',
    'Mantener y medir',
    'Maintain and measure',
    'Establece referencia sin cambiar el flujo.',
    'Establishes a baseline without changing the flow.',
    'Puede mantener bloqueos existentes.',
    'May retain existing blockages.',
  ],
  [
    'O1',
    'Revisión diaria de pendientes',
    'Daily review of pending requests',
    'Revisión breve, responsable asignado y escalado conforme a reglas vigentes.',
    'Brief review, assigned owner and escalation under existing rules.',
    'Puede aumentar carga administrativa.',
    'May increase administrative workload.',
  ],
  [
    'O2',
    'Mejorar completitud en la entrada',
    'Improve intake completeness',
    'Lista de comprobación para reducir devoluciones.',
    'A checklist to reduce returned requests.',
    'Puede alargar la recepción inicial.',
    'May lengthen initial intake.',
  ],
  [
    'O3',
    'Aumentar capacidad',
    'Increase capacity',
    'Ajustar recursos o franjas.',
    'Adjust resources or appointment slots.',
    'Faltan datos y decisión de recursos.',
    'Capacity data and a resource decision are missing.',
  ],
  [
    'O4',
    'Rediseño integral',
    'Redesign the workflow',
    'Rediseñar flujo de extremo a extremo.',
    'Redesign the end-to-end workflow.',
    'No hay prueba específica y el riesgo es mayor.',
    'There is no specific test and the risk is higher.',
  ],
].map(([id, es, en, descriptionEs, descriptionEn, riskEs, riskEn]) => ({
  id,
  title: text(es, en),
  description: text(descriptionEs, descriptionEn),
  risk: text(riskEs, riskEn),
  nature: 'fiction',
}));

const sense = [
  [
    'H1',
    'Parte de las demoras podría relacionarse con solicitudes incompletas.',
    'Some delays may be related to incomplete requests.',
  ],
  [
    'H2',
    'La ausencia de una revisión compartida podría retrasar la detección de bloqueos.',
    'The absence of a shared review may delay detection of blockages.',
  ],
  [
    'H3',
    'La capacidad planificada podría no corresponderse con la demanda.',
    'Planned capacity may not match demand.',
  ],
  [
    'H4',
    'Algunos pasos administrativos podrían duplicarse.',
    'Some administrative steps may be duplicated.',
  ],
  [
    'H5',
    'Las demoras podrían variar por prioridad, tipo de solicitud o grupo.',
    'Delays may differ by priority, request type or group.',
  ],
  [
    'H6',
    'El volumen podría tener variaciones temporales o estacionales.',
    'Volumes may vary over time or by season.',
  ],
].map(([id, es, en]) => ({ id, statement: text(es, en), phase: 'SENSE', nature: 'fiction' }));

const mechanism = {
  id: 'H-V1',
  alternativeId: 'O1',
  phase: 'DESIGN',
  nature: 'fiction',
  statement: text(
    'Una revisión diaria con escalado podría mejorar el seguimiento sin deteriorar la prioridad ni sobrecargar al equipo.',
    'Daily review with escalation could improve follow-up while safeguarding priority access and workloads.',
  ),
  mechanism: text(
    'Identificar bloqueos, responsables y siguiente actuación.',
    'Identify blockages, owners and the next action.',
  ),
  test: text(
    'Contrastar demoras, prioridad, carga y fidelidad de la revisión.',
    'Compare delay, priority, workload and fidelity to the review process.',
  ),
};

const evidence = [
  [
    'EV-DELAY',
    'H-V1',
    'supports',
    'Demora ficticia: 56/200 (28 %) → 36/200 (18 %).',
    'Fictional delay: 56/200 (28%) → 36/200 (18%).',
    'No mide el mecanismo, su ejecución ni causalidad.',
    'It does not measure the mechanism, delivery or causation.',
  ],
  [
    'EV-PRIORITY',
    'H-V1',
    'uncertain',
    'Prioridad ficticia: 48/50 (96 %) → 48/50 (96 %).',
    'Fictional priority: 48/50 (96%) → 48/50 (96%).',
    'El denominador es supuesto y el indicador no acredita seguridad.',
    'The denominator is assumed and this indicator does not establish safety.',
  ],
  [
    'EV-RETURN',
    null,
    'uncertain',
    'Devoluciones ficticias: 30/200 (15 %) → 24/200 (12 %).',
    'Fictional returns: 30/200 (15%) → 24/200 (12%).',
    'No acredita que O2 se aplicara o causara el cambio.',
    'It does not establish that O2 was implemented or caused the change.',
  ],
  [
    'EV-LOAD',
    'H-V1',
    'contradicts',
    'Aumento de carga comunicado en el ejemplo.',
    'Increased workload reported in the example.',
    'Sin medida comparable de carga o efectos distributivos.',
    'No comparable measure of workload or distributional effects.',
  ],
].map(([id, hypothesisId, direction, es, en, limitEs, limitEn]) => ({
  id,
  hypothesisId,
  direction,
  statement: text(es, en),
  limitations: text(limitEs, limitEn),
  nature: 'fiction',
  context: 'CLINIC-001',
  source: 'SIM-CLINIC-001-DATA-v0.1',
  method: text('Dos ventanas simuladas de cuatro semanas.', 'Two simulated four-week windows.'),
}));

export const clinicRecords = {
  alternatives: clinicOptions,
  hypotheses: [...sense, mechanism],
  evidence,
};
