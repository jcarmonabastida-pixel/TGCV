# TGCV — Registro de decisiones de desarrollo

## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).

## DEC-WEB-PT1.3-COR-002 · Aceptación del correctivo y preparación de QA

Dirección acepta PT1.3-DOC-001 y el correctivo PT1.3-COR-001, incluido el retorno de 9a198097. Autoriza exclusivamente preparar PT1.3-QA-FINAL-001 reutilizando PT0, sin modificar el candidato ni ejecutar Actions. Quedan sujetos a autorización posterior el despacho y cualquier reintento. PT1.3 continúa pendiente de aceptación integral, sin integración, despliegue ni cierre. Permanecen aprobados AJ-01 a AJ-05 y abiertas A8, A9, A10 y A13. [Expediente único](work-packages/PT1.3-QA-FINAL-001/README.md).

## DEC-WEB-PT1.3-DESIGN-001 · Investiga

Dirección aprueba Investigate Copy v1.0 e Investigate Experience v1.0 y conserva el boceto v2. Se adopta el [procedimiento transversal](../TGCV_WEB_MASTER_BRIEF_v0.1.md#procedimiento-para-las-páginas-restantes) para las páginas restantes. PT1.3-DOC-001 comprende persistencia y contraste documental. El correctivo anterior no se ejecuta. El nuevo requiere decisión de Dirección sobre destinos y mandato específico. [Matriz de reconciliación](../design/investiga-v2/README.md).

## AJ-01 a AJ-05

**2026-12-14 · DEC-WEB-DESIGN-REF-001 y DEC-WEB-DESIGN-REF-001-COR-001.** Dirección aprueba definitivamente los cinco ajustes en ES y EN. La referencia visual y técnica vigente de Home y Explora es [159b177f9438c742e297cf45b60be25d7cc4191a](https://github.com/jcarmonabastida-pixel/TGCV/commit/159b177f9438c742e297cf45b60be25d7cc4191a) en `web/design-ref-001`. El SHA fija la referencia aunque la rama avance.

| Ajuste | Alcance aprobado |
|---|---|
| AJ-01 | Centrado móvil del título y entrada de Práctica. Fichas y nota conservan la izquierda. |
| AJ-02 | Práctica presenta cinco ámbitos de igual jerarquía desde 66,625rem útiles. |
| AJ-03 | Descubre TGCV comparte esa adaptación, sin orden secuencial. |
| AJ-04 | El cierre móvil de Explora conserva 22px de margen exterior a cada lado. |
| AJ-05 | Título verbal de integración de [Explora Copy 2.1](../TGCV_WEB_EXPLORE_COPY_v2.0.md) en ambos idiomas. |

El [refinamiento](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001/README.md) y la [corrección](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001-COR-001/README.md) sustentan la decisión. Quedan superadas las menciones anteriores a revisión visual pendiente de estos ajustes. Se mantienen A8, A9, A10 y A13 abiertas y todos los estados de aceptación integral, cierre e integración de los WP. Esta decisión no autoriza publicación ni ejecución de PT1.3.

## DEC-WEB-DESIGN-REF-001-COR-001 · 2026-12-14

Dirección confirma AJ-01, AJ-04 y AJ-05 en ff73b0b1 y autoriza corregir exclusivamente AJ-02 y AJ-03 en web/design-ref-001. La [variante local](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md#dec-web-design-ref-001-cor-001) se basa en el ancho interior y el texto efectivo ES/EN. No cambia la retícula general. Aceptación visual definitiva y reservas humanas pendientes.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

Dirección revisa favorablemente RESPONSIVE-001 y TYPOGRAPHY-001 en accae751. Autoriza AJ-01 a AJ-05 según las experiencias de Home y Explora y adopta la continuidad narrativa del [Master Brief](../TGCV_WEB_MASTER_BRIEF_v0.1.md). Sin inicio de Investiga, publicación, cambios de modelo ni cierre administrativo.

## DEC-WEB-TYPOGRAPHY-001

2026-12-14 · Dirección establece cinco principios permanentes para la web a partir de web/responsive-001 en 64f932df. Se conserva RESPONSIVE-001 y la identidad L1. Se limita la implementación a Home y Explora ES/EN. Sin publicación, cambios científicos ni cierre humano. [P1–P5](TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## DEC-WEB-RESPONSIVE-001 · 2026-12-14

Se recuperan los cortes de Home y se extiende DEC-WEB-IDENTITY-003 desde 776a1d12 a Explora v2.9. La [línea base](TGCV_WEB_TECHNICAL_BASELINE.md) sustituye las cinco columnas y prevalece en adaptación. Sin cierre de PT4.3.

**DEC-WEB-DESIGN-003 · 14 de diciembre de 2026.** Dirección aprueba la [Experience v2.9](../design/explora-v2.9/TGCV-Explora-Experience-v2.9.md) y el [boceto v2.9](../design/explora-v2.9/TGCV-Explora-boceto-v2.9.html) para implementar Explora ES/EN en Astro. Esta decisión actualiza el estado de propuesta de los originales, conservados íntegros. Dirección acepta definitivamente el diseño editorial y visual del candidato `4c998b37d044d685363f723c91ee0c2e096c943f` el 14 de diciembre de 2026, tras revisión independiente de las cuatro capturas ES/EN. Reservas en seguimiento: matriz oficial de tres navegadores, accesibilidad humana y destinos pendientes. La comprobación local por Dirección, el cierre administrativo de PT1.2, la integración y la publicación permanecen pendientes. Investiga queda fuera del alcance.

## [DEC-WEB-IDENTITY-003](work-packages/EXEC-002/DEC-WEB-IDENTITY-003/README.md) · 2026-12-14

Dirección aprueba la revisión visual de Home y VIS-01 a VIS-05 de DEC-WEB-HOME-REF-002 en 65779dba. El pie global adopta Brand de Header, monograma L1 y descriptor ES/EN sin variante propia. Se preservan estructura, destinos y Playground. A8, A9, A10 y A13 siguen abiertos. Sin cierre de PT4.3.

## DEC-WEB-HOME-REF-002 · 2026-12-14

Dirección aprueba VIS-01 a VIS-05 sobre 5114ab4e en web/home-visual-001. Se recupera el ancho, se antepone la etiqueta al contexto, se oculta visualmente la leyenda, se distingue el reinicio y se regula el espaciado. Rigen Home Experience 3.65 y Home Copy 2.19. Alcance exclusivamente compositivo. No cambian arquitectura, narrativa, interacción, modelo ni aceptación.

## DEC-WEB-HOME-REF-001 · 2026-12-14

Dirección aprueba el refinamiento integral de Home ES/EN y su ejecución sobre 6f214b56 en web/home-visual-001. Home Copy 2.18 y anexo, Home Experience 3.64, Blueprint 9.8, Brief 5.29 e IA 8.9 gobiernan la intervención. El titular abre directamente la propuesta, con río y dos CTA. La ilustración acompaña tres párrafos sobre el potencial. Las introducciones de conceptos y de participación enlazan las cuatro perspectivas y las cinco invitaciones equivalentes. El Playground distingue acceso, realización y valor antes de presentar los cinco ámbitos exploratorios. Introducción y cierre de ámbitos aprovechan el ancho de la cuadrícula. Se conservan identidad, rutas, navegación y pie.

## 1. Cómo se utiliza

Este registro resume las decisiones que gobiernan actualmente la web. No sustituye sus fuentes originales ni reproduce todas las deliberaciones. El detalle de las autorizaciones técnicas y su evolución permanece en el [expediente histórico](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). Una aprobación anterior no autoriza repetir hoy una ejecución o ampliar su alcance.

| Ámbito | Decisión aplicada | Consecuencia |
|---|---|---|
| Planificación | DEC-WEB-PARALLEL-001 · Dirección, 2026-12-11 | F1, F3 y F4 etapa 1 concurrentes tras F0; exploradores tras integración de Parte I en Starlight; F5 converge |
| Modelo de ingeniería | DEC-PT0-CLOUD-004 | Codex Cloud + GitHub Actions + revisión humana |
| Corrección automática | DEC-PT0-CLOUD-004 | Circuito congelado y no bloqueante para F1; R03 abierta |
| Git y continuidad | DEC-DEV-ADMIN-CONTINUITY-001 | Comprobaciones compensatorias ante visibilidad administrativa limitada |
| Producto web | Arquitectura Astro/Starlight aprobada | Una sola web, rutas bilingües y diseño compartido |
| SP1 | DEC-SP1-BILINGUAL-001 | PT1.1 compartido y Home ES/EN antes de las demás páginas |
| SP2 | DEC-SP2-EDITORIAL-001 | Libro independiente y sincronización unidireccional |
| SP3 | DEC-SP3-ARTIFACT-PUBLICATION-001 | Preservación de originales, publicación selectiva autorizada |
| SP4 | DEC-SP4-INTEGRATED-001 | Un único demostrador Full Chain + VALUE |
| Distribución | DEC-PUB-ORG-001 | Destinos organizativos y manifestación selectiva; publicación pendiente |
| Intercambio temporal | DEC-CLOUD-EXCHANGE-002 | TGCV-Exchange privado con autorización y controles propios |

## 2. Arquitectura operativa

**DEC-WEB-GOV-001 · 2026-12-12 · sustituida en su condición experimental por DEC-WEB-GOV-002.** Se mantienen autonomía, proporcionalidad y mínima intermediación. La versión anterior permanece en el historial Git.

**DEC-WEB-GOV-002 · 2026-12-12 · vigente.** Dirección coordina directamente a Codex Cloud y utiliza ChatGPT Work como instrumento auxiliar de organización, planificación, seguimiento y control. GitHub es la fuente de verdad. No se realizará una PoC, piloto ni integración programática Work–Codex; una futura capacidad nativa documentada podrá reconsiderarse mediante decisión expresa. Se conserva la planificación, WBS, interfaces y concurrencia; se sustituye el relevo obligatorio de D06 sin alterar el cierre de PT0. El Initial Prompt es exclusivamente diagnóstico técnico. No se acepta EXEC-001 ni se autorizan encargos por esta decisión. Dirección conserva alcance, arquitectura relevante, riesgos, autorizaciones y aceptación.

La web se desarrolla en Codex Cloud y utiliza GitHub como fuente de verdad. Las pruebas de navegador se delegan en Actions; una persona revisa los resultados y solicita las correcciones correspondientes. No se habilita automáticamente el corrector experimental ni el consumo de API.

```mermaid
flowchart TD
 A[Modelo Cloud-first] --> B[Ingeniería en Codex Cloud]
 B --> C[GitHub: candidatos y fuentes]
 C --> D[Actions: validación]
 D --> E[Revisión humana y aceptación]
 E -->|fallos| B
```

La PoC mostró que Playwright no pudo navegar en el ejecutor Cloud con los controles requeridos, aunque el fixture de Chrome gestionado sí funcionó. Por tanto, la arquitectura totalmente integrada en Cloud no quedó acreditada para las pruebas de navegador.

**DEC-WEB-EXEC-001 · 2026-12-12 · aprobada por Dirección.** Se acepta EXEC-001 v0.1 como planificación provisional, sujeta a calibración y actualización con datos reales. Se autoriza el Initial Prompt de solo lectura en Codex Cloud mediante coordinación directa, y la custodia del paquete original y adecuación derivada al modelo DEC-WEB-GOV-002. No se autorizan todavía PT1.1, PT3.1 ni PT4.1, ni dispatch de Actions, publicación o cambios en main. La adecuación no bloquea el diagnóstico inicial.

**Recepción EXEC-001 / INIT-001 · 2026-12-12 · informativa, sin decisión de aceptación.** Work comunica custodia íntegra de EXEC-001 v0.1 en TGCV-Evidence commit `bc4ee0adcd14892918ca4f428134835a9dcafa54` y derivada v0.2 en commit `50aef54506aa7b308d32f17ff82f343ae3f8fc78`, con recalibración pendiente. Codex presenta diagnóstico TGCV-WEB-INIT-001 de solo lectura sobre `2351bc8ce427b4de3b2c31fc46aed1037e5e0533`, sin cambios ni tests, y hallazgos H01–H06. En el momento de la recepción aún no se habían aceptado el diagnóstico, la v0.2 ni las fichas PT1.1/PT3.1/PT4.1. La matriz vigente contiene 16 afirmaciones. No se autoriza implementación o nuevas escrituras por esta recepción.

**DEC-WEB-EXEC-002 · 2026-12-12 · aprobada por Dirección.** Se acepta TGCV-WEB-INIT-001 con H01–H06, se adopta EXEC-001 v0.2 como planificación provisional vigente y se autoriza persistencia del diagnóstico y actualización de registros. [Acta de aceptación INIT-001](work-packages/TGCV-WEB-INIT-001-ACTA-DE-ACEPTACION.md). No se autorizan todavía los tres paquetes, Actions, publicación ni cambios en main.

**DEC-WEB-EXEC-003 · 2026-12-12 · aprobada por Dirección.** EXEC-002 autoriza PT1.1 y PT3.1 v0.3 completos dentro de sus fichas y PT4.1 v0.3 exclusivamente para localización documental. Base 4f897140a159d470b68b2ae61a1aae659bf56f1b. Sin push remoto de candidatos, integración, Actions, publicación ni gastos de API. [Acta y fichas](work-packages/EXEC-002/ACTA-DE-AUTORIZACION.md). Sesiones pendientes de lanzamiento y acuse.

## 3. Autorizaciones y límites

### DEC-WEB-PT3.3-001 · 2026-12-13

PT3.3 v0.1 integrado y cerrado con reservas por [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md). La aceptación cubre la plantilla y ejemplos ES/EN y el contrato conceptual [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md). F3 sigue abierta. [PT3.4 v0.1](work-packages/EXEC-002/PT3.4.md) pendiente de autorización. No se autorizan sucesores ni publicación.

### PT3.3-REV-001 · 2026-12-13 · L2

Dirección autoriza una única entrega temporal privada del candidato original ab199c7a35e37319d5619b14138e02212fdc0cea sobre 463bb9ee6f16a0b8013bc621f216e0d40e9652d5 para revisión independiente. El ZIP reúne los tres derivados, diff, admisión, pruebas y manifiesto interno. Se autoriza el manifiesto externo y la recuperación por commit. Sin reconstrucción, originales restringidos, integración, publicación, Actions, TinyFish, corrector, gasto ni sucesores. Dirección conserva la revisión y aceptación.

### DEC-WEB-EXEC-PT3.3-001 · L2 · F3 · intento 1 · 2026-12-13

Dirección autoriza la [ficha PT3.3 v0.1](work-packages/EXEC-002/PT3.3.md) SHA-256 6c1bb493921a869c6cdd0b4d27adfb122b3a4b716dafe7a6d983f78a2e22db71 sobre 463bb9ee6f16a0b8013bc621f216e0d40e9652d5. Solo plantilla, contrato ST/EV e informe locales en web/pt3-3-plantilla-evidencia. Reservas intactas. Solo persistencia administrativa y TRACK-007 en remoto. Sin transferencia, integración, publicación, originales, código, Actions, TinyFish, corrector, gasto ni sucesores.

El trabajo de un paquete se desarrolla dentro del alcance aprobado. Las autorizaciones de implementación, escritura en GitHub, dispatch de Actions, gastos y publicación son distintas y no se sustituyen entre sí.

La rama de integración es `strategy/tgcv-web-master`. `main` no se modifica sin autorización expresa. Toda escritura en el repositorio público requiere verificar contenido, disparadores y seguridad. Cuando los controles administrativos no son visibles se aplica el [protocolo de continuidad](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md), sin eludir reglas ni permisos sustantivos.

La investigación científica, los manuscritos aprobados y los experimentos cerrados mantienen su gobernanza propia. El proyecto web no puede reinterpretarlos unilateralmente.

## 3.1. Planificación y línea base previa al desarrollo

Dirección aprueba el 11 de diciembre de 2026 incorporar PT0-TRANS-06 y PT0-TRANS-07: evaluar Work como coordinación integrada con Codex, preparar WBS y cronograma exportable, y conservar una línea base Git completa con restauración verificada. El alcance se establece en §§7.1 y 8.1 del Plan Maestro. La adopción con relevo humano se aprobó posteriormente mediante D01–D06; la custodia del backup requiere destino autorizado. No se autoriza todavía F1 ni se declara cerrado PT0.


## 3.2. DEC-WEB-ID-002 · Identidad corporativa · 2026-12-12

Dirección aprueba [L1 refinado](../identity/TGCV-ID-002/v0.1/assets/monograma-color.svg) y sustituye el wordmark continuo por el monograma TG/CV con descriptor ES/EN según el [Master Brief v5.26](../TGCV_WEB_MASTER_BRIEF_v0.1.md). El [ZIP original](../identity/TGCV-ID-002/v0.1/TGCV-identidad-corporativa-v0.1.zip) conserva el estado de candidato de origen. Esta decisión establece la aprobación gráfica y documental. No amplía DEC-WEB-ACC-001.

El [informe WIPO de 180 resultados](../identity/TGCV-ID-002/v0.1/evidencias/export_2026-12-12.pdf) identifica dos marcas denominativas registradas con posible solapamiento en investigación, software, formación y consultoría.

| Marca | Registro | Clases comunes a ambas fichas |
|---|---|---|
| [IGCV](../identity/TGCV-ID-002/v0.1/evidencias/GBD-DE500002016104393_20261212.pdf) | Alemania 302016104393 | 35, 40, 41, 42 |
| [TGGV](../identity/TGCV-ID-002/v0.1/evidencias/GBD-FR502014004131611_20261212.pdf) | Francia 4131611 | 35, 40, 41, 42 |

Revisión jurídica prioritaria antes de registrar o explotar comercialmente la marca. Contrastar productos, servicios y territorios en OEPM, EUIPO y registros nacionales. La ausencia comunicada de coincidencia exacta TGCV no acredita disponibilidad ni permite estimar el riesgo de conflicto.

## 4. Estado de aplicación

La validación técnica de PT0 es PASS en el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc` y la custodia permanente de los dos originales de Actions también es PASS, con commit remoto exacto en TGCV-Evidence. El [expediente de aceptación](work-packages/PT0/PT0-TRANS-05-ACCEPTANCE-DOSSIER.md) consolida los resultados. **La aceptación formal de PT0 y F0 ha sido aprobada por Dirección**; PT0-TRANS-06 y PT0-TRANS-07 están cerrados. Dirección aprobó el tratamiento de la observación axe `incomplete / serious` como corrección obligatoria de PT1.1.

La preparación técnica no concede automáticamente ejecución de F1, F3 o F4 ni nuevos dispatches. Se mantiene la arquitectura humana aprobada. El corrector autónomo conserva sus activos y ensayos como antecedentes: J04 no se acreditó completamente, R03 sigue abierta y C01–C04 permanecen en STOP, sin ser una puerta bloqueante de F1.

## 5. Custodia del expediente histórico

Las autorizaciones, run IDs, hashes y diagnósticos anteriores están disponibles en el [registro de decisiones de la revisión fijada](https://github.com/jcarmonabastida-pixel/TGCV/blob/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) y en los expedientes individuales de `work-packages/PT0/`. No se borran ni se presentan como mandatos actuales.

Cuando una nueva decisión cambie este registro, deberá modificarse la sección conceptual correspondiente del Plan Maestro o de las instrucciones operativas, no añadirse al documento una crónica acumulativa.

### Decisión PT0-TRANS-06 · 2026-12-11

D01–D06 aprobadas por Dirección. [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md). Procedimientos vigentes: [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). PT0-TRANS-06 cerrado por Dirección; PT0 y F0 están cerrados.

### Cierre PT0-TRANS-07 · 2026-12-11

Dirección acepta y cierra PT0-TRANS-07. LB0 queda custodiada en TGCV-Evidence (commit `3a3286281a489acf4e7f3371562bc1b353ae3cf3`) y descargada localmente por Dirección. Restauración desde custodia PASS reportado por Codex; recepción independiente confirma cuatro archivos y tamaños. [Acta de cierre PT0-TRANS-07](work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md). PT0-TRANS-06 está cerrado; PT0 y F0 están cerrados por aceptación global expresa.

### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.


### PT1.1-QA-001 · 2026-12-12

Dirección autoriza custodia, recepción independiente, push exclusivo condicionado del candidato `6556eb3c840c59171fafc543197b7c7084fce871` y una ejecución hospedada full, conforme al [acta PT1.1-QA-001](work-packages/EXEC-002/PT1.1-QA-001.md). Las tres líneas han sido lanzadas según Dirección. L1 retorna ejecución local completada; QA y aceptación pendientes. L2 y L3 continúan. Sin integración, modificación de main, publicación, corrector autónomo ni gastos de API.

### PT3.1-REV-001 · 2026-12-12

Dirección autoriza la transferencia temporal de PT3.1 para revisión científica y el registro de la decisión según el [acta PT3.1-REV-001](work-packages/EXEC-002/PT3.1-REV-001.md). Sin integración, modificación de main ni inicio de sucesores.

### PT1.1-QA-001 · Acceso puntual al almacenamiento · 2026-12-12

Dirección autoriza únicamente el dominio adicional `productionresultssa1.blob.core.windows.net` para que GitHub CLI recupere el ZIP 16589462240. El [acta de continuidad](work-packages/EXEC-002/PT1.1-QA-001.md) delimita identidad, custodia, comprobación y corrección local. Se mantienen credenciales y controles. No se autoriza un segundo despacho.

### PT1.1-QA-002 · 2026-12-12

Dirección [autoriza el avance directo y un único despacho full](work-packages/EXEC-002/PT1.1-QA-002.md) sobre `f8373034baff83ec0c7c5e08d9e7a20a36ab940b`. La decisión se limita a la rama técnica, la validación y la custodia. La aceptación queda reservada a Dirección.

### PT1.1-REV-001 · 2026-12-12

Dirección considera [satisfactoria la QA técnica PT1.1-QA-002](work-packages/EXEC-002/PT1.1-QA-002.md) y autoriza la transferencia temporal del expediente de revisión y su manifiesto a TGCV-Exchange para la valoración final. PT1.1 continúa abierto y WEB-01 pendiente de aceptación. Sin autorización de integración, publicación ni sucesores.

### DEC-WEB-ACC-001 · 2026-12-12

Dirección aprueba DEC-WEB-ACC-001: aceptación definitiva del candidato PT1.1, WEB-01 superada en alcance evaluado y PT1.1-REV-001 cerrado. Se autoriza persistencia y verificación documental exclusivamente. Candidato `f8373034baff83ec0c7c5e08d9e7a20a36ab940b`. [Acta de aceptación](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.

### DEC-WEB-PT3.1-001 · 2026-12-12

PT3.1 integrado y cerrado con reservas por [DEC-WEB-PT3.1-001](work-packages/EXEC-002/DEC-WEB-PT3.1-001.md). EV-01 v0.1 queda consolidado como inventario documental inicial. PT3.2 pendiente de autorización. Dirección acepta RS04 y RS05 con reservas. No se acredita revisión científica exhaustiva.

### DEC-WEB-EXEC-PT3.2-001 · 2026-12-12

Dirección autoriza únicamente el intento 1 de [PT3.2 v0.1](work-packages/EXEC-002/PT3.2.md), SHA-256 `a5fd9f67a0872d80fe1c57dcf8b0c3ba367c75b14a7d2b1dd4c0376a5a58e588`, en Codex Cloud sobre `5710f6577f8979a5c7c600268dc10e1ea7db6b6c`, rama local web/pt3-2-auditoria-expedientes. EV-01 v0.1 permanece intacto. Solo lectura documental, pruebas locales y los tres derivados indicados hasta retorno o bloqueo. Única escritura remota permitida, registro administrativo previo. Sin verificación material, cambios en main, Core, matriz o web, Actions, TinyFish, gasto API, corrector, transferencia del candidato, integración, publicación ni sucesores.


### DEC-WEB-TRACK-002 · 2026-12-12

Dirección autoriza implementación y validación local del cuadro de mando vivo conforme al [acta](work-packages/TRACK-002/DEC-WEB-TRACK-002.md) y [encargo Codex](work-packages/TRACK-002/Encargo-Codex.md). TRACK-001 pendiente de aceptación integrada. Creación remota, Pages, ejecución hospedada y publicación reservadas. Sin cambios en main, EXEC-001 ni código web principal.


### DEC-WEB-TRACK-003 · 2026-12-12

Dirección autoriza la [transferencia delimitada y revisión independiente](work-packages/TRACK-002/DEC-WEB-TRACK-003.md) del candidato `a22e34f3012df09d11cc8948e057bd2472093c34` a TGCV-Exchange. Sin integración, publicación, Pages, creación de TGCV-Tracking, Actions ni cambios en main, EXEC-001 o web principal. TRACK-001 y TRACK-002 abiertos.

### DEC-WEB-TRACK-004 · 2026-12-12

Recepción independiente completada e integración técnica de [TRACK-001 y TRACK-002](tracking/README.md) en la rama documental. Ambos siguen abiertos. [Acta, comprobaciones y reservas](work-packages/TRACK-002/DEC-WEB-TRACK-004.md). TGCV-Tracking, Pages y publicación pendientes de autorización diferenciada.

### DEC-WEB-TRACK-005 · 2026-12-12

Dirección autoriza [alternativa B, saneamiento, publicación y pruebas](work-packages/TRACK-002/DEC-WEB-TRACK-005.md). Aceptación final pendiente.

### DEC-WEB-TRACK-006 · 2026-12-12 · Aceptación definitiva

Dirección [aprueba y cierra TRACK-001 y TRACK-002](work-packages/TRACK-002/DEC-WEB-TRACK-006.md). El [cuadro de mando](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) y su [procedimiento](tracking/README.md) quedan en operación como instrumento oficial de seguimiento. Se conserva la reserva de evaluación humana con lector de pantalla, sin declarar conformidad WCAG completa. Sin cambios en los 46 paquetes.

### DEC-WEB-TRACK-007 · 2026-12-12 · Aprobada

Dirección aprueba el [protocolo permanente](work-packages/TRACK-002/DEC-WEB-TRACK-007.md) y autoriza el mantenimiento y la verificación del seguimiento y sus registros administrativos para hechos acreditados. No confiere nuevas autorizaciones de ejecución, aceptación o integración ni permite modificar main, arquitectura o planificación base.

### DEC-WEB-COR-QA-001 · 2026-12-12 · Aprobada

Dirección acredita recepción independiente íntegra y revisión visual y técnica favorable de PT1.1-COR-001. Autoriza, tras registro remoto y preflight satisfactorio, publicar exclusivamente 522d3af1e8c9125b08ddc3c313da104468210265 en web/pt1-1-cor-001 y un solo despacho hospedado full conforme a QA.md. Exige comprobar ascendencia, alcance, disparadores, SHA efectivo, cobertura bilingüe y por tema, accesibilidad, regresión y recuperación de evidencias privadas. Acordar cualquier complemento necesario antes del despacho. STOP ante bloqueo, sin ajustes ni reintentos. Sin corrector, integración, cambios en main, despliegue ni aceptación definitiva. PT1.1 y su corrección siguen abiertos en el alcance pendiente. Se conserva la aceptación histórica de la revisión anterior.

### PT3.2-REV-001 · 2026-12-12

Dirección autoriza una única transferencia temporal privada a TGCV-Exchange del candidato original 7b3819d638878ba622da28f5341b8c21e14a088b sobre 5710f6577f8979a5c7c600268dc10e1ea7db6b6c, PT3.2 v0.1, sesión L2-20261212-151631, intento 1 de web/pt3-2-auditoria-expedientes. Destino exclusivo review/web-pt3-2-scientific-001 en PT3/PT3.2-REV-001/. Incluye tres derivados, diff, comprobaciones y manifiestos. Verificar por commit. Sin originales restringidos, cambios científicos, integración, Actions, publicación, TinyFish, gasto API ni sucesores. Dirección conserva RS01–RS05 y la aceptación.


### DEC-WEB-PT4.1-001

Dirección autoriza y acepta PT4.1-AUDIT-001 y PT4.1-REV-001, resuelve B1–B4, supera PG-01 y cierra PT4.1 tras persistencia verificada. [Acta](work-packages/EXEC-002/DEC-WEB-PT4.1-001.md). PT4.2 no autorizado.

### DEC-WEB-PT3.2-001 · 2026-12-13

PT3.2 queda integrado y cerrado con reservas documentales según [DEC-WEB-PT3.2-001](work-packages/EXEC-002/DEC-WEB-PT3.2-001.md). Se preservan EV-01, las cinco composiciones B614/B668 y las reservas RS02 y RS04. La [ficha de PT3.3](work-packages/EXEC-002/PT3.3.md) era propuesta al cierre de PT3.2. PT3.4 conserva la verificación material. Sin cambio de previsión formal.

### DEC-WEB-COR-QA-COMP-001 · 2026-12-13 · Propuesta con preparación autorizada

Dirección autoriza preparar, verificar sin navegador y documentar el [complemento externo de identidad L1](work-packages/EXEC-002/PT1.1-COR-QA-COMP-001/README.md). La propuesta de coordinación requiere resolución expresa. Se mantiene el STOP de PT1.1-COR-QA-001, con un despacho reservado sin consumir. Sin autorización de infraestructura, push técnico, ejecución, cambio del candidato o de expectativas, aceptación, integración, publicación ni cierre.


### DEC-WEB-EXEC-PT4.2-001

Dirección autoriza PT4.2: diseño funcional integral del Playground, exploración conjunta de accesibilidad y Valor, evaluación de alternativas con prioridad de estudio del híbrido. Sin implementación ni PT4.3. [Mandato](work-packages/EXEC-002/DEC-WEB-EXEC-PT4.2-001.md).

### DEC-WEB-COR-QA-INFRA-001 · 2026-12-13 · Autorizada

Dirección aprueba PT1.1-COR-QA-COMP-001 en 818d340cb02be8cf0c7e70a9131b0a72d3d2f1e3 (234 escenarios y 108 auditorías previstas). Autoriza preparar y validar la variante del workflow 445678261 desde d717c36831c7a203ec7cdc15c79bc23351f36e63. Solo podrá publicarse qa/pt1-1-cor-comp-001 tras acreditar seguridad y disparadores. Candidato inmutable 522d3af1e8c9125b08ddc3c313da104468210265 sin push. Mantener job histórico y complemento aislado, permisos mínimos, sandbox, custodia y revisión de costes. Ningún despacho, reintento, corrector, integración, cambio de main, publicación web ni cierre. La ejecución requiere nueva decisión.

Diferir Starlight ES hasta ruta real. Starlight EN solo 404. Separar reflow de zoom nativo al 200 %, descargas de iconos de selección efectiva y axe de conformidad integral WCAG 2.2 AA. Pendientes las pruebas humanas, lector de pantalla y Apple físico. Mandato recibido con SHA-256 76787120aa7a0af024d4d9a9b6105902e3225d64dc1e77cc5c041be9c402c2cd.


### PT4.2-REV-001 — Decisión de Dirección

Arquitectura híbrida acotada seleccionada; precalculada como contingencia. Candidato v1.0 aceptado como base de refinamiento. RF01–RF07, prototipo ES/EN, custodia, transferencia privada y revisión independiente autorizados. PT4.2 abierto; PT4.3 no autorizado. [Mandato](work-packages/EXEC-002/PT4.2-REV-001.md).

### DEC-WEB-COR-QA-ISO-001 · 2026-12-13 · Autorizada

Dirección acepta el STOP de INFRA-001 y autoriza seleccionar, preparar y verificar una base de coordinación aislada y reutilizable. Solo podrá publicarse la infraestructura auxiliar tras comprobar eventos, reglas, permisos y seguridad para ambas referencias. Preservar el workflow 445678261, la variante funcional dd0bc97d7f7d4e6764e68ca4aaf4c7ea63b7eca9, el candidato inmutable 522d3af1e8c9125b08ddc3c313da104468210265, el complemento 818d340cb02be8cf0c7e70a9131b0a72d3d2f1e3 y las limitaciones de cobertura de INFRA-001. Sin publicación del candidato, despacho, reintento, cambios en main o workflows científicos, ampliaciones administrativas, pagos, corrector, integración, despliegue ni cierre. Una ejecución requiere decisión posterior. SHA-256 del mandato 9a1b48f7a2d9a5c1280953b3f84191a063272b83f64535faad09d787c7d8c533.


### DEC-WEB-PT4.2-001 · 2026-12-13

Dirección acepta PT4.2 v1.1 y su cierre tras persistencia verificada; arquitectura híbrida y contingencia precalculada, RF01–RF07, A1–A13 y dos ajustes de integración aprobados. PT4.3 no autorizado. [Acta](work-packages/EXEC-002/DEC-WEB-PT4.2-001.md).

## DEC-WEB-EXEC-PT3.4-001 · 2026-12-13

Dirección autoriza PT3.4 v0.1, F3 L2, intento 1 en Codex Cloud. Acuse e inicio de sesión L2-20261213-0144. Base fija bd183628fb9a9f9606d1ee89a00fd9c5e796cd51 en web/pt3-4-verificacion-originales, independiente del seguimiento. [Ficha](work-packages/EXEC-002/PT3.4.md) en ec81dd4d18369a634588f86be3b9dbf11faedd35, SHA-256 8d7c96966a2d83fcb98e62e16f879d62c5fbb6b5c87b8e4e6786f2536dfc4c45. Admisión documental conforme, diez huellas y matriz v1.51 comprobadas. Estimación inicial 4–8 h de agente y 2–4 h humanas. Solo lectura y cotejo no ejecutable de TGCV dentro del mapa autorizado. Cuatro derivados locales bajo custodia L2. Sin ampliación de permisos, adquisición externa, transferencia, integración, publicación, ejecución científica ni inicio de sucesores. Solo persistencia administrativa y TRACK-007 en remoto. Aceptación reservada a Dirección.

### DEC-WEB-COR-QA-ISO-001 · Confirmación administrativa · 2026-12-13

Dirección acredita por inspección directa que no identifica integraciones incompatibles, que las condiciones de Actions admiten el procedimiento y la retención de siete días, y que considera favorable la capacidad económica de los dos jobs estándar sin gasto adicional. La confirmación no sustituye el control de disparadores internos ni acredita la inexistencia absoluta de automatizaciones externas. Datos administrativos detallados en custodia privada. No se modifican permisos ni presupuestos. No autoriza publicar la rama candidata ni ejecutar Actions.

### PT3.4-REV-001 · 2026-12-13 · L2

Dirección autoriza una transferencia temporal privada y única de PT3.4 v0.1, intento 1 de DEC-WEB-EXEC-PT3.4-001, sesión L2-20261213-0144. Solo ZIP de revisión y manifiesto externo con recuperación por commit exacto. Se preservan originales, base, restricciones y custodia. F3 abierta y PT3.4 pendiente de aceptación. Recepción y dictamen RS01–RS06 reservados a Dirección. Sin integración ni publicación.

### DEC-WEB-COR-QA-EXEC-001 · Aprobada por Dirección · 2026-12-13

Dirección aprueba el preflight de PT1.1-COR-QA-ISO-001. Autoriza, solo tras GO completo en A, publicar el objeto original 522d3af1e8c9125b08ddc3c313da104468210265 en web/pt1-1-cor-001 y, tras GO en B, un despacho full de 445678261 sobre qa/pt1-1-cor-comp-001 en 7a611e9ec53687a945bd97a16696c28859fdaa08. Jobs browser e identity en ubuntu-24.04, máximos de 30 y 60 minutos. Retención de siete días, recuperación y custodia privada con verificación independiente, evaluación y seguimiento. Sin reconstrucción, reintentos, gasto adicional, cambios de infraestructura, correctores, integración, despliegue ni aceptación. STOP ante discrepancia material y retorno a Dirección. Véase [progreso](TGCV_WEB_DEVELOPMENT_PROGRESS.md).

### DEC-WEB-GOV-003 · Modelo proporcionado · 2026-12-13 · Aprobada por Dirección

GitHub es la fuente de verdad. Dirección coordina directamente con Codex y Work auxilia la planificación y el control. En WP autorizados, N1 cubre ajustes menores con prueba focalizada y registro interno. N2 cubre errores funcionales con pruebas específicas y regresión afectada. Ambos se resuelven sin otro WP ni autorización individual. N3 reúne implementación, ramas autorizadas, pruebas, correcciones, evidencias recuperables, documentación y seguimiento en un mandato y un retorno para aceptación. Resolver incidencias ordinarias y continuar lo independiente. Escalar riesgos materiales, bloqueos irresolubles, exclusiones, permisos y gastos. N4 exige autorización expresa para cambios de alcance, requisitos, arquitectura, identidad aprobada, dependencias estratégicas o decisiones canónicas. N5 la exige para integración definitiva, publicación y despliegue, con validación correspondiente. Solo QA aprobada dentro de límites. Sin gasto adicional, cambios administrativos, de ramas protegidas o workflows científicos.

### Ampliación vinculante de DEC-WEB-GOV-003 · 2026-12-15 · Aprobada por Dirección

**Presupuesto máximo: 0 créditos adicionales de Codex por cada periodo de 30 días, con vigencia indefinida hasta decisión expresa de Dirección.** Se permite utilizar la cuota incluida en la suscripción. No se autoriza adquirir créditos adicionales ni consumir saldo adicional de pago. Si se agota la cuota incluida, detener el trabajo dependiente de Codex hasta su renovación y continuar las líneas independientes. No se presume capacidad de imponer un límite técnico en la cuenta ni de medir por adelantado el coste exacto.

Reglas transversales obligatorias:
- R01: reservar Codex para implementación y resolución técnica que requiera sus capacidades; ChatGPT asume diseño, Copy ES/EN, Experience, bocetos, análisis, revisión, planificación, seguimiento y persistencia documental cuando disponga de acceso.
- R02: contexto mínimo suficiente, fuentes y rutas exactas; evitar releer el repositorio completo sin necesidad.
- R03: esfuerzo de razonamiento mínimo suficiente, proporcional al riesgo.
- R04: agrupar actuaciones relacionadas en un mandato completo y un retorno; evitar microgestión.
- R05: pruebas focalizadas durante desarrollo y correcciones; regresión afectada según riesgo.
- R06: QA integral consolidada en hitos, preferentemente GitHub Actions dentro de permisos, límites y costes autorizados.
- R07: no repetir indiscriminadamente; detener ante bloqueos de infraestructura conocidos y escalar únicamente lo material.
- R08: documentación proporcional, solo fuentes afectadas, sin duplicidades.
- R09: evidencias suficientes y recuperables, proporcionales al cambio; agrupar actualizaciones administrativas por hitos sin perder trazabilidad ni estados materiales.
- R10: presupuesto cero adicional; ninguna excepción sin nueva decisión expresa de Dirección.

Admisión: comprobar si ChatGPT puede resolver la tarea, si es necesaria ahora, si puede agruparse, si el contexto está acotado y si las pruebas y evidencias son proporcionales. Clasificar consumo como C0 (sin Codex), C1 (reducido: cambios localizados), C2 (moderado: implementación ordinaria) o C3 (elevado: arquitectura, seguridad o depuración compleja, autorización específica). Esta clasificación económica es independiente de los niveles de autorización N1–N5, que permanecen vigentes. No inventar estimaciones de créditos ni consumo real.

EXEC-001 y sucesores: incorporar la restricción económica como condición de recursos prevalente sobre fechas estimadas; reordenar concurrencia y calendario según cuota disponible, sin alterar la WBS, dependencias, criterios de aceptación, seguridad, accesibilidad ni estados aprobados. No autoriza nuevos despachos, integraciones, publicación, despliegue ni cambios de alcance. Aplicación inmediata a todos los WP abiertos y futuros.

### DEC-WEB-COR-SIMP-001 · PT1.1 · 2026-12-13 · Aprobada por Dirección

Se sustituye el procedimiento de DEC-WEB-COR-QA-EXEC-001. Cancelados la recuperación forense de 522d3af1 y el despacho extraordinario sin consumo. Conservar antecedentes, coordinador e infraestructura. Reaplicar L1 bilingüe como N1 desde la entrega autorizada sobre la base vigente de PT1.1, persistir y recuperar un candidato nuevo con capturas y validación focalizada. Regresión integral en el siguiente hito ordinario. Sin aceptación ni integración implícitas.

### DEC-WEB-COR-SIMP-001 · Aceptación de Dirección · 2026-12-13

Dirección acepta y cierra el correctivo N1 de identidad PT1.1-COR-001. [3d01e076c88f41bd04dba501c799f5c60f6f05ec](https://github.com/jcarmonabastida-pixel/TGCV/commit/3d01e076c88f41bd04dba501c799f5c60f6f05ec) sustituye a f8373034 como base de continuidad de PT1.1. Continúan los trabajos y correctivos N1/N2 del paquete según DEC-WEB-GOV-003. Regresión pendiente en el próximo hito ordinario. La aceptación global, integración, despliegue y sucesores quedan fuera de esta decisión.

### DEC-WEB-PT1.1-002 · Aprobada por Dirección · 13 de diciembre de 2026

Dirección ratifica la aceptación previa de PT1.1 y el cierre de N1. Acepta N2 de gestión del foco bilingüe y la continuidad funcional de PT1.1 en [d82330cd8b396030c664c5fea8a5e271dba83463](https://github.com/jcarmonabastida-pixel/TGCV/commit/d82330cd8b396030c664c5fea8a5e271dba83463), rama web/pt1-1-continuidad, referencia técnica de F1.

PT1.1 queda aceptado funcionalmente con reservas de QA. La regresión integral del candidato vigente, verificaciones multimotor, accesibilidad humana y dispositivos físicos pasan al siguiente hito ordinario sin bloquear páginas posteriores. QA-002 corresponde exclusivamente al candidato histórico. Se autoriza contrastar dependencias y concurrencia y proponer PT1.2 conforme a DEC-WEB-GOV-003. Quedan fuera la integración efectiva, cambios en main, despliegue e inicio de PT1.2 sin autorización específica.

## DEC-WEB-PT3.4-RS-001 · 2026-12-13

Dirección aprueba el dictamen independiente de PT3.4-REV-001 y autoriza únicamente su persistencia, la preparación documental de PT3.4-CORR-001 v0.1 y la actualización de maestros y seguimiento. PT3.4 pendiente de aceptación y F3 abierta. Corrección pendiente de autorización expresa. Sin integración, nuevos accesos, cambios científicos, solicitudes externas ni inicio de PT3.5 o PT3.6. Se conserva la custodia.

| Control | Dictamen de Dirección |
|---|---|
| RS01 | PASS estructural de trazabilidad. |
| RS02 | Favorable con reservas de alcance y reproducibilidad independiente. |
| RS03 | FAIL material en cuatro objetos y tres patrones inválidos. |
| RS04 | PASS documental, sin ampliación de permisos. |
| RS05 | Conformidad científica condicionada. |
| RS06 | PASS de preparación, sin cursar solicitudes. |

La recepción independiente confirmó las 11 sumas internas, las 703 referencias, los 150 objetos, la coherencia de los 110 registros de doble lectura y las 1.200 decisiones de permisos. Dirección recalculó independientemente los SHA-256 de los cuatro objetos discrepantes y reprodujo exactamente los valores observados por el productor. No se acredita repetición independiente de las 110 lecturas originales, segunda custodia ni auditoría científica exhaustiva.

[DEC-WEB-PT3.4-RS-001](work-packages/EXEC-002/DEC-WEB-PT3.4-RS-001.md) · [PT3.4-CORR-001 v0.1](work-packages/EXEC-002/PT3.4-CORR-001.md). Ficha SHA-256 6a93a7e9a87c5d7929ec0efd8a82368558e2a11dea8f0b7fc08ca714dc1723bd. Estimación inicial de 2–4 h de agente y 2–4 h humanas sin modificar la línea base.


### DEC-WEB-EXEC-PT4.3-001

Dirección autoriza desarrollo autónomo, pruebas Cloud y montaje candidato condicionado de PT4.3. A1–A13 obligatorios; QA hospedada efectiva, integración definitiva y publicación pendientes de decisión. [Acta](work-packages/EXEC-002/DEC-WEB-EXEC-PT4.3-001.md).


### DEC-WEB-PT4.3-CAND-001 · 2026-12-13

Dirección autoriza commit local exacto, transferencia privada temporal y revisión independiente del candidato PT4.3. Sin push de implementación ni despacho QA; PT4.3 abierto. [Acta](work-packages/EXEC-002/DEC-WEB-PT4.3-CAND-001.md).

## DEC-WEB-EXEC-PT3.4-CORR-001 · 2026-12-13

Dirección autoriza exclusivamente la primera fase documental de [PT3.4-CORR-001 v0.1](work-packages/EXEC-002/PT3.4-CORR-001.md), revisión 6797f7f3548a0b8ac02a4b63c2481115d1569f43 y SHA-256 6a93a7e9a87c5d7929ec0efd8a82368558e2a11dea8f0b7fc08ca714dc1723bd. Acuse e inicio L2-20261213-150050, intento 1 en Codex Cloud sobre 33d9ea7ddd4375772b833cac8999c9722f324cfb en web/pt3-4-corr-001-documental. Vigencia hasta retorno o STOP general. Solo documentación ya custodiada, cinco derivados locales aislados y seguimiento administrativo. Sin renovación de permisos, consultas de originales, solicitudes, transferencia, cambios científicos ni segunda fase. Estimación inicial 2–4 h de agente y 2–4 h humanas. F3 abierta y PT3.4 pendiente de aceptación.


### DEC-WEB-PT1.2-001 · Dirección · 2026-12-13 · Aprobada

Dirección confirma la conformidad visual de Home ES/EN en localhost, incluida identidad y cabecera, y autoriza PT1.2 (N3, GOV-003) desde d82330cd8b396030c664c5fea8a5e271dba83463. Aprueba la orientación experiencial de Explora, los textos españoles del boceto de página completa y su composición como referencia directa; extensión próxima a Home, SVG nativos estáticos para los dos entornos, trayectoria breve independiente, sin nuevo Playground ni integración C10-S Direct Z. Reutilizar identidad real PT1.1, adaptar EN con equivalencia, cerrar con Investiga/Aprende/Experimenta. [Experience v2.0](../TGCV_WEB_EXPLORE_EXPERIENCE_v2.0.md) y [Copy v2.0](../TGCV_WEB_EXPLORE_COPY_v2.0.md) concretan la decisión y las aclaraciones mínimas exigidas por P02. Manuscritos históricos intactos. Implementación pendiente por límite temporal de Codex; sin aceptación de PT1.2, integración, publicación ni autorización de PT1.3. Un mandato y un retorno; N1/N2 delegados.


**DEC-WEB-PT1.2-001 · Precisión editorial · 2026-12-13.** El enlace de texto «Experimenta cómo cambian las posibilidades de transformación →» se sitúa inmediatamente debajo del diagrama comparativo A/B, con equivalente EN y tratamiento Home. Su ubicación es parte del diseño aprobado; activar únicamente cuando el demostrador correspondiente esté disponible. No se añade Playground ni se amplía PT1.2.


## DEC-WEB-HERO-001 · 2026-12-13 — Imágenes representativas de Hero
Dirección aprueba una imagen representativa de la idea central en cada Hero de las seis páginas principales (Home, Explora, Investiga, Aprende, Experimenta, Conecta), como familia visual coherente, evocadora y sobria. Una imagen principal por Hero; diagramas interiores solo cuando aporten comprensión, iconografía limitada y funcional, espacio en blanco y jerarquía tipográfica. No usar decoración redundante ni imágenes como evidencia científica. Composición responsive, recursos optimizados, procedencia/licencia verificadas, texto alternativo según función, contraste y legibilidad; no incrustar copy en la imagen. Las metáforas de las restantes páginas son orientativas, no activos aprobados. Explora conserva paisaje montañoso con camino y prolongación gráfica de la trayectoria; Home incorpora imagen sin alterar copy, CTA, identidad ni secuencia editorial. Selección y producción de activos pendientes; no implica integración, despliegue, reapertura de PT1.1 ni nuevo WP.

## DEC-WEB-PT3.4-CORR-REV-001 · 2026-12-13

Dirección autoriza la entrega temporal privada única PT3.4-CORR-REV-001 de la primera fase documental, sesión L2-20261213-150050, intento 1. Solo ZIP de revisión y manifiesto externo con recuperación por commit exacto. Dirección conserva la recepción y el dictamen independiente RC01–RC06. PT3.4 pendiente de aceptación, F3 abierta y segunda fase de contraste y QA sin autorización. Sin cambios científicos ni ampliación de permisos.

### PT4.3 · Correctivo y QA condicionada · 2026-12-13 UTC

Se regulariza la autorización previa [DEC-WEB-PT4.3-COR-001](work-packages/EXEC-002/DEC-WEB-PT4.3-COR-001.md). Dirección acepta exclusivamente OBS-01 y OBS-02 mediante [DEC-WEB-PT4.3-REV-001](work-packages/EXEC-002/DEC-WEB-PT4.3-REV-001.md). [PT4.3-QA-001](work-packages/EXEC-002/PT4.3-QA-001.md) condiciona la publicación técnica y una ejecución hospedada al cumplimiento íntegro de las puertas. PT4.3 sigue abierto.

## DEC-WEB-PT3.4-CORR-RC-001 · 2026-12-14

Dirección aprueba el dictamen independiente RC01–RC06 de la primera fase documental. **FAVORABLE CON RESERVA MENOR**. Recepción independiente completada e integridad del ZIP y manifiestos acreditada. Se reconciliaron estructuralmente 703 referencias y se vincularon 150 objetos. Hay 178 actuaciones preparadas y ninguna cursada. Persisten cuatro FAIL materiales y tres bloqueos de formato. PT3.4 pendiente de aceptación, F3 abierta y segunda fase correctiva sin autorización.

| Control | Dictamen |
|---|---|
| RC01 | PASS |
| RC02 | Favorable con reservas |
| RC03 | PASS documental |
| RC04 | Favorable con reservas |
| RC05 | Favorable con observación aritmética |
| RC06 | PASS de preparación |

**RC05.** Q1, Q2 e I5 suman 3 × 1 h. Q3, C4, Q6, E7, E8, E9 y Q10 suman 7 × 0,5 h. Total reconciliado de **6,5 horas humanas estimadas** frente a 6 h en el resumen original. Cada grupo se cuenta una vez. La conciliación conserva el candidato y no imputa horas reales ni cambia la línea base.

[DEC-WEB-PT3.4-CORR-RC-001](work-packages/EXEC-002/DEC-WEB-PT3.4-CORR-RC-001.md) · [Matriz de 16 actuaciones pendientes](work-packages/EXEC-002/PT3.4-CORR-RC-001/matriz.csv). Sin solicitudes cursadas ni cambios de custodia.

### PT4.3-QA-001-PREFLIGHT · 2026-12-14 UTC

Dirección mantiene el STOP de PT4.3-QA-001 y autoriza la [preparación B1 y B2](work-packages/EXEC-002/PT4.3-QA-001-PREFLIGHT.md). Preparación iniciada sin reabrir el desarrollo ni consumir la ejecución hospedada. PT4.3 continúa bloqueado para publicación técnica y despacho hasta acreditar las puertas.

### PT4.3-QA-001-REV-001 · 2026-12-14 UTC

Dirección acepta el preflight y [autoriza resolver bloqueos y preparar la integración de Home](work-packages/EXEC-002/PT4.3-QA-001-REV-001.md). Sin reapertura funcional. Publicación técnica, despacho e integración siguen suspendidos. PT4.3 abierto con una ejecución disponible y reservas humanas vigentes.

### DEC-WEB-PT4.3-INTEG-001 · 2026-12-14 UTC

[Dirección recibe favorablemente el diseño del coordinador y autoriza ejecución condicionada](work-packages/EXEC-002/DEC-WEB-PT4.3-INTEG-001.md). Protección específica, publicación delimitada, un único intento integral, custodia permanente y promoción aislada tras QA completa favorable. Reservas humanas abiertas. Sin aceptación final ni despliegue.

### DEC-WEB-PT4.3-INTEG-001 · Protección acreditada · 2026-12-14 UTC

Dirección acredita el ruleset 29440002. [Comprobación efectiva en los dos nombres antes de publicar](work-packages/EXEC-002/DEC-WEB-PT4.3-INTEG-001-RESULTADO.md#protección-efectiva-acreditada--14-de-diciembre-de-2026-utc). Protección resuelta. Siguen pendientes los controles administrativos residuales. Sin reserva ni ejecución. Se mantiene la autorización agrupada.

## DEC-WEB-PT3.4-Q1Q2-001 · 2026-12-14

Dirección [autoriza siete consultas de procedencia](work-packages/EXEC-002/DEC-WEB-PT3.4-Q1Q2-001.md) de alcance exclusivamente documental interno. S063–S065 y S040–S043 requieren admisión individual previa. Sin verificación material, Q3, C4 ni segunda fase. PT3.4 pendiente de aceptación y F3 abierta.

### DEC-WEB-PT4.3-INTEG-001 · Publicación y reserva · 2026-12-14 UTC

[Acreditaciones del propietario y comprobaciones operativas](work-packages/EXEC-002/DEC-WEB-PT4.3-INTEG-001-RESULTADO.md). Ambas ramas técnicas protegidas, publicadas y verificadas. Reservado en exclusiva el intento único de QA. Prohibido duplicar o relanzar.

## DEC-WEB-DESIGN-002 · 2026-12-14 — Estándar visual transversal aprobado

Dirección adopta Home v3 (`TGCV-Home-boceto-v3.html`) como referencia visual definitiva y Home y Explora conjuntamente como estándar de look & feel de TGCV Web, aplicable a todas sus páginas con adaptación a su función, incluidas las familias de navegación y contenidos. No es una plantilla rígida. Complementa DEC-WEB-HERO-001 y DEC-WEB-ID-002; prevalece sobre orientaciones visuales anteriores incompatibles, sin alterar la autoridad editorial o científica.

- Hero con una imagen representativa aprobada, integrada mediante transición gradual hacia el texto, composición responsive y legibilidad; preservar activos originales y sus condiciones de uso.
- IBM Plex Sans, titulares contundentes, jerarquía clara, mismo peso y tamaño en las dos frases del Hero de Home, diferenciadas por color corporativo.
- Composición compacta, aprovechamiento horizontal, espaciado proporcionado, transiciones naturales y fondos suaves selectivos; evitar repetición monótona, decoración redundante y tarjetas innecesarias.
- Iconografía SVG compartida; los cuatro conceptos de Home reutilizan exactamente layers, gear, brain y target de Explora (tres primeros TG, último CV).
- CTA editoriales con flecha a la derecha y subrayado en hover/foco; botones reservados para acciones principales. No activar destinos pendientes.
- Footer legible, identidad y descripción con mayor anchura (aproximadamente 40 % en escritorio), adaptación responsive. Mantener monograma L1 y descriptor aprobados.
- Accesibilidad, contraste, teclado, foco, equivalencia ES/EN y recursos optimizados; diagramas funcionales, no evidencia científica por sí mismos.

Home: Hero #F7F7F4; ¿Por qué TGCV? #EEF4F3; Cuatro conceptos #FFFFFF; ¿Qué nuevas posibilidades pueden abrirse? #FBF5EE (arena suave); Ámbitos para descubrir oportunidades #FFFFFF; Descubre TGCV #EEF4F3; Footer #E9ECE9. Esta distribución es específica de Home; las demás páginas adaptan el lenguaje visual a su contenido.

**Invariancia editorial y funcional:** conservar literalmente textos, títulos, traducciones, imágenes aprobadas, orden de secciones, CTA y destinos, funcionalidades y arquitectura. Mantener texto y espacio previsto para Playground, sin anticipar integración experimental. El HTML es referencia visual, no sustituto de Astro ni de los recursos corporativos originales.

**Estado:** decisión estratégica aprobada y vigente desde 2026-12-14. Referencia de Explora: candidato `deacad3f44da93c361fee6663e0d7db1f929940e`. Custodia íntegra del HTML en TGCV-Evidence, manifiesto SHA-256, recuperación remota, implementación integrada Home ES/EN, capturas, pruebas proporcionadas e invariancia y seguimiento corresponden al mandato Codex ya autorizado. No se declaran realizados por este registro. Sin nuevo WP, reapertura PT1.1, integración protegida, publicación, despliegue ni inicio PT1.3. Aplicar GOV-003 y preservar reservas QA vigentes.

### PT4.3-QA-001 · Custodia permanente · 2026-12-14 UTC

Dirección autorizó acceso temporal limitado para recuperar los originales. [Cierre de incidencia de custodia](work-packages/EXEC-002/DEC-WEB-PT4.3-INTEG-001-RESULTADO.md) tras recuperación remota, recomposición exacta y verificación de 208 archivos. PT4.3 sigue abierto con reservas A8, A9, A10 y A13.

### PT4.3-INTEG-001 · Cierre administrativo de red · 2026-12-14 UTC

[Confirmación definitiva y cotejo de política efectiva](work-packages/EXEC-002/DEC-WEB-PT4.3-INTEG-001-RESULTADO.md). Restauradas las 150 entradas y retiradas las tres excepciones. Incidencia administrativa cerrada. Se distingue la verificación en la instancia reanudada del arranque independiente aún no observado. PT4.3 continúa pendiente de aceptación.

### DEC-WEB-PT4.3-HOME-001 · 2026-12-14 UTC

Dirección autoriza la incorporación a la Home visual vigente. [Revisión funcional 55466d3](https://github.com/jcarmonabastida-pixel/TGCV/commit/55466d3eea2fd36002a71815b8863285cd0c6185) verificada en web/home-visual-001. Combina abf63a4d (Hero del río y Why v4) y 412b1810 (Playground). Subárbol del componente idéntico. Ancla #playground en Nuevas posibilidades. Desde web con Node 22.23.5, ejecutar npm ci, npm run build y npm run preview -- --host 127.0.0.1 --port 4321. Abrir /#playground o /en/#playground. Build local y comprobación Chromium ES/EN a 360 y 1280 px de imágenes, teclado, comparación triple y persistencia de selección al cambiar idioma conformes. La QA integral anterior corresponde a 412b1810. Sin nuevo despacho, cambios en main ni despliegue. Realizar A8, A9, A10 y A13 en esta revisión visual. PT4.3 sigue pendiente de aceptación.

**2026-12-14 · PT4.3-HOME-COR-001.** Restaurada la base DEC-WEB-DESIGN-002 (d39775469) en web/home-visual-001 (6f214b56b) con Playground intacto. [Comparación ES/EN](work-packages/EXEC-002/PT4.3-HOME-COR-001/README.md). Pendientes A8, A9, A10, A13 y aceptación definitiva.

## DEC-WEB-PT3.4-CUST-001 · 2026-12-14

Dirección TGCV aprueba el [circuito administrativo Q1/Q2](work-packages/EXEC-002/DEC-WEB-PT3.4-CUST-001.md) hasta el retorno operativo por el proyecto ChatGPT. Dirección centraliza coordinación, autorización e incidencias. Codex presta apoyo documental y seguimiento. GitHub conserva el registro canónico. TGCV-Evidence requiere autorización específica previa para cualquier depósito privado.

Las autoridades científicas y emisoras siguen sin acreditar. Se mantienen los siete STOP de la [admisión anterior](work-packages/EXEC-002/DEC-WEB-PT3.4-Q1Q2-001.md), siete consultas preparadas y ninguna cursada, cuatro FAIL materiales y tres bloqueos de formato. PT3.4 pendiente de aceptación y F3 abierta. Q3, C4 y segunda fase sin autorización.

## DEC-WEB-DESIGN-REF-002 · Ajustes AJ-06–AJ-09 · 2026-12-15

Aprobados por Dirección tras revisión localhost. Esta enmienda prevalece sobre referencias anteriores incompatibles; conserva los bocetos históricos.

- AJ-06: retirar CTA de desplazamiento inmediato del Hero de Explora e Investiga en ES/EN; conservar los dos CTA de Home. En futuras páginas principales, usar CTA Hero solo cuando aporte navegación significativa.
- AJ-07: Hero Investiga integrado como Explora, fondo y degradado lateral en escritorio, apilado centrado y degradado vertical en móvil; preservar activo original, ajustar encuadre sin alterar el archivo. Aplicar este criterio a futuras páginas principales.
- AJ-08/AJ-09: cinco invitaciones de Investiga en TG #176B78, peso 600, flecha editorial. Mientras no existan destinos autorizados, texto no interactivo sin subrayado, href ni foco; al activar destinos reales, subrayado en hover/foco conforme al criterio común. No inventar destinos.
- Preservar restantes contenidos, diagramas, identidad, Header, Footer y Home. Candidato de ajuste `489da9fba9f8343225237cb1ccad962178d9d1fd`, rama `web/pt1-3-investiga`; revisión visual y pruebas proporcionadas pendientes. No implica cierre, integración o publicación. Sin Codex.

## DEC-WEB-EXEC-ALT-001 · Aprobada por Dirección · 2026-12-15

Se adopta EXEC-003 v0.1 como escenario operativo prioritario para el 15–21 de diciembre, conservando EXEC-001 v0.2 como referencia, los 46 WP y sus criterios de aceptación. ChatGPT y GitHub lideran los primeros cuatro días; Codex Cloud se reserva prioritariamente para el demostrador los últimos tres, condicionado a cuota disponible. Presupuesto adicional vigente: cero créditos cada 30 días; cualquier excepción requiere autorización expresa previa. Fechas objetivo, no compromiso de cierre. Parte I completa ES/EN incluida; nuevos contenidos de partes II y III excluidos. Primera actuación: PT1.4 Aprende, acreditación de implementación integral Astro directa. No se autoriza implícitamente integración, publicación ni gasto. Los estados reales de TRACK permanecen intactos.

## DEC-WEB-NAV-002 · Unificación de la navegación principal · 2026-12-15

**Estado: aprobada por Dirección.** Esta decisión prevalece sobre las disposiciones anteriores incompatibles relativas al menú desplegable de Aprende/Learn.

- Navegación principal plana, cinco destinos equivalentes: Explora / Investiga / Aprende / Experimenta / Conecta; EN: Explore / Investigate / Learn / Experiment / Connect.
- Aprende/Learn es una única página de entrada Astro, sin submenú ni desplegable en Header, escritorio o móvil, ES/EN. Mantiene Fundamentos, Cursos y guías y Lecturas como secciones de contenido, no como opciones del menú principal.
- Los contenidos de detalle se organizan en Starlight integrado en el mismo proyecto Astro: cuatro fundamentos, libro y futuras guías, artículos y publicaciones. Conservar navegación contextual, jerarquía, equivalencia bilingüe y URLs estables; activar únicamente destinos reales autorizados.
- Conservar identidad, Footer, accesibilidad, selector de idioma y comportamiento responsive. Revisar enlaces de Home y demás páginas afectados; no eliminar destinos de detalle por retirar el desplegable.
- Implementación del Header común y página Aprende durante PT1.4, conforme a EXEC-003 y DEC-WEB-GOV-003. Validar navegación ES/EN, escritorio/móvil, teclado, foco, estado activo y ausencia de regresiones. No implica autorización de publicación ni altera el contrato de publicación íntegra bilingüe del libro; Parte I en candidata privada.
- Learn Experience deberá incorporar esta decisión. La propuesta de Copy, composición e imagen Hero permanece pendiente de aprobación específica.

## DEC-WEB-ICON-001 · Dos familias de iconografía TGCV · 2026-12-15

**Aprobada por Dirección.** Se distinguen dos niveles complementarios de lenguaje visual:

- **Iconografía convencional — identificar y reconocer.** Mantener los iconos actualmente aprobados en Home, Explora e Investiga y reutilizar exactamente esa familia en Aprende y las restantes páginas principales cuando corresponda. No sustituirlos por los SVG históricos ni rediseñar los componentes ya aceptados.
- **Iconografía conceptual propia TGCV — comprender y explicar.** Conservar los cuatro SVG originales de Pensamiento sistémico, Ingeniería de sistemas, Inteligencia transformacional y Construcción de valor como activos didácticos. Su uso preferente corresponde a los fundamentos de detalle en Starlight, el libro, contenidos científicos y experiencias guiadas cuando resulte pertinente. No implica sustituir ilustraciones editoriales ya aprobadas.
- Los originales representan relaciones, estructuras, apertura de posibilidades y convergencia hacia configuraciones de valor. Constituyen una base potencial para una gramática visual propia, cuyo desarrollo futuro no queda autorizado automáticamente por esta decisión.
- Preservar geometrías, paleta y trazabilidad de los originales. Referencia técnica recuperada: commit 87b2344cd91603eb011cb85e8181f5ad68eb703a, directorio web/public/icons/, archivos systems-thinking.svg, systems-engineering.svg, transformational-intelligence.svg y value-construction.svg. Esta referencia identifica la familia conceptual, no los iconos convencionales actualmente renderizados.
- Aprende v0.4 deberá reutilizar la iconografía convencional efectiva de Home, comprobando los componentes renderizados y no únicamente los nombres de archivos. Mantener el resto de ajustes de v0.3. La aprobación de esta distinción no equivale a aceptación del boceto completo ni autoriza integración o publicación.

## DEC-WEB-PT1.4-DESIGN-001 · Aceptación de referencia visual · 2026-12-15

Dirección acepta el boceto TGCV-Aprende-boceto-v0.6.html como referencia de contenido y composición, subordinada a Master Brief, Information Architecture, Content Blueprint, criterios de aceptación y sistema de diseño vigente. No se autoriza copiar Header/Footer ilustrativos: reutilizar componentes transversales reales; única modificación de Header autorizada: DEC-WEB-NAV-002. Reutilizar Icon.astro (layers, gear, brain, target) conforme a DEC-WEB-ICON-001. Mantener tokens, IBM Plex Sans, identidad L1, anchuras, márgenes, separadores de paleta, CTA, foco, semántica y comportamiento responsive de las páginas anteriores. Hero integrado con degradados y ancho completo móvil, sin CTA redundante. Cubiertas vectoriales equivalentes ES/EN: VALOR TRANSFORMACIONAL — Comprender, diseñar y materializar el valor en sistemas cambiantes; TRANSFORMATIONAL VALUE — Understanding, Designing and Realizing Value in Changing Systems. Fundamentos 4/2/1 columnas, cierre 3/2+1/1; enlaces únicamente a destinos reales. Validar build y pruebas dirigidas de Aprende ES/EN, navegación transversal, Footer común y regresiones de Home, Explora e Investiga en escritorio/tablet/móvil, teclado y accesibilidad; revisión humana y QA hospedada proporcionada antes de aceptación integral. No modificar main, integrar ni publicar sin autorización. Implementación directa ChatGPT/GitHub conforme a EXEC-003, sin Codex. El boceto binario/HTML y Copy literal deberán depositarse y verificarse antes de fijar el candidato de implementación; esta acta no acredita su depósito ni pruebas ejecutadas.

### DEC-WEB-PT1.4-DESIGN-001 · Revisión v0.7 aprobada (2026-12-15)

Dirección aprueba TGCV-Aprende-boceto-v0.7.html, que sustituye a v0.6 como referencia visual de PT1.4. En ES/EN, el icono target de Construcción de Valor utiliza --color-cv (#9C542F); layers, gear y brain mantienen --color-tg (#176B78). Cursos y guías / Courses and guides utiliza exclusivamente la superficie canónica --color-sand (#FBF5EE), comprobada en web/src/styles/tokens.css de 87b2344cd91603eb011cb85e8181f5ad68eb703a. No introducir nuevos tokens ni alterar otras páginas. Mantener todas las condiciones de DEC-WEB-PT1.4-DESIGN-001 y comprobar ambos ajustes en la revisión visual ES/EN y responsive. La aprobación no acredita depósito del HTML, implementación ni QA.

## DEC-WEB-DESIGN-COLOR-001 · Regla cromática transversal de los fundamentos (2026-12-15)

Dirección aprueba la regla transversal ES/EN para Home, Explora, Investiga, Aprende y futuras páginas que presenten los cuatro fundamentos: separador, icono, título y CTA específicamente asociados a Construcción de Valor / Value Construction utilizarán el token --color-cv (#9C542F); los elementos equivalentes de los otros tres fundamentos utilizarán --color-tg (#176B78). Los textos descriptivos conservan los tokens neutros de lectura. La regla no obliga a añadir elementos inexistentes ni cambia CTA generales, Header, Footer o enlaces no asociados al concepto. Mantener contraste, foco visible, estados hover/focus y subrayado de enlaces activos; no depender exclusivamente del color para transmitir significado. SVG compartidos deben heredar currentColor o aplicar el token correspondiente sin trazos verdes fijos que anulen la regla. Comprobar estilos computados ES/EN, responsive y regresiones de las páginas afectadas. Aprende v0.9 incorpora esta corrección sobre v0.7; su comprobación visual y depósito siguen pendientes. Esta decisión documental no acredita cambios de producción ni autoriza integración o publicación.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-11 (ampliado): los cuatro separadores de Fundamentos de Aprende ocupan el ancho completo de cada tarjeta en 4×1, 2×2 y 1×4, en ES/EN y cualquier viewport. Tres TG y cuarto CV, según DEC-WEB-DESIGN-COLOR-001. No extender automáticamente a otros tipos de separador.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

AJ-14 (identificador asignado para trazabilidad): título de sección Home «De las posibilidades al valor» / «From possibilities to value», sin punto final, misma jerarquía h2, tamaño responsive, peso 700 e interlineado que las demás secciones Home. No modificar descripción ni Playground.

AJ-15 (identificador asignado para trazabilidad): Hero Explora con el mismo tratamiento que Investiga y Aprende: TG #176B78, IBM Plex Sans, peso 600, tamaño responsive, interlineado y espaciado equivalentes. Home conserva su título singular bicolor.

Validación exigida: matriz 4 páginas × 2 idiomas × 5 viewports (1440×900, 1152×900, 900×1152, 390×844, 360×800), 40 comprobaciones Hero con capturas y resultado individual. Verificar ausencia de interferencia visual, legibilidad, reflujo y no regresión; separadores Aprende a ancho completo y colores computados; CTA reales ES/EN, sin subrayado en reposo, hover/foco y teclado; equivalencia tipográfica de h2 Home y Hero Explora; conservar Header/Footer y contenido restante. Registrar fallos y repetir controles afectados. No declarar PASS sin evidencia renderizada.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.


## DEC-WEB-PT2.1-DESIGN-001 · Starlight Experience (2026-12-15)

Dirección acepta el boceto v0.1 como referencia visual de PT2.1. La especificación canónica es [Starlight Experience](../TGCV_WEB_STARLIGHT_EXPERIENCE_v0.1.md). Una plataforma Astro, identidad y navegación global compartidas, árbol documental, lectura central e índice contextual accesible en todos los tamaños; búsqueda real del corpus, equivalencia ES/EN y rutas autorizadas. Validación de tres tipos de documento en cinco viewports y dos idiomas (30 combinaciones), build, accesibilidad y no regresión. El boceto no acredita implementación ni publicación. Incorporar fundamentos e investigación antes del libro conforme a EXEC-003 y SP2-IE. Sin cierre ni autorización de despliegue.


## DEC-WEB-PT2.1-DESIGN-002 · AJ-16 y AJ-17 (2026-12-15)

Dirección confirma la corrección visual de ambos ajustes en el candidato [810661c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/810661c81e2bec9ebaf3a59b50e12e75a589653b). AJ-16: una sola identidad corporativa en la cabecera global; la franja de herramientas Starlight conserva búsqueda y selector de tema sin repetir monograma ni descriptor. AJ-17: modo claro con monograma bicolor y texto oscuro; modo oscuro con monograma negativo original, fondo oscuro, descriptor, separador, navegación y controles con contraste adecuado. Modo automático sigue preferencia del sistema. Aplicar ES/EN y cinco viewports, comprobar foco y ausencia de regresiones en Astro. Confirmación visual de Dirección no equivale a matriz QA completa ni cierre PT2.1.


## DEC-WEB-PT2.1-NAV-001 · Arquitectura documental y contrato de rutas (2026-12-15)

Aprobado por Dirección. Starlight mantiene una biblioteca integrada en Astro, con seis corpus y segmentos técnicos comunes ES/EN. Prefijos ES: `/library/foundations/`, `/library/research/`, `/library/book/`, `/library/readings/`, `/library/guides/`, `/library/legal/`. EN añade `/en` al prefijo ES. Identificadores estables por documento, correspondencia bilingüe explícita, referencias cruzadas del mismo idioma y activación solo de destinos reales autorizados. No confundir rutas provisionales /library/preview/ con rutas definitivas.

- Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional, construcción de valor.
- Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación. Las fichas de evidencia pertenecen a este corpus, sin duplicación científica.
- Libro Valor Transformacional / Transformational Value: Parte I (capítulos 1–6, síntesis y reflexión), Partes II y III, anexos, glosario y referencias según fuente editorial aprobada. Integración privada progresiva, publicación pública íntegra bilingüe únicamente.
- Lecturas: artículos y publicaciones autorizados.
- Guías: contribución y demostrador, según sus paquetes.
- Información legal: condiciones, privacidad y licencias autorizadas.

Conexiones: Explora → Fundamentos; Investiga → Investigación y evidencias; Aprende → Fundamentos, Libro y Lecturas; Experimenta → Guías de experiencias; Conecta → Guía de contribución; Footer → Legal y licencias. Una fuente editorial por documento, menú ampliable, búsqueda del corpus autorizado. Validar correspondencia de rutas, enlaces, navegación, búsqueda y ausencia de destinos inexistentes en ambos idiomas. La aprobación no acredita implementación, QA, cierre PT2.1 ni publicación. Siguiente corpus PT2.2 conforme EXEC-003.


## PT2.2-ILL-001 · Programa aprobado por Dirección · 2026-12-15

13 parejas ES/EN (26 SVG): PS-01 componentes y sistema organizado; PS-02 sistema de interés, frontera, entorno y contexto; PS-03 interdependencias y realimentación; IS-01 necesidades, requisitos y arquitectura; IS-02 diseño, integración, verificación y validación; IS-03 migración de software, interfaces y dependencias; IT-01 ejecución frente a razonamiento sobre posibilidades; IT-02 cinco dimensiones candidatas; IT-03 anticipación de posibilidades futuras; CV-01 oportunidad, sistema y valor contextual; CV-02 alternativas, evidencia y decisiones; CV-03 resultados, aprendizaje y renovación de capacidades; INT-01 complementariedad de los cuatro fundamentos sin jerarquía ni cadena causal. Priorizar reutilización de figuras aprobadas del libro, mantener procedencia y originales; SVG nativo, IBM Plex Sans, TG #176B78 y CV #9C542F, pies y alt ES/EN, anclajes editoriales, legibilidad responsive y modos claro/oscuro. Producción integrada con Foundations Copy v0.2. Aprobación del programa, no de las figuras finales ni publicación.

## DEC-WEB-ILL-002 · Autoexplicación y consolidación de Fundamentos

Criterio transversal aprobado por Dirección (2026-12-15): toda ilustración conceptual de TGCV Web debe ser autoexplicativa. Desarrollar las siglas al introducirlas dentro de la propia figura o en una leyenda integrante y visible, conservando la denominación canónica (incluida la inglesa) y una explicación en el idioma de la versión. No depender exclusivamente del texto circundante. Aplicar a nuevas figuras y revisar las existentes antes de aceptación; preservar fuentes originales, equivalencia ES/EN, accesibilidad, legibilidad responsive y temas claro/oscuro. No alterar definiciones científicas ni convertir relaciones analíticas en causalidad demostrada.

Revisión editorial PT2.2: PS contextualiza red de agua, límites, regulación y realimentación, y amplía desde TV-CH-01 v1.20; IS contextualiza IS-01–03 y distingue plan, intento, modificación y evidencia conforme TV-CH-02 v0.6; TI contextualiza IT-01–03, cinco dimensiones candidatas y contraste controlado de información sobre posibilidades según TR-131; CV integra el caso ficticio de clínica v1.1 en el recorrido, elimina duplicación del ciclo y conserva ALIGN, seis fases VCF, VSM, Value Architecture, CCV e IVS exploratorio según VALUE lifecycle v0.4. Se amplía PT2.2-ILL-001 a 16 parejas: IS-04 actividades de ingeniería y realimentación; IT-04 tres distinciones analíticas sin flechas causales; CV-04 arquitectura VALUE con VSM y VCF desarrollados. 32 SVG claros y 32 oscuros. Candidato exacto 6897f7232222f57af10ff7146dbb50abfccacb72, rama web/pt2-1-starlight. Pendiente inspección visual, auditoría de siglas existentes, QA y aceptación integral; no cierre ni publicación.

## DEC-WEB-THEME-001 · Sistema temático global TGCV Web · 2026-12-15

Aprobado por Dirección. Extender claro, oscuro y automático a toda la plataforma Astro/Starlight, ES/EN, mediante una preferencia persistente única compatible con el contrato de Starlight; automático sigue el sistema operativo y sus cambios. Selector accesible y coherente, sin duplicación en Starlight; conservar elección al navegar, cambiar idioma y recargar; evitar destello de tema incorrecto. Centralizar tokens semánticos de superficies, texto, TG/CV, foco y bordes; preservar composición, copy, rutas y activos aprobados en claro. Oscuro: reutilizar monograma negativo, iconos y variantes SVG trazables; adaptar degradados Hero mediante CSS, conservar fotografías originales salvo necesidad justificada; no invertir automáticamente imágenes. Aplicar DEC-WEB-ILL-002 y criterios de contraste, teclado, foco, reflujo, accesibilidad y equivalencia bilingüe. Validar ambos temas y automático, persistencia y transición Astro/Starlight, cinco viewports, build y no regresión del claro. Extender a Experimenta, Conecta y experiencias interactivas desde su diseño; demostrador completo fuera de la estimación inicial. Correctivo transversal F1/PT2.1, sin nuevo WP ni reapertura administrativa de paquetes cerrados. Primero Home como referencia visual, después Explora, Investiga y Aprende; mantener avance editorial PT2.2/PT2.3 conforme EXEC-003 y GOV-003, sin créditos adicionales. Estimación preliminar no medida: 8–14 horas de agente. Aprobación del requisito y preparación/implementación del candidato, no aceptación visual, integración protegida, publicación ni despacho de Actions.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

IMP-002: extensión a Explora, Investiga y Aprende en 9096c99b6cfd699e93d185b9cdc2ba128afa5839; Dirección identifica únicamente dos retoques visuales en revisión comunicada. Correctivos Explora 0ca8ca325ffb4dd5f7f13d7b8b9877e0487ec6ea e Investiga 0903c7ee020c4d89bb9d79cbf65ed7d9465a7747. Confirmación final de retoques, QA integral, homogeneización del selector e integración pendientes.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.

### PT2.2-COR-003 · Coherencia editorial y cromática · 2026-12-15

En Fundamentos ES/EN, título y separador de Construcción de Valor usan --color-cv en claro y oscuro; los otros tres conservan TG. Los encabezados de sección de los cuatro fundamentos no llevan numeración ordinal; preservar orden, contenido y numeración interna cuando tenga significado. Aplicar como criterio de regresión. Candidato `738c3ab94510c5984daed90fdb3cfd173c1c2055` en web/theme-001. Revisar visualmente y repetir comprobaciones afectadas, incluidos anclajes; no implica aceptación formal.

### PT2.2-QA-FINAL-001 · Revisión humana y cabecera responsive · 2026-12-15

Dirección confirma las nueve comprobaciones humanas favorables: contenido, ilustraciones, contraste claro/oscuro, identidad/navegación/footer, idioma, teclado/foco, escritorio, tablet y móvil. Candidato web/theme-001 `da0bd825df0569191341c118d7c602ac85b03403`. Cabecera documental: dos filas independientes, marca global única, búsqueda y apariencia nativas, menú documental diferenciado, altura coordinada mediante --sl-nav-height, monograma 32px hasta 1024px, descriptor visualmente oculto hasta 352px conservando acceso semántico. Preservar estos requisitos en regresiones. Candidatos intermedios 2b88df27 y 29894dae no aceptados visualmente. QA estática previa sobre 0903c7ee: 63 archivos sin diagnósticos, 20 pruebas unitarias PASS, 23 páginas compiladas, 8 rutas sin recursos/destinos ausentes; advertencias i18n, 404 y sitemap pendientes de infraestructura. Repetir controles afectados sobre candidato definitivo y completar QA de navegador; la confirmación humana no equivale a aceptación formal ni certificación WCAG.

## DEC-WEB-F3-CONC-001 · 2026-12-15

Dirección adopta [DEC-WEB-F3-CONC-001](work-packages/EXEC-002/DEC-WEB-F3-CONC-001.md): PT3.4 sigue abierto con todos los STOP y reservas; la preparación de PT3.5 puede avanzar sobre corte documental admisible sin esperar su cierre total. Catálogo y contraste ST/EV–Starlight, piloto ES/EN, producción selectiva, integración PT3.6 coordinada con PT2.2/PT2.3 y revisión PT3.7. Ejecución, integración y publicación requieren autorización separada. Sin cambios de WBS, estados reales, permisos ni criterios de aceptación.

## DEC-WEB-PT3.5-PREP-001 · 2026-12-15

Dirección aprueba [preparación documental PT3.5](work-packages/EXEC-002/DEC-WEB-PT3.5-PREP-001.md), dos tipos de ficha, CAT-01/02, REL-01, ST/EV v0.2 y [ficha de trabajo](work-packages/EXEC-002/PT3.5.md). NEXT2 piloto previsto. Producción e integración no autorizadas; PT3.4 y sus restricciones intactas. TRACK-007 pendiente de regeneración canónica.

## DEC-WEB-F3-PERM-001 · 2026-12-15
Dirección confirma facultades editoriales sobre producción propia TGCV, incluido NEXT2. Régimen común condicionado a titularidad y alcance acreditados; terceros y recursos restringidos excluidos de autorización automática. Registrar permiso nuevo por recurso y operación, sin alterar registros históricos PT3.4. Descarga y redistribución de originales específicas. Sin autorización de producción, integración ni publicación por esta decisión. TRACK-007 pendiente de regeneración canónica.

## PT3.5-PILOT-001
Autorizado y candidato documental NEXT2 ES/EN v0.1 preparado para revisión. Sin integración, publicación ni cierre. TRACK-007 pendiente.

## PT3.5-PILOT-COR-001
Correctivo autorizado y candidato v0.2 documental preparado: dos fichas, ocho SVG, HTML autónomo y modelo editorial candidato. Pendiente aceptación, sin integración/publicación. TRACK-007 pendiente.

## PT3.5-PILOT-COR-002
Autorizado y producido NEXT2 v0.3: tres repeticiones implementadas frente a treinta declaradas, incidencia científica registrada sin modificar fuentes. QA y aceptación pendientes. TRACK-007 pendiente.

## DEC-WEB-PT3.5-PILOT-REAL-001
Dirección autoriza correctivo v0.4 y candidato aislado Starlight sin integración, publicación, Actions ni costes adicionales. Candidato be2c25339b8cb1a94afe1640a8e6bb977e7630f5, rama web/pt3-5-next2-pilot-real, base cf7b69b042217b769de3c5749df952591246ac80. Dos páginas, ocho SVG, CSS y navegación nativa; rutas de prueba no aprobadas para manifiesto. Build, navegador, accesibilidad y revisión independiente pendientes. TRACK-007 pendiente.

## PT3.5-PILOT-COR-003 · Separación editorial y trazabilidad
Dirección aprueba separar lectura pública, consulta científica especializada y gobernanza interna. La ficha pública usa títulos descriptivos, resultados y límites, referencias científicas y enlaces autorizados; no muestra códigos administrativos, claims internos, permisos, hashes o coordenadas de matriz como contenido ordinario. Mantener correspondencia exacta en registro interno, sin pérdida de relaciones ni restricciones ST/EV. Identificadores científicos necesarios para citar pueden conservarse en referencias. No activar enlaces sin admisión. SVG: IBM Plex Sans, jerarquía, separación de etiquetas y flechas, equivalencia ES/EN y temas; inspección efectiva pendiente. Candidato NEXT2 v0.5 8d4204f25e8ca0350fa50a0eda874c24414986ea; build v0.4 favorable según retorno humano, revisión visual preliminar favorable con ajustes. No integración ni publicación. TRACK-007 pendiente.

## DEC-WEB-PT3.5-PILOT-QA-FINAL-001
Dirección autoriza campaña completa hospedada, preparación, custodia, corrección y repetición afectada. Build v0.5 comunicado PASS y revisión visual favorable por Dirección, sin log nuevo recibido. Candidato editorial 8d4204f25e8ca0350fa50a0eda874c24414986ea; rama QA qa/pt3-5-next2-final-001 SHA 4a1e036023decc8a77a76d4977c4c778a63a2a03. Workflow existente en main, despacho full con rama y SHA exactos, sin modificar main. Dos archivos de pruebas añadidos; ejecución pendiente, cobertura efectiva por verificar. Inspección SVG tipográfica y accesibilidad humana pendientes. No publicación ni gasto adicional Codex. TRACK pendiente.


## PT2.2-COR-008-A · Aceptación de diseño por Dirección · 2026-12-15
Dirección acepta AJ-18–22 y congela c23bdea423d8045439df37242de631ab2f09cf0b. Dos filas de cabecera y tercera banda intradocumental en compacto; tres funciones independientes. QA-002 49611215788: 198/198 PASS. Requisitos vigentes detallados en Starlight Experience y Acceptance Criteria, prevalecen sobre antecedentes incompatibles. No reabrir diseño salvo defecto acreditado. Pendientes revisión EN, regresión full, custodia, integración y TRACK; no cierre PT2.2 ni publicación.


## PT2.2-ACC-FINAL · Aceptación definitiva · 2026-12-16
Dirección confirma expresamente las seis comprobaciones humanas EN favorables: identidad y descriptor, composición del buscador, selector de tema, tres niveles de navegación, responsive y equivalencia ES/EN. Aceptación definitiva del diseño Starlight, candidato c23bdea423d8045439df37242de631ab2f09cf0b, incluidos AJ-18 a AJ-22. QA específica 198 PASS; regresión 906 PASS, 48 omisiones justificadas, cero fallos; custodia cerrada en TGCV-Evidence f1df7d5a2da3284fbfa8fded856021f2b7907243. No reabrir diseño salvo defecto acreditado. Pendientes integración técnica autorizada, cierre formal del paquete y sincronización TRACK; no autorización implícita de main.


## TRACK-RECON-F1-F2-001 · Resolución de Dirección · 2026-12-16
Dirección aprueba expresamente las cinco resoluciones: PT1.1 ratificado cerrado y reservas QA superadas actualizadas; PT1.2 Explora, PT1.3 Investiga, PT1.4 Aprende (revisión humana integral favorable confirmada) y PT2.1 Starlight aceptados y cerrados. PT2.2 permanece cerrado. Evidencia transversal: run 49621323934, 906 PASS, 48 omisiones justificadas, candidato c23bdea423d8045439df37242de631ab2f09cf0b, integración aislada 42293a00bb89e0652242d5ea16298ebd542c1c37. No atribuir suite específica inexistente a Aprende ni cobertura de tres corpus a Fundamentos. Validación específica de Investigación y Libro trasladada a PT2.3 y PT2.4; preservar limitaciones de accesibilidad no acreditadas, dependencias futuras y puertas de publicación. Autorizada sincronización agrupada TRACK; pendiente commit atómico y verificación visor. No modificar producto ni main.


## DEC-WEB-SCI-CURRENT-001 · Vigencia científica y no regresión · 2026-12-16
Directriz de Dirección: tomar el estado científico actual, bastante avanzado, nada de retroceder. Aplicación transversal F1–F4 y corpus del libro en web. La autoridad científica es la cadena canónica vigente de investigación, no su copia histórica en una rama web. Antes de cada lote editorial o implementación con contenido científico, resolver desde main en lectura CANONICAL_STATE, RMA, matriz Evidence→Claim, trazabilidad, STATUS y decisiones de consolidación; fijar SHA y contrastar avances posteriores al corte anterior. Base mínima actualmente contrastada d717c36831c7a203ec7cdc15c79bc23351f36e63, RMA v3.43, matriz v1.51; no congelarla como techo de vigencia. Preservar C09 soporte causal empírico delimitado y C10 soporte causal sintético delimitado V_CONT; extensiones abiertas no equivalen a regresión de nivel alcanzado. Revisar diferencias científicas de contenidos existentes y proponer correcciones trazables sin revertir diseño aceptado. STOP editorial ante discrepancias no resueltas. No autoriza cambios en main, experimentos, publicación ni modificación unilateral de candidatos concurrentes.


## DEC-WEB-ILL-003 — Normalización transversal de contenidos visuales Starlight (2026-12-16)

Dirección confirma alcance transversal obligatorio: Fundamentos, Investigación, registro científico, Libro y cualquier contenido visual futuro de Starlight, ES/EN. Complementa DEC-WEB-ILL-002; no reabre administrativamente WP cerrados ni autoriza publicación. La declaración de IBM Plex Sans no acredita su renderizado: reutilizar la fuente canónica del proyecto, garantizar su disponibilidad efectiva en SVG en línea o independiente (fuente autocontenida cuando proceda), conservar texto editable y accesible, comprobar fuentes realmente utilizadas mediante navegador. No sustituir sistemáticamente texto por trazados. Seleccionar variantes por tema activo Starlight (claro/oscuro/auto), no exclusivamente prefers-color-scheme. Preservar originales, geometría, significado, relaciones TG/CV y equivalencia bilingüe; aplicar tokens temáticos vigentes, evitar inversión automática y fondos claros accidentales. Fotografías y originales editoriales se preservan; adaptar su soporte cuando proceda. Iconos, gráficos, diagramas, ilustraciones y visualizaciones interactivas quedan incluidos. Inventariar activos y mecanismos de carga, identificar excepciones justificadas, normalizar mediante infraestructura común y variantes trazables, verificar fuente efectiva, contraste, recortes, reflujo, accesibilidad y cambio de tema en cinco viewports y tres motores; conservar regresión del claro. Los 36 SVG PT2.3 son candidatos pendientes de corrección y aceptación; la galería previa no acredita adaptación interna. Ejecutar en rama aislada, coordinar F2/F3 y preservar fuentes del Libro, sin modificar main ni consumir créditos adicionales. No declarar PASS sin evidencia de navegador. Estado: requisito confirmado; implementación y QA pendientes.


## DEC-WEB-ILL-004 — Contenido editorial nativo de Starlight

Dirección autoriza la transformación de V01 y V13–V18 en contenido HTML semántico y la generación del corpus integrado PT2.3. Aplicación transversal a Fundamentos, Investigación, registro científico, libro y futuros contenidos: texto indexable y accesible, iconos independientes, diseño responsive y tema activo; SVG completo reservado a representaciones gráficas con valor explicativo. V01 índice navegable; V02–V12 ilustraciones científicas; V13–V18 composiciones editoriales nativas. Conservar originales como referencias. Candidato aislado web/ill-003-transversal; no publicación ni modificación de main. Validación de compilación, accesibilidad, representación matemática y referencias pendiente.


## DEC-WEB-ILL-005 — Correctivo de revisión integrada PT2.3

Dirección solicita siete ajustes: eliminar abreviatura redundante de Inteligencia Transformacional ES/EN; homogeneizar tarjetas V01; centrar ecuaciones independientes; corregir delimitadores en instanciación didáctica y diccionario; sustituir código Mermaid visible por V08 existente; garantizar tablas responsive. Infraestructura matemática persistida en b4bbfc9e58740163435f43293ef2c5f925faf4f0; candidato correctivo ab067acd9296dd6c5996efa9dba2e39d35b77164. Aplicación transversal según Starlight Experience. Revisión visual y QA pendientes; no cierre ni publicación.


### DEC-WEB-ILL-005 — Adenda de legibilidad de tablas (2026-12-16)

Por indicación de Dirección, alinear a la izquierda encabezados y textos de celdas, incluidos párrafos y listas; desactivar la separación silábica automática (`hyphens: none`). Conservar anchuras legibles, desplazamiento horizontal contenido y centrado de ecuaciones independientes. Aplicación transversal Starlight ES/EN, ambos temas y todos los corpus. Implementación: `1f9e7e659ba183664b3fbf1d65ffdb3b14557430`; recuperación documental verificada, revisión visual pendiente. No altera el copy científico.


## MOI-INT-009 · Aceptación integrada (2026-12-18)

Dirección confirma 7/7 comprobaciones humanas de MOI-INT-008 y acepta el catálogo contextual: 83 correspondencias, 16 caracterizadas y 67 sin caracterizar con justificación contextual aprobada. Potencial y madurez corresponden al contexto exacto, sin herencia automática. «Sin caracterizar» es un estado válido, no un defecto. Esta decisión sustituye los estados anteriores de aceptación editorial pendiente, sin alterar los resultados históricos ni dar por resueltas reservas técnicas sin evidencia. Se conserva la experiencia bilingüe Home–Starlight y el copy aprobado. [Acta de Dirección](../MOI/MOI-INT-009.md). SHA técnico exacto de INT-008 pendiente de vinculación; no implica publicación ni modificación de main.

Hito transversal sin WP independiente: no crear un paquete ni modificar estados de los 46 WP sin efecto acreditado, conforme a DEC-WEB-TRACK-007. Verificación de TRACK pendiente.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

Dirección confirma 7/7 comprobaciones humanas y autoriza la consolidación documental y cierre de la incidencia transversal. [Acta](work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). Referencia técnica acumulativa aceptada: [38d5dbdbe0b5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5), rama `web/integration-current-001`, run [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546), 1.512 PASS, 0 FAIL, 48 omisiones previstas. Conserva base MOI, correctivos de páginas y Starlight, Experimenta y Parte I en preview aislada. Emplear esta referencia para continuidad web sin sustituir autoridad editorial o científica. PT1.5/PT2.4 pendientes de aceptación formal; demás WP y reservas intactos; no promoción del Libro, producción ni main.

## Cierre formal PT1.5, PT2.4 y PT4.3 · 2026-12-18

Dirección autoriza el cierre formal de [PT1.5-CLOSE-001](work-packages/EXEC-002/PT1.5-CLOSE-001.md), [PT2.4-CLOSE-001](work-packages/EXEC-002/PT2.4-CLOSE-001.md) y [PT4.3-CLOSE-001](work-packages/EXEC-002/PT4.3-CLOSE-001.md) (2026-12-18), sobre [38d5dbdbe0b5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) y [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546). PT1.5 aceptación definitiva de Experimenta contenedora; PT2.4 aceptación y cierre de Parte I en previsualización aislada, sin promoción ni publicación, Partes II/III fuera del corte; PT4.3 aceptación y cierre con reservas A8, A9, A10 y A13 no acreditadas específicamente. Se preservan las puertas independientes de publicación y de futuros WP. No se modifica código ni se autoriza main. Los estados de aceptación pendientes en registros anteriores quedan superados únicamente en este alcance.

## DEC-WEB-CONTINUITY-001 · Secuencia restante aprobada (2026-12-18)

Dirección aprueba el [orden de ejecución](work-packages/EXEC-002/DEC-WEB-CONTINUITY-001.md): completar web principal (CTA, Conecta, contribución, corpus legal); reconciliar SP2-IE; experiencias interactivas (exploradores y demostrador, con dependencias y autorizaciones diferenciadas); guías, informes y aceptación integrada. La inspección del candidato acumulativo identifica CTAs ya diseñados, pendientes de activación en Explora, Investiga y Aprende, y copy histórico de Home. Propuesta precisa en la decisión, pendiente de conformidad; sin modificación técnica, de estados TRACK o de reservas. No autoriza promoción ni publicación.

## DEC-WEB-CTA-EXPERIMENTA-001 · Correctivo aprobado, candidato pendiente de QA

[Acta y candidato](work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md). Dirección acepta el correctivo y solicita cambiar las etiquetas de Investiga y Aprende; se unifican con «Conoce el demostrador» / «Get to know the demonstrator». Enlaces reales localizados a Experimenta; CTA de ilustración Explora a Playground de Home. Copy y Experience de las cuatro páginas reconciliados. Candidato c0b181a2ff35ce1d785309dfb0c4b03153a8c52e en web/cta-experimenta-cor-001, revisión estática PASS; validación integral y aceptación pendientes. Base técnica aceptada y TRACK intactos.

## DEC-WEB-CTA-EXPERIMENTA-001 · Revisión definitiva aprobada, QA pendiente

Dirección aprueba CTA orientados a la experiencia funcional definitiva y coherencia de los dos CTA del Hero: «Explora el programa» / «Prueba el demostrador» (ES), «Explore the programme» / «Try the demonstrator» (EN). Descubre TGCV, Investiga y Aprende: «Experimenta con el demostrador» / «Experiment with the demonstrator». Copy de tarjeta Home actualizado con modelos, casos de uso y posibilidades de transformación y construcción de valor. Explora mantiene sus etiquetas y destinos. [Acta actualizada](work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md): candidato vigente 83e44905f52563cae8ac7c6f92c8417a3479df55 en web/cta-experimenta-cor-001, sustituye c0b181a2ff35ce1d785309dfb0c4b03153a8c52e; control sintáctico PASS y QA integral pendiente. No se ha tocado la referencia acumulativa ni los estados TRACK. La etiqueta provisional anterior no constituye requisito vigente.

## DEC-WEB-CTA-EXPERIMENTA-001 · Armonización de los cierres aprobada (2026-12-18)

Dirección aprueba imperativo en segunda persona del singular para las invitaciones y CTA finales de Home, Explora, Investiga y Aprende, con equivalencia EN. «Prueba el demostrador» / «Try the demonstrator» sustituye la formulación redundante de las tarjetas de Home, Investiga y Aprende; se abrevia la descripción de Home y se alinean los CTA por fila mediante altura flexible, sin alterar rutas o composición. Explora conserva sus tres etiquetas. [Acta vigente](work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md). Candidato [4e515ea85009120fad329a0f76306b7bb33058a0](https://github.com/jcarmonabastida-pixel/TGCV/commit/4e515ea85009120fad329a0f76306b7bb33058a0), rama `web/cta-experimenta-cor-001`, sustituye `83e44905f52563cae8ac7c6f92c8417a3479df55`; la base acumulativa `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5` y el Libro permanecen intactos. QA y aceptación pendientes; no se autoriza despacho, cierre, TRACK, main ni publicación.

Ajuste visual focalizado del mismo correctivo: en el cierre de Aprende, CTA de 1rem (16 px al tamaño raíz habitual) como Investiga y Explora, conservando el diseño, alineación y destinos. Candidato vigente [b8a49667d122b25b86dad4b24c0e1908d6173f23](https://github.com/jcarmonabastida-pixel/TGCV/commit/b8a49667d122b25b86dad4b24c0e1908d6173f23), sustituye `4e515ea85009120fad329a0f76306b7bb33058a0`; se actualiza Experience y la prueba E2E. No se lanzan Actions; revisión renderizada y aceptación pendientes.

## DEC-WEB-CTA-EXPERIMENTA-001 · Aceptado, cerrado e integrado (2026-12-18)

Dirección confirma la revisión visual de los CTA, autoriza la validación focalizada y el cierre/documentación/promoción. [Acta de cierre](work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md): [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df), run [50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805), modo `cta`, 153 E2E + 90 accesibilidad = 243 PASS, 0 FAIL, 0 omisiones en la selección, libro ES/EN generado en preview aislada y tres motores/tres resoluciones. Los CTA finales en imperativo, «Prueba el demostrador», copy abreviado y alineación/tipografía de Aprende constituyen la decisión vigente y superan las formulaciones/estados pendientes de los antecedentes. La rama `web/integration-current-001` avanza por fast-forward desde `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5` al candidato aceptado. Se conserva la evidencia de 1.512 PASS del SHA precedente sin atribuirla al nuevo run; estados TRACK y reservas vigentes intactos. Sin promoción editorial del Libro, main ni publicación. Siguiente: PT1.6 Conecta ES/EN, sujeto a admisión/autorización.

## PT1.6 · Conecta ES/EN — Diseño aprobado e implementado, pendiente QA (2026-12-18)

Dirección aprueba boceto v0.2 con iconografía y autoriza implementación y persistencia en `web/pt1-6-conecta-001` y rama documental. [Ficha y retorno](work-packages/EXEC-002/PT1.6.md); [Copy](../TGCV_WEB_CONECTA_COPY_v0.1.md) y [Experience](../TGCV_WEB_CONECTA_EXPERIENCE_v0.2.md). Candidato [0eb4b77bc59e775d823fcbb309ec447e342d004e](https://github.com/jcarmonabastida-pixel/TGCV/commit/0eb4b77bc59e775d823fcbb309ec447e342d004e), base integrada `1b1b848eaf6f4e06351708eec7837afca5ce30df`; par /conecta/ y /en/connect/, cinco bloques, Hero original verificado, cuatro iconos, enlaces activos a Conecta y nuevas pruebas. Formulario definido e inactivo sin recogida ni envío, guía y privacidad sujetos a PT2.5/2.6 y autorización específica. Revisión estática PASS; build y navegador NOT RUN, pendiente revisión de preview integrada. No se modifica la rama de integración, main, TRACK, Libro ni workflow. No se lanzan Actions ni se declara cierre.

## PT1.6-QA-001 · Conformidad visual y preparación focalizada · 2026-12-18

Dirección declara conforme la revisión visual del candidato `0eb4b77bc59e775d823fcbb309ec447e342d004e` y autoriza preparar el modo `conecta` y registrar la decisión. Candidato de QA [0ea1d0c0fc186d77f92b2ed9725d222ba45e028b](https://github.com/jcarmonabastida-pixel/TGCV/commit/0ea1d0c0fc186d77f92b2ed9725d222ba45e028b), árbol web idéntico, único cambio de workflow. [Ficha y alcance](work-packages/EXEC-002/PT1.6.md): Libro ES/EN preview-only, regresión dirigida a Conecta y componentes comunes, tres motores/tres tamaños. Preparación estática y verificación remota PASS; despacho, unitarias hospedadas, E2E y axe NOT RUN. No se cambia integración, main, TRACK, contacto ni publicación; aceptación técnica y cierre pendientes de QA y decisión separada.

## PT1.6-QA-COR-001 · Correctivo de prueba focalizado · 2026-12-19

[Run 50374253147](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50374253147) FAILURE, candidato `0ea1d0c0fc186d77f92b2ed9725d222ba45e028b`: 588 PASS, 18 FAIL (misma aserción de fieldset disabled), 21 SKIP previstos. Libro y accesibilidad favorables. Dirección autoriza corregir la aserción, documentar y preparar revalidación limitada. Candidato [e7c7c3337795b68ace61e879ecf942b4b6499bc7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7c7c3337795b68ace61e879ecf942b4b6499bc7), solo test y workflow, sin cambio de implementación. `conecta-limites` selecciona los 18 casos afectados; preparación y persistencia verificadas, revalidación NOT RUN. [Expediente](work-packages/EXEC-002/PT1.6.md). Sin modificación de integración, main, TRACK, activación del contacto ni cierre; despacho separado pendiente.

## PT1.6-CLOSE-001 · Aceptación definitiva e integración · 2026-12-19

Dirección acepta Conecta ES/EN, autoriza cierre, integración y TRACK. Candidato [e7c7c3337795b68ace61e879ecf942b4b6499bc7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7c7c3337795b68ace61e879ecf942b4b6499bc7) integrado por fast-forward y verificado, sin nuevas Actions. [Acta](work-packages/EXEC-002/PT1.6-CLOSE-001.md): 606 PASS consolidados, 0 fallos pendientes, 21 omisiones previstas; primer run FAILURE, revalidación de 18 casos SUCCESS. Conformidad visual previa. Contacto no operativo, Libro preview-only y publicación no autorizada. Siguiente PT2.5 guía bilingüe de contribución (admisión/autorización propia). Sin modificar main, reservas, dependencias ni producción. TRACK se consolida conforme a DEC-WEB-TRACK-007.

## PT2.5-CLOSE-001 · Aceptación, integración y cierre · 2026-12-19

Dirección acepta la guía ES/EN de contribución y Conecta con los tres realces aprobados. [Expediente](work-packages/EXEC-002/PT2.5-CONTRIBUTION-001.md). Revalidación [50430207229](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50430207229) SUCCESS; candidato e integración vigente coinciden en `d828da84458d50fe493e7ea980727aba5fe25280`. TRACK publicado y huellas remotas verificadas: [836b81beb47821e85ecf136780b3db9948485e87](https://github.com/jcarmonabastida-pixel/TGCV/commit/836b81beb47821e85ecf136780b3db9948485e87), 46 WP y 164 registros. Comprobación humana del visor pendiente de confirmación explícita. Contacto deshabilitado; PT2.6 pendiente de admisión y autorización. Sin promoción a main ni publicación web.

## DEC-WEB-PT2.6-01 · Política de apertura · 2026-12-19
Dirección aprueba [PT2.6-DEC-01](work-packages/EXEC-002/PT2.6-DEC-01.md): apertura responsable, diferenciada y orientada a construcción de valor; presunción favorable con derechos suficientes, sin restricción comercial transversal, ocho principios y regímenes por familia. Licencias concretas pendientes; reservas F3, libro preview-only, contacto inactivo. Sin autorización de publicación ni cambios main.

## DEC-WEB-PT2.6-02 · Licencias por familias · 2026-12-19
Dirección aprueba [PT2.6-DEC-02](work-packages/EXEC-002/PT2.6-DEC-02.md): CC BY 4.0 contenidos y metodología propios, Apache-2.0 software propio, CC BY 4.0 datos admisibles y CC0 opcional metadatos seleccionados; sujetos a derechos suficientes y restricciones de terceros. Regímenes específicos DEC-03 pendientes. No concesión efectiva ni publicación.

## DEC-WEB-PT2.6-03 · Regímenes específicos · 2026-12-19
Dirección aprueba [PT2.6-DEC-03](work-packages/EXEC-002/PT2.6-DEC-03.md): régimen editorial específico del libro, identidad separada con usos referenciales legítimos e imágenes IA según derechos efectivos. No autorización de publicación ni concesión efectiva de licencias.

## DEC-WEB-PT2.6-04 · Privacidad desde diseño · 2026-12-19
Dirección aprueba [PT2.6-DEC-04](work-packages/EXEC-002/PT2.6-DEC-04.md), alternativa B y ocho principios. Minimización, procesamiento local preferente, ausencia de seguimiento publicitario y evaluación previa de servicios. Sin autorización de publicación ni contacto; datos operativos pendientes.

## DEC-WEB-PT2.6-05 · Gobernanza de participación · 2026-12-19
Dirección aprueba [PT2.6-DEC-05](work-packages/EXEC-002/PT2.6-DEC-05.md), alternativa B: participación progresiva, condiciones proporcionadas, derechos de contribuyentes y activación separada. DEC-01 a 05 aprobadas. No autoriza publicación ni contacto.

## DEC-WEB-PT2.6-ARCH · 2026-12-19
Dirección aprueba arquitectura de cuatro documentos legales ES/EN, footer global, enlaces contextuales y orden COPY-PLAN-001. Sin autorización de publicación.

## DEC-WEB-PT2.6-COPY-01 · 2026-12-19
Aprobado [COPY-01](work-packages/EXEC-002/PT2.6-COPY-01.md): contenido ES/EN, resumen visual e integración posterior. No autorización de publicación.

## DEC-WEB-PT2.6-COPY-02 · 2026-12-19
Aprobado [COPY-02](work-packages/EXEC-002/PT2.6-COPY-02.md), contenido ES/EN, estructura y presentación sobria. Sin publicación.

## DEC-WEB-PT2.6-COPY-03 · 2026-12-19
Aprobado [COPY-03](work-packages/EXEC-002/PT2.6-COPY-03.md), contenido ES/EN, estructura, presentación y distinción actual/futuro. Sin publicación.

## DEC-WEB-PT2.6-PROD-F4 · 2026-12-19
Dirección establece como condición de salida a producción el Demostrador Integrado TGCV implementado y operativo. Redactar todo contenido público ES/EN desde esa versión objetivo, sin referencias al Demostrador como experiencia futura. Verificar afirmaciones contra implementación final; mantener estados reales e históricos en expedientes internos. Correctivo COPY-01/03/04, COPY-PLAN y DESIGN; reconciliar maestros y restantes contenidos públicos en COPY-05. No autoriza publicación ni contacto.

## DEC-WEB-PT2.6-COPY-04 · 2026-12-19
Aprobado COPY-04 ES/EN con tabla, matriz, presentación y correctivo de producción F4. Sin publicación. Próximo COPY-05.

## DEC-WEB-PT2.6-ROUTES-001 · 2026-12-19
Dirección aprueba [arquitectura de integración legal](work-packages/EXEC-002/PT2.6-ROUTES-001.md): ocho rutas ES/EN, footer compartido, anclas, grupo Legal Starlight, enlaces contextuales y diagrama. Sin autorización de publicación ni activación de contacto.

## Aceptación de Dirección · 2026-12-19
DEC-WEB-PT2.6-COPY-05: aceptación de Dirección del cierre documental del bloque 4 y autorización de paso a implementación. No autorización de publicación ni contacto.

## PT1.7-CLOSE-001 · Cierre de F1 con reservas · 2026-12-19

Dirección confirma H1–H5, acepta PT1.7 y autoriza cierre F1 con reservas y TRACK. [Acta de cierre](work-packages/EXEC-002/PT1.7-CLOSE-001.md). QA focalizada COR-001 180/180 PASS y COR-002 36/36 PASS, run inicial con 37 fallos recuperados en ámbito corregido; no sumar casos solapados. Candidato [f9dc540a752c38e58d23e603a5d50d0d6d78eb45](https://github.com/jcarmonabastida-pixel/TGCV/commit/f9dc540a752c38e58d23e603a5d50d0d6d78eb45) integrado por fast-forward verificado en web/integration-current-001. F1: 7/7 aceptados; reservas de accesibilidad y producción F5, Libro preview-only, legal dev-only y R02–R09, contacto inactivo, F3/F4 vigentes. Sin main, publicación, activación de funciones pendientes o autorización de nuevos trabajos. TRACK por procedimiento canónico.

## SP2-IE-CLOSE-001 · Cierre de IE.1 e IE.3 (2026-12-19)

Dirección acepta y autoriza el [cierre de SP2-IE.1 y SP2-IE.3 con reservas](work-packages/SP2/SP2-IE-CLOSE-001.md) y sincronización TRACK. Contrato/admisión de Parte I inicial y derivado ES/EN en previsualización aislada; REC-002 acredita 278 entradas y tres manifiestos idénticos, con custodia histórica. IE.2, IE.4 e IE.5 siguen abiertos. Sin promoción, publicación, modificación editorial o main. Siguiente REC-003 según reservas; recepción TRACK se documentará tras verificación.

## SP2-IE-CLOSE-002 · Cierre de IE.2 e IE.5 (2026-12-19)

Dirección acepta y autoriza el [cierre con reservas de SP2-IE.2 y SP2-IE.5](work-packages/SP2/SP2-IE-CLOSE-002.md), la integración selectiva y sincronización TRACK. Run 50497534109 PASS: 31 book-sync, 2 smoke ES/EN, build autónomo 24 rutas, 376 derivados preservados, 381 gestionados, idempotencia. Rama web/integration-current-001 actualizada por fast-forward verificado al SHA exacto [9411cc0fc454e60a597cbf3abd3ce16976698d6c](https://github.com/jcarmonabastida-pixel/TGCV/commit/9411cc0fc454e60a597cbf3abd3ce16976698d6c), siete archivos. Procedimiento BE-12 vigente en preview. Restauración mediante fixtures, sin ahorro de rendimiento demostrado, fallback conservador y futura admisión expresa. No promoción, publicación, modificación editorial ni main. IE.4 sigue pendiente; siguiente REC-004. TRACK por procedimiento canónico, recepción tras comprobación.

## SP2-IE-CLOSE-003 · Cierre global SP2-IE (2026-12-19)

Dirección autoriza la aceptación y cierre de IE.4 con reservas,
la custodia definitiva, integración y sincronización TRACK.
[Acta de cierre](work-packages/SP2/SP2-IE-CLOSE-003.md).
Runs 50507854900 y 50508024556 PASS; 36 contratos,
376 derivados, 20 páginas HTML sin discrepancias,
6 pruebas Chromium y reutilización delimitada de la
aceptación visual CH1 de PT2.4.

Integración fast-forward no forzada, verificada en
web/integration-current-001, SHA exacto
[6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee](https://github.com/jcarmonabastida-pixel/TGCV/commit/6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee).

SP2-IE: cinco WP aceptados y cerrados con reservas.
Matriz BE-12: 14 acreditados_preview, cero parciales,
uno reservado_F5. Parte I ES/EN PREVIEW_ONLY.
Sin promoción, publicación, modificación editorial,
main ni nuevo gasto. TRACK pendiente de sincronización
canónica y recepción. Siguiente: Demostrador Integrado TGCV.


## DEC-WEB-PT4-BUDGET-001 · 2026-12-19
Dirección autoriza exclusivamente para el Demostrador Integrado TGCV (PT4.7/PT4.9/PT4.10) un paquete de 500 créditos por 20 EUR; sin recarga automática ni compras posteriores sin autorización. Estimación 465, objetivo 600 y techo provisional 800 créditos, no autorizaciones de gasto. Mandato v0.6 reconciliado; base web/integration-current-001 @ 6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee. I0–I8 y reservas intactos; disponibilidad efectiva y lanzamiento pendientes. Sin cambio TRACK, main ni publicación.

## DEC-WEB-GOV-004 · Validación asíncrona y separación de consumo · 2026-12-22 · Aprobada por Dirección

**Aplicación permanente a los encargos abiertos y futuros.** Dirección acuerda separar estrictamente ingeniería, ejecución hospedada de QA, seguimiento y aceptación. La experiencia de PT4/R6 y R2-FID-007 evidenció desviaciones reiteradas de previsión durante validación (instalaciones, reintentos, localizadores, recuperación de artefactos y seguimiento). No se dispone de atribución medida por actividad; no se imputan los descensos del contador compartido exclusivamente a Codex ni se afirma ahorro cuantificado.

- QA01 — Codex prepara candidato identificable, realiza comprobaciones locales proporcionadas, prepara/lanza exclusivamente las suites hospedadas autorizadas y devuelve SHA exacto, rama, workflow, modo y perfiles, IDs/enlaces de runs e intento, oráculos, alcance, evidencia y próxima actuación. El encargo activo termina o queda suspendido tras el despacho y retorno; no permanece monitorizando, esperando, sondeando logs, consultando repetidamente el estado ni regenerando artefactos por rutina.
- QA02 — GitHub Actions ejecuta las suites con independencia de la sesión de Codex. Dirección, con apoyo auxiliar de ChatGPT cuando sea necesario, consulta estado y resultados, recupera artefactos, contrasta SHA/cobertura y comunica fallos concretos. Los runs ya despachados no se cancelan por el mero cierre de la sesión.
- QA03 — Ante FAIL/BLOCKED/NOT RUN, Dirección delimita el alcance y distingue causa de infraestructura, defecto del producto y prueba desfasada. Codex se reactiva únicamente para diagnóstico o corrección técnica que requiera ingeniería, entrega checkpoint y pruebas focalizadas justificadas; no se reabre el encargo integral ni se repiten suites satisfactorias sin motivo. Dirección puede relanzar los jobs afectados dentro de la autorización vigente; los nuevos permisos/gastos requieren decisión expresa.
- QA04 — Preservar todos los oráculos, cobertura, accesibilidad, integridad, seguridad, ciencia, permisos y condiciones de aceptación. No actualizar criterios para forzar PASS; adaptar localizadores o procedimientos equivalentes conservando el oráculo funcional y documentar alcance. La acumulativa final se realiza cuando proceda según el mandato. Evidencias y resultados se vinculan al SHA exacto; distinguir cambios de código y documentación, resultados históricos y revalidación diferencial. No declarar PASS en pruebas no ejecutadas.
- QA05 — Estimar implementación y validación por separado, diferenciando tiempo activo de agente, espera hospedada, seguimiento humano y contingencias. En admisión reservar capacidad de cierre y QA; no inventar tasas ni equivalencias créditos/cuota. Si el techo autorizado o la reserva corre riesgo, detener consumo activo y entregar checkpoint recuperable; no iniciar nuevos runs sin capacidad/permiso cuando sea necesario. Mantener R01–R10, C0–C3 y N1–N5 de DEC-WEB-GOV-003, salvo esta concreción operativa; no autoriza compras ni consumo adicional.
- QA06 — Consolidar un único expediente técnico proporcional con evidencias válidas existentes, fallos y reservas. Dirección acepta; Codex solo interviene para consolidación técnica necesaria, sin volver a monitorizar. ChatGPT puede apoyar documentación y seguimiento directo. El cambio no altera WBS, estados TRACK, aceptación de WP, integración, main ni publicación; no ordena nuevos despachos.

**Regla de cierre del despacho QA:** «Candidato persistido + SHA + runs autorizados despachados + retorno verificable = terminar intervención activa de Codex y transferir seguimiento a Dirección». Solo una necesidad técnica concreta y autorizada justifica reactivarlo.


## RECON-WEB-MAESTROS-001 · 2026-12-22

Dirección autoriza reconciliar documentos maestros transversales con todo el conjunto de cambios del demostrador, guía y Lecturas. Se consolidan las adendas de TGCV_WEB_EXPERIMENTA_EXPERIENCE_v0.6.md, TGCV_WEB_EXPERIMENTA_COPY_v0.6.md, TGCV_WEB_LEARN_EXPERIENCE_v0.1.md, TGCV_WEB_LEARN_COPY_v1.0.md, TGCV_WEB_STARLIGHT_EXPERIENCE_v0.1.md, TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md, TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md, TGCV_WEB_MASTER_BRIEF_v0.1.md. R6 y guía, CTA y tipografía aceptados, integrados en cc7a619746626fa142627fc7774f57032315dd12; Lecturas candidato 34d86d81d5975785d823502b1581a3adee21785e, QA focalizada PASS, pendiente de conformidad editorial/visual e integración. Se distingue Starlight documental de colección editorial independiente Astro; vigencia de rutas, copy, experiencia, referencias y límites. No se altera TRACK (44/46 WP cerrados; PT2.8 y PT5.1 pendientes), main ni publicación, ni se abre ciclo de pruebas. Reserva de notación matemática no bloqueante. Acceso legal contextual específico desde guía: conservar requisito de prepublicación hasta acreditarlo.


## DEC-WEB-LECTURAS-CLOSE-001 · 2026-12-22

Dirección considera conformes las lecturas, el estilo, la navegación y los metadatos, y condiciona la conformidad definitiva de la página a que la introducción de la portada aproveche el ancho útil de página. Se ejecuta exclusivamente ese cambio en [38f31802](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35): se elimina `max-width: 48rem` de `.index-heading` sin cambiar el límite de ancho de los artículos, el texto, las rutas, tarjetas, metadatos ni el resto de la web. Cotejo de diff: un archivo, una línea eliminada y sustituida por una, 0 commits divergentes. Condición documental satisfecha; Dirección autoriza integración definitiva. PASS de las cuatro pruebas de Lecturas ES/EN escritorio/móvil [run 51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) corresponde al SHA 5901363ae43ab8fa5c08b7f8f540394496aa4126; no se atribuye ese PASS al ajuste CSS posterior ni se repiten pruebas automatizadas por el cambio tipográfico. Sin publicación ni main.

DEC-WEB-LECTURAS-CLOSE-001: conformidad condicionada al único ajuste de ancho de introducción, realizado y verificado por diff. Integración autorizada. Mantener publicación fuera de alcance.


## DEC-WEB-STARLIGHT-COR-001 · 2026-12-22

Dirección autoriza la segmentación contextual de experiencias documentales antes del cierre de PT2.8. Fundamentos e Investigación comparten Biblioteca; Valor Transformacional tiene navegación propia de Libro; Guías forman un contexto funcional; Legal es área institucional con navegación exclusiva y acceso por footer/contexto; Lecturas conserva su sección Astro independiente. Una aplicación Astro/Starlight y Pagefind compartido, conservación de rutas, idiomas, contenidos, fuente editorial y PREVIEW_ONLY. Sin levantar gate legal, habilitar contacto ni autorizar publicación. Paginación interna por contexto. En este corte se conserva el renderer Starlight para Legal sin migrar rutas/layout. Correctivo acotado pendiente de verificación y conformidad técnica. Diseño, diagrama y criterios: [PT2.8-STARLIGHT-COR-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-STARLIGHT-COR-001.md).


## DEC-WEB-STARLIGHT-COR-001-CLOSE · PT2.8-CLOSE-001 · 2026-12-22

Dirección confirma la navegación y el espacio legal en desarrollo y responde «Autorizado» a la aceptación del correctivo, integración definitiva, aceptación/cierre PT2.8 y F2 y sincronización TRACK. Candidata [862830e9](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94) integrada en web/integration-current-001 por fast-forward verificado (1 commit, 5 archivos, 0 divergencias, 0/0 posterior). Seis contratos PASS, compilación local 108 páginas con Pagefind y MOI PASS; recepción humana favorable. Biblioteca, Libro, Guías y área Legal tienen navegación exclusiva según contexto (Fundamentos/Investigación juntos); Lecturas intacta. Se preservan rutas, búsqueda global, PREVIEW_ONLY y aislamiento legal. No se vuelve a ejecutar QA. F2/SP2 aceptado y cerrado con reservas; PT5.1 queda pendiente. Sin publicación ni main. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-CLOSE-001.md).


## PT5.1-PLAN-001 · 2026-12-22

Dirección solicita la recepción final mediante candidata privada integral con Libro PREVIEW_ONLY, Pagefind y los ocho borradores legales, sin habilitar contacto ni alterar los gates del árbol consolidado. Se prepara procedimiento de derivación local aislada, manifiesto, revisión de enlaces/paridad y triage de reservas; sin publicar ni promover a main. [Plan y procedimiento](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-PLAN-001.md). PT5.1 en preparación; pendiente recepción y aceptación expresa, TRACK 45/46 cerrado hasta nuevo hecho aceptado.


## DEC-WEB-CTA-EXPLORA-PT5.1-001 · 2026-12-22

Dirección autoriza rectificar únicamente el destino del CTA bajo el diagrama A/B en Explora: «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» apunta ahora a `/experimenta/#demonstrator` / `/en/experiment/#demonstrator`, directamente al Demostrador Integrado TGCV ya aceptado. Sustituye la decisión anterior que enlazaba al Playground de Home; este último permanece intacto y diferenciado como experiencia introductoria. No cambian copy, estilo, ubicación, CTA de cierre ni rutas. [Candidato a92c9a1c](https://github.com/jcarmonabastida-pixel/TGCV/commit/a92c9a1cfe1c5bc5157e4cf37059fb9529c19379) integrado por fast-forward verificado desde 862830e9, dos archivos (componente ES/EN compartido y prueba E2E actualizada), sin nueva ejecución de QA. Verificación focalizada en la compilación privada PT5.1, pendiente de recepción. No se toca main, publicación ni gates.


## PT5.1-R6-COR-001 · 2026-12-23

Dirección solicita refinamiento final de R6 durante recepción PT5.1. Nombre público «Acceso a citas clínicas» / «Access to clinical appointments», procedencia legible sin perder IDs y fuentes, etapas de cálculo alineadas al comienzo sin particiones arbitrarias, tablas de registros de paneles apiladas por fila con campo/valor, matrices centrales intactas. Las actividades Diamond enfocan su explicación; las fases VALUE abren orientación y actividad/instrumento existente donde corresponde, ALIGN/SENSE sin actividad propia, sin inventar itinerario; flujo clínico completo intacto. Guía textual ES/EN reconciliada, capturas R6 históricas conservadas. [Candidato c2e61ae6](https://github.com/jcarmonabastida-pixel/TGCV/commit/c2e61ae6d88041e5a9979756ad5d572b76839ddb), rama `web/pt5-1-demonstrator-corrective-001`, pendiente de comprobación focalizada y aceptación/integración. [Expediente](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-R6-COR-001.md). Sin cambios motor ni datos ni publicación.


**Recepción parcial (2026-12-23):** Dirección confirma los demás correctivos y detecta guionado residual «ob-servación» en etapas de cálculo. El candidato e6eba33070f078b723ba6026bbf300da4fdfa1dc sustituye `hyphens: auto` por `hyphens: none` exclusivamente en los botones de etapas de cálculo (una línea CSS; resto de árboles idéntico). Se mantienen alineación inicial, salto entre palabras y tamaño auxiliar. Pendiente comprobar visualmente esta última corrección y formalizar recepción; sin repetir ciclos acumulativos.


**Convención de lectura y trazabilidad (2026-12-23, aprobada por Dirección):** denominaciones ES/EN en la superficie de lectura para identificadores internos del caso clínico, sin transformación de datos persistidos, valores de formularios, referencias, exportaciones ni algoritmos. EV-DELAY, EV-PRIORITY, EV-RETURN y EV-LOAD son evidencias sobre demoras, prioridad, devoluciones y carga de trabajo; SIM-CLINIC-001-DATA-v0.1 es «Datos de simulación clínica · v0.1» y SIM-CLINIC-001-EXEC-v0.1 es «Secuencia contrafactual ilustrativa · v0.1», conforme a la reclasificación de VALUE_FICTIONAL_CASE_CLINIC_001_v1.1 (no ejecución realizada). Originales consultables en A5 «Fuente, contexto y método», «Referencias técnicas», edición y exportación. A5 transversal, tablas de alternativas, diálogo de evaluación, indicador y lectura documental usan etiquetas; permanecen A–D, A1–A8, O0–O4, identificadores de modelización y notación matemática. Los códigos ajenos al diccionario no se renombran. Guía ES/EN y aserciones focalizadas actualizadas; candidato 491fdb7a03af99a2ca43f6c503da2b4d2772d7bf, seis archivos, un commit sobre e6eba33070f078b723ba6026bbf300da4fdfa1dc. Comprobación sintáctica y siete aserciones aisladas del diccionario PASS; compilación, E2E y recepción visual pendientes, incluida la corrección del guionado. No se repite matriz R6 ni se promueve a integración/main hasta recepción.


**PT5.1 · Refinamiento final del Playground Home (2026-12-23):** Dirección solicita reducir densidad de la primera entrada y sección 02 y completar los escenarios de método. Mantener «De las posibilidades al valor» con entrada breve ES/EN («Abre nuevas posibilidades y comprueba por qué no todas contribuyen a construir valor»), identificación de experimento sintético y una sola explicación del permiso. Eliminar rótulo redundante y texto genérico de 02; instrucciones concisas en 01. Tras elegir perfil, mostrar signo, estimación e intervalo principal redondeados a tres decimales, interpretación breve y separación visual clara; preservar advertencia de intervalo que incluye cero y distinción continuidad/valor global. En «Método, fuentes y límites», mostrar los nueve perfiles documentados incluido «Sin error» (P1-F), contraste seleccionado y valores originales a seis decimales; conservar método estadístico, límites, parámetros del perfil seleccionado y fuente. No confundir contraste con escenario, ni presentar estadísticas sin perfil acreditado, con fuente inválida o en exploración libre. Catálogo, digest, motor, datos, modos, restauración y estados permanecen intactos. Candidato 2c804be8f07c9009b94cefa738b2078b9ec38c16 (seis archivos, un commit sobre 491fdb7a03af99a2ca43f6c503da2b4d2772d7bf); prueba aislada con catálogo y modelo reales, renderizado textual ES/EN y supresión en exploración libre PASS. E2E focalizado ajustado, no ejecutado; compilación privada y recepción visual pendientes, incluida la última revisión del demostrador. Sin promoción a integración/main ni lanzamiento de matriz acumulativa.


**Ajuste tipográfico de recepción (2026-12-23):** los párrafos directos de «Método, fuentes y límites» aprovechan el ancho interior del desplegable. Se elimina el límite de 80 caracteres de ancho solo en `[data-pg-method] > p` (max-width: none); el resto de desplegables conserva su medida, con adaptación móvil intacta. Candidato a66bba958ac354f17e61e32a521d91b535b9dd39: tres líneas de CSS sobre 2c804be8f07c9009b94cefa738b2078b9ec38c16, sin cambios de texto, datos, motor o interacción. Pendiente comprobar visualmente en la compilación privada; sin nueva matriz de pruebas ni promoción a integración/main.


**PT5.1 · MOI-PT5.1-REF-001 (2026-12-23):** Dirección aprueba la revisión contextual de las 16 oportunidades y la matriz ámbito × necesidad. Nuevo catálogo v0.2.2 (88 correspondencias: 64 directas, 24 complementarias, 16 caracterizadas y 72 sin caracterizar), revisión editorial v1.1. Se conservan las 83 correspondencias anteriores y sus clases, se precisan 12 justificaciones ES/EN y se añaden cinco relaciones directas: OP-12/A1/N2, OP-12/A2/N2, OP-16/A4/N6, OP-14/A5/N6 y OP-05/A5/N5. OP-14/A4/N6 permanece complementaria: la capacidad tecnológica habilita posibilidades, no garantiza valor. En Home y Starlight, cuando ambos filtros están completos, la tarjeta muestra la justificación del contexto exacto y tipo de relación; la contribución general se conserva en detalle, sin duplicar la justificación. No se modifican filtros, constelación, rutas, activos, caracterizaciones, reglas de no herencia, ni se presuponen resultados o aplicaciones acreditadas. Fuente canónica `06_WEB/MOI/MOI-CATALOG-DATA-v0.2.2.json`, aprobación `06_WEB/MOI/MOI-EDITORIAL-APPROVED-v1.1.json` y acta `06_WEB/MOI/MOI-PT5.1-REF-001.md` prevalecen para este corte sin reescribir hitos históricos. Candidato a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b; proyección determinista PASS, contratos MOI 123/123 PASS y 120 renderizados aislados (30 combinaciones × ES/EN × compacto/completo) PASS. E2E focalizado preparado, no ejecutado; compilación privada y recepción humana pendientes. No se reabre el cierre anterior ni se modifica TRACK, integración, main o producción.


**Ajuste editorial de recepción (2026-12-23):** Dirección confirma «Todos los cambios se han hecho» y solicita únicamente ajustar la introducción de Playground. Sobre 01 — Explora las posibilidades, con separación vertical: título «Playground TGCV - Continuidad de admisión de un despliegue de servicio» / «TGCV Playground - Admission continuity in a service deployment», en terracota (token CV), negrita 700; descripción inferior a 0.95 rem: «Un servicio sin permiso no puede solicitar el despliegue. Con permiso puede solicitarlo. Que se ejecute y mejore la continuidad depende de lo que ocurra después. Más opciones no garantizan mayor Valor.» / «A service without permission cannot request deployment. With permission it can. Whether deployment takes place and improves continuity depends on what happens next. More options do not guarantee greater Value.» Se mantiene el epígrafe superior «De las posibilidades al valor» y la naturaleza sintética explicitada en Método, fuentes y límites. Candidato 1bf46997999980ee52a596d60a6f84c27e7b4e82 (tres archivos: componente, CSS y aserción focalizada actualizada; datos, motor, MOI, demostrador y demás páginas intactos). Confirmación humana de los correctivos previos registrada; pendiente comprobación visual del ajuste editorial y recepción formal. No nuevos runs, integración, main o producción.

**PT5.1 · Reconciliación visual de la guía del Demostrador (2026-12-23):** durante la revisión final Dirección identifica el identificador interno de fuente visible en la captura clínica. Revisión de las 14 imágenes ES/EN: se mantienen las doce no afectadas por los refinamientos visibles en sus encuadres; se sustituyen únicamente `es-clinic-indicators.png` y `en-clinic-indicators.png` por recapturas auténticas del candidato `1bf46997999980ee52a596d60a6f84c27e7b4e82` (árbol web `4c140a382b0c8e1c3f49e56a66598feed7f11725`, Firefox 159.0, 1440×900). Se muestran «Datos de simulación clínica · v0.1» / «Clinical simulation data · v0.1» y el desplegable de referencias técnicas cerrado; se mantienen cifras, límites y CTA A5. Cotejo visual y SHA-256 PASS. Se actualizan nota de procedencia ES/EN y ubicación de la explicación de fuentes, sin alterar los recorridos. Nuevo candidato [6c49d688383d](https://github.com/jcarmonabastida-pixel/TGCV/commit/6c49d688383d261a28326a7bf6c71f5ff8550ad6); [manifiesto actualizado con identificación de origen por imagen](https://github.com/jcarmonabastida-pixel/TGCV/blob/6c49d688383d261a28326a7bf6c71f5ff8550ad6/qa/pt4-guide-001/captures-manifest.json). El manifiesto de aceptación R6 permanece recuperable en su commit histórico. No se repiten pruebas acumulativas, no se reabren PT4.11/PT2.7 ni se promueve a integración, main o producción. Pendiente comprobar la guía en la compilación privada del nuevo candidato y recepción formal PT5.1.

**PT5.1 · Armonización visual transversal del Demostrador (2026-12-23):** Dirección considera conveniente la propuesta de jerarquía tipográfica y escala de grises. El alcance es estrictamente de presentación, restringido a las hojas `web/src/lib/demonstrator/demonstrator.css` y `r6-conformidad.css`. Se conserva IBM Plex Sans y la paleta semántica TGCV (TG/CV, texto principal y secundario del sitio, superficies R6 y variantes oscuras); niveles compartidos en rem: título 26 px, sección 20 px, tarjeta 16 px, cuerpo 15 px, control 14 px, auxiliar 13 px, compacto 12 px solo en contextos estrechos, métrica 30 px (equivalencias para raíz de 16 px); títulos móviles 24 px, interlineado cuerpo 1.5 y encabezado 1.3, pesos 400/500/600. Los tamaños SVG y símbolos gráficos se conservan; las etapas mantienen alineación inicial y ausencia de silabeo. No se alteran geometría de paneles, estados, foco, semántica, datos, motor, navegación, permisos o persistencia. Se respetan variantes claras/oscuras; el valor 26 px es máximo en títulos, no uniforme para tarjetas. Candidato [8b58ab838edd](https://github.com/jcarmonabastida-pixel/TGCV/commit/8b58ab838edd183a66be3dd57791cba3034ce217), sobre 6c49d688383d261a28326a7bf6c71f5ff8550ad6; comprobación estructural de llaves y referencias de tokens PASS, diff restringido a dos CSS. Pendiente compilación privada y revisión humana focalizada ES/EN escritorio, tableta y móvil (incluido contraste y reflujo, diálogos, etapas, tablas de inspector y modo oscuro). Tras conformidad visual, recapturar las 14 imágenes de la guía porque la escala transversal puede afectar también a los recortes centrales; conservar la evidencia histórica. No repetir pruebas acumulativas, no dar por probado contraste/render ni cerrar PT5.1, no modificar TRACK, integración, main o producción.

**PT5.1 · Segunda revisión de escala visual (2026-12-23):** Dirección detecta tamaños dispares aún visibles en textos de lectura (p. ej. aviso «Caso ficticio. Formalización computacional pendiente de revisión.» en el inspector y texto de «Oportunidad de valor» en A2). En la hoja anterior el aviso era un párrafo fuera de las tarjetas y heredaba cuerpo 15 px, frente a 14 px en tarjetas y controles. Se elimina esa diferencia: cuerpo y control comparten exactamente un token de 0.875 rem (14 px con raíz de 16 px), incluidos texto documental, campos, botones, descripciones, avisos y desplegables ordinarios; los párrafos de especialización/expediente usan la misma medida y gris secundario que las tarjetas. Metadatos genuinos conservan 13 px; excepciones de densidad móvil/tableta, SVG, títulos y métricas se mantienen. El enlace a la guía también usa el token común. Candidato [690822b1edf3](https://github.com/jcarmonabastida-pixel/TGCV/commit/690822b1edf3ef3c99fd1ad805162bfc2e528401), sobre 8b58ab838edd183a66be3dd57791cba3034ce217, limitado a CSS de dos hojas y declaración de estilo del enlace en IntegratedDemonstrator.astro; llaves y referencias de tokens comprobadas, sin cambios de lógica. Pendiente rendición privada y conformidad humana con escala y reflujo; no atribuir PASS visual anterior a esta revisión. Recaptura de guía solo tras conformidad final. No modificar TRACK, integración, main ni producción.

**PT5.1 · Escala de lectura única (2026-12-23):** Dirección aporta capturas de A8 y Evaluar e identifica persistencia de diferencias visuales de escala entre cabeceras internas de tarjeta, procedencia, títulos auxiliares y texto. Se refina el criterio anterior: sección interna, tarjeta, texto, campo, control y metadatos comparten el mismo token de 0.875 rem (14 CSS px para raíz de 16 px). Jerarquía por peso 600 en cabeceras, 500 en desplegables y color semántico para metadatos, sin incrementar tamaño de título de inspector. Se conserva el título principal de instrumento/documento 26 px (24 móvil), las métricas y símbolos gráficos; controles realmente compactos móviles y tramos de etapas en tableta conservan 12 px. Se mantienen los roles/etiquetas, textos, geometría, casos, lógica y persistencia. Candidato [3321be6a7b0b](https://github.com/jcarmonabastida-pixel/TGCV/commit/3321be6a7b0bd86f583a92aab707f4df4282d9bb) sobre 690822b1edf3ef3c99fd1ad805162bfc2e528401, dos CSS exclusivamente. Cotejo estructural de llaves y diff acotado PASS; pendiente revisión real del render, particularmente A8, Evaluar y panel lateral. No atribuir PASS visual, no repetir matriz acumulativa; recaptura de guía solo tras conformidad. Sin promoción a integración/main, TRACK ni cierre formal.

**Conformidad visual de Dirección (2026-12-23):** «El resultado es satisfactorio», tras cargar el candidato `3321be6a7b0bd86f583a92aab707f4df4282d9bb` en la compilación privada del puerto 4396 y revisar la escala de lectura única. Se da por conforme el refinamiento tipográfico, sin presentarlo como ejecución de la matriz acumulativa ni como recepción o integración formal de PT5.1. Solo queda reconciliar las 14 capturas bilingües de la guía con este corte: guion PT5.1-GUIA-CAPTURE-001.mjs (ubicación canónica `06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-GUIA-CAPTURE-001.mjs`), derivado del guion R6 original, mismos estados y encuadres, navegador local, 1440×900, SHA exacto y manifiesto individual SHA-256; reutilizar dist privado, no recompilar ni lanzar pruebas. Conservar evidencia histórica; tras la recaptura y cotejo, actualizar assets, manifiesto y nota de procedencia ES/EN. No cerrar PT5.1, no modificar TRACK, integración, main o producción hasta recepción y autorización expresa.

**PT5.1 · Recaptura definitiva de la guía bilingüe (2026-12-23):** Tras la conformidad visual de Dirección («El resultado es satisfactorio»), recepción del ZIP `TGCV-GUIA-FINAL.zip` generado localmente desde el candidato `3321be6a7b0bd86f583a92aab707f4df4282d9bb` (árbol web declarado por el guion `25efeec4b1719a8b2d60ceadf2e4c02298e1d507`, Firefox 159.0, viewport 1440×900). Las siete parejas reproducen entrada, Diamond, Explorar, Realizar, matriz clínica, indicadores clínicos y caso propio. Cotejo visual PASS; SHA-256 14/14 PASS y recuperación remota por identidad de blob 14/14 PASS. Se sustituyen las catorce imágenes, se actualizan las notas de procedencia ES/EN y el manifiesto [capturas](https://github.com/jcarmonabastida-pixel/TGCV/blob/b6271824efa56fc9713a01a1a984d9f1d902521f/qa/pt4-guide-001/captures-manifest.json) con referencia a evidencia histórica. Candidato [b6271824efa5](https://github.com/jcarmonabastida-pixel/TGCV/commit/b6271824efa56fc9713a01a1a984d9f1d902521f); diff acotado a 17 archivos: 14 PNG, dos guías y manifiesto. Sin cambios en el Demostrador aceptado, sin nueva matriz de pruebas, no se reabren PT4.11/PT2.7. Pendiente cotejo de guía publicada en compilación privada del nuevo candidato y recepción formal de Dirección; no promoción a integración/main, TRACK ni cierre PT5.1.


### PT5.1 · Guía de uso: capturas adaptadas al tema (2026-12-23)

Se incorpora el requisito de Dirección de mostrar capturas reales del Demostrador en el mismo tema de lectura de la guía, tanto ES como EN. Se mantienen las siete capturas claras de cada idioma y se añaden sus catorce equivalentes oscuras, obtenidas en Firefox 159.0 a 1440 × 900 sobre el candidato `b6271824efa56fc9713a01a1a984d9f1d902521f`. Las 14 sumas SHA-256 y dimensiones de las parejas fueron cotejadas; revisión visual de las 14 favorable. No se utilizan filtros ni imágenes recreadas. La selección se realiza mediante `data-theme` de Starlight y CSS acotado a las rutas de imágenes de la guía, sin modificar sus Markdown, atributos alt, capturas claras ni lógica del Demostrador. [Manifiesto oscuro](https://github.com/jcarmonabastida-pixel/TGCV/blob/766f526c17975f13880a4469a75f6b53644145c8/qa/pt4-guide-001/captures-manifest-dark.json); [candidato](https://github.com/jcarmonabastida-pixel/TGCV/commit/766f526c17975f13880a4469a75f6b53644145c8). Diff limitado a 14 PNG, CSS y manifiesto. Pendiente comprobar la alternancia real claro/oscuro en las dos guías en compilación privada y recibir aceptación expresa de Dirección. No se relanzan matrices acumulativas, no se reabren PT4.11/PT2.7, no se modifica TRACK ni se promueve a integración/main; PT5.1 permanece pendiente de recepción.


**PT5.1 · Conformidad visual final de la guía (2026-12-23):** Dirección responde «Conforme» tras la comprobación solicitada de la alternancia claro/oscuro de la guía en la compilación privada del candidato `766f526c17975f13880a4469a75f6b53644145c8` (puerto 4398). Se registra la conformidad humana del último correctivo, sin atribuir nuevas ejecuciones automatizadas. La comparación de integración muestra 13 commits de avance, 0 de divergencia y 54 archivos afectados frente a `a92c9a1cfe1c5bc5157e4cf37059fb9529c19379`. Pendiente reunir el manifiesto y auditoría de la compilación privada exacta y formalizar recepción integrada con reservas y autorización expresa de promoción a la rama de integración y cierre TRACK. No se autoriza publicación, main ni activación de contacto o corpus legal público.


**PT5.1 · Manifiesto y propuesta de recepción (2026-12-23):** Dirección aporta manifiesto privado y auditoría del candidato `766f526c17975f13880a4469a75f6b53644145c8`: 116 HTML, 1.328 archivos, 56/56 rutas requeridas, 12.309 referencias locales y una incidencia (404.html → /en/404/ ausente), 180 referencias externas no consultadas, ocho borradores legales, publicación/contacto false. Diagnóstico: el encabezado Starlight genera pares de rutas por slug sin excepción para 404. Se propone reserva PT5.1-R404-001 y corrección focalizada antes de publicación, sin alterar la candidata recibida. Evidencia por transcripción; no se afirma comprobación independiente de SHA256SUMS del dist. Dictamen propuesto favorable con reservas, pendiente de aceptación expresa e integración/cierre TRACK; no main ni publicación. [Acta propuesta](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-REC-001.md).


**PT5.1-CLOSE-001 (2026-12-23):** Dirección responde «Sí» y autoriza aceptación de PT5.1 y cierre F5 con reservas, integración definitiva y sincronización TRACK, sin nuevos ciclos QA ni promoción a main. Candidato [766f526c17975f13880a4469a75f6b53644145c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/766f526c17975f13880a4469a75f6b53644145c8) integrado por fast-forward no forzado en `web/integration-current-001` (13 commits, 54 archivos, 0 divergencias, identidad remota 0/0 posterior). Main intacta en d717c36831c7a203ec7cdc15c79bc23351f36e63, verificado 0/0. Manifiesto y reservas de [recepción](https://github.com/jcarmonabastida-pixel/TGCV/blob/d9d80619bbf8be52447dd900856805fc980dba04/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-REC-001.md) aceptados; PT5.1-R404-001 y restantes reservas pasan a preparación de publicación. Publicación/contacto/Libro no autorizados. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-CLOSE-001.md). TRACK se sincronizará por procedimiento canónico para reflejar 46/46 WP aceptados y cerrados, no disponibilidad pública.


**PT5.1-R404-001 · Mantenimiento postcierre (2026-12-23):** Dirección solicita resolver la reserva de enlace 404. Excepción exclusiva de slug raíz 404 en el header Starlight: el selector dirige a Home ES/EN mediante `homeRoutes`; las páginas ordinarias conservan sus equivalencias. [Candidato 1781182c20b6317c3292edf1785756fc92e873e5](https://github.com/jcarmonabastida-pixel/TGCV/commit/1781182c20b6317c3292edf1785756fc92e873e5), un archivo; evaluación aislada 6/6 variantes 404 y 10/10 rutas ordinarias PASS. Pendiente comprobar HTML compilado y promoción a integración; no alterar el corte histórico, main, TRACK, gates legales/editoriales ni producción. [Expediente](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-R404-001.md).


**Resolución PT5.1-R404-001 (2026-12-23):** Dirección confirma expresamente el PASS del guion focalizado sobre HTML compilado del candidato `1781182c20b6317c3292edf1785756fc92e873e5`: ausencia del enlace inválido /en/404/, selector English desde 404 hacia /en/ existente y navegación ordinaria de la guía ES/EN conservada. Evidencia por confirmación humana del resultado informado, no ejecución independiente del build por este asistente. Integración fast-forward no forzada en `web/integration-current-001` desde `766f526c17975f13880a4469a75f6b53644145c8`: un commit, un archivo, 0 divergencias; identidad remota verificada 0/0. `main` permanece en `d717c36831c7a203ec7cdc15c79bc23351f36e63` (0/0). **Reserva 404 resuelta y mantenimiento cerrado.** Se conserva el corte histórico de PT5.1 y TRACK (46/46 WP cerrados; la reserva allí citada corresponde al momento de aceptación, queda resuelta por este expediente). No se reabre F5, no se repite matriz acumulativa, no se alteran otras reservas, Libro, contacto, legal ni autorización de publicación.


**Conformidad de la web integrada postcorrectivo (2026-12-23):** Dirección declara «comprobada que la web integrada está completa» tras cargar la revisión privada desde `web/integration-current-001`, candidato `1781182c20b6317c3292edf1785756fc92e873e5` (identidad de rama comprobada 0/0). Se registra conformidad humana del conjunto, posterior al cierre R404-001; no se atribuye una nueva auditoría automatizada ni se autoriza publicación. Dirección indica que todavía no dispone de datos jurídicos ni de contacto; se mantiene su activación bloqueada. Siguiente actuación propuesta: diagnóstico de prepublicación no dependiente de dichos datos (auditorías y avisos previos, SEO, rendimiento, seguridad y accesibilidad; opciones de infraestructura, artefacto publicable, promoción y reversión; preparación documental), sujeto a alcance y autorización de Dirección. No se altera TRACK, el desarrollo cerrado, main, corpus legal, contacto o admisión editorial del Libro.
