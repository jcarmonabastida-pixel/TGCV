import type { Locale, RoutePair } from './site-navigation';

export interface Reading {
  slug: string;
  category: string;
  editionDate: string;
  publishedOn?: string;
  author?: string;
  title: string;
  summary: string;
  lead: string;
  sections: [string, string[]][];
  links: [string, string][];
}

export const readingsRoutes = { es: '/aprende/lecturas/', en: '/en/learn/readings/' } as const;

export const readings: Record<Locale, Reading>[] = [
  {
    "es": {
      "slug": "mas-alla-de-optimizar",
      "title": "Más allá de optimizar: transformar sistemas",
      "summary": "¿Y si el problema no estuviera en cómo hacemos las cosas, sino en lo que podemos llegar a hacer?",
      "lead": "Un equipo puede cumplir cada vez mejor sus tareas y seguir sin poder responder a una situación nueva. Mejorar el desempeño y cambiar las posibilidades de actuación son dos formas distintas —y complementarias— de intervenir sobre un sistema.",
      "sections": [
        [
          "Un cambio que no cabe en el procedimiento",
          [
            "Imaginemos una organización que recibe solicitudes de ayuda técnica. Cada solicitud pasa por un único equipo que la clasifica, la asigna y comprueba su resolución. Una mejor herramienta de registro reduce los errores y acelera el proceso. Ese avance es valioso si responde a las necesidades de sus usuarios, pero el recorrido disponible sigue siendo el mismo.",
            "Ahora supongamos que aparece un tipo de problema que requiere colaboración inmediata entre dos equipos. La organización podría seguir intentando acelerar la clasificación o examinar si resulta posible habilitar otra forma de coordinación. En el segundo caso, la cuestión no es solo cuánto mejora el proceso existente, sino qué otras actuaciones pasan a estar a su alcance."
          ]
        ],
        [
          "Dos preguntas diferentes",
          [
            "La optimización pregunta cómo obtener un resultado mejor bajo unas condiciones dadas. La transformación del sistema puede hacer que cambien las condiciones, las relaciones o las posibilidades mismas. No son categorías excluyentes: optimizar puede exigir cambios estructurales, y transformar puede servir a un objetivo de mejora.",
            "En TGCV interesa distinguir qué cambia en el desempeño de una operación y qué cambia en el espacio de transformaciones accesibles. Una alternativa puede existir en un diseño sin estar disponible de manera efectiva: hará falta comprobar recursos, conocimientos, permisos y condiciones de realización."
          ]
        ],
        [
          "No toda ampliación es una mejora",
          [
            "Abrir un nuevo recorrido no garantiza que convenga utilizarlo ni que sea sostenible. Puede introducir costes de coordinación, responsabilidades ambiguas o efectos que no se anticiparon. También puede ser razonable cerrar posibilidades que resultan perjudiciales.",
            "La pregunta útil no es si transformar resulta preferible a optimizar. Es qué posibilidades necesita el sistema para abordar una necesidad, qué cambios son viables y cómo podríamos comprobar si producen resultados valiosos. La respuesta dependerá del contexto y de las personas implicadas."
          ]
        ]
      ],
      "links": [
        [
          "Pensamiento Sistémico",
          "/library/foundations/systems-thinking/"
        ],
        [
          "Ingeniería de Sistemas",
          "/library/foundations/systems-engineering/"
        ]
      ],
      "category": "Reflexión",
      "editionDate": "2026-12-22"
    },
    "en": {
      "slug": "beyond-optimisation",
      "title": "Beyond optimisation: transforming systems",
      "summary": "What if the problem lay not in how we do things, but in what we are able to do?",
      "lead": "A team may perform its tasks increasingly well and still be unable to respond to a new situation. Improving performance and changing the possibilities for action are distinct—and complementary—ways to intervene in a system.",
      "sections": [
        [
          "A change that does not fit the procedure",
          [
            "Imagine an organisation receiving technical support requests. Every request goes through one team that classifies it, assigns it and checks its resolution. A better tracking tool reduces errors and speeds up the process. That improvement is valuable if it meets users’ needs, but the available route remains the same.",
            "Now suppose a new type of problem requires two teams to collaborate immediately. The organisation could keep trying to accelerate classification or examine whether another form of coordination could be enabled. In the latter case, the question concerns not only how much the existing process improves, but what other actions become available."
          ]
        ],
        [
          "Two different questions",
          [
            "Optimisation asks how to obtain a better result under given conditions. Transforming the system can change those conditions, the relationships or the possibilities themselves. The categories are not mutually exclusive: optimisation can require structural changes, and transformation can serve an improvement objective.",
            "TGCV is interested in distinguishing changes in the performance of an operation from changes in the space of accessible transformations. An alternative may exist in a design without being effectively available: resources, knowledge, permissions and conditions for realisation must be examined."
          ]
        ],
        [
          "Not every expansion is an improvement",
          [
            "Opening a new route does not guarantee that it is advisable to use it or that it is sustainable. It may introduce coordination costs, unclear responsibilities or unanticipated effects. It may also be reasonable to close possibilities that prove harmful.",
            "The useful question is not whether transformation is preferable to optimisation. It is which possibilities the system needs to address a need, which changes are feasible and how we could establish whether they produce valuable outcomes. The answer depends on the context and the people involved."
          ]
        ]
      ],
      "links": [
        [
          "Systems Thinking",
          "/en/library/foundations/systems-thinking/"
        ],
        [
          "Systems Engineering",
          "/en/library/foundations/systems-engineering/"
        ]
      ],
      "category": "Reflection",
      "editionDate": "2026-12-22"
    }
  },
  {
    "es": {
      "slug": "el-espacio-de-lo-posible",
      "title": "El espacio de lo posible",
      "summary": "Una decisión puede cambiar no solo el estado de un sistema, sino las alternativas que estarán disponibles después.",
      "lead": "Cuando imaginamos el futuro de un sistema, solemos pensar en resultados. Pero llegar a un resultado y poder recorrer distintos caminos hacia él son cuestiones diferentes. ¿Qué ocurre si cambiamos las condiciones que hacen posible uno de esos caminos?",
      "sections": [
        [
          "Un mapa sencillo",
          [
            "Pensemos en cuatro estados llamados A, B, C y D. En una primera configuración podemos ir de A a B y después a D. La transición de A a C no está habilitada, aunque existe una transición de C a D. Desde A, el estado C queda fuera del alcance del recorrido disponible.",
            "Si ahora habilitamos A → C, y las demás condiciones permanecen iguales, el modelo permite dos caminos hacia D: A → B → D y A → C → D. También podemos alcanzar C sin llegar a D. El ejemplo es deliberadamente abstracto: no describe una intervención real ni dice nada, por sí mismo, sobre el valor de esos caminos."
          ]
        ],
        [
          "Posibilidad, accesibilidad y elección",
          [
            "Que una transformación esté representada en el modelo no significa que resulte accesible en un escenario concreto. Una condición no satisfecha, una restricción o el estado actual del sistema pueden impedir su realización. La existencia de una ruta tampoco demuestra que se haya recorrido.",
            "Al analizar un sistema conviene distinguir las transformaciones representadas, las accesibles bajo las condiciones consideradas, los estados que pueden alcanzarse y las trayectorias que podrían recorrerse. Las preguntas no son equivalentes, aunque se relacionen entre sí."
          ]
        ],
        [
          "¿Podemos razonar sobre ese espacio?",
          [
            "La Inteligencia Transformacional plantea, como hipótesis de investigación, que un sistema pueda utilizar información sobre la estructura y evolución de sus posibilidades para orientar sus elecciones. No basta con observar que se abre una ruta o con ejecutar una operación correctamente para acreditar esa capacidad.",
            "El demostrador permite modificar la transición del ejemplo Diamond y observar las consecuencias dentro del modelo. Es una invitación a formular preguntas: qué cambió, qué sigue igual, qué condiciones se asumieron y qué habría que investigar antes de trasladar el resultado a un sistema real."
          ]
        ]
      ],
      "links": [
        [
          "Inteligencia Transformacional",
          "/library/foundations/transformational-intelligence/"
        ],
        [
          "Experimenta con Diamond",
          "/experimenta/"
        ]
      ],
      "category": "Experimento didáctico",
      "editionDate": "2026-12-22"
    },
    "en": {
      "slug": "the-space-of-possibilities",
      "title": "The space of possibilities",
      "summary": "A decision may change not only the state of a system, but the alternatives available afterwards.",
      "lead": "When imagining a system’s future, we often think about outcomes. But reaching an outcome and being able to take different paths towards it are distinct questions. What happens if we change the conditions that make one of those paths possible?",
      "sections": [
        [
          "A simple map",
          [
            "Consider four states named A, B, C and D. In an initial configuration, we can move from A to B and then to D. The transition from A to C is disabled, although a transition from C to D exists. From A, state C lies beyond the available route.",
            "If we now enable A → C and the other conditions remain the same, the model permits two paths towards D: A → B → D and A → C → D. We can also reach C without reaching D. The example is deliberately abstract: it does not describe an actual intervention or, by itself, say anything about the value of those paths."
          ]
        ],
        [
          "Possibility, accessibility and choice",
          [
            "The fact that a transformation is represented in the model does not mean that it is accessible in a particular scenario. An unmet condition, a restriction or the system’s current state may prevent its realisation. The existence of a route also does not demonstrate that it has been travelled.",
            "When analysing a system, it helps to distinguish the transformations represented, those accessible under the conditions considered, the states that can be reached and the trajectories that could be followed. These questions are related but not equivalent."
          ]
        ],
        [
          "Can we reason about that space?",
          [
            "Transformational Intelligence proposes, as a research hypothesis, that a system could use information about the structure and evolution of its possibilities to guide its choices. Observing that a route opens, or executing an operation successfully, does not establish that capability.",
            "The demonstrator lets you change the transition in the Diamond example and observe the consequences within the model. It is an invitation to ask questions: what changed, what remains unchanged, what conditions were assumed and what would need to be investigated before applying the result to a real system?"
          ]
        ]
      ],
      "links": [
        [
          "Transformational Intelligence",
          "/en/library/foundations/transformational-intelligence/"
        ],
        [
          "Experiment with Diamond",
          "/en/experiment/"
        ]
      ],
      "category": "Educational experiment",
      "editionDate": "2026-12-22"
    }
  },
  {
    "es": {
      "slug": "construir-valor-en-sistemas-cambiantes",
      "title": "Construir valor en sistemas cambiantes",
      "summary": "Abrir posibilidades es importante. Saber para quién, en qué condiciones y con qué consecuencias es otra cuestión.",
      "lead": "Un cambio puede resultar técnicamente posible, producir el resultado previsto y, aun así, no aportar lo que las personas necesitan. La construcción de valor requiere relacionar las posibilidades de transformación con propósitos, criterios y evidencias.",
      "sections": [
        [
          "¿Qué significa que algo haya mejorado?",
          [
            "Imaginemos un centro de formación que permite reservar plazas por internet y reduce el tiempo necesario para gestionar inscripciones. La organización puede apreciar el ahorro de trabajo; algunas personas pueden valorar la comodidad. Otras, que no disponen de conexión o habilidades digitales, podrían encontrar más dificultades. El ejemplo es ficticio, pero permite considerar distintas perspectivas sobre un mismo cambio.",
            "El valor no está contenido automáticamente en el cambio ni en una cifra aislada de rendimiento. Depende de quién evalúa el resultado, con qué criterios, bajo qué condiciones y en qué horizonte. Una valoración rigurosa necesita reconocer beneficios, costes, límites y posibles efectos distributivos."
          ]
        ],
        [
          "De la oportunidad a la evidencia",
          [
            "En TGCV, VALUE es un marco de trabajo en desarrollo para dar estructura a ese recorrido. Invita a considerar la intención de valor y comprender el sistema, conectar conocimientos y evidencias, explorar alternativas, decidir, actuar cuando corresponda y aprender de los resultados.",
            "Estos pasos no constituyen una receta que garantice valor. En el centro de formación habría que comparar las alternativas, incluir a las personas afectadas y decidir qué indicadores permitirían evaluar el acceso. Una propuesta favorable no equivale a una intervención autorizada; una intervención realizada tampoco equivale a un resultado valioso."
          ]
        ],
        [
          "Aprender antes de dar por concluido el cambio",
          [
            "Podríamos observar que disminuye el tiempo de inscripción sin saber si mejora la cobertura. ¿Se han contado las personas que no consiguieron inscribirse? ¿Se ha trasladado trabajo a otros equipos? ¿Cambian los resultados para distintos grupos? La ausencia de información obliga a mantener abiertas esas preguntas.",
            "Construir valor implica hacer explícito qué se espera conseguir, explorar posibilidades, evaluar resultados y revisar las decisiones cuando cambian las condiciones o aparece evidencia nueva. La transformación abre un campo de actuación; la valoración contextual ayuda a decidir qué hacer con él."
          ]
        ]
      ],
      "links": [
        [
          "Construcción de Valor",
          "/library/foundations/value-construction/"
        ],
        [
          "Guía del demostrador",
          "/library/guides/demonstrator/"
        ]
      ],
      "category": "Reflexión aplicada",
      "editionDate": "2026-12-22"
    },
    "en": {
      "slug": "building-value-in-changing-systems",
      "title": "Building value in changing systems",
      "summary": "Opening possibilities matters. Knowing for whom, under what conditions and with what consequences is a different question.",
      "lead": "A change may be technically feasible and produce the intended outcome, yet fail to deliver what people need. Value construction entails relating transformation possibilities to purposes, criteria and evidence.",
      "sections": [
        [
          "What does it mean for something to improve?",
          [
            "Imagine a training centre introducing online booking and reducing the time needed to process registrations. The organisation may appreciate the reduction in workload; some people may value the convenience. Others, without internet access or digital skills, might face greater difficulties. The example is fictional, but illustrates different perspectives on the same change.",
            "Value is not automatically contained in a change or an isolated performance figure. It depends on who evaluates the outcome, according to which criteria, under what conditions and over what time horizon. A rigorous assessment needs to acknowledge benefits, costs, limits and possible distributional effects."
          ]
        ],
        [
          "From opportunity to evidence",
          [
            "Within TGCV, VALUE is a framework under development for structuring that journey. It invites us to consider value intent and understand the system, connect knowledge and evidence, explore alternatives, decide, act when appropriate and learn from outcomes.",
            "These steps are not a recipe that guarantees value. At the training centre, alternatives would need to be compared, affected people included and indicators chosen to assess access. A favourable proposal is not an authorised intervention; a completed intervention is not necessarily a valuable outcome."
          ]
        ],
        [
          "Learning before declaring the change complete",
          [
            "We might observe shorter registration times without knowing whether coverage has improved. Have people who could not register been counted? Has workload shifted to other teams? Do outcomes differ across groups? A lack of information means these questions must remain open.",
            "Constructing value involves making intended outcomes explicit, exploring possibilities, assessing results and revisiting decisions as conditions change or new evidence emerges. Transformation opens a field of action; contextual assessment helps decide what to do with it."
          ]
        ]
      ],
      "links": [
        [
          "Value Construction",
          "/en/library/foundations/value-construction/"
        ],
        [
          "Demonstrator user guide",
          "/en/library/guides/demonstrator/"
        ]
      ],
      "category": "Applied reflection",
      "editionDate": "2026-12-22"
    }
  }
];

export function readingRoutes(item: Record<Locale, Reading>): RoutePair {
  return {
    es: readingsRoutes.es + item.es.slug + '/',
    en: readingsRoutes.en + item.en.slug + '/',
  };
}

export function readingMinutes(item: Reading): number {
  const text = [item.title, item.lead, ...item.sections.flatMap(([heading, paragraphs]) => [heading, ...paragraphs])].join(' ');
  return Math.max(1, Math.ceil(text.trim().split(/\s+/).length / 200));
}
