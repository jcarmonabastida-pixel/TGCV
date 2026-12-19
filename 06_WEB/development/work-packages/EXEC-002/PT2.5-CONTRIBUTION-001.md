# PT2.5-CONTRIBUTION-001 · Guía de contribución y evolución de Conecta

**Estado:** aceptado, integrado y cerrado por Dirección el 2026-12-19 (PT2.5-CLOSE-001). TRACK publicado y huellas remotas verificadas; comprobación humana del visor pendiente.

## Entrada y alcance

- Rama base web/integration-current-001, SHA e7c7c3337795b68ace61e879ecf942b4b6499bc7. Contiene PT1.6 aceptado, libro, MOI y correctivos integrados.
- Candidato exclusivo: web/pt2-5-contribution-001, commit [d7188358a01800588661a120d16789bbd7758207](https://github.com/jcarmonabastida-pixel/TGCV/commit/d7188358a01800588661a120d16789bbd7758207) (revisado visual y funcionalmente por Dirección el 2026-12-19, conforme salvo el realce de tres declaraciones de principios). Correctivo visual [6f304a66b327384cc139923af84bcd6db3eb68d3](https://github.com/jcarmonabastida-pixel/TGCV/commit/6f304a66b327384cc139923af84bcd6db3eb68d3): realce de los tres párrafos existentes ES/EN sin modificar su contenido; pendiente de revisión final y QA. Documentación: strategy/tgcv-web-master. No modificar main, rama integrada ni lanzar Actions.
- Diseño: [Conecta Experience v0.3](../../../TGCV_WEB_CONECTA_EXPERIENCE_v0.3.md), [Copy v0.3](../../../TGCV_WEB_CONECTA_COPY_v0.3.md), [estrategia](../../../TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md), [detalle](../../../TGCV_WEB_PARTICIPATION_DETAIL_COPY_v0.1.md) y [guía](../../../TGCV_WEB_CONTRIBUTION_GUIDE_COPY_v0.1.md).

## Entregables y pruebas

Conecta ES/EN, constelación interactiva, dos parejas de destinos Starlight, navegación Guías / Guides, iconos y acentos coincidentes, enlace desde la guía de investigación, pruebas específicas E2E y axe en las suites Conecta. Sin dependencias nuevas, cambios de libro/MOI, activación de contacto, canal de recogida, comunidad operativa, ofertas ni compromisos de financiación.

Validación estática realizada sobre el copy, anclas, iconos, acentos y rutas de los nuevos ficheros. Build y pruebas de navegador pendientes: el entorno no dispone del checkout completo ni dependencias. Dirección ha revisado diseño, textos y comportamiento del candidato inicial y solicita únicamente el realce de tres declaraciones de principios. Revisar visualmente el correctivo desde su SHA, ejecutar el workflow existente en modo conecta con autorización separada y resolver defectos. No dar por aceptado el candidato hasta completar revisión humana/QA; sincronizar TRACK conforme al procedimiento canónico después de aceptación.

## Revalidación técnica

Dirección confirma la revisión visual, editorial y funcional de Conecta y su detalle Starlight, incluidos los tres realces, el 2026-12-19. El run [50429044184](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50429044184) sobre 6f304a66b327384cc139923af84bcd6db3eb68d3 obtiene Chromium y WebKit PASS; Firefox FAIL en seis instancias (dos idiomas × tres vistas) de una misma aserción E2E: al volver a las guías, HTTP 304 (no modificado) frente a 200 esperado. Firefox registra 84 pruebas de accesibilidad PASS. El correctivo de prueba [d828da84458d50fe493e7ea980727aba5fe25280](https://github.com/jcarmonabastida-pixel/TGCV/commit/d828da84458d50fe493e7ea980727aba5fe25280) exige 200 mediante una petición independiente y admite 200/304 al revisitar, comprobando URL, contenido, idioma y reflujo. No modifica la web aprobada. Pendiente de nueva ejecución y aceptación; no cerrar TRACK ni integrar todavía.

## PT2.5-CLOSE-001 · Cierre definitivo

Dirección autoriza completar el cierre el 2026-12-19. Revalidación [50430207229](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50430207229): PASS. Candidato e integración coinciden en [d828da84458d50fe493e7ea980727aba5fe25280](https://github.com/jcarmonabastida-pixel/TGCV/commit/d828da84458d50fe493e7ea980727aba5fe25280), sin diferencias. Las indicaciones de pendientes anteriores constituyen historial superado. Contacto permanece deshabilitado hasta PT2.6 y autorización expresa. No modificar main. Reconciliar TRACK mediante su procedimiento canónico y verificar publicación antes de iniciar PT2.6.

## Verificación TRACK

[Commit de sincronización](https://github.com/jcarmonabastida-pixel/TGCV/commit/836b81beb47821e85ecf136780b3db9948485e87): 46 WP, 164 registros, cuatro productos validados y huellas locales/remotas coincidentes. Visor pendiente de confirmación humana explícita.
