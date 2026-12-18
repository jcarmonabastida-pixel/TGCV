# INC-WEB-INTEGRATION-001 · BOOK-QA-001

Fecha: 2026-12-18. Continuación de AUDIT-001/COR-002. No implica promoción ni publicación.

## Evidencia previa verificada
- Candidato COR-002: `8f2a99e161c1b25d4b3d4db636a4332c7ea6d283`, rama `web/integration-current-001`.
- [Run 50306004233](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50306004233): 999 E2E, 213 a11y, 29 Vitest, 122 contratos MOI, 22 contratos book-sync; total 1 385 PASS, 48 omisiones justificadas, cero fallos. Logs de los tres jobs inspeccionados.
- El build ordinario no genera el libro. El enlace desde Aprende solo es operativo en la previsualización que incorpora el resultado de PT2.4.

## Validación integrada del libro
- Modo `book` de `tgcv-web-browser-validation.yml`, workflow y candidato deben coincidir por SHA. Usar el commit editorial admitido `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`, sin editar fuentes.
- `sync.mjs --stage`: exigir determinismo PASS y validation PASS, respetar STOP y salida 1 deliberados; `preview.mjs`: exigir PREVIEW_ONLY y mismo SHA técnico. Generar en worktree independiente y conservar manifiesto, evidencias de diagnóstico y resultados de pruebas. No subir derivados editoriales al Git ni convertir la preview en publicación.
- Ejecutar unitarias/contratos una vez y todas las pruebas existentes E2E/a11y **sobre la preview integrada**, más pruebas específicas del libro en ES/EN, Chromium/Firefox/WebKit y tres viewports.
- Cobertura propia: CTA real de Aprende; portada, índice de seis capítulos/56 secciones; todos los 12 destinos por idioma; enlaces y anclas internos de contenido; búsqueda Pagefind y cambio de idioma; glosario de 43 conceptos; 35 referencias (17 apéndice + 18 capítulo 6); once ilustraciones del capítulo 1, temas claro/oscuro, visibilidad, zoom, foco y soluciones desplegables del capítulo 2. Axe sobre portada, índice, lectura y colecciones en ambos temas.
- No se ejecutan peticiones a destinos externos ni se acredita validación visual humana exhaustiva. Las nuevas pruebas pueden revelar defectos reales en la preview.
- Antes de consolidar base: verificar resultado remoto, analizar eventuales fallos sin eliminar cobertura, revisión visual/funcional humana de páginas estáticas, MOI, Playground y biblioteca completa. Resolver el procedimiento de entrega del libro para un futuro build publicable; no sustituir el CTA por la maqueta.
- Cambios limitados a workflow, configuraciones de test, nuevas pruebas y este expediente. Sin cambios de aplicación, contenido editorial ni main. Resultado previo no se extiende automáticamente al nuevo candidato.
