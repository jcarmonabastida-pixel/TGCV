# PT2.6-AUDIT-005 · Licencias y diseño del Demostrador Integrado TGCV

Fecha 2026-12-19. Primera revisión documental; no aprobación de licencias. Fuentes canónicas EXEC-003/PT4.4/README.md, PT4.5/README.md, PT4.6/README.md, PT4.6/DEC-WEB-PT4.6-001.md, PT4.8/DEC-WEB-PT4.8-001.md y DEC-WEB-EXEC-PT4-001.md; TRACK. Diseño PT4-DESIGN-CLOSE-001 v0.8 fijado a d837910d8ca9595d716f7463a21eade5b775f054, expediente 71 archivos aún no inspeccionado íntegramente.

| Activo o mecanismo | Requisito de auditoría |
|---|---|
| Full Chain HTML/CSS/JS y Python referencia, corte d717c36831c7a203ec7cdc15c79bc23351f36e63 | Acreditar titularidad, licencia y permisos de adaptación/distribución; distinguir motor distribuido y referencia QA |
| VALUE, VCF/VSM, A1–A8, diagramas y metodología | Separar expresión documental, plantillas, implementación y derechos de terceros; decidir reutilización |
| Astro/TS, isla Svelte propuesta, SVG-first; D3/Cytoscape condicionales | Inventariar versiones y licencias reales al admitir dependencias; no afirmar instalación |
| Diamond, CLINIC ficticio, fixtures históricos/adversariales | Verificar procedencia y derechos de cada recurso; ficción no implica licencia abierta |
| JSON portable, expedientes, modelos, evidencia, resultados e informes | Distinguir licencia de formato/software de derechos sobre entradas y resultados; no apropiación automática de contenido visitante |
| IndexedDB cases/entities/computations/artifacts/history/packages/preferences | Actualizar privacidad y almacenamiento antes de activación; informar persistencia local, exportación, eliminación y límites; no afirmar ausencia futura de almacenamiento |
| Importación de entradas no confiables, hashes y replay | Condiciones de uso, seguridad y límites: integridad no autenticidad ni validación científica |
| Sin backend obligatorio, Worker condicionado a medición | No prometer ausencia de transmisión futura; reevaluar si cambia arquitectura |

PT4.4/5/6/8 aceptados con reservas; PT4.7/9/10 autorizados con lanzamiento diferido, PT4.11 pendiente. Separar software, documentación, datos, identidad y aportaciones. No fijar licencia propia sin decisión de Dirección ni confundir apertura científica con redistribución de originales. Pendiente inspeccionar expediente completo de 71 archivos, fuentes Full Chain/VALUE, licencias propias/ajenas y distribución efectiva del build. No modificar diseño congelado, implementación, TRACK ni main. Contacto inactivo.

## Auditoría de origen y manifiesto F4

Corte d717c36831c7a203ec7cdc15c79bc23351f36e63: LICENSE, LICENSE.md, prototypes/collective_toy/LICENSE y 05_ASSETS/Business_Translation/LICENSE devuelven 404. No equivale a búsqueda exhaustiva ni prueba de titularidad. Contrato TGCV_FULL_CHAIN_DEMONSTRATOR_CONTRACT_001.md sin declaración explícita de licencia localizada. VALUE_METHODOLOGY_LIFECYCLE_001.md v0.4 exige comprobar licencia y derechos antes de anunciar contribución/reutilización; licencia abierta, gobierno y propiedad intelectual pendientes. Manifiesto PT4.8 en d837910d8ca9595d716f7463a21eade5b775f054 recuperado: inventario con huellas de documentos, CSV, diagramas DOT/SVG/PNG, reproducciones páginas 062–101, fuente PDF y tres variantes L1. PROCEDENCIA.md acredita origen L1 DEC-WEB-ID-002, commit 209a48e2abae61c3faabf802959e6291f3acfd86, no licencia pública. Separar identidad de licencia general. Custodia y hashes no acreditan derechos. No se han leído todos los binarios ni verificado sus hashes independientemente. Pendiente inventario de avisos de licencia en fuentes, activos publicados y dependencias efectivamente distribuidas; decisión expresa sobre titularidad y licencias propias. Sin cambios de implementación ni TRACK.

## Arquitectura de licenciamiento propuesta

![Arquitectura de licenciamiento propuesta TGCV](PT2.6-LICENSING-ARCH-001.svg)

Cinco familias: conocimiento (teoría, investigación, libro); metodología (VALUE, modelos, plantillas); software (web, Playground, Demostrador); datos y evidencias (propios, terceros, usuarios); identidad (marca, logotipo, monograma). Propuesta de separación de regímenes, no selección ni aprobación de licencias. La exclusión de identidad de una licencia general es propuesta pendiente de decisión. Los derechos de terceros prevalecen sobre cualquier declaración general. Diagrama SVG autónomo custodiado junto al expediente; no modifica el diseño F4.
