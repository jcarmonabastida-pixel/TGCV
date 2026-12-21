// PT4.8 §§51–57 and CLINIC-001 v1.1 at d717c368. These prompts are not case records.
export const diamondPrompts = [
  [
    ['¿Qué representa cada grafo?', 'What does each graph represent?'],
    [
      'Distingue los estados y las transiciones del sistema de las transformaciones y sus relaciones en TGCV.',
      'Identify system states and transitions, then compare them with TGCV transformations and their relations.',
    ],
    [
      '¿Qué relación perderías de vista si solo miraras el grafo de estados?',
      'What relationship might you miss by looking only at the state graph?',
    ],
  ],
  [
    ['¿Qué paso deja de estar disponible desde A?', 'Which step becomes unavailable from A?'],
    [
      'Consulta el diagnóstico con A → C deshabilitado. Comprueba qué paso sigue habilitado desde A.',
      'Inspect the diagnosis with A → C disabled. Check which step is still enabled from A.',
    ],
    [
      'Distingue la posibilidad declarada de la disponibilidad desde un estado e historial.',
      'Distinguish a declared possibility from availability for a given state and history.',
    ],
  ],
  [
    ['¿Qué cambia al restaurar A → C?', 'What changes when you restore A → C?'],
    [
      'Crea una variante desde el escenario bloqueado y conserva ese escenario como referencia.',
      'Create a variant from the blocked scenario and keep that scenario as the reference.',
    ],
    [
      'Comprueba que la variante deja intacto el escenario de referencia.',
      'Check that the variant leaves the reference scenario intact.',
    ],
  ],
  [
    [
      '¿Qué posibilidad aparece después del primer paso?',
      'What becomes possible after the first step?',
    ],
    [
      'Compara los resultados de la variante y de la referencia. D se alcanza por B aun con A → C deshabilitado.',
      'Compare the variant and reference results. D remains reachable via B with A → C disabled.',
    ],
    [
      'Distingue cambios en estados alcanzables y cambios en las transiciones habilitadas al inicio.',
      'Distinguish a change in reachable states from a change in initially enabled transitions.',
    ],
  ],
  [
    ['¿Qué caminos llegan a D?', 'Which paths reach D?'],
    [
      'Explora la variante restaurada y filtra las candidatas por destino D. Inspecciona ambas rutas.',
      'Explore the restored variant, filter candidates by destination D, and inspect both routes.',
    ],
    [
      'Si la enumeración se trunca, una candidata ausente queda por investigar.',
      'If enumeration is truncated, an absent candidate remains an open question.',
    ],
  ],
  [
    ['¿En qué paso se detiene la secuencia?', 'At which step does the sequence stop?'],
    [
      'Compara una simulación por B con el intento por C en el escenario bloqueado. Inspecciona el primer bloqueo.',
      'Compare a simulation via B with an attempt via C in the blocked scenario. Inspect the first blocked step.',
    ],
    [
      'El prerrequisito histórico se puede probar con el fixture temporal separado.',
      'Use the separate temporal fixture to test a historical prerequisite.',
    ],
  ],
  [
    [
      '¿Qué criterio permitiría valorar lo obtenido?',
      'What criterion would help assess the outcome?',
    ],
    [
      'Registra una alternativa y un criterio con observador, unidad y contexto. Vincula A5 si hay evidencia.',
      'Record an alternative and a criterion with observer, unit and context. Link A5 when evidence is available.',
    ],
    [
      'Una nueva posibilidad deja abierta la pregunta de quién se beneficia y bajo qué salvaguardas.',
      'A new possibility leaves open who benefits and under what safeguards.',
    ],
  ],
  [
    [
      '¿Qué necesita otra persona para reproducir tu resultado?',
      'What would another person need to reproduce your result?',
    ],
    [
      'Exporta la ejecución desde Realizar y revisa ese paquete desde Recuperar. Conserva el expediente para retomar el caso.',
      'Export the run from Realize and inspect that package through Recover. Keep the case records so you can resume.',
    ],
    [
      'Revisa escenario, entradas, motor y alcance de la verificación antes de reutilizar la conclusión.',
      'Check the scenario, inputs, engine and scope of verification before reusing a conclusion.',
    ],
  ],
];

export const clinicPrompts = [
  ['¿Quién espera y qué debemos proteger?', 'Who is waiting and what should we protect?'],
  ['¿Qué podría explicar las demoras?', 'What might explain the delays?'],
  [
    '¿Cómo se relacionan personas, información y recursos?',
    'How do people, information and resources relate?',
  ],
  ['¿Qué cambiaría cada alternativa?', 'What would each alternative change?'],
  [
    '¿Qué decisión se puede justificar con lo que sabemos?',
    'Which decision can the available evidence support?',
  ],
  [
    '¿Qué tendría que cumplir un piloto antes de comenzar?',
    'What would a pilot need before it could start?',
  ],
  [
    '¿Qué podemos aprender de los resultados ficticios?',
    'What can we learn from the fictional outcomes?',
  ],
];

export const clinicChecks = [
  [
    'Contrasta los motivos de devolución y los datos ausentes en la entrada.',
    'Compare reasons for returns and missing intake data.',
  ],
  [
    'Examina antigüedad de pendientes, frecuencia de revisión y tiempos de resolución.',
    'Review backlog age, review frequency and resolution times.',
  ],
  [
    'Contrasta la demanda por tipo de solicitud con la capacidad planificada.',
    'Compare demand by request type with planned capacity.',
  ],
  [
    'Busca registros de pasos repetidos y su contexto.',
    'Look for records of duplicated steps and their context.',
  ],
  [
    'Desglosa tiempos por prioridad, tipo de solicitud y grupo cuando los datos lo permitan.',
    'Break down times by priority, request type and group where data permits.',
  ],
  [
    'Revisa series comparables de volumen y su cobertura temporal.',
    'Review comparable volume series and their coverage over time.',
  ],
];

export const clinicPlan = {
  scope: [
    'O1 · Propuesta ficticia de cuatro semanas para un equipo o segmento acotado.',
    'O1 · Fictional four-week proposal for one team or a limited segment.',
  ],
  responsible: [
    'Coordinación de citas. Referente clínico para las salvaguardas y patrocinador por confirmar.',
    'Appointments coordination. Clinical lead for safeguards and a sponsor to be confirmed.',
  ],
  resources: [
    'Tiempo del equipo y acceso autorizado al sistema de registro. Capacidad y datos pendientes de confirmar.',
    'Staff time and authorised access to the records system. Capacity and data still to be confirmed.',
  ],
  safeguards: [
    'Mantener las reglas de prioridad. Acordar controles de privacidad, carga, calidad y parada.',
    'Keep the priority rules. Agree controls for privacy, workload, quality and stopping.',
  ],
  actions: [
    'Validar línea base y roles. Proponer revisión diaria, asignación de seguimiento y escalado conforme a reglas vigentes. Revisar acceso, prioridad y carga durante el piloto y al cierre.',
    'Validate the baseline and roles. Propose daily review, assign follow-up and escalate under existing rules. Review access, priority and workload during the pilot and at close.',
  ],
  dependencies: [
    'Definiciones, capacidad, datos, responsables, criterios previos y autorización formal antes de iniciar.',
    'Definitions, capacity, data, named roles, criteria and formal authorisation before starting.',
  ],
};
