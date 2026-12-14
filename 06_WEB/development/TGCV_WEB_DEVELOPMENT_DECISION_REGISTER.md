# TGCV — Registro de decisiones de desarrollo

## DEC-WEB-PT1.3-COR-001 · Reconciliación integral

Dirección acepta PT1.3-DOC-001 en d122286f y autoriza reconciliar 8d5bacc7 con Copy y Experience v1.0, sin reabrir AJ-01 a AJ-05. Las invitaciones solo se activan con destino bilingüe pertinente. Se autoriza la retícula 3, 2 + 1 y 1 en ambos tríos de Investiga. El enlace de salto común queda condicionado a ausencia de regresiones. Se protege la geometría local y se conservan Home, Explora, Header, Footer transversal, imágenes, diagramas, iconografía, tokens y tipografía. La aceptación exige fidelidad y ausencia de regresiones simultáneas. A8, A9, A10 y A13 siguen abiertas. Sin autorización de integración, despliegue, Actions, cambio de main ni cierre. [Expediente y matriz de reconciliación](work-packages/PT1.3-COR-001/README.md).

## PT1.3 · Investiga y Footer transversal

Dirección amplía DEC-WEB-EXEC-PT1.3-001 v0.2 para consolidar el Footer de Home 159b177f como estándar único de todas las páginas, sin reabrir AJ-01 a AJ-05. [Expediente del candidato](work-packages/PT1.3/README.md#footer-transversal).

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

**DEC-WEB-DESIGN-002 · aprobada por Dirección.** El boceto v3 fija la referencia visual de Home. Home y Explora establecen el [estándar transversal](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md) de TGCV Web. El alcance se limita a la presentación de Home ES/EN sobre PT1.2, preservando Explora y el espacio del Playground. La custodia del original corresponde a TGCV-Evidence.

**DEC-WEB-GOV-003 · HOME-VISUAL-001.** Dirección autoriza la actualización visual en F1 con ajustes menores autónomos, comprobaciones proporcionales y un retorno integrado. El seguimiento continúa en el registro existente, sin crear WP ni reabrir PT1.1. Quedan fuera la integración en main y la publicación.

**DEC-WEB-HERO-001.** Se adopta la [composición bilingüe y los activos de Home](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md) del paquete TGCV-HOME-VISUAL-001, con la cuarta versión de «¿Por qué TGCV?».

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

## 3. Autorizaciones y límites

El trabajo de un paquete se desarrolla dentro del alcance aprobado. Las autorizaciones de implementación, escritura en GitHub, dispatch de Actions, gastos y publicación son distintas y no se sustituyen entre sí.

La rama de integración es `strategy/tgcv-web-master`. `main` no se modifica sin autorización expresa. Toda escritura en el repositorio público requiere verificar contenido, disparadores y seguridad. Cuando los controles administrativos no son visibles se aplica el [protocolo de continuidad](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md), sin eludir reglas ni permisos sustantivos.

La investigación científica, los manuscritos aprobados y los experimentos cerrados mantienen su gobernanza propia. El proyecto web no puede reinterpretarlos unilateralmente.

## 3.1. Planificación y línea base previa al desarrollo

Dirección aprueba el 11 de diciembre de 2026 incorporar PT0-TRANS-06 y PT0-TRANS-07: evaluar Work como coordinación integrada con Codex, preparar WBS y cronograma exportable, y conservar una línea base Git completa con restauración verificada. El alcance se establece en §§7.1 y 8.1 del Plan Maestro. La adopción con relevo humano se aprobó posteriormente mediante D01–D06; la custodia del backup requiere destino autorizado. No se autoriza todavía F1 ni se declara cerrado PT0.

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
