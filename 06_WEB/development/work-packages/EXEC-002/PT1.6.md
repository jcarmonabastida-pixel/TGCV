# PT1.6 · Conecta ES/EN

**L1 · F1 · revisión v0.2 · Implementado, revisión visual conforme, QA hospedada preparada y pendiente de despacho.** Fecha 2026-12-18. Intento 1. Dirección aprueba la arquitectura, boceto v0.2 con iconografía («Me gusta. Vamos a implementarla»), y autoriza expresamente crear la rama de trabajo y persistir candidato, Copy/Experience y ficha en la rama documental. Sin caducidad específica. Sesión de ChatGPT Work; ID técnico de sesión no disponible. Coste adicional de Codex Cloud: no utilizado; medición interna de tiempo/coste no disponible.

## Encargo, admisión y exclusiones

- Repositorio: `jcarmonabastida-pixel/TGCV`. Base exacta aceptada: `1b1b848eaf6f4e06351708eec7837afca5ce30df` de `web/integration-current-001` ([acta de cierre CTA](DEC-WEB-CTA-EXPERIMENTA-001.md), run 50363986805, 243 PASS). Regresión integral precedente: 1.512 PASS, 0 FAIL, 48 omisiones previstas en `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`. Se conserva su ascendencia y no se modifica LB0.
- Rama asignada `web/pt1-6-conecta-001`. Rama documental `strategy/tgcv-web-master`. No se autoriza integración, despacho de Actions, main, publicación, transferencia externa o gastos adicionales. La revisión v0.2 autoriza únicamente preparar/persistir el modo `conecta` en la rama asignada y registrar la conformidad visual.
- Predecesor PT1.5 cerrado [acta](PT1.5-CLOSE-001.md), correctivo CTA cerrado; continuidad [DEC-WEB-CONTINUITY-001](DEC-WEB-CONTINUITY-001.md). Se conservan reservas de PT1.1/PT4.3 y Libro preview-only, Parte I ES/EN. No reabrir paquetes; PT2.5 guía y PT2.6 condiciones/privacidad son dependencias posteriores de activación funcional.
- Alcance: cinco bloques de Conecta ES/EN, Hero aprobado y cuatro iconos, formularios en diseño inactivo, navegación/enlaces de Conecta desde Home, Investiga, Aprende, cabecera y pie compartidos Astro/Starlight. Reutiliza WEB-01 (SiteLayout, Header, Footer, rutas localizadas). No altera contenidos de páginas revisadas, MOI, Playground, Investigación, Libro ni dependencias/lockfile.
- Archivos exclusivos del candidato (custodia L1, cambios comunes delimitados a activar Conecta y pruebas pertinentes):

- `web/src/lib/connect-content.ts`
- `web/src/pages/conecta/index.astro`
- `web/src/pages/en/connect/index.astro`
- `web/src/lib/site-navigation.ts`
- `web/src/components/layout/Header.astro`
- `web/src/components/layout/Footer.astro`
- `web/src/components/explore/Icon.astro`
- `web/src/pages/investiga/index.astro`
- `web/src/pages/aprende/index.astro`
- `web/src/lib/explore.test.ts`
- `web/tests/e2e/home-bilingual.spec.ts`
- `web/tests/e2e/navigation.spec.ts`
- `web/tests/e2e/keyboard.spec.ts`
- `web/tests/e2e/investigate-copy.spec.ts`
- `web/tests/e2e/investigate.spec.ts`
- `web/tests/e2e/learn.spec.ts`
- `web/tests/e2e/footer.spec.ts`
- `web/tests/e2e/connect.spec.ts`
- `web/tests/a11y/connect.spec.ts`
- `web/public/images/hero-conecta.webp`

## Autoridad y entregables

- [Copy v0.1](../../../TGCV_WEB_CONECTA_COPY_v0.1.md) y [Experience v0.2](../../../TGCV_WEB_CONECTA_EXPERIENCE_v0.2.md); Information Architecture §29.8, Content Blueprint §20.6, Work Packages PT1.6, Master Brief y AGENTS raíz/web.
- Hero `06_WEB/assets/TGCV-HERO-001/hero-conecta.webp` de `6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0`: blob `80e999526422c5f89bb4db2b78f7baecb305a202` y SHA-256 `85a1a80ed10a913ae19622813712b66b9ed79cc2ae428286b08857173d5d49d2` verificados. Único activo añadido a web.
- Candidato [0eb4b77bc59e775d823fcbb309ec447e342d004e](https://github.com/jcarmonabastida-pixel/TGCV/commit/0eb4b77bc59e775d823fcbb309ec447e342d004e), un commit por delante de la base, 0 divergencia, 20 archivos de alcance. Verificación pos-escritura de rama, 19 fuentes textuales y blob de imagen: PASS. Sin ejecuciones inesperadas de Actions. Material público de diseño y código aprobado, sin secretos, backend o datos personales.
- `/conecta/`, `/en/connect/`. El formulario es una especificación visual con fieldset y controles deshabilitados, sin elemento form, action, field names o submit. No existe canal monitorizado; la guía PT2.5 no tiene enlace activo. Dirección autorizó diseñar la estructura, **no** activar contacto. No presentar esta versión como formulario funcional.

## Retorno técnico · intento 1 (histórico, revisión v0.1)

| Control | Resultado |
|---|---|
| Comparación base/candidato, alcance y revisión de disparadores | PASS |
| Sintaxis de 19 TypeScript o frontmatters Astro mediante Node 24, stripTypeScriptTypes y SourceTextModule | PASS (no certifica markup Astro ni tipos del proyecto) |
| Copy ES/EN frente al aprobado, cinco destinos, ruta Conecta y estado deshabilitado estático | PASS |
| Imagen exacta y SHA-256 | PASS |
| Build Astro, unitarias Vitest y pruebas E2E/axe | NOT RUN (dependencias/runner no disponibles en este entorno; no se autoriza despacho en este encargo) |
| Revisión visual sobre previsualización integrada | Pendiente (boceto v0.2 aprobado, no equivale a QA del Astro) |

Próximo paso registrado en revisión v0.1: generar preview aislada del Libro ES/EN con `scripts/book-sync/sync.mjs --stage` y `preview.mjs`, build y revisión visual en el worktree exacto del candidato. Solicitar autorización separada para QA hospedada focalizada (nuevas suites connect, rutas/CTA/teclado/footer, comprobación de accesibilidad y regresión de lo compartido; conservar matriz tres motores/tres tamaños). El workflow actual no dispone de modo específicamente PT1.6; no se ha modificado. No repetir integral sin decisión. Tras QA y aceptación, reconciliar estado TRACK y evaluar promoción de rama por autorización de Dirección. No se cierran ni se alteran WP/estados TRACK en este retorno; la sincronización administrativa se coordinará en el siguiente corte. Esfuerzo restante y coste medido desconocidos.

**Decisión requerida en intento 1 (histórica):** revisar la web integrada y autorizar preparación de QA focalizada.


## Retorno · PT1.6-QA-001 · revisión v0.2 / intento 2 · 2026-12-18

Dirección comunica «Revisado. Conforme» tras recibir el script de preview integrada del candidato `0eb4b77bc59e775d823fcbb309ec447e342d004e` y después autoriza («Sí») incorporar el modo `conecta`, preparar el candidato de QA y registrar la conformidad visual. Se trata de conformidad visual declarada, no de un informe independiente de compilación o acreditación de cada control humano de accesibilidad. La revisión v0.1 permanece íntegra en [963afd3cc42b87c5c3cc1cb838290b025415b6b5](https://github.com/jcarmonabastida-pixel/TGCV/blob/963afd3cc42b87c5c3cc1cb838290b025415b6b5/06_WEB/development/work-packages/EXEC-002/PT1.6.md), SHA-256 `f048c5a0b6ba48079a4b7586c035b8d5f5c6fbbb56abcb5eced8294a001d4104`.

- Base de preparación: `0eb4b77bc59e775d823fcbb309ec447e342d004e`; integración vigente `1b1b848eaf6f4e06351708eec7837afca5ce30df`. Nuevo candidato de QA [0ea1d0c0fc186d77f92b2ed9725d222ba45e028b](https://github.com/jcarmonabastida-pixel/TGCV/commit/0ea1d0c0fc186d77f92b2ed9725d222ba45e028b) en `web/pt1-6-conecta-001`, dos commits por delante de la integración y ninguno por detrás. Único archivo nuevo en el diferencial de preparación: `.github/workflows/tgcv-web-browser-validation.yml` (blob `5860ea2d38e60c9545870b9457bbfd7e89e56d2e`). Árbol `web/` idéntico al visualmente conforme: `26116cfc13314fe55c4c90af9107d3356c7c062e`. Sin cambio de código, diseño, contenidos, pruebas existentes, dependencias ni Libro.
- Modo `conecta` en workflow 445678261, activo; verifica SHA del candidato y del propio workflow, conserva permisos contents: read, despacho manual, sandbox, informes y matriz de tres navegadores × tres tamaños (1440×900, 768×1024, 390×844). Generación determinista de Libro ES/EN desde admisión editorial, en preview aislada, sin promoción.
- Contrato unitario focalizado: `npm run test -- src/lib/explore.test.ts` una vez en Chromium; E2E: connect, home-bilingual, investigate-copy, investigate, learn, navigation, keyboard, footer (ocho ficheros). Axe: connect, home-bilingual.accessibility, explore, investigate, learn, experiment y moi (siete ficheros; MOI cubre superficies Home y Starlight). Incluye ES/EN, claro/oscuro en Conecta, enlaces entrantes y navegación compartida, partición responsive, accesibilidad y ausencia de formulario operativo. No se repite la batería integral del Libro ni pruebas ajenas; regresión integral pendiente del hito de aceptación integrada.
- Preparación verificada: sintaxis YAML, shell `bash -n`, matriz, permisos, disparadores, identidad, ámbito y lectura remota PASS; ejecución unitaria, build hospedado, E2E, axe NOT RUN. Cero runs en la rama candidata tras la escritura. No se ha despachado ni se autorizan reintentos; coste medido desconocido y sin uso de créditos adicionales.

**Estado operativo:** revisión visual conforme; candidato de QA preparado, no ejecutado. Se conserva el estado de paquete pendiente de aceptación técnica, sin cierre ni promoción. Sin cambio formal de previsión ni transición TRACK; se reconciliará al próximo corte de aceptación. Próxima decisión: autorizar un despacho manual `mode=conecta` sobre el SHA exacto y revisar resultados antes de aceptación. Activación del contacto, guía PT2.5, privacidad PT2.6 y publicación permanecen fuera del alcance.
