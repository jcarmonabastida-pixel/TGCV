# PT1.1 · Infraestructura compartida y Home bilingüe

**L1 · F1 · v0.3 · Propuesta para autorización**  
**Rama propuesta** `web/pt1-1-infra-home-bilingue`  
**Responsables** Codex L1 ejecuta, UX/editorial y QA revisan, Dirección coordina y acepta. Estimación heredada de subtareas 9 días de trabajo base, 10 h humanas y 25 h activas de agente. El hito padre añade cero esfuerzo. La espera de aceptación se calibra por separado.

Dirección coordina directamente a Codex Cloud. Work es apoyo auxiliar a solicitud de Dirección. GitHub es fuente de verdad. Ficha v0.2 contrastada: SHA-256 declarado `fb714f8ceaea714fc982cb72aaddbed8922bb83635ac1b432de35ac5c3180670`. DEC-WEB-GOV-002 y DEC-WEB-EXEC-002 vigentes.

## Permiso propuesto para decisión conjunta

Una vez autorizado expresamente: ejecución del alcance delimitado, archivos de trabajo y candidato local en Codex Cloud (incluido commit local si necesario), pruebas locales autorizadas y retorno a Dirección. No se autoriza push, creación de rama remota, PR, integración, Actions, custodia externa, publicación ni gasto API. Rama propuesta para identificación del candidato, no autorización remota. Sin caducidad específica propuesta; termina con retorno o bloqueo. No ejecutar antes de autorización.

## Resultado y secuencia

1. **PT1.1.1.** Inventaríe el comportamiento de Home ES y de la infraestructura existente. Extraiga layout, identidad, cabecera, navegación, footer, estilos y metadatos comunes y parametrice idioma y destinos. Mantenga la URL existente ES `/` y valide `/en/` como ruta EN del par. Preserve identidad, tipografía, menú Aprende, jerarquía, orden de secciones, copy y apariencia aprobados de ES. Mantenga las convenciones del proyecto Astro y la conexión Starlight. H04: concilie el alcance técnico del preparador Starlight (capítulos 1–3 ES/EN observados; cuarto no acreditado), sin integrar el libro ni alterar la base editorial de seis capítulos. Registre enlaces legales y destinos aún pendientes como tales, sin crear rutas funcionales ficticias.
2. **PT1.1.2.** Implemente Home EN mediante los mismos componentes, estilos, imágenes e iconos. Reconcilie el copy EN con las decisiones vigentes y sométalo a revisión editorial. Home ES mantiene su secuencia Hero, ¿Por qué TGCV?, Cuatro conceptos, Nuevas posibilidades, Áreas de oportunidad, Descubre TGCV y footer. Playground, libro y páginas de menú posteriores quedan fuera de esta entrega.
3. **PT1.1.3.** Corrija la observación axe `aria-prohibited-attr` (incomplete/serious) del selector. Compruebe el lenguaje del documento, navegación en par y retorno, accesibilidad de enlaces y control Aprende, teclado/foco, menú móvil, metadatos y equivalencia ES/EN. Use capturas comparables con Home ES y compruebe ausencia de regresión visual. Informe cualquier diferencia para decisión editorial.
4. **PT1.1.** Entregue candidato web, nota de implementación, contrato WEB-01, tabla de destinos y diagnóstico comparativo ES/EN, vista de pruebas y material para revisión editorial y de accesibilidad. La aceptación de Dirección habilita PT1.2 y el montaje posterior del Playground cuando su módulo esté aceptado. La interfaz verificable de PT1.1.1 puede habilitar PT2.1 con su autorización propia.

## Exclusividad e interfaces

Custodia L1 de los siguientes archivos candidatos. Un cambio fuera de esta relación requiere resolver titularidad con Dirección antes de incorporarlo. `web/package.json`, `web/package-lock.json`, configuración Playwright, activos públicos y Actions quedan bajo custodia de coordinación/L1 como interfaces reservadas sin edición prevista en este encargo.

- `web/astro.config.mjs`
- `web/src/components/home/Concepts.astro`
- `web/src/components/home/DiscoverTGCV.astro`
- `web/src/components/home/Hero.astro`
- `web/src/components/home/NewPossibilities.astro`
- `web/src/components/home/OpportunityAreas.astro`
- `web/src/components/home/WhyTGCV.astro`
- `web/src/components/layout/Container.astro`
- `web/src/components/layout/Footer.astro`
- `web/src/components/layout/Header.astro`
- `web/src/components/layout/Section.astro`
- `web/src/components/layout/SocialLinks.astro`
- `web/src/content.config.ts`
- `web/src/layouts/SiteLayout.astro`
- `web/src/lib/home-content.ts`
- `web/src/lib/site-navigation.ts`
- `web/src/pages/en/index.astro`
- `web/src/pages/index.astro`
- `web/src/styles/global.css`
- `web/src/styles/tokens.css`
- `web/tests/a11y/home-bilingual.accessibility.spec.ts`
- `web/tests/a11y/home.accessibility.spec.ts`
- `web/tests/e2e/home-bilingual.spec.ts`
- `web/tests/e2e/home.spec.ts`
- `web/tests/e2e/keyboard.spec.ts`
- `web/tests/e2e/navigation.spec.ts`
- `web/tests/e2e/production.spec.ts`
- `web/tests/e2e/responsive.spec.ts`

**WEB-01 v0.1 propuesta.** L1 entrega por SHA contrato de pares ES/EN, estrategia de rutas, comportamiento del selector, composición de layout, puntos de extensión Starlight y de montaje y pruebas de compatibilidad. PT2.1 consume layout/locales y prepara su adaptador bajo dueño único. PT4.3 y PT4.9 consumen punto de montaje y contrato de presentación cuando corresponda. PT3.6 consumirá el contrato Starlight y el de evidencias, con aceptación propia. Revalide por importación/build y recorridos de navegación del candidato integrado. Ninguna de las primeras auditorías L2/L3 consume este contrato para arrancar.

## Fuentes de producto y pruebas

[Home Experience v3.60](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md) · [Home Copy v2.17](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/TGCV_WEB_HOME_COPY_v0.1.md) · [IA v8.6](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md) · [Código web](https://github.com/jcarmonabastida-pixel/TGCV/tree/b8bc446bc6ccf52a63c014631745bb0d22184aa6/web) · [Contrato navegadores](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/development/technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md) · [Workflow en main](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/.github/workflows/tgcv-web-browser-validation.yml)

La preparación comprobó el workflow activo (ID 445678261) y el blob de referencia en main. Con la autorización de desarrollo, use `cd web && npm ci && npm run validate` en Codex Cloud. Pruebas de navegador en Actions por decisión separada, workflow `tgcv-web-browser-validation.yml`, SHA de candidato y modo autorizado. H05: compruebe presencia y estado del workflow en main y su compatibilidad con el candidato, sin copiar YAML ni despachar, control de disparadores y alcance de las suites. Revalide PT1.1 en Chromium, Firefox y WebKit, escritorio 1440×900, tableta 768×1024, móvil 390×844, para ambos idiomas con revisión manual. Verifique el selector sin observación seria pendiente y conserve evidencia de exclusiones, aislamiento y custodia. El PASS técnico, funcional, ARIA, responsive, editorial y el contrato comprobable se requieren para presentar aceptación. Si falta autorización de navegador, entregue estado pendiente de QA con NOT RUN, previo a aceptación.

## Admisión y permisos

- Revisión v0.3. El SHA-256 de los bytes de esta ficha está en `Control-fichas.csv`. Al autorizar, confirme base, versión y hash en el acuse. Registre ID de sesión y número de intento. Si cambia un dato del encargo, emita revisión y huella nuevas.
- Autorización pendiente. Dirección debe aprobar expresamente el alcance de esta ficha antes de entregar el encargo directamente a Codex Cloud. Caducidad si Dirección la fija. Trabaje en Codex Cloud. Push o commit remoto, despacho de Actions, custodia externa y publicación requieren sus permisos correspondientes. Presupuesto de API de pago cero. `main` solo se consulta. Se mantiene congelado el corrector autónomo. TinyFish queda excluido.
- Repositorio `jcarmonabastida-pixel/TGCV`. Base propuesta `4f897140a159d470b68b2ae61a1aae659bf56f1b` de `strategy/tgcv-web-master`, rama de integración reservada al integrador tras autorización. Confirme estado limpio, procedencia de la rama y diferencias con LB0. El inventario LB0 registra `e403490d6ae92d7bbca31ba69c287a0bd33a15d1` para esa rama. La comparación histórica de preparación no acredita la base actual. Compruebe ascendencia LB0, diff neto y checkout exacto antes de actuar; detenga solo esta línea si no puede admitir la base. Preserve LB0 y cualquier cambio ajeno. [LB0 y referencias](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/3a3286281a489acf4e7f3371562bc1b353ae3cf3)
- Predecesor común H-F0 aceptado el 11 de diciembre de 2026. Cierre PT0/F0 y las actuaciones 06 y 07 se acreditan con actas. [Cierre global](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/development/work-packages/PT0/PT0-FINAL-CLOSURE.md) · [Expediente integrado](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8bc446bc6ccf52a63c014631745bb0d22184aa6/06_WEB/development/work-packages/PT0/PT0-FINAL-ACCEPTANCE-DOSSIER.md)
- Aplique AGENTS raíz y web, Work Packages, criterios de aceptación y el contrato operativo de esta revisión. INIT-001 aceptado mediante DEC-WEB-EXEC-002; aplique H01–H06 según alcance. [Acta](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/06_WEB/development/work-packages/TGCV-WEB-INIT-001-ACTA-DE-ACEPTACION.md). [AGENTS raíz](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/AGENTS.md) · [AGENTS web](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/web/AGENTS.md) · [Work Packages](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/06_WEB/development/TGCV_WEB_WORK_PACKAGES.md) · [Aceptación](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/06_WEB/development/TGCV_WEB_ACCEPTANCE_CRITERIA.md) · [Contrato](https://github.com/jcarmonabastida-pixel/TGCV/blob/4f897140a159d470b68b2ae61a1aae659bf56f1b/06_WEB/development/technical/TGCV_WEB_WORK_CODEX_CONTRACT.md)
- Si falla admisión, devuelva bloqueo, alcance, evidencia y condición para reanudar. Si una fuente autorizada cambia, Dirección resolverá la repercusión y aprobará ficha y huella actualizadas antes de continuar con el alcance afectado.

## Retorno y aceptación

Devuelva el resultado directamente a Dirección. Incluya ID, versión y huella, sesión, intento, autorización, SHA base, candidato exacto (o «sin candidato»), diff e inventario, exclusiones, comandos y resultados PASS/FAIL/BLOCKED/NOT RUN, motor y tamaño y run/intento si procede, rutas, tamaños y SHA-256 de artefactos, clasificación, destino, incidencias y decisión requerida. Declare horas humanas, tiempo activo de agente, tiempo transcurrido, restante humano y agente, días y esperas, y coste medido o desconocido. Declare la fuente de las medidas. El revisor contrasta el retorno y Dirección decide aceptación, corrección o desbloqueo. Conserve intentos previos. Cualquier incorporación a GitHub requiere autorización de escritura, destino y clasificación de contenido acordados.
