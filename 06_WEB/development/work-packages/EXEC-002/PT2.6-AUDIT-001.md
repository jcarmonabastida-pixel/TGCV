# PT2.6-AUDIT-001 · Auditoría técnica y jurídica — primera pasada

Fecha 2026-12-19. Estado: inspección estática parcial, no dictamen jurídico ni auditoría completa. Base técnica aceptada d828da84458d50fe493e7ea980727aba5fe25280. Arquitectura: [PT2.6-DESIGN-001](PT2.6-DESIGN-001.md). Regla de Dirección: actualizar y verificar documentación canónica al finalizar cada bloque.

## Hallazgos

| Evidencia inspeccionada | Hallazgo | Implicación |
|---|---|---|
| web/src/layouts/SiteLayout.astro (SHA aceptado) | Lee localStorage starlight-theme y preferencia del sistema | Inventariar almacenamiento de tema; verificar escritura, duración y necesidad |
| web/src/components/layout/Footer.astro | Etiquetas legales y licencias son span, no enlaces | Activar rutas localizadas en PT2.6 |
| web/src/components/layout/StarlightFooter.astro | Reutiliza Footer común | Una fuente compartida para enlaces legales |
| web/src/lib/site-navigation.ts (SHA aceptado) | Tres etiquetas legales y tres de licencias por idioma | Conservar distinción editorial; tres enlaces de licencias pueden apuntar a anclas del documento único |
| web/src/pages/conecta/index.astro | Fieldset y controles deshabilitados, sin form/action ni nombres de envío | No se acredita recogida por formulario; mantener inactivo |
| web/src/components/layout/SocialLinks.astro (SHA aceptado) | Canales por configuración; iconos SVG locales, enlaces cuando disponibles | Verificar configuración real y destinos, no confundir enlace con integración de terceros |
| web/package.json y astro.config.mjs | Astro, Starlight, IBM Plex Sans, KaTeX, remark/rehype; sin SDK de analítica explícito en dependencias directas | No prueba ausencia de rastreo; inventario completo pendiente |
| web/package-lock.json (primeras 100 líneas) | Metadatos de licencias de dependencias, por ejemplo MIT | Extraer inventario completo y avisos de distribución |
| LICENSE, LICENSE.md y web/LICENSE | Consultas 404 en rama integrada | No se ha acreditado licencia propia; buscar otras rutas y repositorios, no inferir ausencia global |

## Pendientes técnicos

Inspeccionar árbol completo, scripts, contenido generado, fuentes, imágenes, enlaces externos, cookies, local/session storage, IndexedDB, service workers, solicitudes de red y cabeceras en navegador limpio. Separar desarrollo de producción. Confirmar proveedor de alojamiento, CDN, registros de acceso, retención, ubicación y subencargados. Inventariar licencias de activos propios y ajenos, publicaciones, datasets, libro, ilustraciones y código; comprobar textos de licencia y atribuciones, no solo metadatos npm.

## Pendientes jurídicos y decisiones

Confirmar titular/responsable y jurisdicción, contacto jurídico y datos publicables; finalidad y bases de tratamientos efectivos; proveedor y condiciones; régimen de reutilización por activo. Evaluar RGPD, LOPDGDD y LSSI-CE si corresponde España/UE, y necesidad de consentimiento conforme a tecnologías efectivas. No afirmar cumplimiento ni ausencia de cookies hasta verificar. No activar contacto, analítica ni canales de financiación. Revisión jurídica previa a publicación.

## Siguiente actuación

Completar inventario reproducible del checkout exacto y observación de navegador; después resolver decisiones de Dirección. No modificar TRACK, main ni implementación. La arquitectura sigue pendiente de aprobación explícita; la autorización de avanzar permite inspección, no aprobación legal.

## Bloque 2.2 · Protocolo de inventario reproducible

Inspeccionar mediante git grep y git ls-tree el SHA d828da84458d50fe493e7ea980727aba5fe25280, sin checkout ni modificación. Acotar código a web/src, web/public y configuración; excluir contenido editorial de la búsqueda de APIs cuando proceda y separar enlaces de solicitudes automáticas. Inventariar archivos LICENSE/COPYING/NOTICE/ATTRIBUTION y fuentes en web y documentos de licencias del repositorio; extraer licencias de package-lock con Python, diferenciando dependencias de desarrollo. Conservar resultados como evidencia, revisar falsos positivos y completar observación en navegador limpio (red, almacenamiento, cookies, cabeceras). Estado: protocolo preparado; ejecución local y resultados pendientes. No lanzar Actions ni modificar TRACK. Actualizar este expediente con resultados y verificar remotamente antes de cerrar el bloque.

## Resultados PT2.6-AUDIT-002 · 2026-12-19

Informe local recibido, SHA técnico correcto d828da84458d50fe493e7ea980727aba5fe25280; SHA256 del informe 3d3cb28bd69672f089f6a3b9408a01dd4a4f0973b307024dcabc53b0300ef6e0. Marcador de finalización presente. Seis coincidencias de almacenamiento: ThemeSelect y SiteLayout (localStorage, preferencia visual), Playground view.ts (sessionStorage escritura, lectura y eliminación). No coincidencias en patrones de comunicaciones externas, analítica, nombres de licencias ni fuentes versionadas; resultados negativos limitados a patrones y alcance, no acreditan ausencia global. Lockfile: 190 entradas DEV y 463 NO-DEV (653 total), 542 MIT; todas con licencia declarada. IBM Plex Sans OFL-1.1; KaTeX MIT en metadatos npm; revisar fuentes y avisos específicos. LGPL y MPL requieren distinguir herramientas de build y activos realmente distribuidos. Presencia de @astrojs/telemetry, cookie y cookie-es no acredita uso en navegador. Pendiente observación dinámica, inventario de activos y alojamiento. No declarar ausencia de cookies ni cumplimiento definitivo. No modificar TRACK ni activar contacto.

### Contraste funcional de almacenamiento

En view.ts líneas 527–575 del SHA aceptado, la clave `tgcv.pt43.ref1` conserva parámetros numéricos acotados del Playground al cambiar idioma; se elimina tras lectura. No se observan identificadores personales en este mecanismo. `starlight-theme` conserva preferencia visual. Ambos usos son funcionales; evaluar exención de consentimiento tras comprobación dinámica. No confundir dependencias de compilación con distribución efectiva. Próximo bloque: navegador limpio y revisión de activos generados.
