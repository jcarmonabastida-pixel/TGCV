# TGCV — Registro de decisiones de desarrollo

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

**DEC-WEB-GOV-001 · 2026-12-12.** Dirección requiere automatización y proporcionalidad de gestión; esta actualización no acepta EXEC-001 ni autoriza encargos. La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

Codex resuelve implementación, pruebas y correcciones ordinarias dentro del alcance autorizado; Work (cuando opere como coordinador) resuelve secuenciación, dependencias y revisión ordinaria. Dirección conserva alcance, arquitectura relevante, riesgos significativos, autorizaciones y aceptación. No fragmentar encargos ni duplicar controles; consolidar retornos y documentación por hitos, replanificar ante desviaciones relevantes y detener solo líneas afectadas. No ampliar permisos de Git, Actions, gasto, publicación ni acceso a datos.

El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia.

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
