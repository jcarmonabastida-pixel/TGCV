# PT2.3 · Estándar de desarrollo científico editorial v0.2
Dirección solicita corpus bien fundamentado, enriquecido, entendible y formulación matemática completa. Sustituye el criterio de síntesis de COPY v0.1, que queda como esqueleto histórico no publicable.
## Autoridad
Corte d717c36831c7a203ec7cdc15c79bc23351f36e63; RMA v3.43, matriz v1.51, siete activos vigentes. Regla pública ya obligatoria en 00_GOVERNANCE/PT2_PT4_SCIENTIFIC_PROPAGATION.md: no exponer códigos internos, protocolos, gates, claims ni acrónimos internos; usar nombres descriptivos nativos ES/EN. Trazabilidad separada de contenido renderizado. No confundir control de activo con autorización de publicación.
## Patrón de capítulo
Pregunta motivadora; explicación intuitiva; definiciones y notación; desarrollo argumental; ejemplo explícitamente didáctico; evidencia con diseño, resultado y alcance; conexiones y referencias públicas verificadas. No imponer todos los elementos a cada subsección. Seis rutas aprobadas, con TOC y profundidad interna. Ilustraciones científicas originales coherentes con identidad y accesibilidad.
## Inventario formal
F01 Core S y distinción analítica T_acc: TCP v0.5 §2, ARM v0.3 §2.
F02 U_tau, tau, P_tau(S,C,L), T_acc: TCP §2.
F03 dinámica de membresía y cuatro casos: TCP §3; formal model post EMP11 v0.2 §4 como antecedente no congelado; notación didáctica G=A1\\A0, D=A0\\A1, intersección y clasificación de conjuntos explícitamente derivadas, no nuevos axiomas.
F04 ejecución/selección y transición: TCP §4, RMA metodología M0–M8, fuentes especializadas TI pendientes de recuperación.
F05 Reach potencial H=1 y trayectorias: RMA Rust y KGFS, ARM; formalización general especializada pendiente; no promover borrador histórico §5 a teorema.
F06 Outcome/Value: TCP §10, ARM §3, RII; VSL y contrato causal confirmatorio pendientes de recuperación detallada. No asumir función universal de valor.
F07 causalidad: C09 empírico delimitado y C10 sintético delimitado V_CONT; estimandos exactos desde expedientes, no inventar.
F08 transición arquitectónica: Core intacto; derivación gobernada pendiente, no incorporar arquitectura candidata como consolidada.
## Controles de aceptación
Cobertura de formulaciones vigentes y de instanciaciones experimentales seleccionadas; cada fórmula clasificada como definición vigente, operacionalización específica, derivación didáctica o hipótesis; no regresión de niveles causales; sin identificadores internos en prosa, captions, alt, títulos ni navegación; referencias públicas verificadas; equivalencia ES/EN; ejemplos diferenciados de resultados; diagramas accesibles y modo oscuro; auditoría de páginas existentes sin modificación unilateral. No declarar corpus completo hasta recuperación especializada y revisión de seis pares.


## Contextualización narrativa de la investigación — criterio aprobado

Cada primera mención pública de un estudio debe identificarlo mediante un título descriptivo, su pregunta científica, contexto y naturaleza (análisis de datos externos, experimento propio, reconstrucción o revisión). Desarrollar metodología, hallazgo, contribución y transición a la siguiente pregunta sin imponer una plantilla mecánica. No atribuir a TGCV la ejecución de intervenciones externas analizadas. Las menciones posteriores deben recuperar el referente descriptivo, no introducir resultados como hechos aislados. Aplicar en ES/EN, figuras y pies. Los códigos internos permanecen exclusivamente en trazabilidad editorial. El índice visual articula las seis preguntas conductoras; los enlaces se activarán solo tras verificar destinos. Preservar el estado científico vigente y separar evidencia de hipótesis de aplicación.


## Correctivo editorial integrado — DEC-WEB-ILL-005

En ES/EN mantener denominación Inteligencia Transformacional sin abreviatura redundante. V01 tarjetas homogéneas y responsive; V08 representa la cadena analítica sin código Mermaid visible. Usar delimitadores matemáticos compatibles con remark-math en texto, tablas y diccionario; ecuaciones independientes centradas. Preservar expresiones y significado científico, no modificar afirmaciones. Tablas con columnas legibles y desplazamiento contenido. Candidato ab067acd9296dd6c5996efa9dba2e39d35b77164; revisión visual pendiente. Incorporar estas reglas a futuras revisiones del copy y comprobar contra el candidato antes de regenerar páginas.


### DEC-WEB-ILL-005 — Adenda de legibilidad de tablas (2026-12-16)

Por indicación de Dirección, alinear a la izquierda encabezados y textos de celdas, incluidos párrafos y listas; desactivar la separación silábica automática (`hyphens: none`). Conservar anchuras legibles, desplazamiento horizontal contenido y centrado de ecuaciones independientes. Aplicación transversal Starlight ES/EN, ambos temas y todos los corpus. Implementación: `1f9e7e659ba183664b3fbf1d65ffdb3b14557430`; recuperación documental verificada, revisión visual pendiente. No altera el copy científico.


## PT2.3-DOC-FINAL-001 · Integridad editorial y búsqueda · 2026-12-16

El copy es autoridad editorial; no eliminar referencias para igualar implementación. Contrastar las catorce páginas ES/EN con copy vigente, incluyendo fórmulas, figuras, tablas, referencias y composición. Diferenciar bibliografía pública verificada de trazabilidad interna; consultar PT2.3-SOURCES.md y mantener COR-REF-001 abierto hasta resolver identidad, DOI, dataset y permisos. Preservar límites científicos y carácter exploratorio de TI-001. Indexar páginas destinadas a búsqueda en ambos idiomas y verificar resultado exacto y navegación; exclusiones justificadas explícitamente. QA técnica favorable no sustituye aceptación editorial, visual ni autorización de publicación.


### PT2.3-COR-VIS · Disposición final 2026-12-16

Dirección valida responsive de tarjetas a 1152 × 900. Adoptar columnas según ancho útil (mínimo 19rem limitado al 100% del contenedor), sin rupturas arbitrarias de títulos. Centrado de ecuaciones independientes preferente, no obligatorio; alineación izquierda aceptable. Dos intentos de centrado sin efecto visual retirados; preservar estilos matemáticos del candidato base. Candidato limpio 3448659b98ecce76335d16d9a649fc7b10ce3573; recuperación remota verificada. Pendiente QA técnica del nuevo SHA y restantes puertas editoriales y bibliográficas; no implica aceptación global ni actualización TRACK.


### PT2.3-COR-MATH-001 — normalización matemática (2026-12-16)

Dirección confirma el centrado visual en Concepto y Core ES (2467c6cdf083594672602dfde36bc4b4dcc83def). Las ecuaciones independientes deben usar delimitadores `$$` en líneas propias, con la expresión entre ellos; las fórmulas en línea conservan `$...$`. Remark-math y rehype-katex generan el bloque nativo KaTeX, sin nuevas sobrescrituras CSS. Este criterio sustituye la tolerancia provisional de alineación izquierda para ecuaciones independientes. Candidato bilingüe e14df024101622c1fbfcbfe78d41487a41b1067a; QA integrada y comprobación EN pendientes. No implica aceptación de PT2.3.


### Correctivo final de tablas e índice (2026-12-16)

Tablas: text-align:left, hyphens:none, saltos entre palabras y desplazamiento horizontal de tabla cuando proceda. Índice En esta página: etiquetas completas en varias líneas, sin truncamiento, ambos temas e idiomas. Regresión hyphens:auto detectada en revisión humana; candidato 39810aa369ab7517228ca49d9cc8eade2fbd3943. Verificación visual y QA pendientes.


Aclaración de Dirección (2026-12-16): índice lateral en oscuro validado; el recorte era de la captura, no de la interfaz. Se retira el correctivo de índice y se conserva exclusivamente el de tablas. Candidato 87f72ce820c13250579e1ffb3c4acbaa9920f1ed. La regla general de legibilidad permanece; no existe incidencia de navegación abierta por esta captura.
