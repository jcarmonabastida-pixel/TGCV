# PT5.1-REC-001 · Propuesta de recepción integrada de la candidata privada

Fecha: 2026-12-23. **Dictamen propuesto: favorable con reservas delimitadas. Pendiente aceptación expresa de Dirección y autorización de integración/cierre.** No es autorización de publicación.

## Identidad y alcance

- Rama candidata: `web/pt5-1-demonstrator-corrective-001`, [commit 766f526c17975f13880a4469a75f6b53644145c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/766f526c17975f13880a4469a75f6b53644145c8).
- Base de integración: `web/integration-current-001`, `a92c9a1cfe1c5bc5157e4cf37059fb9529c19379`; comparación 13 commits de avance, 0 de divergencia, 54 archivos afectados. Promoción todavía no realizada.
- Fuente editorial del Libro: `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`. Libro en PREVIEW_ONLY, sin promover distribución.
- Revisión humana de la web integrada y correctivos: expediente [PT5.1-R6-COR-001](PT5.1-R6-COR-001.md), incluida conformidad final de Dirección sobre guía ES/EN claro/oscuro.
- Evidencia técnica acumulada: cierres previos F1, F2, F3 y F4, pruebas R6 y Q28 corregido, recapturas y comprobaciones focalizadas documentadas en los expedientes respectivos. No se repite matriz acumulativa ni se presenta la recepción humana como nueva prueba automatizada.

## Manifiesto y auditoría recibidos

Dirección aporta en conversación la salida de `private-manifest.json` y `link-audit.json` de la compilación local iniciada con el guion PT5.1-PREVIEW-001.sh. Transcripción fiel de resultados (se omite únicamente la ruta temporal local de la máquina):

| Campo | Resultado |
|---|---|
| Modo | PRIVATE_REVIEW_ONLY |
| SHA técnico | 766f526c17975f13880a4469a75f6b53644145c8 |
| SHA editorial | 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f |
| Páginas HTML | 116 |
| Archivos | 1328 |
| Rutas requeridas | 56/56; ninguna ausente |
| Referencias locales | 12.309 revisadas; 1 incidencia |
| Referencias externas | 180 no consultadas en esta auditoría |
| Borradores legales | 8 |
| Autorización publicación / contacto | false / false |
| Archivos de evidencia referidos | SHA256SUMS, book-manifest.json, private-overlay.patch |

El manifiesto y auditoría se reciben por transcripción; no se ha recibido el archivo SHA256SUMS ni se ha verificado independientemente cada fichero de dist. No se declara auditoría de enlaces sin incidencias.

## Incidencia residual y reservas

- **PT5.1-R404-001:** desde `/404.html` se genera `/en/404/` y el destino no existe. Diagnóstico de fuente exacta: [StarlightHeader.astro](https://github.com/jcarmonabastida-pixel/TGCV/blob/766f526c17975f13880a4469a75f6b53644145c8/web/src/components/layout/StarlightHeader.astro) calcula pares de rutas por slug sin distinguir la página de error. La ausencia está verificada por auditoría aportada. Propuesta: diferir a preparación de publicación, utilizar destinos seguros existentes (por ejemplo Home del idioma elegido) en el 404 y comprobar ambos idiomas de forma focalizada en la futura candidata; no tocar ahora el SHA recibido. No afecta al conjunto de 56 rutas requeridas.
- Mantener borradores legales R02–R09, datos jurídicos y de contacto pendientes, contacto no activado, publicación no autorizada. Mantener separación entre vista privada y artefacto publicable.
- Conservar reservas de accesibilidad humana (contraste manual, tecnologías asistivas y dispositivos físicos), seguridad/dependencias (avisos npm audit pendientes de evaluación), SEO/rendimiento de producción, referencias externas no verificadas en esta auditoría y condiciones de independencia organizativa e infraestructura de publicación según Plan Maestro. Sin inferir cumplimiento integral por la revisión privada.
- Promoción a `main` y despliegue necesitan decisión separada. No efectuar todavía.

## Propuesta de decisión

Aceptar PT5.1 y autorizar cierre F5/desarrollo con reservas anteriores, integración fast-forward al candidato exacto en `web/integration-current-001`, y sincronización TRACK, sin publicación, sin main y sin nuevos ciclos acumulativos. Pendiente de autorización expresa. Las reservas se trasladan a la preparación de publicación, no se declaran resueltas.


**PT5.1-CLOSE-001 (2026-12-23):** Dirección responde «Sí» y autoriza aceptación de PT5.1 y cierre F5 con reservas, integración definitiva y sincronización TRACK, sin nuevos ciclos QA ni promoción a main. Candidato [766f526c17975f13880a4469a75f6b53644145c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/766f526c17975f13880a4469a75f6b53644145c8) integrado por fast-forward no forzado en `web/integration-current-001` (13 commits, 54 archivos, 0 divergencias, identidad remota 0/0 posterior). Main intacta en d717c36831c7a203ec7cdc15c79bc23351f36e63, verificado 0/0. Manifiesto y reservas de [recepción](https://github.com/jcarmonabastida-pixel/TGCV/blob/d9d80619bbf8be52447dd900856805fc980dba04/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-REC-001.md) aceptados; PT5.1-R404-001 y restantes reservas pasan a preparación de publicación. Publicación/contacto/Libro no autorizados. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-CLOSE-001.md). TRACK se sincronizará por procedimiento canónico para reflejar 46/46 WP aceptados y cerrados, no disponibilidad pública.
