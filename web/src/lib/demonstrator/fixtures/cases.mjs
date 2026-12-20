import { clinicRecords } from './clinic-reference.mjs';
import diamondReference from './diamond-reference.json';

const historical = 'd717c36831c7a203ec7cdc15c79bc23351f36e63';
const sources = `https://github.com/jcarmonabastida-pixel/TGCV/blob/${historical}/`;
const diamondSource = sources + 'prototypes/collective_toy/web/index.html';
const clinicSource =
  sources + '05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md';

const bilingual = (es, en) => ({ es, en });
const clinicElements = [
  ['E01', 'actor', 'Paciente o cuidador', 'Patient or carer'],
  ['E02', 'actor', 'Recepción', 'Reception'],
  ['E03', 'actor', 'Administración de citas', 'Appointments administration'],
  ['E04', 'actor', 'Coordinación de citas', 'Appointments coordination'],
  ['E05', 'actor', 'Profesional sanitario', 'Healthcare professional'],
  ['E06', 'resource', 'Sistema de registro', 'Records system'],
  ['E07', 'actor', 'Dirección de operaciones', 'Operations management'],
  ['K01', 'knowledge', 'Estado y fecha de cada solicitud', 'Request status and date'],
  [
    'F01',
    'flow',
    'Recepción, clasificación, asignación, seguimiento',
    'Intake, classification, allocation, follow-up',
  ],
  [
    'C01',
    'capability',
    'Revisión y escalado de excepciones',
    'Review and escalation of exceptions',
  ],
  [
    'FR01',
    'friction',
    'Pendientes sin seguimiento visible',
    'Pending requests with no visible follow-up',
  ],
  [
    'RE01',
    'restriction',
    'No cambiar reglas clínicas de priorización',
    'Keep the clinical prioritisation rules',
  ],
  ['F02', 'flow', 'Seguimiento diario propuesto', 'Proposed daily follow-up', 'desired'],
].map(([id, type, es, en, mode]) => ({
  id,
  type,
  label: bilingual(es, en),
  nature: 'fiction',
  mode: mode ?? 'both',
}));
const clinicRelations = [
  ['R01', 'E01', 'E02', 'flow'],
  ['R02a', 'E02', 'E06', 'flow'],
  ['R02b', 'E06', 'E03', 'flow'],
  ['R03', 'E03', 'E06', 'information'],
  ['R04', 'E04', 'E03', 'coordination'],
  ['R05', 'E03', 'E05', 'referral'],
  ['R06', 'E03', 'E01', 'communication'],
  ['R07a', 'E07', 'E03', 'resources'],
  ['R07b', 'E07', 'E04', 'resources'],
  ['R08', 'E06', 'K01', 'information'],
  ['R09', 'E04', 'C01', 'capacity'],
  ['R10', 'F01', 'FR01', 'friction'],
  ['R11', 'C01', 'RE01', 'restriction'],
  ['R12', 'E04', 'F02', 'proposal'],
].map(([id, from, to, type]) => ({
  id,
  from,
  to,
  type,
  bidirectional: ['R03', 'R04', 'R05'].includes(id),
  reference: id.replace(/[ab]$/, ''),
  derivation: /[ab]$/.test(id) ? 'projection' : Number(id.slice(1)) > 7 ? 'extension' : 'canonical',
}));

const clinicNotes = [
  [
    'Mejorar el acceso a citas sin deteriorar calidad, equidad ni sostenibilidad de la carga.',
    'Improve access to appointments while safeguarding quality, fairness and sustainable workloads.',
  ],
  [
    'Delimitar dónde se acumulan solicitudes pendientes y quién necesita mejor seguimiento.',
    'Identify where pending requests accumulate and who needs better follow-up.',
  ],
  [
    'Modelo contextual provisional de solicitudes, coordinación, información y restricciones. La formalización computacional sigue pendiente.',
    'Provisional contextual model of requests, coordination, information and constraints. Computational formalisation is pending.',
  ],
  [
    'H-V1 propone contrastar una revisión diaria de pendientes y el escalado de excepciones. Alternativas: mantener y medir, mejorar completitud, aumentar capacidad o rediseñar el flujo.',
    'H-V1 proposes testing daily review of pending requests and escalation of exceptions. Alternatives include measuring without a change, improving intake completeness, adding capacity or redesigning the flow.',
  ],
  [
    'Evidencia ficticia: 200 solicitudes en cada ventana. Pendientes fuera de plazo, 56/200 (28 %) y 36/200 (18 %). Prioritarias dentro de plazo, 96 % y 96 %. Carga comunicada en aumento sin medida comparable. Denominadores y solicitudes abiertas requieren revisión.',
    'Fictional evidence: 200 requests in each period. Overdue pending requests, 56/200 (28%) and 36/200 (18%). Priority requests on time, 96% and 96%. Reported workload increased without a comparable measure. Denominators and open requests need review.',
  ],
  [
    'Decisión ilustrativa de considerar un piloto de cuatro semanas. Confirmar capacidad, autoridad, salvaguardas y datos antes de autorizar una ejecución.',
    'Illustrative decision to consider a four-week pilot. Confirm capacity, authority, safeguards and data before authorising implementation.',
  ],
  [
    'Plan ilustrativo de revisión diaria y escalado con las reglas vigentes. SIM-CLINIC-001-EXEC-v0.1 es un ejemplo ficticio.',
    'Illustrative plan for daily review and escalation under existing rules. SIM-CLINIC-001-EXEC-v0.1 is a fictional example.',
  ],
  [
    'Contrastar tiempos, salvaguardas y carga de trabajo antes de interpretar el resultado. Revisar la línea base y renovar el ciclo de aprendizaje.',
    'Compare timing, safeguards and workload before interpreting the result. Review the baseline and renew the learning cycle.',
  ],
];

export function caseTemplate(id, lang, name) {
  if (id === 'diamond') {
    return {
      id: 'Diamond',
      name: 'Diamond',
      nature: 'calculation',
      source: { url: diamondSource, revision: historical, description: 'toy-diamond-001' },
      model: { ...diamondReference, model_id: 'toy-diamond-001' },
      artifacts: {
        A1: {
          text: bilingual(
            'Comprender cómo cambian las posibilidades de transformación.',
            'Understand how transformation possibilities change.',
          )[lang],
        },
        A2: {
          text: bilingual(
            'Comparar la referencia con el escenario que deshabilita t_ac.',
            'Compare the reference with the scenario where t_ac is disabled.',
          )[lang],
        },
      },
    };
  }
  if (id === 'clinic') {
    return {
      id: 'CLINIC-001',
      name: 'CLINIC-001',
      nature: 'fiction',
      source: {
        url: clinicSource,
        revision: historical,
        description: 'VALUE-CASE-CLINIC-001 · v1.1',
      },
      vsm: { elements: clinicElements, relations: clinicRelations },
      records: clinicRecords,
      artifacts: Object.fromEntries(
        clinicNotes.map(([es, en], i) => [
          `A${i + 1}`,
          {
            text: bilingual(es, en),
            ...(i === 4
              ? { references: clinicRecords.evidence.map((item) => item.id) }
              : i === 3
                ? {
                    references: [...clinicRecords.alternatives, ...clinicRecords.hypotheses].map(
                      (item) => item.id,
                    ),
                  }
                : {}),
          },
        ]),
      ),
    };
  }
  return {
    id: 'own',
    name,
    nature: 'reported',
    source: { description: lang === 'es' ? 'Aportado por el usuario' : 'User supplied' },
    model: {
      schema_version: 'collective-toy-input-001',
      model_id: 'working-model',
      initial_state: 'S0',
      states: ['S0'],
      transitions: [],
      relations: [],
      rule_profile: { type: 'temporal_prerequisite_graph', version: '1' },
      scenarios: [{ id: 'baseline', disabled_transitions: [] }],
      exploration: { max_depth: 4, max_trajectories: 1000 },
    },
  };
}
