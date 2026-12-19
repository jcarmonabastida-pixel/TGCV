# PT1.7-REVIEW-001 · Revisión integral SP1 / web principal

**Fecha** 2026-12-19. Dirección solicita continuar tras el cierre de PT2.6. Inicio de preparación de revisión, no aceptación de F1 ni autorización de publicación. Alcance canónico: [catálogo §3](../../TGCV_WEB_WORK_PACKAGES.md) (seis páginas, navegación, coherencia visual, responsive, rendimiento, SEO y accesibilidad) y [criterios §2–3](../../TGCV_WEB_ACCEPTANCE_CRITERIA.md). Rendimiento y SEO se evalúan proporcionalmente a SP1; auditoría integral corresponde a F5.

## Admisión y evidencia acumulada

Base técnica vigente `web/integration-current-001` [897bb8db81cfeef6b519501a90b525fb77009fa9](https://github.com/jcarmonabastida-pixel/TGCV/commit/897bb8db81cfeef6b519501a90b525fb77009fa9), posterior a PT2.6 y correctivo del footer. Comparaciones remotas: candidato histórico de regresión 38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5 (72 commits por delante, cero por detrás), PT1.6 e7c7c3337795b68ace61e879ecf942b4b6499bc7 (64/0), PT2.5 d828da84458d50fe493e7ea980727aba5fe25280 (61/0), precedentes del candidato vigente. No partir de ramas antiguas ni reintegrar por bloques.

| WP | Aceptación previa | Referencia |
|---|---|---|
| PT1.1 | Cerrado con reservas | [TRACK-RECON-F1-F2-001](TRACK-RECON-F1-F2-001.md); infraestructura y Home bilingüe |
| PT1.2–PT1.4 | Cerrados | [TRACK-RECON-F1-F2-001](TRACK-RECON-F1-F2-001.md); Explora, Investiga, Aprende |
| PT1.5 | Cerrado | [PT1.5-CLOSE-001](PT1.5-CLOSE-001.md); Experimenta contenedora |
| PT1.6 | Cerrado | [PT1.6-CLOSE-001](PT1.6-CLOSE-001.md); Conecta, contacto inactivo |

Evidencia transversal [INC-WEB-INTEGRATION-001](INC-WEB-INTEGRATION-001/README.md): 1.512 PASS, 0 FAIL, 48 omisiones previstas, run 50330858546 en SHA 38d5dbd…; conformidad humana 7/7. Posteriormente, CTA corregidos run 50363986805 (243 PASS); Conecta revalidado run 50412233496 (606 pruebas consolidadas; 18 revalidadas tras fallo de aserción); evolución Conecta/guía PT2.5 run 50430207229 PASS; PT2.6 run 50443220765 PASS en de548646…, footer PASS local comunicado sobre 897bb8db…. No sumar resultados solapados ni atribuirlos al SHA de revisión nuevo. TRACK corte b13c4c9f…: F1 6/7 aceptados; PT1.7 Pendiente. Las integraciones históricas PT1.1–PT1.5 figuran en rama aislada; contrastar y reconciliar la dimensión integración de las cinco sin reabrir aceptaciones al cierre SP1.

## Plan de validación focalizada — modalidad f1

Candidato de pruebas [3f5dea7c093fe54f120d36309087bfd46497a61c](https://github.com/jcarmonabastida-pixel/TGCV/commit/3f5dea7c093fe54f120d36309087bfd46497a61c) en `web/pt1-7-review-001`; comparación con base: 4 commits, 0 divergencia, exactamente 3 ficheros (workflow y dos nuevas pruebas E2E/axe). Producto, diseño, textos, activos, dependencias, lockfile, corpus legales y puertas de disponibilidad no cambian. Archivos remotos cotejados con el contenido preparado. Sintaxis TS por stripTypeScriptTypes + node --check y parsing YAML / bash -n: PASS; no sustituye compilación, ejecución ni typecheck.

| Control | Evidencia prevista |
|---|---|
| R1 | Seis parejas principales, 12 rutas: HTTP200, contenido y copy, H1, identidad, cabecera/footer, cinco destinos localizados y recorridos con teclado, recursos gráficos, ausencia de errores JS/HTTP locales. |
| R2 | Tres motores (Chromium, Firefox, WebKit) × escritorio 1440×900, tableta 768×1024, móvil 390×844, dos idiomas. Menú, foco, reflujo, coherencia de footer y pruebas responsive existentes. Capturas de viewport claro/oscuro de escritorio/móvil Chromium. |
| R3 | 108 casos nuevos de revisión transversal: 12 rutas × nueve proyectos, selector real Claro/Oscuro/Auto, cambio de preferencia del sistema, persistencia al pasar al idioma equivalente, ausencia de desbordamiento en ambos temas; comprobación básica de MOI y Playground en Home sin repetir contratos funcionales independientes. |
| R4 | 216 auditorías axe (12 rutas × 2 temas × 9 proyectos), tags WCAG 2/2.1/2.2 A/AA; informes completos incl. incomplete; más pruebas Home de menú, foco, semántica y defecto inyectado. No certifica WCAG, lectores de pantalla o dispositivos físicos. Conservar reservas PT4.3 A8/A9/A10/A13 y F3/Libro/Legal. |
| R5 | SEO técnico preliminar: títulos localizados exactos, descripción no vacía, H1 único, lang, viewport, alternates recíprocos ES/EN; recoger canonical, robots y valores concretos. SiteLayout no configura canonical absoluto ni origen de producción; alternates relativos actuales; dominio, sitemap, indexación y canonical/hreflang absolutos quedan para validación F5 al fijar despliegue. No introducir dominio supuesto. |
| R6 | Rendimiento laboratorio local: navegación inicial en contexto fresco, respuesta y fin, DOMContentLoaded y load, bytes de navegación/recursos y número de recursos iniciales por proyecto/ruta; adjunto JSON. Sin umbrales de ms inventados, sin throttling ni métricas de campo, sin pretender medir toda carga diferida o Core Web Vitals. Analizar anomalías y definir presupuestos de producción en F5. |
| R7 | Preview aislada del libro a partir de editorial fijado 5861c6e4…; comprobar acceso real desde Aprende bajo preview y recorridos hacia Starlight. No promocionar Libro ni ejecutar suites específicas de Libro, evidencias F3, contratos MOI o motores F4. Conecta/guías y footer preservan las puertas aprobadas. |

Workflow registrado `tgcv-web-browser-validation.yml` (ID 445678261), añade `mode=f1`: verifica SHA workflow=candidato, rama explícita, genera libro aislado como modos ya acreditados, ejecuta suites de seis páginas y transversal, más axe focalizado en **una invocación Playwright/build de preview por motor** (no segundo job/step de axe; informes combinados en artefactos playwright-e2e). No dispersar evidencia ni repetir `full` o `book` integral. Sin colector de licencias ni auditoría legal repetida; su evidencia mantiene SHA y límites originales, la implementación de producto no se modifica. 

## Puertas de aceptación

Pendiente dispatch autorizado, recepción de informes/resultados y JSON SEO/rendimiento, análisis de anomalías e incomplete, comprobación humana del conjunto, conciliación de integración en TRACK y dictamen expreso de Dirección. No contar como PASS pruebas no ejecutadas, no relajar criterios ni omitir fallos. Si hay defectos, correctivo focalizado y nueva evidencia sobre su SHA. F1 puede cerrar su alcance de web principal sin declarar funcional el Demostrador PT4.10 ni guía PT4.11/PT2.7; contacto inactivo, Libro en preview, PT2.6 reservas R02–R09 vigentes, autorización jurídica y publicación separadas. No main, gasto adicional Codex Cloud o publicación. Sin cambio en TRACK por esta preparación: transición acreditada al ejecutar/aceptar y reconciliación por procedimiento canónico.

## Inicio de ejecución focalizada · 2026-12-19

Dirección comunica «lanzado». API GitHub confirma [run 50446520063](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50446520063), workflow 445678261, evento workflow_dispatch asociado a SHA `3f5dea7c093fe54f120d36309087bfd46497a61c`, en curso. Jobs Chromium 155654717503, Firefox 155654717228 y WebKit 155654717518 en progreso; audit 155654718809 omitido conforme al alcance previsto. Estado de PT1.7: En QA, aún sin dictamen. Pendiente recepción de logs/artefactos y contraste del modo y SHA exactos, resultados, rendimiento/SEO y revisión humana; no lanzar nueva ejecución por defecto.

## Recepción FAIL y correctivo PT1.7-COR-001 · 2026-12-19

Run 50446520063, SHA `3f5dea7c093fe54f120d36309087bfd46497a61c`, finalizado con fallo. Recepción de logs de los tres motores: Chromium 350 PASS / 12 FAIL / 16 SKIP, Firefox 349 / 13 / 16, WebKit 350 / 12 / 16. Total 1.049 PASS, 37 FAIL, 48 omisiones previstas (1.134 casos); conservar esta evidencia sin convertir fallos en éxitos ni sumar pruebas solapadas. Audit omitido por su alcance independiente.

| Causa | Casos fallidos | Diagnóstico y correctivo |
|---|---:|---|
| Contraste real Explora/Explore oscuro | 18 | Axe color-contrast en leyenda de transformación no accesible (#9c542f sobre #20363b, 2,25:1) y enlace Construcción de valor (#9c542f sobre #20262c, 2,7:1). Reutilizar token temático existente --color-cv (#9c542f claro, #e6ad89 oscuro), sin modificar textos, estructura ni diseño claro. Ratios calculadas 6,48:1 y 7,78:1; confirmar en navegador. Commit f116395909056a69f7f8d342a1363c6c6f6b419f. |
| Aserción histórica del footer Home | 18 | La prueba esperaba un único enlace, incompatible con DEC-WEB-FOOTER-NAV-001 aceptado. Actualizar a cinco destinos exactos, ordenados y localizados, sin habilitar enlaces legales en la compilación ordinaria/preview de Libro. Commit 7c7d02876875fdc589687f9e7c1b6a09e561eaa8. |
| Evento de cancelación Firefox tableta Learn EN→ES | 1 | NS_BINDING_ABORTED en /aprende/ pese a aserciones posteriores de navegación correctas. Hipótesis de cancelación del navegador: no silenciar errores generales. Registrar evento, admitirlo únicamente durante cambio de idioma y URL exacta de destino; comprobar respuesta de navegación 200/304 y carga, GET independiente 200, H1, título localizado, tema persistido y errores restantes. Adjuntar pt17-navigation.json. Commit 07d49e2b42f750c26b76032e71cc628313de3e63. |

Artefactos combinados de la ejecución fallida: Chromium ID 17292761955, Firefox 17293406100 y WebKit 17292996780. Recepción por logs; pendientes análisis de JSON de laboratorio/SEO y axe incomplete de los artefactos conservados (no se declara revisión de dichos JSON). La evidencia de ejecuciones de otras familias y las reservas de publicación se preservan.

**Candidato correctivo** [9977fccecfb4f0b35b4ec016628c33de3c71d5a2](https://github.com/jcarmonabastida-pixel/TGCV/commit/9977fccecfb4f0b35b4ec016628c33de3c71d5a2) en `web/pt1-7-review-001`. Comparación remota respecto al SHA fallido: cinco commits, cero divergencia, cuatro ficheros (Explora compartida ES/EN, Home E2E, revisión transversal E2E y workflow). No se cambian dependencias, rutas, contenidos, otras páginas, puertas legales ni corpus. Verificación de sintaxis de ambas pruebas TS mediante stripTypeScriptTypes + node --check y de YAML/Bash del workflow: PASS; no sustituye ejecución real ni typecheck. La última revisión del workflow corrige un defecto de preparación de su selector antes del dispatch; solo se autoriza el SHA final consignado.

Modalidad `f1-corrective`, workflow registrado 445678261: una invocación Playwright con preview aislada por motor, nueve proyectos, 180 casos previstos (108 transversales por alteración del observador compartido, 36 axe Explora/Explore en ambos temas, 18 Home equivalencia y 18 PT1.2 funcionales). No ejecutar full ni repetir suites históricas fuera del radio del correctivo. El nuevo resultado debe identificar SHA final y modo exactos, demostrar recuperación de los 37 fallos y ausencia de regresiones en su ámbito; conservar resultados anteriores sin sumarlos. F1/PT1.7 permanece En QA, sin integración ni publicación ni transición de TRACK. Aceptación y cierre pendientes de evidencia, revisión humana y autorización expresa.

### Inicio de revalidación COR-001 · 2026-12-19

Dirección comunica «lanzado». API GitHub confirma [run 50448096904](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50448096904), workflow 445678261, evento workflow_dispatch para SHA `9977fccecfb4f0b35b4ec016628c33de3c71d5a2`, en curso. Chromium job 155659743577, Firefox 155659743296 y WebKit 155659743594 en progreso; audit omitido conforme al alcance. Pendientes recepción de logs, comprobación del modo exacto y los 180 casos previstos, análisis de resultados y aceptación. PT1.7 permanece En QA; no transición de TRACK, integración ni publicación.
