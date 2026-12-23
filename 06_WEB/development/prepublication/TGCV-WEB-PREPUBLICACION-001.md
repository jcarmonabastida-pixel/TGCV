# TGCV-WEB-PREPUBLICACION-001 · Plan de preparación de la publicación

**Versión:** v0.1 · **Fecha:** 2026-12-23 · **Estado:** propuesta de trabajo custodiada a petición de Dirección; pendiente de revisión y autorización de ejecución. No es autorización de publicación.

## 1. Contexto y línea base

El desarrollo de TGCV Web se encuentra aceptado y cerrado con reservas: 46/46 WP, 194 registros TRACK, F0–F5 cerradas. La web integrada completa ha sido comprobada por Dirección tras resolver el correctivo residual 404.

- Rama de integración: `web/integration-current-001`, [corte técnico 1781182c20b6317c3292edf1785756fc92e873e5](https://github.com/jcarmonabastida-pixel/TGCV/commit/1781182c20b6317c3292edf1785756fc92e873e5).
- Fuente documental: `strategy/tgcv-web-master`; [conformidad humana de la web completa](https://github.com/jcarmonabastida-pixel/TGCV/commit/58bed861367569162638091f118e972008dfb67e).
- [Acta de cierre PT5.1](../work-packages/EXEC-003/PT5.1/PT5.1-CLOSE-001.md) y [recepción integrada](../work-packages/EXEC-003/PT5.1/PT5.1-REC-001.md).
- [Reserva R404-001 resuelta](../work-packages/EXEC-003/PT5.1/PT5.1-R404-001.md).
- [TRACK sincronizado: 46/46 WP](https://github.com/jcarmonabastida-pixel/TGCV/commit/4f4a30034f72bd380f73159a85cb9c64e981bcc1).
- `main` no promovida en este corte; publicación y contacto no autorizados. Libro Parte I ES/EN en PREVIEW_ONLY, sin promoción editorial; Partes II/III excluidas. Corpus legal en borrador para revisión privada. Datos jurídicos y de contacto todavía no disponibles.

Esta etapa es independiente del alcance de desarrollo cerrado: no amplía ni reabre los 46 WP, no modifica TRACK ni presume el levantamiento de ninguna reserva. Los identificadores PRE son referencias de planificación de prepublicación, no nuevos WP aprobados.

## 2. Objetivo y criterios operativos

Preparar una candidata publicable, un procedimiento reproducible de despliegue y reversión y un expediente de decisión para Dirección, adelantando trabajos que no dependen de datos jurídicos ni de contacto.

1. Diagnosticar antes de intervenir: distinguir hallazgos confirmados, advertencias, restricciones y riesgos no evaluados.
2. Aprovechar evidencia ya obtenida; solicitar únicamente la evidencia faltante, no repetir matrices acumulativas por defecto.
3. No actualizar dependencias indiscriminadamente, ni emplear correcciones forzadas de npm. Justificar cada cambio y validar solo lo afectado.
4. Preservar el candidato aceptado y la trazabilidad; cualquier correctivo tendrá rama/corte identificable y autorización de integración.
5. Evitar consumo innecesario de créditos y seguimiento automatizado continuo. Dirección puede lanzar y consultar las ejecuciones; informes y decisiones se registran en GitHub. Codex no es obligatorio.
6. No activar contacto, habilitar legal para producción, promover Libro a distribución, promocionar main, contratar servicios, transferir dominios ni publicar sin las autorizaciones correspondientes. La vista privada y el artefacto publicable son distintos. No publicar el dist de revisión privada.

## 3. Actuaciones que pueden prepararse sin los datos pendientes

| Ref. | Actuación | Prioridad | Entregable / criterio de terminación |
|---|---|---|---|
| PRE-01 | Auditoría técnica de seguridad, dependencias y avisos de compilación | Alta | Inventario de avisos y alertas, alcance runtime/desarrollo, análisis de aplicabilidad, riesgos y propuesta de correctivos focalizados. Confrontar informes npm audit del corte exacto; distinguir deprecaciones y otros avisos de vulnerabilidades. |
| PRE-02 | SEO, metadatos, sitemap, indexación y paridad ES/EN | Alta | Inventario de títulos, descripciones, canonical/hreflang, rutas e indexabilidad, sitemap y robots; distinguir revisión privada de futura producción. Determinar qué puede verificarse localmente y qué depende del dominio final. |
| PRE-03 | Rendimiento y optimización de recursos | Alta | Baseline reproducible, páginas representativas, tamaños de recursos, imágenes, fuentes, scripts e índice de búsqueda; identificar cuellos de botella y correctivos justificados. Medición final en infraestructura real pendiente de disponer de ella. |
| PRE-04 | Accesibilidad y reservas acumuladas | Alta | Inventario de reservas pendientes, estrategia de verificación humana focalizada (contraste, teclado, foco, tecnologías asistivas y dispositivos físicos), evidencias existentes y resultados pendientes. No declarar certificación global sin evidencia. |
| PRE-05 | Infraestructura, hosting y dominio | Alta | Requisitos, alternativas, costes y condiciones a evaluar, decisión de ubicación/dominio y administración, HTTPS, DNS, configuración de seguridad, observabilidad, privacidad y mecanismo de despliegue. Mantener independencia organizativa exigida por el Plan Maestro. Sin contratación ni despliegue automático. |
| PRE-06 | Procedimiento de despliegue, promoción y reversión | Alta | Runbook reproducible: origen exacto del código y editorial, permisos, artefacto publicable, validación de gates, secretos fuera del repositorio, promoción a main, despliegue, comprobaciones y rollback. Ensayo solo si se autoriza; no crear/desplegar una release pública. |
| PRE-07 | Mantenimiento y actualización de contenidos | Media | Reconciliar procedimientos existentes (Libro, investigación, Lecturas, MOI, demostrador, legal y contacto), roles, revisión, publicación, evidencias, incidencias, backups y periodicidad. Evitar duplicar documentación canónica existente. |
| PRE-08 | Expediente final de autorización de publicación | Alta | Matriz de reservas y gates, manifiesto del artefacto publicable, comprobaciones proporcionales, decisiones, responsabilidades, acta de aceptación y autorización de publicación por Dirección. Puede prepararse el esquema mientras se esperan datos; no puede cerrarse sin resolver o delimitar y aceptar las condiciones pertinentes. |

Las referencias PRE no se lanzan por este documento: deberán acordarse alcance, evidencia y ejecución antes de cada actuación. PRE-01 es el primer lote recomendado. PRE-02 a PRE-04 constituyen el diagnóstico técnico complementario; PRE-05 y PRE-07 pueden prepararse en paralelo una vez delimitado el diagnóstico, y PRE-06 depende de las decisiones de infraestructura y del contrato de artefacto. PRE-08 se prepara desde el principio como expediente vivo y culmina al converger todas las condiciones.

## 4. Actuaciones condicionadas y puertas de decisión

| Actuación | Dependencia / condición | Situación |
|---|---|---|
| Formalización del corpus legal | Datos jurídicos definitivos, reservas R02–R09 y aprobación de condiciones | Bloqueada hasta información y autorización |
| Activación del formulario de contacto | Datos, canal de recepción, configuración y condiciones de privacidad | Bloqueada hasta información y autorización |
| Publicación del Libro | Autorización editorial específica y verificación de alcance/derechos; no confundir PREVIEW_ONLY con publicación | Puerta editorial independiente |
| Promoción a main | Aceptación de candidata publicable, procedimiento y autorización expresa | No autorizada |
| Publicación efectiva | Infraestructura, gates aceptados y autorización final de Dirección | No autorizada |

La candidata publicable deberá excluir cualquier contenido o función que carezca de autorización, según la decisión de alcance adoptada. No debe transformar una revisión privada en publicación por accidente. Las referencias externas no verificadas en la auditoría privada y las reservas de derechos, independencia organizativa e infraestructura se incorporarán al expediente PRE-08.

## 5. Secuencia propuesta

```mermaid
flowchart TD
    A["Desarrollo completado: 46/46 WP<br/>Web integrada conforme"] --> B["PRE-01 a PRE-04<br/>Diagnóstico técnico: seguridad, SEO, rendimiento y accesibilidad"]
    B --> C["Correctivos justificados<br/>Solo si se autorizan y con validación focalizada"]
    B --> D["PRE-05 y PRE-07<br/>Infraestructura y mantenimiento"]
    D --> E["PRE-06<br/>Procedimiento de promoción, despliegue y reversión"]
    L["Datos jurídicos y de contacto<br/>Pendientes; pueden avanzar en paralelo cuando estén disponibles"] --> F["Aprobación legal y decisión sobre contacto"]
    G["Puerta editorial del Libro<br/>Autorización específica o exclusión del alcance público"] --> H
    C --> H["PRE-08<br/>Candidata publicable, manifiesto y recepción"]
    E --> H
    F --> H
    H --> I["Autorización de Dirección"]
    I --> J["Promoción a main"]
    J --> K["Publicación y comprobaciones de servicio"]
    B -. "Preparar expediente desde el inicio" .-> H
```

**Lectura del diagrama:** el desarrollo está cerrado. El diagnóstico no obliga a modificar; si no existen correctivos justificados, se documenta expresamente. Infraestructura y mantenimiento pueden prepararse mientras se resuelven datos y puertas independientes. No hay paso automático desde recepción privada a publicación; cada condición se documenta, resuelve o delimita bajo autorización antes de avanzar.

## 6. Primer lote propuesto: PRE-01

Recuperar los informes existentes de la última compilación privada del candidato exacto, sin relanzar el build ni ejecutar pruebas:

- `private-manifest.json` y `link-audit.json`;
- `npm-audit.json` y `npm-audit-runtime.json`;
- avisos de compilación disponibles, y si procede el manifiesto del Libro y las decisiones técnicas anteriores.

Identificar dependencias directas y transitivas, diferencias entre desarrollo/runtime, explotación o exposición aplicable, versiones compatibles y acciones que requieran justificación. No interpretar automáticamente el recuento npm audit como vulnerabilidades explotables de la web publicada. Recoger cualquier resultado no disponible como pendiente; elaborar inventario y propuesta priorizada antes de autorizar cambios. Sin seguimiento continuo de runs ni Codex por defecto.

## 7. Control y reanudación

El documento queda custodiado para recuperar el trabajo cuando Dirección disponga de cuota y tiempo. Próximo paso: revisar esta propuesta y autorizar únicamente el diagnóstico PRE-01, si procede. Reutilizar la compilación privada y evidencia ya existentes; corroborar el SHA de integración antes de trabajar. Las decisiones de cada lote y sus resultados se añadirán a los documentos canónicos pertinentes, sin alterar los cierres históricos.

**Estado al depósito:** planificación propuesta; no se ha iniciado PRE-01 ni ningún otro lote, no se han lanzado pruebas, no se han modificado código, TRACK, main, corpus legal, contacto o infraestructura.
