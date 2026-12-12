# TGCV — Prompt inicial de reconocimiento de la web

## Finalidad

La adopción permanente de Work queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano es contingencia inicial; si es exclusivamente manual, Dirección coordina Codex directamente y utiliza Work puntualmente. Si es parcial, Dirección decide según beneficio neto. El piloto no bloquea el desarrollo autorizado.

El Initial Prompt autorizado, de solo lectura, precede a PT1.1, PT3.1 y PT4.1. Work intenta despacho, seguimiento y recepción automática del diagnóstico; registra sesión, canal, acuse, tiempos y evidencia, sin simular capacidades ni usar TinyFish o API de pago. Si falla, completar por dirección directa. Dirección acepta el diagnóstico y autoriza persistencia; cada sesión sucesora verifica su preflight. Durante ejecución autorizada acreditar concurrencia efectiva y realimentación automática. Medir carga humana, esperas, duplicación y retrabajo evitado. No añadir fases preparatorias.

Contrastar EXEC-001 v0.1 y las tres fichas con la revisión autorizada, si disponibles; informar discrepancias sin modificar planificación ni iniciar sucesores. Registrar canal real de recepción y retorno, sesión, revisión, SHA, tiempos y limitaciones; no declarar automatización por mera disponibilidad de GitHub.

Este encargo permite a Codex Cloud comprender el estado real de TGCV Web antes de desarrollar el primer paquete de F1. **Es un diagnóstico de solo lectura.** Se ejecuta únicamente cuando PT0 haya sido aceptado y Dirección haya autorizado expresamente el inicio correspondiente.

El resultado debe permitir a otra sesión continuar a partir de GitHub sin depender de conversaciones anteriores.

## Contexto del proyecto

TGCV Web es una aplicación Astro con Starlight para descubrimiento, investigación, aprendizaje, evidencias científicas y experiencias interactivas. Su navegación principal es Explora, Investiga, Aprende, Experimenta y Conecta. La Home española implementada es la referencia visual; Home EN y las demás páginas están pendientes de trabajo autorizado.

La ingeniería se realiza en Codex Cloud. GitHub es fuente de verdad y las pruebas E2E/accesibilidad se ejecutan en GitHub Actions mediante autorización específica. Los informes vuelven a Codex por revisión humana. El circuito de corrección autónoma está congelado y no condiciona F1.

D01–D06 establecieron el relevo humano inicial; la adopción permanente está condicionada. Antes del diagnóstico, comprobar la aceptación formal de PT0, el resultado de esa evaluación, la planificación vigente y el manifiesto de LB0 de PT0-TRANS-07. Contrastar la referencia autorizada del checkout con LB0 y explicar divergencias; no restaurar ni modificar referencias. Si falta una condición de inicio, detenerse y comunicarla.

Consultar [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). El diagnóstico devuelve datos de planificación, no un candidato de implementación; registrar la revisión de ficha y el SHA admitido, y declarar sin candidato. No iniciar encargos sucesores.

## Reglas de la tarea

No instalar paquetes, ejecutar builds o tests, modificar archivos, crear ramas, cambiar permisos, abrir servicios o disparar Actions. No utilizar `main` como rama de desarrollo ni tocar materiales científicos o editoriales. Si un acceso no está disponible, registrar la carencia y continuar con la parte verificable.

Leer y aplicar `AGENTS.md` del repositorio y `web/AGENTS.md`, así como [Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [Work Packages](TGCV_WEB_WORK_PACKAGES.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md), [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md), [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md) y [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md).

## Reconocimiento solicitado

1. **Repositorio y configuración.** Identificar rama, SHA, cambios presentes, scripts de `web/package.json`, dependencias y configuración Astro/Starlight. Distinguir declaración de ejecución acreditada.
2. **Diseño y navegación.** Localizar los componentes y tokens de la Home, el menú, el selector de idioma y las rutas existentes. Compararlos con los cinco maestros de producto sin proponer una modificación no aprobada.
3. **Libro y Learning.** Identificar la fuente editorial canónica y la Parte I completa ES/EN, la PoC Starlight y los recursos interactivos especificados. Separar contenido aprobado, prototipo descrito y código verificado.
4. **Investigación y evidencias.** Localizar el puntero vigente de la matriz científica en `main`, los expedientes y el registro de artefactos. No usar copias históricas como fuente científica vigente.
5. **Experiencias interactivas.** Inventariar Playground, Full Chain, fuentes metodológicas VALUE y exploradores del libro. **No suponer que Value Explorer está implementado** ni confundir una especificación con un motor ejecutable.
6. **Pruebas y publicación.** Identificar el workflow de navegador realmente disponible, las suites E2E/axe, su cobertura y posibles carencias. Confirmar el procedimiento de realimentación humana, sin ejecutar nada. Revisar también el modelo de publicación selectiva y las dependencias institucionales aún pendientes.

En cada punto indicar qué se ha comprobado directamente, qué procede de documentación y qué está pendiente.

## Planificación concurrente

Identificar dependencias y oportunidades de trabajo independiente para F1, F3 y F4 etapa 1 (Playground y demostrador), así como la infraestructura necesaria para F2. F4 etapa 2 (exploradores) espera la integración aceptada de Parte I en Starlight. Proponer paquetes delimitados sin iniciarlos.

Consultar la WBS, dependencias, cronograma y asignaciones vigentes identificados en GitHub. F2 comienza cuando dispone de infraestructura Starlight, sin esperar al cierre de F1. Identificar archivos compartidos, interfaces, posibles conflictos y entregables que habilitan otros paquetes. Reconocer la corrección obligatoria de `aria-prohibited-attr` del selector de idioma en PT1.1, sin implementarla en este diagnóstico.

## Entregable

Redactar un informe breve y estructurado con: estado del repositorio, arquitectura y componentes reutilizables, fuentes y versiones, estado de los cuatro subproyectos, riesgos y carencias, pruebas disponibles y propuesta de primer paquete ejecutable. Incluir rutas, SHA y referencias contrastables, junto con un diagrama de dependencias si aclara la continuidad.

Incluir una tabla reutilizable por Work con ID de paquete, predecesores, entregables, archivos/componentes, riesgos, estimación preliminar (o desconocida), referencias y condiciones de aceptación. Distinguir planificación de autorización y hechos de propuestas.

No cerrar PT0, no iniciar PT1.1, no modificar los maestros y no publicar el diagnóstico sin autorización. Presentar resultados para revisión de Dirección y detener la tarea.
