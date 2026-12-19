# PT2.6-CLOSE-001 · Aceptación y cierre del corpus legal ES/EN

**Fecha:** 2026-12-19. Dirección confirma «Visto, funcionan los enlaces y está integrado el contenido de legal», comunica PASS para DEC-WEB-FOOTER-NAV-001 y responde «Sí» a la conformidad visual, editorial y funcional de las páginas legales ES/EN y al cierre de PT2.6 y sincronización de TRACK, manteniendo las reservas acordadas. Aceptación del alcance de desarrollo y previsualización, no aprobación jurídica ni autorización de publicación.

**Candidato aceptado e integrado:** [897bb8db81cfeef6b519501a90b525fb77009fa9](https://github.com/jcarmonabastida-pixel/TGCV/commit/897bb8db81cfeef6b519501a90b525fb77009fa9), rama `web/pt2-6-legal-001`. Comparación remota con `web/integration-current-001` anterior `d828da84458d50fe493e7ea980727aba5fe25280`: 61 commits por delante, cero divergencia, 28 archivos de alcance legal, navegación, Conecta, guía, avisos y validación. Fast-forward sin forzar a `web/integration-current-001` efectuado y comprobado por comparación remota idéntica (0/0). No se ha modificado main ni desplegado.

## Alcance aceptado

- Cuatro familias de documentos (aviso legal y condiciones de uso, privacidad, cookies y almacenamiento, licencias y reutilización) en dos idiomas; navegación, enlaces de footer y Starlight, anclas de licencias y enlaces contextuales de Conecta y guía de contribución. Copy y diseño según [PT2.6-DESIGN-001](PT2.6-DESIGN-001.md), PT2.6-COPY-01…05 y PT2.6-DEC-01…05.
- Ocho páginas en borrador, accesibles en desarrollo editorial; build ordinario excluye las rutas y sus destinos legales. No se convierte el borrador en texto jurídico vigente. Contacto inactivo, sin formulario operativo ni recogida/envío. Los cinco destinos principales del footer son enlaces reales ES/EN, sin cambios de copy o diseño, según DEC-WEB-FOOTER-NAV-001.
- Convivencia humana confirmada con el Libro Parte I en previsualización aislada, fuente editorial fijada `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`. Libro mantiene autoridad editorial, sin promoción ni publicación. No se reabren los paquetes previos.

## Evidencia y límites

| Evidencia | Resultado acreditado | Alcance / límites |
|---|---|---|
| [50441999808](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50441999808), IMP-005 | PASS | Integridad cuatro avisos y bloqueo esperado; artefacto 17290997650, SHA256 5f457d39889a56e78799185a7202121319c7dbc4c0df04848c45f5064b8b7ad7, recepción independiente. Inventario 851 archivos dist, 224 textos únicos; no certifica atribución completa ni derechos aprobados. |
| [50442953573](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50442953573) | FAIL histórico | Región scrollable de tabla storage ES; correctivo focalizado ES/EN, no se elimina resultado histórico. |
| [50443220765](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50443220765), SHA de548646c5ce39ec4ebde8aad69bc3642983f372 | PASS | Build ordinario, 74 HTML sin violaciones de aislamiento; 8 rutas de preview, 80 configuraciones (5 viewports × 2 temas × 8 páginas), axe WCAG 2/2.1 A/AA, enlaces, contacto deshabilitado. Artefacto 17291123307, SHA256 65c0ae091d2c2f470b570a3192c8164d778ec682d0b2b60da62ab3d321ac931f, recepción independiente. Tema aplicado por atributo, no ensayo exhaustivo de selector, lectores de pantalla o navegación completa por teclado. |
| DEC-WEB-FOOTER-NAV-001, SHA aceptado | PASS comunicado por Dirección | Diferencia respecto del SHA validado en run 50443220765: solo Footer.astro y footer.spec.ts; cuatro casos previstos ES/EN × escritorio/móvil. Validación local comunicada, sin log separado inspeccionado. No se atribuye run anterior al nuevo SHA ni se repite matriz legal completa. |
| Revisión humana | Conforme | Dirección confirma visual, editorial y funcional ES/EN y coexistencia libro/legal. No equivale a certificación de accesibilidad integral ni a revisión jurídica. |

Expedientes: [IMP-005](PT2.6-IMP-005.md), [IMP-006](PT2.6-IMP-006.md), [matriz de reservas](PT2.6-RESERVES-001.md) y [diagrama de aceptación progresiva](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg).

## Reservas trasladadas — no levantar por el cierre

R01 resuelta (integridad avisos). R02 atribución de bundles JS/CSS/WASM, R03 avisos accesibles en distribución, R04 derechos propios/terceros, R05 dependencias y activos F4, R06 titular/alojamiento, R07 privacidad/almacenamiento real, R08 aprobación jurídica, R09 contacto conservan responsable, hito y criterio definidos en PT2.6-RESERVES-001. Demostrador integrado operativo como condición de producción; reconciliar F4, actualizar inventario, aprobar derechos y conectar el gate a publicación, que actualmente bloquea en la comprobación específica y no está cableado a un flujo efectivo de despliegue. Mantener reservas F3 y Libro. R09 exige decisión independiente; no activar automáticamente con el cierre de R02–R08.

**Dictamen:** PT2.6 aceptado y cerrado con reservas de publicación, integración técnica confirmada. TRACK: transición a Aceptado y cerrado, aceptación con reservas, cierre WP, Integrada (código y borradores; no publicación). Visor deberá actualizarse por procedimiento canónico: un único commit de cuatro productos. Próximas dependencias: PT2.7 guía definitiva del demostrador tras implementación F4 operativa y PT2.8 informe SP2 en su hito; reservas a integración final/prepublicación. No se declara cerrado F2 ni se autoriza main, contacto o producción.
