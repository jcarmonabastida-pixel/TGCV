# PT2.6-ROUTES-001 · Arquitectura de integración legal
2026-12-19 · Propuesta pendiente de aprobación. Contraste remoto web/integration-current-001: web/src/components/layout/Footer.astro, StarlightFooter.astro, web/src/lib/site-navigation.ts, web/astro.config.mjs. Footer común; seis textos legales/licencias sin href; Starlight root/es y en con slugs comunes. No implementación.
## Rutas propuestas
| Documento | ES | EN |
|---|---|---|
| Aviso legal | /library/legal/terms/ | /en/library/legal/terms/ |
| Privacidad | /library/legal/privacy/ | /en/library/legal/privacy/ |
| Cookies y almacenamiento | /library/legal/storage/ | /en/library/legal/storage/ |
| Licencias y reutilización | /library/legal/licensing/ | /en/library/legal/licensing/ |
## Footer
Conservar identidad, Descubre TGCV, Legal, Investigación abierta y software; grid existente 4/2/1. No alterar otros enlaces en este WP. Centralizar pares y anclas en site-navigation.ts; Footer compartido y StarlightFooter sin duplicación.
| ES | EN | Destino relativo a idioma |
|---|---|---|
| Aviso legal y condiciones de uso | Legal notice and terms of use | /library/legal/terms/ |
| Privacidad | Privacy | /library/legal/privacy/ |
| Cookies y almacenamiento | Cookies and storage | /library/legal/storage/ |
| Licencia de contenidos de investigación | Research Content License | /library/legal/licensing/#research-content |
| Licencias de software | Software Licenses | /library/legal/licensing/#software |
| Licencias y atribuciones de terceros | Third-Party Licenses & Attributions | /library/legal/licensing/#third-party |
Anclas explícitas estables ES/EN, independientes de títulos traducidos. Añadir sección de avisos de terceros con referencia a avisos reales, sin inventar licencias; ajuste editorial sujeto a aprobación. Resumen visual enlaza al detalle, no sustituye texto.
## Navegación y enlaces
Proponer grupo Starlight Legal al final del sidebar, cuatro entradas traducidas; no sexto destino principal. Índice de página accesible. Selector de idioma conserva documento homólogo. Conecta: privacidad y aviso legal junto al contacto inactivo; guía contribución: licencias, privacidad y aviso legal según contexto. Guía demostrador PT4.11: licencias, privacidad, almacenamiento. Aviso legal enlaza a los otros tres y guía contribución; privacidad a almacenamiento; almacenamiento a privacidad; licencias a guía y avisos. No activar contacto. No indexar/publicar marcadores ni borradores.
## Validación
Comprobar ocho rutas HTTP, seis enlaces footer por idioma en web y Starlight, tres anclas, cambio idioma, enlaces contextuales, sidebar, búsqueda de contenido autorizado, responsive y contraste. Contrastar colisiones de rutas con árbol real antes de implementar. Producción exige F4 operativo y reservas PT2.6 resueltas. No main, TRACK, código ni publicación.

## Diagrama de arquitectura de enlaces contextuales
![Arquitectura de enlaces contextuales del corpus legal TGCV](PT2.6-CONTEXTUAL-LINKS-001.svg)
Representación de la propuesta del apartado 6: accesos desde Conecta y las guías al corpus legal Starlight y footer compartido. La matriz de enlaces determina los destinos concretos. Custodia documental; aprobación de rutas y validación de renderizado pendientes.

## Aprobación de Dirección · 2026-12-19
Aprobada arquitectura de ocho rutas ES/EN, footer compartido, anclas estables, grupo Legal Starlight, enlaces contextuales y diagrama PT2.6-CONTEXTUAL-LINKS-001. Pendientes comprobación de colisiones, contraste editorial y validación técnica. Sin autorización de publicación.
