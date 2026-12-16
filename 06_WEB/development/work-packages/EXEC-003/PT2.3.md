# PT2.3 v0.1 · Corpus ES/EN de investigación · propuesta para Dirección · 2026-12-16

## Base contrastada
Work Packages PT2.3, Content Blueprint §16, Information Architecture §29 y DEC-WEB-PT2.1-NAV-001, Starlight Experience, PT3.5 y DEC-WEB-F3-CONC-001. Base técnica aceptada 42293a00bb89e0652242d5ea16298ebd542c1c37: library/foundations y preview; research inexistente. Corte concurrente F3 2f874d83cb489df3eb23be099cbed12a56866f46: library/research/evidence existente. No fusionar ramas ni duplicar fichas.

## Arquitectura propuesta
Prefijo ES /library/research/, EN /en/library/research/. Segmentos propuestos, no rutas activas:
| ES | EN | Segmento |
|---|---|---|
| Visión y posicionamiento | Vision and positioning | vision |
| Concepto y Core | Concept and Core | concept-core |
| Evidencias y preguntas abiertas | Evidence and open questions | evidence-open-questions |
| Impacto y transferencia | Impact and transfer | impact-transfer |
| Mapa de oportunidades | Opportunity map | opportunities |
| Guía de investigación | Research guide | guide |

Catálogo de evidencias subordinado a Investigación, preservar /library/research/evidence/ y equivalente EN; fichas y manifiestos producidos por PT3.5 e integrados por PT3.6. No duplicar definiciones de Fundamentos ni la guía de contribución PT2.5. Investiga enlaza a visión cuando destino exista y sea autorizado.

## Contrato editorial
Programa de investigación aplicada e innovación, no teoría establecida. Core ontológico S y representación analítica T_acc; distinguir Delta T_acc, Reach, Trajectory, Outcome y Value; cambio de signo neutro, sin garantía de ejecución ni valor. Preguntas, lógica metodológica, falsabilidad, evidencia fechada y delimitada, límites y cuestiones abiertas. No convertir hipótesis en resultados ni confundir evidencia sintética y empírica. Cotejar fuentes científicas vigentes antes de redactar; no inventar resultados, permisos ni destinos. Separar lectura pública, consulta especializada y gobernanza interna. Una fuente por documento, par ES/EN y referencias del mismo idioma.

## Producción agrupada
A: inventario de fuentes exactas y matriz sección-fuente-afirmación-permiso; B: seis pares de textos y diagramas necesarios, revisión editorial conjunta; C: implementación aislada sobre base aceptada, sidebar y enlaces, coordinación con F3 sin fusionar unilateralmente; D: build, rutas, Pagefind, equivalencia, temas, foco, navegación independiente, cinco tamaños y tres motores; validación del tipo documental Investigación trasladada de PT2.1; E: revisión humana, custodia, aceptación e integración autorizada, TRACK.
No modificar diseño compartido salvo defecto acreditado. Cero créditos adicionales, sin main ni publicación. Estado propuesta de ficha y arquitectura, no implementación ni autorización de ejecución. Pendiente aprobación de Dirección y contraste de fuentes científicas antes de copy.

## Aprobación de Dirección · 2026-12-16
Arquitectura aprobada. Autorizados conjuntamente bloques A y B (inventario y producción editorial para revisión), sin implementación, integración ni publicación. Mantener coordinación F3 y restricciones científicas.


## PT2.3-DOC-FINAL-001 · Estado de revisión · 2026-12-16

Candidato técnico e9457120b3104929e868af037a7da83af1b8ed8d, rama qa/pt2-3-search-001. Run 49850439059: 906/906 PASS (783 E2E y 123 accesibilidad), Chromium, Firefox y WebKit. Run inicial 49828401101: 18 fallos COR-007; diagnóstico 49835734311 confirmó búsqueda funcional pero Fundamentos excluidos mediante pagefind: false. Correctivo habilita ocho páginas y prueba resultado exacto de Pensamiento Sistémico ES/EN. No acredita consultas genéricas ni los otros tres conceptos individualmente. Foundations Copy reconciliado d4dad04fbb891158e6859a71ba80302c6f6778b7; fuentes y reservas 43baa0e715607d0b77a0afaee589492bdd7f5ba1. Catorce páginas de Investigación recuperadas; diferencias de referencias y composición respecto a copy v0.20, COR-REF-001 abierto. Pendientes: reconciliación definitiva copy–páginas, bibliografía y permisos, revisión humana ES/EN en cinco configuraciones y temas, QA afectada de cualquier nuevo candidato, aceptación formal, integración y TRACK. No declarar cierre ni publicación.


### PT2.3-REV-FINAL-001 · Observaciones humanas 2026-12-16

- OBS-01: ecuaciones independientes alineadas a izquierda; centrado deseable, no obligatorio según Dirección. No bloqueante.
- OBS-02: a 1152 × 900, índice Investigación muestra ruptura de «posicionamiento» con letra final aislada. Correctivo responsive pendiente. Propuesta: adaptar columnas al ancho útil del contenedor, preservar legibilidad, iconos y homogeneidad; validar ES/EN, temas y cinco configuraciones. No se presume aceptación del resto de comprobaciones.


### PT2.3-COR-VIS · Disposición final 2026-12-16

Dirección valida responsive de tarjetas a 1152 × 900. Adoptar columnas según ancho útil (mínimo 19rem limitado al 100% del contenedor), sin rupturas arbitrarias de títulos. Centrado de ecuaciones independientes preferente, no obligatorio; alineación izquierda aceptable. Dos intentos de centrado sin efecto visual retirados; preservar estilos matemáticos del candidato base. Candidato limpio 3448659b98ecce76335d16d9a649fc7b10ce3573; recuperación remota verificada. Pendiente QA técnica del nuevo SHA y restantes puertas editoriales y bibliográficas; no implica aceptación global ni actualización TRACK.


### PT2.3-COR-MATH-001 — normalización matemática (2026-12-16)

Dirección confirma el centrado visual en Concepto y Core ES (2467c6cdf083594672602dfde36bc4b4dcc83def). Las ecuaciones independientes deben usar delimitadores `$$` en líneas propias, con la expresión entre ellos; las fórmulas en línea conservan `$...$`. Remark-math y rehype-katex generan el bloque nativo KaTeX, sin nuevas sobrescrituras CSS. Este criterio sustituye la tolerancia provisional de alineación izquierda para ecuaciones independientes. Candidato bilingüe e14df024101622c1fbfcbfe78d41487a41b1067a; QA integrada y comprobación EN pendientes. No implica aceptación de PT2.3.


### DEC-WEB-SCI-001 (2026-12-16)

Dirección aprueba comunicación científica mediante contenidos de Investigación y fichas resumen F3 ES/EN, sin enlaces ni exposición de artefactos internos. Mantener referencias externas, fuentes originales de datos, trazabilidad interna y reservas científicas. No se exige acceso público a originales; STOP materiales y permisos siguen vigentes. Cierre administrativo PT3.4 sujeto a contraste de criterios restantes y TRACK; no equivale a verificación material integral.


### PT2.3-REV-FINAL-001 · Retorno humano 2026-12-16

Dirección confirma favorablemente las dos comprobaciones restantes: tablas sin división silábica y composición de Guía de investigación. Se conserva la validación previa de navegación oscura, índice, visión, evidencias y centrado de ecuaciones. Candidato 87f72ce820c13250579e1ffb3c4acbaa9920f1ed. Revisión humana de los correctivos favorable; no equivale a aceptación formal del WP. Pendientes reconciliación residual, resolución de referencias externas y QA hospedada final.


### PT2.3-QA-FINAL-001 · PASS verificado

Run 49870116284, job 153677773483, SHA 87f72ce820c13250579e1ffb3c4acbaa9920f1ed. Logs recuperados: 783 E2E y 123 a11y PASS, 906 total. Todos los pasos e informes PASS. Candidato posterior 48a428bbaacacca9c635706823c25e08113796c6 añade citas D178 ES/EN; requiere validación posterior. No cierre ni TRACK.


### PT2.3-QA-FINAL-002 · Dictamen favorable para aceptación

Run 49879780901, job 153711967647, candidato 48a428bbaacacca9c635706823c25e08113796c6: 783 E2E + 123 accesibilidad = 906/906 PASS, identidad y pasos verificados mediante API y logs. Auditoría DOI completada con limitaciones de acceso documentadas. Véase PT2.3-QA-FINAL-002.md. Pendiente aceptación formal de Dirección; no cierre TRACK ni publicación. Integración fichas F3 corresponde a PT3.6.


### PT2.3-CLOSE-001 · Aceptado y cerrado

Dirección autoriza proceder con la aceptación y cierre el 2026-12-16. Véase [acta](PT2.3-CLOSE-001.md). Base fijada 48a428bbaacacca9c635706823c25e08113796c6. Integración global pendiente; TRACK por procedimiento canónico. No publicación.
