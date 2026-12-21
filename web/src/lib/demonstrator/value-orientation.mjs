// Activities and instrument relevance from PT4.8 §§21–34.
export const orientation = [
  {
    instruments: [0, 3, 5],
    activity: [
      'Registra el propósito, a quién afecta y bajo qué criterios considerarás un cambio.',
      'Record the purpose, who is affected and the criteria for considering a change.',
    ],
    outcome: [
      'A1 delimita qué quieres conseguir. Contrasta qué señales justifican explorar una oportunidad.',
      'A1 captures what you want to achieve. Examine which signals justify exploring an opportunity.',
    ],
  },
  {
    instruments: [0, 1, 2, 3],
    activity: [
      'Distingue señales, hipótesis y datos que faltan. Puedes consultar la evidencia en A5.',
      'Distinguish signals, hypotheses and missing data. Consult the evidence in A5.',
    ],
    outcome: [
      'A2 delimita la oportunidad. Revisa si ya puedes explicar a quién afecta y en qué contexto.',
      'A2 frames the opportunity. Consider whether you can explain who is affected and in what context.',
    ],
  },
  {
    instruments: [0, 1, 2, 3],
    activity: [
      'Inspecciona actores, relaciones y capacidades desde el VSM. Revisa los supuestos de cualquier formalización.',
      'Inspect actors, relationships and capabilities in the VSM. Review the assumptions behind any formalisation.',
    ],
    outcome: [
      'A3 documenta el sistema. Identifica qué representación es adecuada para la pregunta.',
      'A3 describes the system. Identify which representation fits the question.',
    ],
  },
  {
    instruments: [0, 1, 2, 3, 4, 5],
    activity: [
      'Conserva una referencia y explora intervenciones o alternativas. Formula mecanismos e hipótesis contrastables.',
      'Keep a reference and explore interventions or alternatives. Formulate mechanisms and testable hypotheses.',
    ],
    outcome: [
      'A4 reúne opciones. Contrasta los cambios observados con los criterios y la evidencia de A5.',
      'A4 gathers options. Compare the observed changes with your criteria and evidence in A5.',
    ],
  },
  {
    instruments: [3, 0, 1, 2, 4, 5],
    activity: [
      'Compara resultados por criterio, revisa contradicciones y decide, reformula o aplaza.',
      'Compare results by criterion, consider contradictions and decide, revise or defer.',
    ],
    outcome: [
      'A6 registra fundamento, autoridad y alcance. Cualquier autorización se registra por separado.',
      'A6 records rationale, authority and scope. Record any authorisation separately.',
    ],
  },
  {
    instruments: [4, 0, 1, 2, 3, 5],
    activity: [
      'Simula una secuencia sobre un modelo o prepara un plan A7. Registra una realización efectiva solo con permiso explícito.',
      'Simulate a sequence on a model or prepare an A7 plan. Record actual delivery only with explicit permission.',
    ],
    outcome: [
      'Inspecciona trazas y bloqueos. Documenta por separado lo simulado y lo observado.',
      'Inspect traces and blockages. Document simulated and observed results separately.',
    ],
  },
  {
    instruments: [5, 3, 0, 1, 2, 4],
    activity: [
      'Contrasta resultados por perspectiva y relaciona lo aprendido con criterio, contexto y evidencia.',
      'Compare outcomes by perspective and connect learning with criteria, context and evidence.',
    ],
    outcome: [
      'Registra en A8 qué mantendrías o revisarías. Abre otro ciclo conservando las referencias anteriores.',
      'Record in A8 what you would keep or reconsider. Start another cycle while preserving previous references.',
    ],
  },
];

// The fictional case has a primary workspace for each phase. All instruments remain available.
export const clinicInstruments = [0, 0, 0, 3, 3, 4, 5];
