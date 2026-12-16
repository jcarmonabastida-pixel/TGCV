# Corpus de investigación v0.21 — candidato editorial
Metadatos internos no renderizables: corte d717c36831c7a203ec7cdc15c79bc23351f36e63. Fuentes: VP v0.4, RP v0.3, TCP v0.5, ARM v0.3, SIP v0.3, RII v0.2, MOI v0.2. Desarrollo editorial, no publicación. Referencias y figuras pendientes de auditoría. Ampliación v0.6: fuentes internas de trazabilidad 02_LITERATURE/SLR-1_GLOBAL_ARCHITECTURAL_ABSORPTION_MATRIX_v0.1.md, SLR-1_DECISION_AND_CONTRIBUTION_BOUNDARY_v0.1.md, SLR-1_OPERATIONAL_PROTOCOL_v0.1_RECONSTRUCTED.md (reconstrucción normativa, no original histórico), 00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_CANDIDATE_REGISTER_001.md, TGCV_APPLICATION_FIT_WP2_CROSS_CASE_SYNTHESIS_C01_C03_C04_C05_C08_001.md, 03_EXPERIMENTS/TSTC/tstc_fixture_engine_v003.py (preflight), matriz v1.51 para estado de ejecución y claims. No utilizar el estado científico histórico de los registros como estado actual. Extensiones matemáticas de Reach, trayectoria y evaluación: ejemplos didácticos condicionados, no formulaciones canónicas nuevas. Base TCP v0.5 §§2–4, 10; ARM v0.3 §§2–4; modelo formal histórico §5–6 no congelado.

Correctivo v0.18 (metadatos internos): DEC-WEB-ILL-004/005; V01 y V13–V18 son composiciones HTML nativas, no imágenes de texto; V02–V12 conservan ilustraciones. V08 sustituye el bloque Mermaid redundante. Delimitadores matemáticos compatibles con remark-math; ecuaciones independientes centradas por estilo compartido. Candidato técnico ab067acd9296dd6c5996efa9dba2e39d35b77164; revisión visual pendiente.

Correctivo v0.21 (metadatos internos no renderizables): referencias externas reconciliadas según PT2.3-SOURCES.md, commit 07076ac23fe14642b30d8fd7157cbb2ba1473998. Enlaces GitHub internos conservados exclusivamente para trazabilidad, no autorizados para exposición pública. Resolución HTTP directa de DOI y enlace específico D178 pendientes. Centrado de ecuaciones preferente, no obligatorio. Base técnica 3448659b98ecce76335d16d9a649fc7b10ce3573. No aceptación ni publicación.

# ES — La investigación TGCV

Comprender las posibilidades de transformación de los sistemas y su contribución a la construcción de valor.

### 1. ¿Qué queremos comprender?

<!-- Visual editorial V01 ES; ver PT2.3-VISUAL-RECON-001.md -->
[Visión y posicionamiento](/library/research/vision/) — Motivación, literatura y contribución.

### 2. ¿Cómo lo representamos?
[Concepto y Core](/library/research/concept-core/) — Fundamentos y formulación matemática.

### 3. ¿Qué hemos descubierto?
[Evidencias y preguntas abiertas](/library/research/evidence-open-questions/) — Experimentos, resultados y preguntas.

### 4. ¿Qué podemos conseguir?
[Impacto y transferencia](/library/research/impact-transfer/) — Potencial y maduración.

### 5. ¿Dónde podemos aplicarlo?
[Mapa de oportunidades](/library/research/opportunities/) — Contextos y acoplamiento entre dominios.

### 6. ¿Cómo seguimos avanzando?
[Guía de investigación](/library/research/guide/) — Métodos y colaboración.

# EN — Research overview

Understanding systems' transformation possibilities and their contribution to value construction.

### 1. What do we want to understand?

<!-- Visual editorial V01 EN; ver PT2.3-VISUAL-RECON-001.md -->
[Vision and positioning](/en/library/research/vision/) — Motivation, literature and contribution.

### 2. How do we represent it?
[Concept and Core](/en/library/research/concept-core/) — Foundations and mathematical formulation.

### 3. What have we discovered?
[Evidence and open questions](/en/library/research/evidence-open-questions/) — Experiments, findings and questions.

### 4. What could we achieve?
[Impact and transfer](/en/library/research/impact-transfer/) — Potential and maturation.

### 5. Where could we apply it?
[Opportunity map](/en/library/research/opportunities/) — Contexts and cross-domain coupling.

### 6. How do we move forward?
[Research guide](/en/library/research/guide/) — Methods and collaboration.

# ES — Visión y posicionamiento

## Más allá de lo que un sistema hace

Imaginemos dos organizaciones que hoy prestan el mismo servicio. Una puede adaptarlo a nuevas necesidades, combinar recursos y acceder a tecnologías alternativas; la otra depende de una configuración rígida. Sus resultados presentes pueden ser semejantes, pero sus posibilidades de evolución son diferentes. Comprender esa diferencia exige mirar no solo lo que un sistema es o hace, sino también lo que puede llegar a hacer y cómo cambian esas posibilidades.

Esta es la pregunta que articula TGCV: ¿cómo se transforman las posibilidades de transformación de un sistema y qué consecuencias tiene esa dinámica para su evolución y la construcción de valor?

## De las posibilidades a la transformación

Una posibilidad no es todavía una acción realizada. Un agente de IA puede disponer de una herramienta cuyo uso no está autorizado; una infraestructura puede estar reparada sin que se hayan restablecido las condiciones externas para utilizarla. Para estudiar estas situaciones necesitamos distinguir las transformaciones candidatas de aquellas que son accesibles bajo las condiciones presentes.

El interés no reside únicamente en identificar esas alternativas, sino en comprender cómo aparecen, desaparecen o se reconfiguran, y cómo ello modifica las trayectorias futuras. Esta perspectiva conecta el pensamiento sistémico, que sitúa las posibilidades en su contexto, con la ingeniería de sistemas, que permite representarlas y estudiar sus cambios. Introduce también dos preguntas complementarias: cómo reconocer y navegar esas posibilidades (inteligencia transformacional) y cómo evaluar sus consecuencias (construcción de valor).

## El diálogo con la literatura científica

¿Hasta qué punto esta forma de mirar los sistemas aporta algo que no conocemos ya? Para responder, desarrollamos una revisión sistemática de literatura orientada a comparar arquitecturas analíticas, buscando deliberadamente antecedentes capaces de cuestionar nuestra propuesta. No bastaba encontrar palabras semejantes: había que comparar qué representa cada enfoque, cómo explica el cambio y qué consecuencias permite estudiar.

### Las posibilidades también evolucionan

<!-- Visual editorial V02 ES; ver PT2.3-VISUAL-RECON-001.md -->

La investigación sobre sistemas autoadaptativos proporciona un punto de partida especialmente cercano. [Gheibi y Weyns (2024)](https://doi.org/10.1145/3636428) estudian espacios de adaptación cuyas opciones pueden desaparecer o emerger con el tiempo. Esta aportación obliga a reconocer que la dinámica de las opciones accesibles no es una novedad por sí misma. Los sistemas de transición reconfigurables y los grafos reactivos ([Cunha et al., 2026](https://doi.org/10.1007/978-3-031-94748-3_9)) ofrecen otra perspectiva: las propias estructuras de transición pueden modificarse durante la ejecución.

La misma inquietud aparece en un contexto muy diferente. [Dagnino y Mariani (2007)](https://doi.org/10.1007/978-3-540-49465-2_17) estudian la coevolución de capacidades y oportunidades organizacionales, distinguiendo posibilidades potenciales y realizadas. La literatura de capacidades dinámicas ([Teece et al., 1997](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z)) sitúa la transformación de capacidades en el problema de la adaptación estratégica. El diálogo entre estas disciplinas permite preguntar si existen distinciones analíticas comunes sin identificar indebidamente una capacidad empresarial con una transición de software.

### Las posibilidades no son todas del mismo tipo

La investigación sobre alcanzabilidad y viabilidad estudia qué estados pueden alcanzarse bajo determinadas restricciones ([Maidens et al., 2013](https://doi.org/10.1016/j.automatica.2013.03.020)). Los trabajos sobre espacios de posibilidades de [Ross et al. (2025)](https://doi.org/10.1111/ejn.70038) se centran en resultados disponibles. El adyacente posible ([Devereaux et al., 2024](https://doi.org/10.1007/s00191-024-00855-9)), la generatividad y los rangos expresivos ([Smith y Whitehead, 2010](https://doi.org/10.1145/1814256.1814260)) examinan cómo aparecen nuevas configuraciones y resultados. La ingeniería dirigida por modelos estudia transformaciones y espacios de diseño.

Estas perspectivas son complementarias, pero no necesariamente equivalentes: una operación accesible, un estado alcanzable y un resultado posible representan objetos distintos. Esta distinción orientó la comparación hacia la identidad de las transformaciones y las condiciones que permiten realizarlas, en lugar de limitarla a contar opciones.

### De los antecedentes a una contribución contrastable

La revisión comparó semejanza terminológica, equivalencia de constructos, equivalencia estructural y absorción de la arquitectura completa. Para ello examinó si los antecedentes representaban explícitamente el sistema, las transformaciones accesibles, sus condiciones de admisibilidad, su cambio temporal, las relaciones con alcance y trayectoria y los mecanismos explicativos.

El resultado, dentro de la cobertura documentada, no identificó una absorción completa de la arquitectura. Sin embargo, las comparaciones posteriores reconocieron una elevada redundancia local, particularmente en los espacios de adaptación. La contribución candidata se precisó así: una arquitectura mínima de traducción transversal que preserve la semántica de cada dominio y distinga accesibilidad, ejecución, alcanzabilidad, trayectoria, resultado y valor.

La cuestión científica que emerge no es si podemos renombrar conceptos conocidos, sino si esta traducción permite identificar diferencias relevantes que otras representaciones no hacen explícitas. Esa es una pregunta susceptible de contrastación y refutación.

## De la propuesta científica a su contraste
La formulación adquiere interés científico cuando permite plantear preguntas que pueden contrastarse. ¿Cambian realmente los espacios accesibles? ¿Es ese cambio distinto del alcance? ¿Puede influir causalmente en las trayectorias y en el valor? El programa ha abordado estas preguntas mediante diseños complementarios.

El estudio de versiones de paquetes de software ha mostrado que las posibilidades accesibles cambian frecuentemente y que su cambio no equivale al cambio de alcance potencial. La investigación sobre banca rural ha identificado una contribución causal empírica delimitada a trayectorias posteriores. Un experimento sintético sobre continuidad de admisión ha establecido una contribución causal delimitada a un indicador de valor. Estos resultados no son intercambiables: responden a preguntas distintas con diseños distintos.

El horizonte científico es establecer cuándo la representación añade información, cuándo las relaciones son identificables y cuándo la traducción conserva significado. Los resultados negativos y las fronteras de identificación forman parte de ese horizonte.

La siguiente etapa es construir el lenguaje que permite estudiar estas preguntas: Concepto y Core.

## Referencias científicas

- Gheibi, O. & Weyns, D. (2024). Dealing with Drift of Adaptation Spaces in Learning-based Self-Adaptive Systems Using Lifelong Self-Adaptation. ACM Transactions on Autonomous and Adaptive Systems, 19(1), article 5, 57 pp. [DOI](https://doi.org/10.1145/3636428).
- Cunha, J., Madeira, A. & Barbosa, L. S. (2026). Paraconsistent Reactive Graphs. SEFM 2024 Collocated Workshops, LNCS 15551, 105–111. [DOI](https://doi.org/10.1007/978-3-031-94748-3_9).
- Dagnino, G. B. & Mariani, M. M. (2007). Dynamic gap bridging and realized gap set development: The strategic role of the firm in the coevolution of capability space and opportunity space. Innovation, Industrial Dynamics and Structural Transformation, 321–341. [DOI](https://doi.org/10.1007/978-3-540-49465-2_17).
- Teece, D. J., Pisano, G. & Shuen, A. (1997). Dynamic Capabilities and Strategic Management. Strategic Management Journal, 18(7), 509–533. [DOI](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z).
- Maidens, J. N., Kaynama, S., Mitchell, I. M., Oishi, M. M. K. & Dumont, G. A. (2013). Lagrangian methods for approximating the viability kernel in high-dimensional systems. Automatica, 49(7), 2017–2029. [DOI](https://doi.org/10.1016/j.automatica.2013.03.020).
- Ross, L. N., Jirsa, V. & McIntosh, A. R. (2025). The Possibility Space Concept in Neuroscience: Possibilities, Constraints, and Explanations. European Journal of Neuroscience, 61(5), e70038. [DOI](https://doi.org/10.1111/ejn.70038).
- Devereaux, A., Koppl, R. & Kauffman, S. (2024). Creative evolution in economics. Journal of Evolutionary Economics, 34, 489–514. [DOI](https://doi.org/10.1007/s00191-024-00855-9).
- Smith, G. & Whitehead, J. (2010). Analyzing the Expressive Range of a Level Generator. Proceedings of the 2010 Workshop on Procedural Content Generation in Games, article 4, 1–7. [DOI](https://doi.org/10.1145/1814256.1814260).

# EN — Vision and positioning

## Beyond what a system does

Imagine two organizations delivering the same service today. One can adapt it to new needs, combine resources and access alternative technologies; the other depends on a rigid configuration. Their present outcomes may be similar, but their possibilities for evolution differ. Understanding that difference requires looking beyond what a system is or does to what it can become capable of doing and how those possibilities change.

This is the question organizing TGCV: how do a system's possibilities for transformation themselves change, and what consequences does that dynamic have for its evolution and value construction?

## From possibilities to transformation

A possibility is not yet a realized action. An AI agent may have a tool whose use is not authorized; infrastructure may be repaired before the external conditions for using it are restored. Studying these situations requires distinguishing candidate transformations from those accessible under current conditions.

The interest lies not only in identifying alternatives but in understanding how they emerge, disappear or are reconfigured and how this changes future trajectories. This perspective connects systems thinking, which situates possibilities in context, with systems engineering, which provides ways to represent and study their changes. It also introduces two complementary questions: how to recognize and navigate those possibilities (transformational intelligence), and how to evaluate their consequences (value construction).

## Dialogue with the scientific literature

How far does this way of looking at systems contribute something we do not already know? To answer, we conducted a systematic literature review comparing analytical architectures and deliberately seeking prior work capable of challenging our proposal. Similar words were not enough: we needed to compare what each approach represents, how it explains change and which consequences it enables us to study.

### Possibilities themselves evolve

<!-- Visual editorial V02 EN; ver PT2.3-VISUAL-RECON-001.md -->

Research on self-adaptive systems provides a particularly close starting point. [Gheibi and Weyns (2024)](https://doi.org/10.1145/3636428) study adaptation spaces whose options can disappear or emerge over time. This contribution requires acknowledging that changing accessible options are not novel in themselves. Reconfigurable transition systems and reactive graphs ([Cunha et al., 2026](https://doi.org/10.1007/978-3-031-94748-3_9)) offer another perspective: transition structures themselves can change during execution.

The same concern appears in a very different context. [Dagnino and Mariani (2007)](https://doi.org/10.1007/978-3-540-49465-2_17) study the coevolution of organizational capabilities and opportunities, distinguishing potential and realized possibilities. Dynamic capabilities literature ([Teece et al., 1997](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z)) places capability transformation within strategic adaptation. Dialogue between these disciplines raises the question of shared analytical distinctions without equating a business capability with a software transition.

### Possibilities are not all of the same kind

Reachability and viability research studies which states can be reached under given constraints ([Maidens et al., 2013](https://doi.org/10.1016/j.automatica.2013.03.020)). Work on possibility spaces by [Ross et al. (2025)](https://doi.org/10.1111/ejn.70038) focuses on available outcomes. The adjacent possible ([Devereaux et al., 2024](https://doi.org/10.1007/s00191-024-00855-9)), generativity and expressive ranges ([Smith and Whitehead, 2010](https://doi.org/10.1145/1814256.1814260)) examine how new configurations and outcomes emerge. Model-driven engineering studies transformations and design spaces.

These perspectives are complementary but not necessarily equivalent: an accessible operation, a reachable state and a possible outcome are distinct objects. This distinction directed the comparison towards transformation identity and conditions enabling execution, rather than merely counting options.

### From prior work to a testable contribution

The review compared terminological similarity, construct equivalence, structural equivalence and absorption of the complete architecture. It examined whether prior work explicitly represented the system, accessible transformations, admissibility conditions, temporal change, relationships with reach and trajectory, and explanatory mechanisms.

Within documented coverage, the review did not identify complete architectural absorption. Subsequent comparisons nevertheless recognized substantial local redundancy, particularly in adaptation spaces. The candidate contribution was thus refined: a minimal transversal translation architecture preserving domain semantics and distinguishing accessibility, execution, reachability, trajectory, outcome and value.

The scientific question is not whether we can rename known concepts, but whether translation identifies relevant distinctions that other representations do not make explicit. That question is open to testing and falsification.

## From scientific proposal to testing
The formulation becomes scientifically interesting when it supports testable questions. Do accessible spaces actually change? Is that change distinct from reachability? Can it causally influence trajectories and value? The programme has addressed these questions through complementary designs.

Research on software package versions has shown that accessible possibilities frequently change and that their change is distinct from potential reachability change. Rural banking research has identified a bounded empirical causal contribution to subsequent trajectories. A synthetic experiment on continuity of admission has established a bounded causal contribution to a value endpoint. These findings are not interchangeable: they address different questions through different designs.

The scientific horizon is to establish when the representation adds information, when relationships are identifiable and when translation preserves meaning. Negative findings and identification boundaries are part of that horizon.

The next step is to build the language for studying these questions: Concept and Core.

## Scientific references

- Gheibi, O. & Weyns, D. (2024). Dealing with Drift of Adaptation Spaces in Learning-based Self-Adaptive Systems Using Lifelong Self-Adaptation. ACM Transactions on Autonomous and Adaptive Systems, 19(1), article 5, 57 pp. [DOI](https://doi.org/10.1145/3636428).
- Cunha, J., Madeira, A. & Barbosa, L. S. (2026). Paraconsistent Reactive Graphs. SEFM 2024 Collocated Workshops, LNCS 15551, 105–111. [DOI](https://doi.org/10.1007/978-3-031-94748-3_9).
- Dagnino, G. B. & Mariani, M. M. (2007). Dynamic gap bridging and realized gap set development: The strategic role of the firm in the coevolution of capability space and opportunity space. Innovation, Industrial Dynamics and Structural Transformation, 321–341. [DOI](https://doi.org/10.1007/978-3-540-49465-2_17).
- Teece, D. J., Pisano, G. & Shuen, A. (1997). Dynamic Capabilities and Strategic Management. Strategic Management Journal, 18(7), 509–533. [DOI](https://doi.org/10.1002/%28SICI%291097-0266%28199708%2918%3A7%3C509%3A%3AAID-SMJ882%3E3.0.CO%3B2-Z).
- Maidens, J. N., Kaynama, S., Mitchell, I. M., Oishi, M. M. K. & Dumont, G. A. (2013). Lagrangian methods for approximating the viability kernel in high-dimensional systems. Automatica, 49(7), 2017–2029. [DOI](https://doi.org/10.1016/j.automatica.2013.03.020).
- Ross, L. N., Jirsa, V. & McIntosh, A. R. (2025). The Possibility Space Concept in Neuroscience: Possibilities, Constraints, and Explanations. European Journal of Neuroscience, 61(5), e70038. [DOI](https://doi.org/10.1111/ejn.70038).
- Devereaux, A., Koppl, R. & Kauffman, S. (2024). Creative evolution in economics. Journal of Evolutionary Economics, 34, 489–514. [DOI](https://doi.org/10.1007/s00191-024-00855-9).
- Smith, G. & Whitehead, J. (2010). Analyzing the Expressive Range of a Level Generator. Proceedings of the 2010 Workshop on Procedural Content Generation in Games, article 4, 1–7. [DOI](https://doi.org/10.1145/1814256.1814260).

# ES — Concepto y Core

La pregunta planteada en Visión y posicionamiento requiere una representación que distinga el sistema, sus posibilidades de transformación y las consecuencias de sus cambios. Construiremos esa representación paso a paso, desde el sistema hasta el valor.

## Sistema y representación

### ¿Qué necesitamos representar?

<!-- Visual editorial V03 ES; ver PT2.3-VISUAL-RECON-001.md -->

Retomemos el ejemplo del agente de IA. El agente, sus herramientas y su configuración forman parte del sistema que estudiamos. Las condiciones externas de autorización pueden cambiar sin que se haya ejecutado una tarea. Para explicar qué operaciones quedan disponibles necesitamos distinguir el sistema de la representación de sus posibilidades.

Esta distinción es fruto de una revisión de la arquitectura científica: el espacio accesible depende del sistema y sus condiciones, pero hacerlo explícito resulta indispensable cuando queremos estudiar cómo cambia. No necesitamos postular una entidad ontológica adicional para analizar ese fenómeno.

El núcleo ontológico vigente es el sistema S. El espacio accesible no es un segundo objeto ontológico independiente: es una representación analítica del sistema bajo condiciones relevantes. La interacción puede explicar modificaciones del sistema y su contexto, sin constituir un primitivo adicional.

$$
\mathrm{Core}_{ontological}=S
$$

$$
T_{\mathrm{acc},t}=F(S_t,C_t,L)
$$

Sea $U_\tau$ el universo candidato declarado y $P_\tau$ una regla de accesibilidad previa a la ejecución:

$$
T_{\mathrm{acc},t}=\{\tau\in U_\tau\mid P_\tau(S_t,C_t,L)=1\}
$$

Aquí $C_t$ representa el contexto y $L$ las restricciones, recursos y condiciones de admisibilidad. Una transformación candidata no es un estado, ni su ejecución demuestra por sí sola que era accesible bajo las condiciones de decisión originales. La regla no puede utilizar información futura ni el resultado que se pretende explicar.

## Dinámica

### Cuando una transformación modifica otras posibilidades

<!-- Visual editorial V04 ES; ver PT2.3-VISUAL-RECON-001.md -->

La ejecución de una operación puede modificar el estado del sistema; también pueden cambiar las condiciones externas sin que el sistema ejecute ninguna operación. En ambos casos interesa comparar la estructura accesible antes y después. Por ejemplo, conceder permiso de modificación a un agente puede abrir una alternativa; revocar simultáneamente el permiso de consulta puede cerrar otra. El número de alternativas podría mantenerse aunque su composición cambie.

La formulación científica vigente expresa el cambio estructural, no una resta escalar:

$$
\Delta T_{\mathrm{acc}}(t,t+1)=T_{\mathrm{acc},t+1}\not\simeq T_{\mathrm{acc},t}
$$

La notación representa la diferencia estructural bajo la semántica declarada; no asigna por sí misma magnitud ni signo de valor.

El fenómeno central es la modificación de la estructura accesible. Para conjuntos comparables A y B en instantes consecutivos, la siguiente descomposición es una derivación didáctica de teoría de conjuntos, no un axioma adicional:

$$
A=T_{\mathrm{acc},t},\quad B=T_{\mathrm{acc},t+1}
$$
$$
G=B\setminus A,\quad D=A\setminus B,\quad K=A\cap B
$$

En conjuntos finitos, $|B|-|A|=|G|-|D|$. La expansión estricta conserva las alternativas anteriores e incorpora otras; la contracción estricta pierde alternativas sin incorporar otras; la persistencia conserva el conjunto; la reconfiguración combina ganancias y pérdidas. Una reconfiguración puede mantener o cambiar la cardinalidad.

Ejemplo didáctico: A contiene a,b,c y B contiene a,b,d. Ambos tienen tres elementos, pero c deja de ser accesible y d pasa a serlo. El cambio no se detecta contando alternativas.

## De la accesibilidad a la alcanzabilidad: un ejemplo formal

<!-- Visual editorial V05 ES; ver PT2.3-VISUAL-RECON-001.md -->

La accesibilidad responde a una pregunta sobre transformaciones: ¿qué operaciones son admisibles ahora? La alcanzabilidad responde a una pregunta diferente: ¿a qué configuraciones permiten llegar esas operaciones? Para ilustrar la diferencia, consideremos un modelo determinista de un paso, con una función de transición $f(s,\tau)$. Esta es una instanciación didáctica, no una definición universal de Reach.

$$
R_1(s)=\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}
$$

Supongamos que dos operaciones distintas, a y b, conducen a la configuración x, mientras c conduce a y. Si inicialmente son accesibles a y c, y posteriormente b y c, el espacio de transformaciones cambia, pero el conjunto de destinos sigue siendo {x,y}. Si desaparece c, el alcance se reduce a {x}. Si se incorpora una operación hacia z, aparece un nuevo destino. La comparación exige mantener explícitas las condiciones y la semántica de transición.

Para una extensión didáctica de horizonte finito, definimos $R_0=\{s_0\}$ y:

$$
R_{h+1}=\bigcup_{s\in R_h}\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}
$$

Esta recurrencia presupone que el estado contiene las condiciones necesarias para evaluar cada transición; si contexto, restricciones o tiempo cambian, deben incorporarse explícitamente al modelo. No presupone que los sistemas reales sean deterministas. Tampoco implica que el estudio empírico de alcance potencial de un paso haya validado horizontes superiores.

Una trayectoria admisible de longitud n puede representarse como:

$$
\omega=(s_0,\tau_0,s_1,\ldots,\tau_{n-1},s_n),\qquad \tau_i\in T_{\mathrm{acc}}(s_i),\quad s_{i+1}=f(s_i,\tau_i)
$$

Dos trayectorias pueden alcanzar el mismo destino con diferentes operaciones, costes o tiempos. El conjunto de destinos no conserva necesariamente esa información. Una trayectoria posible tampoco es una trayectoria realizada.

## Del resultado a su evaluación

<!-- Visual editorial V06 ES; ver PT2.3-VISUAL-RECON-001.md -->

En una instanciación didáctica, sea $O(\omega)$ una medida de resultado y $v(O(\omega),c)$ una regla evaluativa explícita en un contexto c. No se propone una función universal de valor. Por ejemplo, dos procesos pueden completar la misma tarea, pero requerir recursos distintos; si el criterio de evaluación incluye esos recursos, los resultados funcionales iguales pueden recibir evaluaciones distintas. Inversamente, añadir una alternativa que nunca se utiliza puede dejar inalterado el indicador de valor.

La evidencia sintética disponible demuestra precisamente que el incremento de accesibilidad no implica necesariamente incremento de valor. El experimento causal posterior identifica una contribución a un indicador específico de continuidad de admisión, bajo condiciones explícitas. La formulación general debe conservar ambas conclusiones.

## Inteligencia transformacional

### Decidir teniendo en cuenta las posibilidades futuras

<!-- Visual editorial V07 ES; ver PT2.3-VISUAL-RECON-001.md -->

Hasta aquí hemos descrito cómo cambian las posibilidades. Surge entonces una pregunta distinta: ¿puede un sistema de decisión reconocer esos cambios y seleccionar acciones teniendo en cuenta las posibilidades que abrirán o cerrarán?

Como ejemplo didáctico, imaginemos dos acciones con el mismo resultado inmediato. Una conserva alternativas para resolver una contingencia posterior; la otra las elimina. Elegir la primera puede ser coherente con una estrategia sensible a posibilidades futuras, pero observar esa elección una sola vez no demuestra que exista tal mecanismo. Podría deberse a una preferencia fija.

Para distinguir ambas explicaciones, el programa ha desarrollado una línea experimental sobre selección de acciones y seguimiento del espacio futuro. Sus resultados aportan evidencia acotada sobre mecanismos, trazabilidad y potencia de diseño; la validación general del constructo sigue siendo una pregunta científica.

La capacidad de seleccionar acciones atendiendo a cómo cambian las posibilidades futuras constituye una línea de investigación. Una preferencia estable por una acción puede parecer navegación inteligente sin que exista seguimiento del espacio futuro. Los diseños experimentales deben discriminar ambas explicaciones. La evidencia disponible localiza mecanismos y límites de discriminación, sin establecer una capacidad general validada.

## Identificación parcial
No es universalmente necesario enumerar exhaustivamente todas las alternativas. Una investigación puede identificar una transformación concreta, reconstruir el estado y contexto previos, especificar una regla de admisibilidad independiente del resultado y reconstruir la transición. La falta de información sobre otras alternativas limita el alcance de la inferencia, pero no invalida automáticamente el estudio.

## La cadena analítica completa

<!-- Visual editorial V08 ES; ver PT2.3-VISUAL-RECON-001.md -->

$$
\text{mecanismo}\to(S_t,C_t)\to(S_{t+1},C_{t+1})
$$

$$
\to\Delta T_{\mathrm{acc}}\to\Delta Reach\to\Delta Trajectory\to Outcome\to Value
$$

La primera parte representa la modificación de las condiciones del sistema; la segunda examina sus consecuencias analíticas y evaluativas. La interacción es un mecanismo explicativo posible, no un primitivo ontológico. Las flechas no afirman causalidad universal ni identifican efectos mediados individuales.


La evidencia estructural distingue accesibilidad y alcance potencial de un paso. La evidencia de banca rural identifica una contribución causal empírica delimitada a trayectorias. La evidencia sintética identifica una contribución causal delimitada de una intervención estructural a continuidad de admisión, sin identificar por separado todos los eslabones intermedios. El criterio de valor debe permanecer independiente. La extensión empírica del vínculo con valor, su predicción y la generalización siguen siendo preguntas de investigación.

## Diccionario científico integrado

| Concepto | Definición y frontera |
|---|---|
| Sistema $S$ | Objeto ontológico mínimo; su representación de estado depende del dominio. |
| Contexto $C$ | Condiciones relevantes para evaluar las transformaciones. |
| Restricciones y recursos $L$ | Condiciones de admisibilidad de la operacionalización. |
| Transformación $\tau$ | Operación candidata distinguible del estado y de su resultado. |
| Accesibilidad | Admisibilidad de una transformación bajo condiciones declaradas antes de observar el resultado, expresada por $P_\tau(S,C,L)=1$. |
| Espacio accesible | Conjunto de candidatos que satisfacen esa regla. |
| Cambio de accesibilidad | Modificación de membresía o estructura, sin signo valorativo inherente. |
| Alcanzabilidad (Reach) | Configuraciones o estados alcanzables mediante transiciones admisibles, bajo semántica y horizonte declarados. |
| Trayectoria | Desarrollo temporal ordenado de estados y transiciones; distinguir posible de realizado. |
| Resultado (Outcome) | Consecuencia observada, medida independientemente de la definición de accesibilidad. |
| Valor (Value) | Consecuencia evaluativa dependiente de un criterio explícito y contexto; no sinónimo de resultado. |
| Inteligencia transformacional | Constructo de investigación sobre reconocimiento y navegación de posibilidades cambiantes; su validez general requiere pruebas discriminantes. |

Con esta arquitectura podemos distinguir qué ha demostrado cada estudio y qué preguntas siguen abiertas.

## Fuentes de investigación y evidencias

- [Documento de concepto contrastable](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/TCP/TGCV-EXT-TCP-001_v0.5.md).
- [Mapa de arquitectura de investigación](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).

# EN — Concept and Core

The question introduced in Vision and positioning requires a representation distinguishing the system, its transformation possibilities and the consequences of their changes. We build that representation step by step, from system to value.

## System and representation

### What do we need to represent?

<!-- Visual editorial V03 EN; ver PT2.3-VISUAL-RECON-001.md -->

Return to the AI agent example. The agent, its tools and configuration form part of the system under study. External authorization conditions may change without any task being executed. Explaining which operations become available requires distinguishing the system from the representation of its possibilities.

This distinction follows from a review of the scientific architecture: accessible space depends on the system and its conditions, but making it explicit is indispensable when studying how it changes. No additional ontological entity needs to be postulated.

The current ontological core is the system S. Accessible space is not a second independent ontological object: it is an analytical representation of the system under relevant conditions. Interaction may explain changes in system and context without constituting an additional primitive.

$$
\mathrm{Core}_{ontological}=S
$$
$$
T_{\mathrm{acc},t}=F(S_t,C_t,L)
$$

Let $U_\tau$ be the declared candidate universe and $P_\tau$ a pre-execution accessibility rule:

$$
T_{\mathrm{acc},t}=\{\tau\in U_\tau\mid P_\tau(S_t,C_t,L)=1\}
$$

Here $C_t$ represents context and $L$ constraints, resources and admissibility conditions. A candidate transformation is not a state, nor does its execution alone establish that it was accessible under the original decision conditions. The rule cannot use future information or the outcome it is intended to explain.

## Dynamics

### When a transformation changes other possibilities

<!-- Visual editorial V04 EN; ver PT2.3-VISUAL-RECON-001.md -->

Executing an operation may modify system state; external conditions may also change without the system executing any operation. In both cases we compare accessible structure before and after. Granting modification permission to an agent may open one alternative while simultaneously revoking query permission closes another. The number of alternatives could remain unchanged while their composition changes.

The current scientific formulation expresses structural change, not scalar subtraction:

$$
\Delta T_{\mathrm{acc}}(t,t+1)=T_{\mathrm{acc},t+1}\not\simeq T_{\mathrm{acc},t}
$$

The notation represents structural difference under declared semantics; it does not itself assign a magnitude or evaluative sign.

The central phenomenon is change in accessible structure. For comparable sets A and B at consecutive times, the following decomposition is a didactic set-theoretic derivation, not an additional axiom:

$$
A=T_{\mathrm{acc},t},\quad B=T_{\mathrm{acc},t+1}
$$
$$
G=B\setminus A,\quad D=A\setminus B,\quad K=A\cap B
$$

For finite sets, $|B|-|A|=|G|-|D|$. Strict expansion retains previous alternatives and adds others; strict contraction loses alternatives without adding others; persistence retains the set; reconfiguration combines gains and losses. Reconfiguration may preserve or change cardinality.

Didactic example: A contains a,b,c and B contains a,b,d. Both have three elements, but c ceases to be accessible and d becomes accessible. Counting alternatives does not detect this change.

## From accessibility to reachability: a formal example

<!-- Visual editorial V05 EN; ver PT2.3-VISUAL-RECON-001.md -->

Accessibility asks which transformations are admissible now. Reachability asks which configurations those operations can attain. To illustrate the distinction, consider a deterministic one-step model with transition function $f(s,\tau)$. This is a didactic instantiation, not a universal definition of Reach.

$$
R_1(s)=\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}
$$

Suppose distinct operations a and b lead to configuration x, while c leads to y. If a and c are initially accessible and b and c subsequently become accessible, transformation space changes but the destination set remains {x,y}. Removing c reduces reach to {x}. Adding an operation leading to z introduces a new destination. Comparison requires explicit conditions and transition semantics.

For a didactic finite-horizon extension, define $R_0=\{s_0\}$ and:

$$
R_{h+1}=\bigcup_{s\in R_h}\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}
$$

This recurrence assumes the state contains the conditions required to evaluate each transition; changing context, constraints or time must be represented explicitly. It does not assume real systems are deterministic or imply that empirical one-step potential reachability research has validated longer horizons.

An admissible trajectory of length n can be represented as:

$$
\omega=(s_0,\tau_0,s_1,\ldots,\tau_{n-1},s_n),\qquad \tau_i\in T_{\mathrm{acc}}(s_i),\quad s_{i+1}=f(s_i,\tau_i)
$$

Two trajectories may reach the same destination with different operations, costs or durations. Destination sets need not retain this information. A possible trajectory is not a realized trajectory.

## From outcome to evaluation

<!-- Visual editorial V06 EN; ver PT2.3-VISUAL-RECON-001.md -->

In a didactic instantiation, let $O(\omega)$ measure an outcome and $v(O(\omega),c)$ be an explicit evaluative rule in context c. No universal value function is proposed. For example, two processes may complete the same task while requiring different resources; if the evaluation criterion includes those resources, identical functional outcomes may receive different evaluations. Conversely, adding an alternative that is never used may leave the value endpoint unchanged.

Available synthetic evidence demonstrates that increased accessibility need not increase value. The subsequent causal experiment identifies a contribution to a specific continuity-of-admission endpoint under explicit conditions. The general formulation must preserve both conclusions.

## Transformational intelligence

### Making decisions with future possibilities in mind

<!-- Visual editorial V07 EN; ver PT2.3-VISUAL-RECON-001.md -->

So far we have described how possibilities change. A different question now arises: can a decision system recognize those changes and select actions taking account of the possibilities they will open or close?

As a didactic example, imagine two actions with the same immediate outcome. One preserves alternatives for addressing a later contingency; the other removes them. Choosing the first may be consistent with a future-possibility-sensitive strategy, but observing that choice once does not establish such a mechanism. It could reflect a fixed preference.

To distinguish these explanations, the programme has developed an experimental line on action selection and future-space tracking. Its findings provide bounded mechanism, traceability and design-power evidence; general construct validation remains a scientific question.

The ability to select actions with regard to changing future possibilities is a research direction. A stable action preference may resemble intelligent navigation without tracking future space. Experimental designs must discriminate these explanations. Available evidence localizes mechanisms and discrimination boundaries without establishing a validated general capability.

## Partial identification
Exhaustive enumeration of alternatives is not universally required. Research may identify a concrete transformation, reconstruct prior state and context, specify an outcome-independent admissibility rule and reconstruct the transition. Missing information about other alternatives limits inference but does not automatically invalidate the study.

## The complete analytical chain

<!-- Visual editorial V08 EN; ver PT2.3-VISUAL-RECON-001.md -->

$$
\text{mechanism}\to(S_t,C_t)\to(S_{t+1},C_{t+1})
$$

$$
\to\Delta T_{\mathrm{acc}}\to\Delta Reach\to\Delta Trajectory\to Outcome\to Value
$$

The first part represents modification of system conditions; the second examines analytical and evaluative consequences. Interaction is a possible explanatory mechanism, not an ontological primitive. The arrows do not assert universal causality or identify individual mediated effects.


Structural evidence distinguishes accessibility from one-step potential reachability. Rural banking evidence identifies a bounded empirical causal contribution to trajectories. Synthetic evidence identifies a bounded causal contribution of a structural intervention to continuity of admission, without separately identifying all intermediate links. The value criterion must remain independent. Empirical extension of the value link, prediction and generalization remain research questions.

## Integrated scientific glossary

| Concept | Definition and boundary |
|---|---|
| System $S$ | Minimal ontological object; its state representation is domain-dependent. |
| Context $C$ | Conditions relevant to evaluating transformations. |
| Constraints and resources $L$ | Admissibility conditions of the operationalization. |
| Transformation $\tau$ | Candidate operation distinct from state and its outcome. |
| Accessibility | Admissibility of a transformation under declared conditions before observing the outcome, expressed by $P_\tau(S,C,L)=1$. |
| Accessible space | Set of candidates satisfying that rule. |
| Accessibility change | Membership or structural change, without inherent evaluative sign. |
| Reachability (Reach) | Configurations or states attainable through admissible transitions under declared semantics and horizon. |
| Trajectory | Ordered temporal development of states and transitions; distinguish possible from realized. |
| Outcome | Observed consequence, measured independently of the accessibility definition. |
| Value | Evaluative consequence dependent on explicit criteria and context; not synonymous with outcome. |
| Transformational intelligence | Research construct concerning recognition and navigation of changing possibilities; general validity requires discriminating tests. |

With this architecture we can distinguish what each study has established and which questions remain open.

## Research sources and evidence

- [Testable concept paper](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/TCP/TGCV-EXT-TCP-001_v0.5.md).
- [Architectural research map](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).

# ES — Evidencias y preguntas abiertas

La arquitectura anterior distingue preguntas que no pueden responderse con una sola prueba. Primero debemos observar si las posibilidades cambian y si ese cambio se distingue del alcance; después, investigar sus consecuencias sobre trayectorias y valor. Los estudios de reconstrucción complementan esa secuencia al determinar qué puede medirse en cada dominio.

## Dinámica en ecosistemas de software

### Cuando cambiar no significa crecer

<!-- Visual editorial V09 ES; ver PT2.3-VISUAL-RECON-001.md -->

Para investigar la dinámica de las transformaciones accesibles, realizamos un estudio estructural de la evolución de paquetes del ecosistema Rust. Este contexto ofrece una oportunidad singular para observar el fenómeno: las versiones sucesivas dejan un registro de configuraciones y dependencias que permite comparar posibilidades a través del tiempo. La pregunta no era si el software mejora con cada versión, sino si la estructura de alternativas accesibles permanece estable y si contar alternativas basta para describir su evolución.

La respuesta obliga a distinguir expansión de reconfiguración. De los 438.203 cambios observados, 426.122 fueron reconfiguraciones: aproximadamente el 97,24 % de los cambios. La imagen de una evolución que simplemente añade opciones resulta insuficiente en esta representación. También importa qué alternativas desaparecen y cuáles ocupan su lugar.

El análisis de 516.061 pares de versiones adyacentes distinguió 3.786 contracciones, 8.295 expansiones, 77.858 persistencias y 426.122 reconfiguraciones. El 84,91 % mostró cambios. La representación estructural permitió distinguir 159.921 cambios de accesibilidad sin cambio de alcance potencial de un paso y 278.282 con cambio de alcance. En 266.201 pares se observó igual cardinalidad del alcance con distinta pertenencia. Estos resultados corresponden a la representación estructural estudiada, no a ejecución observada del gestor de paquetes.

## De la accesibilidad a las trayectorias

### Del espacio de posibilidades a la vida de las personas

Observar una modificación estructural no basta para saber si influye en lo que sucede después. Para investigar esa relación se necesita una intervención identificable y una trayectoria posterior que pueda medirse por separado. Desarrollamos un análisis TGCV del estudio de apertura de sucursales bancarias en entornos rurales de [Barboni, Field y Pande (2022)](https://isps.yale.edu/resource/rural-banks-can-reduce-poverty-experimental-evidence-from-870-indian-villages), basado en un diseño de asignación aleatoria de apertura temprana. El caso permite distinguir la disponibilidad estructural de servicios de las decisiones posteriores de los hogares.

La distinción es importante: si definiéramos el acceso a un préstamo por el hecho de haberlo contratado, confundiríamos la posibilidad con su realización. La asignación aleatoria de apertura temprana permite estudiar una modificación de las condiciones de acceso sin definirla a partir de la conducta posterior.

En este estudio, la apertura temprana aleatorizada de sucursales modifica la infraestructura de acceso a servicios financieros. La representación distingue las capacidades estructurales introducidas —préstamos, ahorro, seguros y asesoramiento— de su utilización posterior. La reconstrucción longitudinal, con 74 de 74 archivos auditados, sustenta una contribución causal empírica delimitada a trayectorias posteriores. No identifica un efecto universal ni un efecto causal sobre valor.

## De la accesibilidad al valor

### La pregunta más exigente

<!-- Visual editorial V10 ES; ver PT2.3-VISUAL-RECON-001.md -->

Incluso si las posibilidades influyen en las trayectorias, ¿cuándo contribuyen al valor? Una alternativa adicional puede no utilizarse, o puede conducir a un resultado que no mejora el criterio de evaluación. El programa examinó primero esta separación mediante escenarios sintéticos emparejados, donde una alternativa adicional coexistía con valor inalterado. A partir de ahí, la pregunta dejó de ser si más opciones son siempre mejores y pasó a ser bajo qué condiciones una intervención de accesibilidad produce una contribución causal medible.

Para abordar esta pregunta diseñamos un experimento sintético sobre la contribución causal de la accesibilidad a la construcción de valor. Elegimos como indicador específico la continuidad de admisión: la posibilidad de continuar siendo admitido bajo las reglas del sistema. El experimento estudia cómo cambia ese indicador como consecuencia de una intervención estructural. El diseño sintético permite controlar mecanismos y contrastar condiciones favorables, adversas e inciertas sin confundir el indicador con una medida universal de valor.

En la fase confirmatoria de este experimento estudiamos una intervención estructural directa sobre la accesibilidad y su contribución a la continuidad de admisión, definida como indicador de valor en esa construcción. Tras 6.400 asignaciones de calibración, la confirmación utilizó nueve condiciones, veinte mundos por condición, 744 unidades y 186 grupos por mundo, diez asignaciones por mundo. Los 1.800 registros primarios se reprodujeron exactamente mediante una segunda ejecución; no se combinaron para inferencia.

La condición favorable de referencia presentó un efecto de +17,6013 puntos porcentuales, con intervalo simultáneo condicional del 95 % [14,0434; 21,1591]. Tres condiciones mostraron efectos positivos, dos adversos y cuatro inciertos. Cinco de seis contrastes preespecificados fueron direccionales. La atribución exige contraste efectivo de accesibilidad, condiciones previas comunes, exclusión de vías alternativas no resueltas, aislamiento de interferencia y medición completa del resultado especificado.

El mecanismo favorable estaba incorporado al generador sintético. Recuperarlo respalda la operacionalización causal dentro de esa construcción, no una ley descubierta independientemente en sistemas materiales. La inferencia se limita al banco finito y a la incertidumbre de asignación. La extensión empírica y la predicción requieren estudios propios. Otro estudio sintético mostró que una alternativa accesible adicional puede coexistir con valor construido inalterado.

## Investigar cómo se eligen las posibilidades futuras

<!-- Visual editorial V11 ES; ver PT2.3-VISUAL-RECON-001.md -->

La formulación de inteligencia transformacional plantea un desafío experimental: una elección aparentemente sensible al futuro podría explicarse por una preferencia estable por una acción. Para distinguir ambas explicaciones desarrollamos una serie de experimentos de selección en los que se reasignan las estructuras de transformación futura.

En uno de los experimentos exploratorios, la reasignación produjo una reorganización dependiente de la condición experimental de la correspondencia entre la acción seleccionada y el perfil asociado. El contraste de interacción entre identidad de acción, perfil y condición obtuvo un estadístico chi-cuadrado de 2902,9464 con nueve grados de libertad. El resultado localiza una diferencia en esa correspondencia, pero no identifica un mecanismo único ni demuestra inteligencia transformacional general.

Un estudio metodológico complementario examinó la capacidad del diseño para detectar efectos mediante simulación Monte Carlo: cuarenta condiciones de diseño y mil réplicas por condición. La calibración bajo la hipótesis nula y el comportamiento creciente de la potencia permiten fundamentar el diseño de futuras pruebas, no afirmar que el constructo esté validado. La pregunta sigue siendo cómo discriminar de manera convincente el seguimiento de posibilidades futuras frente a explicaciones alternativas.

## Cuando una transformación atraviesa dominios

<!-- Visual editorial V12 ES; ver PT2.3-VISUAL-RECON-001.md -->

Para estudiar si la misma representación puede conservar significado en sistemas heterogéneos, desarrollamos un demostrador sintético que conecta tres contextos: orquestación de infraestructura digital, agentes de IA y movilidad eléctrica. En lugar de suponer que compartir vocabulario demuestra transversalidad, definimos transformaciones candidatas y reglas de admisibilidad propias de cada contexto.

En la infraestructura digital, perder la confianza en un nodo cierra la opción de desplegar allí. En el agente, retirar la autorización de repositorio cierra tres operaciones: inspeccionar, abrir una solicitud de cambios y modificar el repositorio; consultar la base de datos y completar la tarea permanecen admisibles según las reglas del escenario. En movilidad eléctrica, reducir la capacidad de red cierra dos alternativas de inicio de carga. Los tres controles negativos preservaron los espacios accesibles.

El demostrador también estudia dos conexiones mediante reglas sintéticas explícitas. Una restricción de seguridad en la infraestructura revoca permisos del agente. En un segundo escenario independiente, una modificación autorizada del repositorio cambia un requisito de movilidad y cierra una alternativa de redirección de carga. No se trata de una secuencia única en la que el agente modifica un repositorio después de perder autorización.

La comparación es tan importante como la ejecución: reconstruimos los conjuntos factibles con un modelo de orquestación de estados finitos, una matriz de control de acceso con flujo de trabajo y un modelo de factibilidad de recursos. Los tres modelos convencionales recuperaron los mismos conjuntos que TGCV. Este resultado de equivalencia local permite estudiar una representación común sin atribuirle superioridad inexistente. La posible aportación adicional reside en la traducción entre dominios y requiere pruebas comparativas específicas.

## Evidencia metodológica y límites
Para comprobar si la representación puede trasladarse a otros dominios, desarrollamos estudios de software adaptativo, planificación, verificación probabilística y transformación de modelos. Estos estudios aportan reconstrucción e instrumentación reproducibles bajo semánticas específicas. Otros estudios muestran que disponer de datos estructurales y longitudinales no basta para identificar accesibilidad. La evidencia negativa y los resultados indeterminados delimitan la aplicabilidad, no se reinterpretan como confirmaciones.

## Preguntas que continúan
La replicación independiente de la contribución a trayectorias, la extensión causal empírica del resultado sintético, la predicción separada de valor, la suficiencia de trayectorias de mayor horizonte, la utilidad transversal y la comparación con antecedentes son preguntas distintas. Resolver una no cierra automáticamente las demás.

Estos resultados permiten formular hipótesis de intervención y explorar su potencial de transferencia.

## Fuentes de investigación y evidencias

- [Reconstrucción temporal de accesibilidad en Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_FULL_TEMPORAL_TACC_DELTA_TACC_v0.1_RESULT_REVIEW.md).
- [Reconstrucción de alcanzabilidad potencial en Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_POTENTIAL_REACH_TEMPORAL_RECONSTRUCTION_v0.1_RESULT_REVIEW.md).
- [Consolidación de evidencia causal empírica sobre trayectorias](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Consolidación de evidencia causal sintética sobre valor](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Auditoría de experimentos sintéticos entre dominios](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).

## Fuente externa del estudio de banca rural

- Barboni, G., Field, E. & Pande, R. (2022). [Rural Banks Can Reduce Poverty: Experimental Evidence from 870 Indian Villages](https://isps.yale.edu/resource/rural-banks-can-reduce-poverty-experimental-evidence-from-870-indian-villages). Yale ISPS (registro institucional; análisis TGCV diferenciado).
- Pande, R., Barboni, G. & Field, E. (2022). [Rural Banks Can Reduce Poverty: Experimental Evidence from 870 Indian Villages - Household Data](https://doi.org/10.60600/YU/M5AO1B). Yale Dataverse, V2.

# EN — Evidence and open questions

The preceding architecture distinguishes questions that cannot be answered by a single test. First we must observe whether possibilities change and whether that change differs from reachability; then investigate consequences for trajectories and value. Reconstruction studies complement this sequence by determining what can be measured in each domain.

## Dynamics in software ecosystems

### When change does not mean growth

<!-- Visual editorial V09 EN; ver PT2.3-VISUAL-RECON-001.md -->

To investigate accessible transformation dynamics, we conducted a structural study of package evolution in the Rust ecosystem. This context offers a distinctive opportunity to observe the phenomenon: successive versions record configurations and dependencies, allowing comparison of possibilities over time. The question was not whether software improves with each release, but whether accessible alternatives remain stable and whether counting them adequately describes their evolution.

The answer requires distinguishing expansion from reconfiguration. Of 438,203 observed changes, 426,122 were reconfigurations: approximately 97.24% of changes. In this representation, evolution cannot adequately be pictured as simply adding options. Which alternatives disappear and which replace them also matters.

Analysis of 516,061 adjacent version pairs distinguished 3,786 contractions, 8,295 expansions, 77,858 persistences and 426,122 reconfigurations. Changes occurred in 84.91%. The structural representation distinguished 159,921 accessibility changes without one-step potential reachability change and 278,282 with reachability change. In 266,201 pairs, reachability cardinality was equal but membership differed. These findings concern the studied structural representation, not observed package-manager execution.

## From accessibility to trajectories

### From possibility spaces to people's lives

Observing structural change is not enough to establish whether it influences what happens next. Studying that relationship requires an identifiable intervention and a subsequent trajectory that can be measured separately. We conducted a TGCV analysis of the rural bank branch opening study by [Barboni, Field and Pande (2022)](https://isps.yale.edu/resource/rural-banks-can-reduce-poverty-experimental-evidence-from-870-indian-villages), based on a randomized early-opening design. The case distinguishes structural service availability from subsequent household decisions.

The distinction matters: defining access to a loan by whether it was taken up would confuse possibility with realization. Random assignment of early opening allows changes in access conditions to be studied without defining them through later behaviour.

In this study, randomized early branch opening changes infrastructure for access to financial services. The representation distinguishes introduced structural capabilities — loans, savings, insurance and advice — from subsequent use. Longitudinal reconstruction, with 74 of 74 files audited, supports a bounded empirical causal contribution to subsequent trajectories. It identifies neither a universal effect nor a causal effect on value.

## From accessibility to value

### The more demanding question

<!-- Visual editorial V10 EN; ver PT2.3-VISUAL-RECON-001.md -->

Even if possibilities influence trajectories, when do they contribute to value? An additional alternative may remain unused or lead to an outcome that does not improve the evaluation criterion. The programme first examined this separation through paired synthetic scenarios in which an additional alternative coexisted with unchanged value. The question then shifted from whether more options are always better to the conditions under which an accessibility intervention makes a measurable causal contribution.

To address this question we designed a synthetic experiment on the causal contribution of accessibility to value construction. We selected continuity of admission as a specific endpoint: the possibility of continued admission under system rules. The experiment studies how that endpoint changes following a structural intervention. The synthetic design allows mechanisms to be controlled and favorable, adverse and uncertain conditions compared without treating the endpoint as a universal measure of value.

In the confirmatory phase of this experiment we studied a direct structural accessibility intervention and its contribution to continuity of admission, defined as a value endpoint within that construction. After 6,400 calibration assignments, confirmation used nine conditions, twenty worlds per condition, 744 units and 186 clusters per world, and ten assignments per world. The 1,800 primary records were reproduced exactly in a second execution; they were not pooled for inference.

The favorable reference condition showed an effect of +17.6013 percentage points, with a simultaneous conditional 95% interval [14.0434, 21.1591]. Three conditions showed positive effects, two adverse and four uncertain. Five of six prespecified contrasts were directional. Attribution requires effective accessibility contrast, common pre-intervention conditions, exclusion of unresolved alternative pathways, interference isolation and complete measurement of the specified endpoint.

The favorable mechanism was embedded in the synthetic generator. Recovering it supports causal operationalization within that construction, not an independently discovered law of material systems. Inference is limited to the finite bank and assignment uncertainty. Empirical extension and prediction require their own studies. Another synthetic study showed that an additional accessible alternative can coexist with unchanged constructed value.

## Investigating how future possibilities are selected

<!-- Visual editorial V11 EN; ver PT2.3-VISUAL-RECON-001.md -->

Transformational intelligence poses an experimental challenge: a choice apparently sensitive to the future could reflect a stable action preference. To distinguish these explanations, we developed a series of selection experiments reassigning future transformation structures.

In one exploratory experiment, reassignment produced a condition-dependent reorganization of the correspondence between selected action and associated profile. The interaction test between action identity, profile and condition yielded a chi-square statistic of 2902.9464 with nine degrees of freedom. This locates a difference in that correspondence but does not identify a unique mechanism or establish general transformational intelligence.

A complementary methodological study examined design sensitivity through Monte Carlo simulation: forty design conditions and one thousand replicates per condition. Null calibration and increasing power behavior inform future test design, rather than establish construct validity. The question remains how to convincingly discriminate future-possibility tracking from alternative explanations.

## When a transformation crosses domains

<!-- Visual editorial V12 EN; ver PT2.3-VISUAL-RECON-001.md -->

To investigate whether the same representation can preserve meaning in heterogeneous systems, we developed a synthetic demonstrator connecting three contexts: digital infrastructure orchestration, AI agents and electric mobility. Rather than assuming that shared vocabulary demonstrates transversality, we defined candidate transformations and admissibility rules specific to each context.

In digital infrastructure, losing trust in a node closes the option of deploying there. In the agent, withdrawing repository authorization closes three operations: inspection, opening a pull request and modifying the repository; querying the database and completing the task remain admissible under scenario rules. In electric mobility, reducing grid capacity closes two charging-start alternatives. All three negative controls preserved accessible spaces.

The demonstrator also studies two connections through explicit synthetic rules. An infrastructure security restriction revokes agent permissions. In a second independent scenario, an authorized repository modification changes a mobility requirement and closes a charging-redirection alternative. This is not a single sequence in which an agent modifies a repository after losing authorization.

Comparison matters as much as execution: we reconstructed feasible sets using a finite-state orchestration model, an access-control matrix with workflow, and a resource feasibility model. All three conventional models recovered the same sets as TGCV. This local equivalence allows a common representation to be studied without claiming nonexistent superiority. Any additional contribution from cross-domain translation requires specific comparative tests.

## Methodological evidence and boundaries
To examine whether the representation can transfer to other domains, we conducted studies of adaptive software, planning, probabilistic verification and model transformation. These studies provide reproducible reconstruction and instrumentation under specific semantics. Other studies show that structural and longitudinal data alone do not identify accessibility. Negative and indeterminate findings delimit applicability rather than being reinterpreted as confirmations.

## Continuing questions
Independent replication of the trajectory contribution, empirical causal extension of the synthetic result, separate value prediction, longer-horizon trajectory sufficiency, transversal usefulness and comparison with prior art are distinct questions. Resolving one does not automatically resolve the others.

These findings enable intervention hypotheses and exploration of their transfer potential.

## Research sources and evidence

- [Temporal accessibility reconstruction in Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_FULL_TEMPORAL_TACC_DELTA_TACC_v0.1_RESULT_REVIEW.md).
- [Potential reachability reconstruction in Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_POTENTIAL_REACH_TEMPORAL_RECONSTRUCTION_v0.1_RESULT_REVIEW.md).
- [Consolidation of empirical causal evidence on trajectories](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Consolidation of synthetic causal evidence on value](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Audit of synthetic cross-domain experiments](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).

## External source for the rural banking study

- Barboni, G., Field, E. & Pande, R. (2022). [Rural Banks Can Reduce Poverty: Experimental Evidence from 870 Indian Villages](https://isps.yale.edu/resource/rural-banks-can-reduce-poverty-experimental-evidence-from-870-indian-villages). Yale ISPS (institutional record; distinct from the TGCV analysis).
- Pande, R., Barboni, G. & Field, E. (2022). [Rural Banks Can Reduce Poverty: Experimental Evidence from 870 Indian Villages - Household Data](https://doi.org/10.60600/YU/M5AO1B). Yale Dataverse, V2.

# ES — Impacto y transferencia

Los resultados anteriores permiten pasar de una pregunta descriptiva a una pregunta de diseño: ¿podemos intervenir sobre las condiciones que configuran las posibilidades de un sistema? Pensemos en una infraestructura que recupera una capacidad, o en un agente que adquiere acceso autorizado a una herramienta. El interés práctico está en identificar qué cambia y qué consecuencias puede tener, no solo en ejecutar una operación.

## De la evidencia a una aplicación

### Diseñar para ampliar o preservar posibilidades

El potencial de uso de TGCV reside en cambiar la unidad de análisis de una intervención. Además de preguntar si una solución funciona hoy, podemos preguntar qué alternativas conserva, cuáles elimina y qué nuevas decisiones habilita mañana. En ingeniería, esto motiva métodos de monitorización de posibilidades y evaluación de arquitecturas; en organizaciones, análisis de capacidades y restricciones; en sistemas inteligentes, hipótesis sobre decisiones que tienen en cuenta opciones futuras.

Consideremos un agente de IA que puede consultar información pero no modificar un repositorio. Incorporar una autorización cambia su espacio de actuación, aunque todavía no ejecute ninguna modificación. Una representación explícita permitiría comparar la configuración anterior y posterior, identificar dependencias y examinar trayectorias de trabajo. El beneficio adicional frente a modelos de permisos y flujos existentes es una pregunta de aplicación que debe medirse.

Una representación de posibilidades cambiantes puede ayudar a formular hipótesis de intervención: qué restricciones modificar, qué capacidades incorporar o qué alternativas conservar. Su utilidad práctica debe medirse, no deducirse de la elegancia de la representación. La madurez científica, la viabilidad técnica, la preparación para transferencia y el impacto realizado son dimensiones diferentes.

Un proceso de transferencia comienza con un problema concreto y una línea de base. Define las transformaciones candidatas, sus condiciones de accesibilidad y el mecanismo de intervención. Después establece qué resultado se medirá y, si se reivindica valor, qué criterio independiente permitirá evaluarlo. Un demostrador puede verificar funcionamiento técnico sin demostrar beneficio organizativo.

## De observar posibilidades a diseñar intervenciones

Imaginemos un equipo responsable de una infraestructura que debe seguir prestando servicio mientras cambian sus recursos, dependencias y restricciones. Una evaluación convencional puede mostrar que el servicio funciona hoy. Una evaluación complementaria de sus posibilidades de transformación preguntaría qué alternativas de recuperación, adaptación o sustitución seguirían disponibles si cambiasen esas condiciones.

### Cinco líneas de aplicación

<!-- Visual editorial V13 ES; ver PT2.3-VISUAL-RECON-001.md -->

#### Monitorizar las posibilidades de transformación

Identificar cómo evolucionan las alternativas disponibles de un sistema, más allá de monitorizar su estado y comportamiento actuales.

**Conexión científica:** el estudio estructural de paquetes Rust muestra cambios de accesibilidad y su distinción respecto al alcance potencial.

#### Comprender los mecanismos de transformación

Identificar qué cambios en capacidades, recursos, restricciones e interacciones abren o cierran posibilidades.

**Conexión científica:** los estudios de software adaptativo y el demostrador sintético multidominio permiten representar cambios de admisibilidad bajo condiciones explícitas.

#### Diseñar sistemas y arquitecturas

Explorar arquitecturas teniendo en cuenta sus posibilidades de adaptación, recuperación y evolución.

**Conexión científica:** los estudios de reconstrucción de transiciones y recuperación funcional motivan la comparación de alternativas arquitectónicas.

#### Desarrollar sistemas inteligentes de decisión

Investigar decisiones que incorporen las consecuencias sobre los espacios de transformación futuros.

**Conexión científica:** los experimentos de inteligencia transformacional estudian cómo distinguir el seguimiento de posibilidades futuras de preferencias estables.

#### Construir valor mediante la transformación

Diseñar intervenciones y evaluar sus efectos sobre las trayectorias, los resultados y el valor.

**Conexión científica:** el estudio empírico de banca rural y el experimento sintético sobre continuidad de admisión aportan respaldos causales acotados y distintos para trayectorias y un indicador de valor, respectivamente.

Estas cinco líneas conectan Pensamiento Sistémico, Ingeniería de Sistemas, Inteligencia Transformacional y Construcción de Valor. Son direcciones de aplicación motivadas por la investigación, no beneficios operativos demostrados.

### Del conocimiento al impacto

<!-- Visual editorial V14 ES; ver PT2.3-VISUAL-RECON-001.md -->

El recorrido de transferencia comienza con una pregunta científica y evidencia reproducible, continúa con replicación y delimitación de condiciones, y permite formular un principio reutilizable. Después se necesita maduración técnica, una hipótesis de aplicación concreta, un demostrador controlado, medición frente a una referencia y, finalmente, adopción y valor demostrado.

Estas etapas distinguen cuatro dimensiones: madurez científica, técnica, de transferencia e impacto realizado. La primera dispone de resultados acotados; la segunda se encuentra en desarrollo temprano; la tercera es exploratoria; la cuarta aún no cuenta con valor atribuible a TGCV demostrado en producción. La colaboración académica, doctoral, industrial y los programas competitivos de investigación son vías posibles para recorrer estas etapas.

## Colaboración y maduración
La investigación académica, las tesis doctorales, los programas competitivos y la investigación industrial ofrecen vías complementarias. Los resultados causales actuales permiten formular hipótesis más precisas sobre trayectorias y valor, incluyendo efectos adversos o nulos. No trasladan automáticamente magnitudes de efecto a otros dominios. La progresión desde hipótesis hasta impacto requiere evidencia específica, comparación y condiciones de parada.

El siguiente capítulo sitúa estas posibilidades en contextos concretos de aplicación.

## Fuentes de investigación y evidencias

- [Investigación e impacto](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/RII/TGCV-EXT-RII-001_v0.2.md).
- [Prospecto de investigación](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.3.md).
- [Consolidación de evidencia causal sintética sobre valor](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).

# EN — Impact and transfer

The preceding findings allow us to move from description to design: can we intervene in the conditions shaping a system's possibilities? Consider infrastructure recovering a capability or an agent acquiring authorized access to a tool. The practical interest lies in identifying what changes and its possible consequences, not merely executing an operation.

## From evidence to application

### Designing to expand or preserve possibilities

TGCV's potential lies in changing the unit of analysis of an intervention. Beyond asking whether a solution works today, we can ask which alternatives it preserves, which it removes and which future decisions it enables. In engineering this motivates possibility monitoring and architecture assessment; in organizations, capability and constraint analysis; in intelligent systems, hypotheses about decisions that account for future options.

Consider an AI agent that can query information but cannot modify a repository. Adding authorization changes its action space even before any modification is executed. An explicit representation could compare configurations, identify dependencies and examine work trajectories. Added benefit over existing permission and workflow models is an application question requiring measurement.

A representation of changing possibilities may help formulate intervention hypotheses: which constraints to modify, which capabilities to acquire or which alternatives to preserve. Practical usefulness must be measured, not inferred from representational elegance. Scientific maturity, technical feasibility, transfer readiness and realized impact are different dimensions.

Transfer begins with a concrete problem and baseline. It defines candidate transformations, accessibility conditions and the intervention mechanism. It then establishes which outcome will be measured and, if value is claimed, which independent criterion will evaluate it. A demonstrator may verify technical functioning without demonstrating organizational benefit.

## From observing possibilities to designing interventions

Imagine a team responsible for infrastructure that must continue delivering service as resources, dependencies and constraints change. A conventional assessment may show that the service works today. A complementary assessment of transformation possibilities would ask which recovery, adaptation or replacement alternatives would remain available if conditions changed.

### Five application directions

<!-- Visual editorial V13 EN; ver PT2.3-VISUAL-RECON-001.md -->

#### Monitor transformation possibilities

Identify how a system's available alternatives evolve, beyond monitoring its current state and behavior.

**Scientific connection:** the structural study of Rust packages shows accessibility changes and their distinction from potential reach.

#### Understand transformation mechanisms

Identify which changes in capabilities, resources, constraints and interactions open or close possibilities.

**Scientific connection:** adaptive software studies and the synthetic cross-domain demonstrator represent admissibility changes under explicit conditions.

#### Design systems and architectures

Explore architectures in terms of their possibilities for adaptation, recovery and evolution.

**Scientific connection:** transition reconstruction and functional recovery studies motivate comparison of architectural alternatives.

#### Develop intelligent decision systems

Investigate decisions that account for consequences for future transformation spaces.

**Scientific connection:** transformational intelligence experiments investigate how to distinguish future-possibility tracking from stable preferences.

#### Construct value through transformation

Design interventions and evaluate their effects on trajectories, outcomes and value.

**Scientific connection:** the empirical rural banking study and the synthetic continuity-of-admission experiment provide distinct bounded causal support for trajectories and a value endpoint, respectively.

These five directions connect Systems Thinking, Systems Engineering, Transformational Intelligence and Value Construction. They are research-informed application directions, not demonstrated operational benefits.

### From knowledge to impact

<!-- Visual editorial V14 EN; ver PT2.3-VISUAL-RECON-001.md -->

Transfer begins with a scientific question and reproducible evidence, proceeds through replication and boundary conditions, and enables formulation of a reusable principle. Technical maturation, a concrete application hypothesis, a controlled demonstrator, measurement against a baseline and ultimately adoption and demonstrated value are then required.

These stages distinguish four dimensions: scientific, technical and transfer readiness, and realized impact. The first has bounded results; the second is at an early stage; the third is exploratory; the fourth has no demonstrated production value attributable to TGCV. Academic, doctoral and industrial collaboration and competitive research programmes are possible channels for progressing through these stages.

## Collaboration and maturation
Academic research, doctoral work, competitive programmes and industrial research offer complementary channels. Current causal findings enable more precise hypotheses about trajectories and value, including adverse or null effects. They do not automatically transfer effect magnitudes to other domains. Progression from hypothesis to impact requires specific evidence, comparison and stop conditions.

The next chapter places these possibilities in concrete application contexts.

## Research sources and evidence

- [Research and impact interface](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/RII/TGCV-EXT-RII-001_v0.2.md).
- [Research prospectus](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.3.md).
- [Consolidation of synthetic causal evidence on value](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).

# ES — Mapa de oportunidades

¿Dónde resulta especialmente interesante esta perspectiva? En sistemas donde las posibilidades dependen de capacidades, recursos, permisos y condiciones que cambian, y especialmente cuando una transición en un dominio altera las alternativas de otro. Los contextos siguientes permiten explorar ese fenómeno desde diferentes disciplinas.

## Acoplamiento transformacional entre dominios

La exploración de adecuación a aplicaciones identificó ocho contextos: orquestación 5G/cloud-edge/seguridad; redes autodefensivas con operaciones agénticas; agentes IA conectados a herramientas de ingeniería; gemelos digitales para mantenimiento predictivo; coordinación vehículo eléctrico-red; servicios sociales municipales integrados; integración sanitaria y social; y justicia digital entre organismos.

Cinco recibieron análisis comparativo profundo. En orquestación, la confianza y los recursos determinan despliegue y reconfiguración. En agentes IA, disponer de una herramienta no equivale a poder utilizarla: permisos, autenticación y estado del backend condicionan consultas, modificaciones y solicitudes de integración. En gemelos digitales, el estado físico, el conocimiento obtenido por sensores y modelos, la disponibilidad de recursos y las restricciones de seguridad condicionan las operaciones de mantenimiento. En energía-movilidad, la capacidad de red y la demanda condicionan carga y redirección. En justicia digital, autoridad, estado procedimental, artefactos e interoperabilidad condicionan las siguientes acciones de cada organismo.

La coexistencia de tecnologías no basta para establecer acoplamiento transformacional. La hipótesis exige una transición en un dominio que modifique la admisibilidad de transformaciones en otro, con consecuencias observables para su trayectoria. El análisis produjo un instrumento común de comparación de transiciones: congelar condiciones de decisión, representar candidatos y predicados, aplicar una transición, reconstruir accesibilidad sucesora y comparar con una representación convencional bajo información equivalente.

La experimentación sintética posterior incluyó orquestación, agentes IA y energía-movilidad. En agentes IA, un escenario explícito representa consultas de base de datos, inspección y modificación de repositorio, apertura de solicitudes de integración y finalización de tareas; retirar permisos altera las acciones admisibles. En orquestación, modificar la confianza de un recurso cambia alternativas de despliegue. En energía-movilidad, las restricciones de capacidad cambian alternativas de operación. Los gemelos digitales y la justicia interinstitucional permanecen como contextos analizados en profundidad, sin atribuirles esa ejecución sintética. Los ocho contextos son oportunidades de investigación, no aplicaciones industriales validadas.

## Contextos de aplicación explorados
La adecuación de la representación a un dominio y la traducción entre dominios son dimensiones distintas de la validación de utilidad. El siguiente mapa incluye contextos estudiados, no nuevas admisiones industriales.

| Contexto | Objeto analítico | Evidencia y límite |
|---|---|---|
| Ecosistemas de software | Dinámica de dependencias y alcance potencial | Evidencia estructural empírica |
| Software autoadaptativo | Reconfiguración y reconstrucción de transiciones | Instrumentación metodológica |
| Planificación y navegación | Acciones admisibles y estados sucesores | 20 registros reconstruidos |
| Verificación probabilística | Transiciones bajo semántica probabilística | 16 registros reconstruidos |
| Ingeniería dirigida por modelos | Transformación ejecutable de modelos | Ejecución y reproducción independiente delimitadas |
| Sistemas eléctricos | Restricciones técnicas y alternativas de configuración | Reconstrucción parcial; admisibilidad incompleta |
| Vehículo eléctrico y red | Alternativas admisibles de operación | Adecuación sintética; espacio de 8 a 6 en una condición |
| Banca rural | Acceso estructural a servicios y trayectorias | Contribución causal empírica delimitada a trayectorias |
| Infraestructura urbana | Transformaciones estructurales en 342 polígonos | Resultado causal negativo intervención-accesibilidad; no valor |
| Comercio y exportación | Reconstrucción de cambios estructurales | Accesibilidad no identificada |
| Acceso rural a energía | Intervención y conectividad longitudinal | Reconstrucción parcial; accesibilidad no identificada |
| Empoderamiento de mujeres | Traducción de instrumentos a variables y resultados | Reconstrucción operacional; no prueba de accesibilidad |

Los estudios sintéticos heterogéneos permiten examinar la adecuación de la representación y controles negativos. Los estudios de planificación y verificación probabilística permiten comparar una estructura común conservando identidades de transformación propias de cada dominio. La reconstrucción parcial en electricidad y conectividad muestra que identificar candidatos no equivale a identificar admisibilidad. La investigación de selección de decisiones y la construcción sintética de valor constituyen líneas transversales, no sectores industriales adicionales.

## Escenarios de aplicación: qué investigar y cómo medirlo

<!-- Visual editorial V15 ES; ver PT2.3-VISUAL-RECON-001.md -->

Los siguientes escenarios son propuestas ilustrativas de investigación, no nuevos casos admitidos ni pilotos autorizados.

### Seis ámbitos para imaginar nuevas aplicaciones

#### Agentes de inteligencia artificial
¿Cómo evolucionan las capacidades efectivas de un agente cuando cambian sus herramientas, permisos y dependencias?

**Potencial:** arquitecturas agénticas, planificación, autonomía y coordinación multiagente.

#### Gemelos digitales
¿Podemos complementar la representación del estado de un sistema con la representación de sus posibilidades de transformación?

**Potencial:** mantenimiento, simulación de alternativas, evolución y operación adaptativa.

#### Infraestructuras digitales y telecomunicaciones
¿Qué alternativas de recuperación y reconfiguración permanecen accesibles cuando cambian las condiciones operativas?

**Potencial:** resiliencia, orquestación, automatización y gestión de redes.

#### Energía y movilidad
¿Cómo modifica una transformación en el sistema energético las posibilidades de actuación del sistema de movilidad?

**Potencial:** acoplamiento multidominio, flexibilidad y gestión de recursos.

#### Organizaciones y sistemas sociales
¿Cómo pueden las intervenciones estructurales modificar las oportunidades efectivas y las trayectorias de personas y organizaciones?

**Potencial:** políticas públicas, transformación organizacional y acceso a servicios.

#### Fabricación y sistemas productivos
¿Qué posibilidades de producción se abren o cierran al modificar recursos, utillaje y configuraciones?

**Potencial:** fabricación flexible, planificación y reconfiguración industrial.

### Preguntas, comparaciones y mediciones

| Escenario | Pregunta de aplicación | Comparación y medición propuestas |
|---|---|---|
| Agentes de IA | ¿Cómo cambian las operaciones y trayectorias factibles al modificar permisos, herramientas o dependencias? | Comparar con matrices de acceso y flujos de trabajo; medir identificación correcta de alternativas y decisiones admisibles. |
| Gemelos digitales | ¿Puede una representación de posibilidades complementar el seguimiento del estado físico y anticipar alternativas de mantenimiento? | Comparar con el gemelo y las reglas de mantenimiento existentes; evaluar alternativas identificadas antes de observar resultados. |
| Infraestructura cloud y redes | ¿Qué alternativas de recuperación o reconfiguración quedan disponibles tras cambiar una dependencia? | Comparar con runbooks y modelos de orquestación; medir reconstrucción de admisibilidad y utilidad decisional. |
| Movilidad eléctrica y energía | ¿Cómo modifica una restricción de capacidad las opciones de carga y las trayectorias de servicio? | Comparar con modelos de factibilidad y optimización; medir opciones factibles y resultados de servicio por separado. |
| Servicios públicos y organizaciones | ¿Puede una intervención estructural modificar las posibilidades de acceso y las trayectorias de usuarios? | Medir acceso independientemente del uso; diseñar comparación causal y definir resultados y valor por separado. |
| Fabricación | ¿Qué alternativas de producción permanecen disponibles ante cambios de utillaje o preparación? | Reconstruir disponibilidad real en el momento de decisión; comparar con planificación convencional. |

Los escenarios se apoyan en contextos ya explorados o señales documentadas; las métricas propuestas son hipótesis editoriales de diseño, no resultados. El mapa industrial controlado que sigue conserva sus cuatro entradas y sus límites: dos rutas de descubrimiento respaldadas por evidencia acotada y dos casos detenidos por límites de identificación o reproducibilidad.

## Oportunidades industriales controladas
Los cuatro contextos siguientes pertenecen al mapa industrial vigente. Los dos primeros conservan rutas de descubrimiento informadas por evidencia; los dos últimos permanecen detenidos por límites de evidencia. No se modifica su madurez.

## Sistemas tecnológicos y operaciones
Un estudio de recuperación funcional de una infraestructura cloud permitió examinar la importancia de distinguir una reparación interna de las condiciones externas que permiten utilizar el sistema recuperado. El caso aporta una ruta de descubrimiento respaldada por evidencia delimitada. En un estudio sobre operaciones de movilidad de redes, la reconstrucción de un evento permitió estudiar condiciones de decisión y transiciones sin afirmar mejoras de rendimiento.

## Fronteras de aplicación
En fabricación, identificar una alternativa técnica no basta cuando sus condiciones de admisibilidad en el momento de decisión son desconocidas. En decisiones reguladas de ingeniería, la ausencia de reconstrucción independiente suficiente impide una inferencia industrial. Ambos casos orientan futuras preguntas, no constituyen oportunidades listas para despliegue.

## Señales para explorar
La evolución de dependencias de software sugiere estudiar la monitorización de posibilidades cambiantes. Los modelos adaptativos sugieren investigar reconfiguración y rediseño de procesos. La banca rural orienta preguntas sobre acceso a servicios y trayectorias. Los experimentos sintéticos de valor orientan la comparación de alternativas mediante indicadores independientes. La inteligencia transformacional plantea hipótesis de apoyo a decisiones. Estas señales no equivalen a aplicaciones validadas ni a nuevas admisiones al mapa controlado.

Cada contexto abre preguntas que requieren métodos y diseños específicos, desarrollados en la guía de investigación.

## Fuentes de investigación y evidencias

- [Mapa de oportunidades industriales](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/MOI/TGCV-EXT-MOI-001_v0.2.md).
- [Auditoría de experimentos sintéticos entre dominios](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).

# EN — Opportunity map

Where is this perspective particularly interesting? In systems where possibilities depend on changing capabilities, resources, permissions and conditions, especially when a transition in one domain alters alternatives in another. The following contexts explore this phenomenon across disciplines.

## Cross-domain transformational coupling

Application-fit exploration identified eight contexts: 5G/cloud-edge/security orchestration; self-defending networks with agentic operations; AI agents connected to engineering tools; digital twins for predictive maintenance; electric vehicle-grid coordination; integrated municipal social services; integrated health and social care; and cross-agency digital justice.

Five received deep comparative analysis. In orchestration, trust and resources determine deployment and reconfiguration. In AI agents, having a tool is not equivalent to being able to use it: permissions, authentication and backend state condition queries, modifications and pull requests. In digital twins, physical state, knowledge obtained from sensors and models, resource availability and safety constraints condition maintenance operations. In energy-mobility, grid capacity and demand condition charging and redirection. In digital justice, authority, procedural state, artefacts and interoperability condition each agency's next actions.

Technology coexistence alone does not establish transformational coupling. The hypothesis requires a transition in one domain to modify admissibility of transformations in another, with observable consequences for its trajectory. The analysis produced a common transition-comparison instrument: freeze decision conditions, represent candidates and predicates, apply a transition, reconstruct successor accessibility and compare with a conventional representation under equivalent information.

Subsequent synthetic experimentation included orchestration, AI agents and energy-mobility. In AI agents, an explicit scenario represents database queries, repository inspection and modification, pull requests and task completion; removing permissions changes admissible actions. In orchestration, changing resource trust alters deployment alternatives. In energy-mobility, capacity constraints change operational alternatives. Digital twins and cross-agency justice remain deeply screened contexts without attributing that synthetic execution to them. All eight are research opportunities, not validated industrial applications.

## Explored application contexts
Domain fit and cross-domain translation are distinct from utility validation. The following map includes studied contexts, not new industrial admissions.

| Context | Analytical object | Evidence and boundary |
|---|---|---|
| Software ecosystems | Dependency dynamics and potential reach | Bounded empirical structural evidence |
| Self-adaptive software | Reconfiguration and transition reconstruction | Methodological instrumentation |
| Planning and navigation | Admissible actions and successor states | 20 reconstructed records |
| Probabilistic verification | Transitions under probabilistic semantics | 16 reconstructed records |
| Model-driven engineering | Executable model transformation | Bounded execution and independent replay |
| Electricity systems | Technical constraints and configuration alternatives | Partial reconstruction; incomplete admissibility |
| Electric vehicles and grid | Admissible operational alternatives | Synthetic fit; space reduced from 8 to 6 in one condition |
| Rural banking | Structural service access and trajectories | Bounded empirical causal contribution to trajectories |
| Urban infrastructure | Structural transformations across 342 polygons | Negative intervention-accessibility causal result; not value |
| Trade and exports | Structural change reconstruction | Accessibility not identified |
| Rural energy access | Intervention and longitudinal connectivity | Partial reconstruction; accessibility not identified |
| Women's empowerment | Translation from instruments to variables and outcomes | Operational reconstruction; not an accessibility test |

Heterogeneous synthetic studies examine representational fit and negative controls. Planning and probabilistic verification studies compare a common structure while retaining domain-native transformation identities. Partial reconstruction in electricity and connectivity shows that identifying candidates is not equivalent to identifying admissibility. Decision-selection research and synthetic value construction are transversal research directions, not additional industrial sectors.

## Application scenarios: what to investigate and how to measure it

<!-- Visual editorial V15 EN; ver PT2.3-VISUAL-RECON-001.md -->

The following scenarios are illustrative research proposals, not newly admitted cases or authorized pilots.

### Six areas for imagining new applications

#### AI agents
How do an agent's effective capabilities evolve as tools, permissions and dependencies change?

**Potential:** agent architectures, planning, autonomy and multi-agent coordination.

#### Digital twins
Can a representation of system state be complemented by a representation of transformation possibilities?

**Potential:** maintenance, alternative simulation, evolution and adaptive operation.

#### Digital infrastructure and telecommunications
Which recovery and reconfiguration alternatives remain accessible when operating conditions change?

**Potential:** resilience, orchestration, automation and network management.

#### Energy and mobility
How does a transformation in the energy system change possibilities for action in mobility systems?

**Potential:** cross-domain coupling, flexibility and resource management.

#### Organizations and social systems
How can structural interventions change effective opportunities and trajectories for people and organizations?

**Potential:** public policy, organizational transformation and service access.

#### Manufacturing and production systems
Which production possibilities open or close when resources, tooling and configurations change?

**Potential:** flexible manufacturing, planning and industrial reconfiguration.

### Questions, comparisons and measurements

| Scenario | Application question | Proposed comparison and measurement |
|---|---|---|
| AI agents | How do feasible operations and trajectories change when permissions, tools or dependencies change? | Compare with access matrices and workflows; measure correct alternative identification and admissible decisions. |
| Digital twins | Can possibility representation complement physical state monitoring and anticipate maintenance alternatives? | Compare with the existing twin and maintenance rules; assess alternatives identified before outcomes are observed. |
| Cloud infrastructure and networks | Which recovery or reconfiguration alternatives remain available after a dependency changes? | Compare with runbooks and orchestration models; measure admissibility reconstruction and decision utility. |
| Electric mobility and energy | How does a capacity constraint change charging options and service trajectories? | Compare with feasibility and optimization models; measure feasible options and service outcomes separately. |
| Public services and organizations | Can a structural intervention change access possibilities and user trajectories? | Measure access independently of use; design causal comparisons and define outcomes and value separately. |
| Manufacturing | Which production alternatives remain available when tooling or setup changes? | Reconstruct actual decision-time availability; compare with conventional planning. |

These scenarios draw on explored contexts or documented signals; proposed metrics are editorial design hypotheses, not findings. The controlled industrial map that follows retains its four entries and boundaries: two evidence-bounded discovery routes and two cases held because of identification or reproducibility limits.

## Controlled industrial opportunities
The following four contexts belong to the current industrial map. The first two retain evidence-informed discovery routes; the last two remain on hold because of evidence boundaries. Their maturity is unchanged.

## Technological systems and operations
A case study of functional recovery in cloud infrastructure illustrates why internal repair must be distinguished from external conditions enabling use of the recovered system. The case provides a discovery route informed by bounded evidence. In a study of network mobility operations, reconstruction of an event enabled study of decision conditions and transitions without claiming performance improvement.

## Application boundaries
In manufacturing, identifying a technical alternative is insufficient when its decision-time admissibility conditions are unknown. In regulated engineering decisions, insufficient independent reconstruction prevents industrial inference. Both cases guide future questions rather than constituting deployment-ready opportunities.

## Signals to explore
Software dependency evolution suggests monitoring changing possibilities. Adaptive models suggest research on reconfiguration and process redesign. Rural banking informs questions about service access and trajectories. Synthetic value experiments inform comparison of alternatives through independent endpoints. Transformational intelligence raises decision-support hypotheses. These signals are neither validated applications nor new admissions to the controlled map.

Each context opens questions requiring specific methods and designs, developed in the research guide.

## Research sources and evidence

- [Industrial opportunity map](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/MOI/TGCV-EXT-MOI-001_v0.2.md).
- [Audit of synthetic cross-domain experiments](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).

# ES — Guía de investigación

## Una investigación que continúa

A lo largo de este recorrido hemos partido de una pregunta sobre las posibilidades de transformación de los sistemas, examinado sus antecedentes, construido una representación analítica y estudiado sus consecuencias mediante experimentos y casos empíricos. Hemos encontrado fenómenos estructurales reproducibles, contribuciones causales delimitadas y también situaciones en las que las representaciones convencionales ofrecen la misma información o la accesibilidad no puede identificarse.

El siguiente paso no consiste en volver a demostrar indiscriminadamente lo ya conseguido. Consiste en utilizar ese conocimiento para formular mejores preguntas, extender los resultados a condiciones independientes y descubrir dónde dejan de ser válidos.

TGCV ofrece así un espacio de investigación para disciplinas diferentes: desde la ingeniería y la inteligencia artificial hasta la economía y las ciencias sociales. La unidad del programa reside en sus preguntas y distinciones analíticas, no en imponer una ontología común a todos los sistemas.

## Las preguntas que orientan el programa

### ¿Cómo evolucionan las posibilidades de transformación?

El estudio de ecosistemas de software ha mostrado que una estructura accesible puede reconfigurarse sin crecer y que accesibilidad y alcance potencial de un paso no son equivalentes. Interesa ahora estudiar persistencia, pérdida, novedad, reversibilidad, dependencia histórica y ramificación, así como horizontes superiores y otros dominios. Una investigación puede comparar la información aportada por la composición del espacio frente a su cardinalidad y frente a representaciones nativas.

### ¿Qué podemos aprender al conectar dominios?

Los estudios de planificación, verificación probabilística, ingeniería de modelos y el demostrador sintético multidominio han aportado operacionalizaciones acotadas. La pregunta siguiente es si una traducción conserva información relevante, permite comparar fenómenos y descubre relaciones que no resultan explícitas en las representaciones de referencia. La equivalencia local observada no es superioridad: constituye una base de comparación. Una prueba debe mantener las semánticas nativas y ofrecer la misma información a los modelos comparados.

### ¿Cómo reconocer la inteligencia transformacional?

El constructo de trabajo comprende razonar sobre las transformaciones accesibles, navegar entre ellas, adaptarse a los cambios del espacio y orientar trayectorias hacia resultados deseados bajo un modelo de valor independiente. No se define por el éxito observado. Los experimentos realizados aportan evidencia acotada de mecanismos y potencia de diseño; sigue siendo necesario discriminar el seguimiento de posibilidades futuras frente a preferencias estables, aprendizaje, búsqueda y otros mecanismos alternativos. Una línea de investigación puede reasignar perfiles futuros manteniendo controladas las preferencias por acciones y evaluar si la selección sigue la estructura reasignada.

### ¿Cuándo cambian las trayectorias?

El análisis de la intervención aleatorizada de apertura temprana de sucursales rurales ha identificado una contribución causal empírica acotada a trayectorias. La cuestión siguiente es replicarla en contextos independientes, determinar horizontes relevantes y estudiar cuándo una diferencia de accesibilidad se traduce en una diferencia de trayectoria y cuándo no. No se presupone suficiencia general ni se identifica automáticamente una trayectoria con su resultado.

### ¿Cuándo contribuyen las transformaciones a construir valor?

El experimento sintético sobre continuidad de admisión ha establecido una contribución causal acotada a ese indicador, bajo condiciones explícitas. El desafío es extender esa evidencia a indicadores empíricos de valor definidos independientemente, sin trasladar automáticamente el mecanismo sintético a sistemas reales. Otra investigación, separada, debe estudiar capacidad predictiva mediante pruebas prospectivas o fuera de muestra. La causalidad y la predicción son preguntas diferentes. Los resultados nulos y adversos son tan informativos como los favorables.

### ¿Dónde están los límites de la arquitectura?

La revisión sistemática ha identificado antecedentes cercanos y redundancia local. La posible contribución residual de traducción transversal, su utilidad explicativa y su originalidad requieren comparaciones adicionales. También permanece abierta la revisión de la arquitectura científica: la evidencia debe preceder a cualquier modificación del Core, actualmente centrado en el sistema S. Una investigación puede concluir que un constructo es redundante, que una representación nativa basta o que una extensión conceptual no está justificada.

## De una pregunta a una investigación reproducible

Imaginemos que queremos estudiar si la modificación de permisos de un agente de IA altera sus posibilidades de resolver una tarea. No sería suficiente observar que el agente ha completado una tarea y deducir retrospectivamente que todas las operaciones utilizadas eran accesibles. Debemos reconstruir las condiciones en las que podía actuar antes de conocer el resultado.

1. **Delimitar la pregunta.** Identificar qué relación se estudia, la unidad de análisis, el sistema, el horizonte temporal y qué observación podría refutar la explicación.
2. **Conocer los antecedentes.** Consultar literatura, experimentos existentes y sus límites; elegir una representación convencional de referencia.
3. **Operacionalizar la accesibilidad.** Identificar transformaciones candidatas, estado, contexto, restricciones y una regla de admisibilidad independiente del resultado. No es obligatorio enumerar exhaustivamente todas las posibilidades si la pregunta puede resolverse mediante candidatos concretos.
4. **Fijar el diseño antes de observar resultados.** Congelar condiciones de decisión, reglas temporales, controles, métricas, criterios de parada y límites de inferencia.
5. **Ejecutar o reconstruir.** Registrar las transiciones, transformaciones realizadas, condiciones y desviaciones. Preservar datos, versiones, código y configuración cuando proceda.
6. **Contrastar y reproducir.** Comparar explicaciones, verificar la ejecución, buscar controles negativos y distinguir reproducción exacta de replicación independiente.
7. **Interpretar e integrar.** Comunicar resultados favorables, negativos e indeterminados, su alcance y qué pregunta queda abierta. Incorporar el aprendizaje sin ampliar injustificadamente las afirmaciones científicas.

Este recorrido no constituye autorización de ejecución. Cada nueva operación necesita su propio diseño, comprobaciones previas y autorización aplicable.

## Elegir el tipo de evidencia adecuado

| Pregunta | Diseño adecuado | Qué permite concluir |
|---|---|---|
| ¿Cómo cambia la estructura accesible? | Análisis estructural longitudinal con identidad de transformaciones y condiciones explícitas | Dinámica observada bajo la representación declarada |
| ¿Puede reconstruirse una transición? | Instrumentación, reconstrucción y reproducción | Adecuación metodológica delimitada |
| ¿Una intervención modifica una trayectoria o un indicador de valor? | Diseño causal con contraste efectivo, controles y medición independiente | Contribución causal dentro del alcance identificado |
| ¿Podemos anticipar un resultado? | Evaluación prospectiva o fuera de muestra con referencias y métricas fijadas | Capacidad predictiva en las condiciones evaluadas |
| ¿Aporta información adicional una representación? | Comparación con referencias nativas y condiciones informativas equivalentes | Utilidad diferencial o redundancia en la prueba |
| ¿Se mantiene un resultado en otro contexto? | Replicación independiente y traducción explícita | Robustez o delimitación de aplicabilidad |

En una prueba causal, la asignación o estrategia de identificación, la comparabilidad previa, las vías alternativas, la interferencia y la integridad de medición deben examinarse según el caso. En una prueba predictiva, solo debe utilizarse información disponible en el momento de predicción. Repetir exactamente una ejecución no equivale a obtener evidencia independiente.

## Una arquitectura de colaboración científica

Las líneas de trabajo del programa pueden organizarse en ocho ámbitos conectados:

- **Consolidación científica:** mantener coherencia entre conceptos, afirmaciones, evidencias y límites.
- **Dinámica transformacional:** estudiar la evolución de espacios accesibles y sus consecuencias estructurales.
- **Aplicabilidad transversal:** operacionalizar, comparar y traducir entre dominios heterogéneos.
- **Inteligencia transformacional:** diferenciar y contrastar el constructo y sus mecanismos.
- **Trayectorias, resultados y valor:** replicar la evidencia causal empírica, extender la evidencia sintética de valor y evaluar predicción separadamente.
- **Transferencia:** formular hipótesis de aplicación, madurar instrumentos y diseñar demostradores controlados.
- **Arquitectura y ontología:** evaluar si las distinciones actuales son suficientes y revisar el Core solo cuando la evidencia lo justifique.
- **Investigación doctoral:** articular preguntas falsables, antecedentes, diseños y contribuciones acumulativas.

No son ocho proyectos autorizados ni un calendario. Constituyen un mapa de investigación. La prioridad de una propuesta depende de su capacidad de reducir incertidumbre, falsar explicaciones, aportar evidencia independiente y reproducible y preservar el significado de los dominios, considerando también el esfuerzo requerido.

## Cómo contribuir

Un investigador puede partir de una pregunta del programa y contrastarla en su disciplina; un doctorando puede formular una contribución delimitada que conecte antecedentes, modelo y validación; un equipo de ingeniería puede proponer un contexto con reglas de admisibilidad reconstruibles y una referencia convencional; un equipo interdisciplinar puede investigar acoplamientos entre sistemas. Estas son modalidades posibles de colaboración, no convocatorias ni acuerdos existentes.

Como punto de partida, una propuesta debería explicar el problema, la pregunta científica, los antecedentes, el sistema y los datos disponibles, la operacionalización, el contraste propuesto, las condiciones de refutación y el alcance esperado. Si los datos no permiten identificar accesibilidad, debe declararse esa limitación antes de inferir consecuencias.

## Leer la evidencia y continuar el recorrido

El registro de investigaciones permite recorrer los estudios por pregunta, método, resultado, contribución y límites. Conviene comenzar por el estudio relacionado con la pregunta propia, recuperar sus fuentes primarias y examinar qué se ha establecido y qué permanece abierto. La guía de contribución complementará este recorrido con los procedimientos de participación cuando esté disponible.

La investigación no tiene un resultado final predeterminado. Puede conducir a una teoría consolidada, a una arquitectura útil en determinados dominios, a una delimitación de aplicabilidad o a resultados negativos. Su valor científico reside en aprender de forma acumulativa y contrastable.

La invitación de TGCV es precisamente esa: investigar cómo cambian las posibilidades de transformación, cómo podemos navegar por ellas y en qué condiciones contribuyen a construir valor.

## Fuentes de investigación y evidencias

- [Prospecto de investigación](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.3.md).
- [Plan de integración científica](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/SIP/TGCV-EXT-SIP-001_v0.3.md).
- [Mapa de arquitectura de investigación](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).

# EN — Research guide

## Research that continues

Throughout this journey we have started from a question about systems' transformation possibilities, examined prior work, developed an analytical representation and investigated its consequences through experiments and empirical cases. We have found reproducible structural phenomena, bounded causal contributions and situations where conventional representations provide the same information or accessibility cannot be identified.

The next step is not to indiscriminately repeat what has already been established. It is to use that knowledge to formulate better questions, extend findings to independent conditions and discover where they cease to hold.

TGCV thus offers a research space for different disciplines, from engineering and artificial intelligence to economics and social sciences. The programme's unity lies in its questions and analytical distinctions, not in imposing a common ontology on all systems.

## Questions guiding the programme

### How do transformation possibilities evolve?

The software ecosystem study showed that accessible structure can be reconfigured without growing and that accessibility and one-step potential reachability are not equivalent. Research can now examine persistence, loss, novelty, reversibility, historical dependence and branching, as well as longer horizons and other domains. A study may compare information provided by space composition against cardinality and native representations.

### What can we learn by connecting domains?

Planning, probabilistic verification, model engineering and the synthetic cross-domain demonstrator have provided bounded operationalizations. The next question is whether translation preserves relevant information, enables comparison and reveals relationships not explicit in reference representations. Observed local equivalence is not superiority; it provides a basis for comparison. Tests must preserve native semantics and provide compared models with equivalent information.

### How can transformational intelligence be recognized?

The working construct encompasses reasoning over accessible transformations, navigating among them, adapting to changes in the space and orienting trajectories towards desired outcomes under an independent value model. It is not defined by observed success. Completed experiments provide bounded mechanism and design-power evidence; future research must distinguish future-possibility tracking from stable preferences, learning, search and other alternative mechanisms. A study may reassign future profiles while controlling action preferences and evaluate whether selection follows the reassigned structure.

### When do trajectories change?

Analysis of randomized early rural bank branch openings identified a bounded empirical causal contribution to trajectories. The next question is how to replicate it in independent contexts, determine relevant horizons and study when accessibility differences translate into trajectory differences and when they do not. General sufficiency is not assumed, and trajectories are not automatically equated with outcomes.

### When do transformations contribute to value construction?

The synthetic continuity-of-admission experiment established a bounded causal contribution to that endpoint under explicit conditions. The challenge is to extend this evidence to independently defined empirical value endpoints without automatically transferring the synthetic mechanism to real systems. Separate research must examine predictive ability through prospective or out-of-sample tests. Causality and prediction are different questions. Null and adverse findings are as informative as favorable ones.

### Where are the architecture's limits?

The systematic review identified close antecedents and local redundancy. The possible residual contribution of transversal translation, its explanatory usefulness and originality require further comparisons. Review of the scientific architecture also remains open: evidence must precede any modification of the Core, currently centered on system S. Research may conclude that a construct is redundant, a native representation sufficient or a conceptual extension unjustified.

## From a question to reproducible research

Imagine studying whether changing an AI agent's permissions alters its possibilities for solving a task. Observing that the agent completed a task and retrospectively inferring that all operations used were accessible would not suffice. We must reconstruct the conditions under which it could act before knowing the outcome.

1. **Delimit the question.** Identify the relationship, unit of analysis, system, time horizon and observations that could refute the explanation.
2. **Understand prior work.** Consult literature, existing experiments and their boundaries; select a conventional reference representation.
3. **Operationalize accessibility.** Identify candidate transformations, state, context, constraints and an outcome-independent admissibility rule. Exhaustive enumeration is not mandatory if concrete candidates suffice to answer the question.
4. **Freeze the design before observing outcomes.** Fix decision-time conditions, temporal rules, controls, metrics, stopping criteria and inference boundaries.
5. **Execute or reconstruct.** Record transitions, realized transformations, conditions and deviations. Preserve data, versions, code and configuration where appropriate.
6. **Test and reproduce.** Compare explanations, verify execution, seek negative controls and distinguish exact replay from independent replication.
7. **Interpret and integrate.** Communicate favorable, negative and indeterminate findings, their scope and remaining questions. Incorporate learning without unjustifiably broadening scientific claims.

This process does not authorize execution. Each new operation requires its own design, preflight checks and applicable authorization.

## Choosing the appropriate evidence

| Question | Appropriate design | What it can establish |
|---|---|---|
| How does accessible structure change? | Longitudinal structural analysis with transformation identity and explicit conditions | Observed dynamics under declared representation |
| Can a transition be reconstructed? | Instrumentation, reconstruction and reproduction | Bounded methodological adequacy |
| Does an intervention change a trajectory or value endpoint? | Causal design with effective contrast, controls and independent measurement | Causal contribution within identified scope |
| Can we anticipate an outcome? | Prospective or out-of-sample evaluation with frozen baselines and metrics | Predictive ability under evaluated conditions |
| Does a representation provide additional information? | Comparison with native baselines and equivalent information | Differential usefulness or redundancy in the test |
| Does a finding hold in another context? | Independent replication and explicit translation | Robustness or applicability boundaries |

Causal tests must examine assignment or identification strategy, prior comparability, alternative pathways, interference and measurement integrity as appropriate. Predictive tests must use only information available at prediction time. Exact replay is not independent evidence.

## An architecture for scientific collaboration

The programme's work can be organized into eight connected areas:

- **Scientific consolidation:** maintain coherence between concepts, claims, evidence and boundaries.
- **Transformational dynamics:** study the evolution of accessible spaces and structural consequences.
- **Cross-domain applicability:** operationalize, compare and translate across heterogeneous domains.
- **Transformational intelligence:** differentiate and test the construct and its mechanisms.
- **Trajectories, outcomes and value:** replicate empirical causal evidence, extend synthetic value evidence and evaluate prediction separately.
- **Transfer:** formulate application hypotheses, mature instruments and design controlled demonstrators.
- **Architecture and ontology:** assess the sufficiency of current distinctions and review the Core only when warranted by evidence.
- **Doctoral research:** articulate falsifiable questions, prior work, designs and cumulative contributions.

These are not eight authorized projects or a schedule. They form a research map. Proposal priority depends on uncertainty reduction, falsification, independent reproducible evidence, preservation of domain meaning and required effort.

## How to contribute

A researcher may test a programme question in their discipline; a doctoral researcher may formulate a bounded contribution connecting prior work, model and validation; an engineering team may propose a context with reconstructable admissibility rules and a conventional baseline; an interdisciplinary team may investigate coupling between systems. These are possible collaboration formats, not existing calls or agreements.

A proposal should explain the problem, scientific question, prior work, system and available data, operationalization, proposed comparison, refutation conditions and expected scope. If data cannot identify accessibility, that limitation must be declared before inferring consequences.

## Reading evidence and continuing the journey

The research catalogue enables readers to explore studies by question, method, finding, contribution and boundaries. Begin with a study related to your question, recover its primary sources and examine what has been established and what remains open. The contribution guide will complement this journey with participation procedures when available.

Research has no predetermined final result. It may lead to a consolidated theory, an architecture useful in certain domains, an applicability boundary or negative findings. Its scientific value lies in cumulative, testable learning.

TGCV's invitation is precisely this: investigate how transformation possibilities change, how we can navigate them and under which conditions they contribute to value construction.

## Research sources and evidence

- [Research prospectus](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.3.md).
- [Scientific integration plan](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/SIP/TGCV-EXT-SIP-001_v0.3.md).
- [Architectural research map](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).



### PT2.3-COR-MATH-001 — normalización matemática (2026-12-16)

Dirección confirma el centrado visual en Concepto y Core ES (2467c6cdf083594672602dfde36bc4b4dcc83def). Las ecuaciones independientes deben usar delimitadores `$$` en líneas propias, con la expresión entre ellos; las fórmulas en línea conservan `$...$`. Remark-math y rehype-katex generan el bloque nativo KaTeX, sin nuevas sobrescrituras CSS. Este criterio sustituye la tolerancia provisional de alineación izquierda para ecuaciones independientes. Candidato bilingüe e14df024101622c1fbfcbfe78d41487a41b1067a; QA integrada y comprobación EN pendientes. No implica aceptación de PT2.3.


### Reconciliación DEC-WEB-SCI-001

No renderizar enlaces a artefactos internos. Distinguir estudio original de banca rural de análisis TGCV; TI exploratorio. Las fichas F3 complementan el relato sin duplicación. Mantener referencias externas y reservas.
