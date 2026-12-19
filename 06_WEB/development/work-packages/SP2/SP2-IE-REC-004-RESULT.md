# SP2-IE-REC-004-RESULT · Recepción parcial y diagnóstico HTML

**Fecha:** 2026-12-19. [Run 50503372111](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50503372111), intento 1, job 155831409947, conclusión failure en modalidad book-fidelity, SHA exacto 9a504e758a04a8bfa13287ce2cad165267ded381. **No aceptación; IE.4 continúa En QA.** [Alcance](SP2-IE-REC-004.md) · [Inicio QA](SP2-IE-REC-004-QA.md).

## Evidencia recibida

- [Artefacto original](./evidence/SP2-IE-REC-004-50503372111.zip) ID 17315084522, 97 281 bytes, SHA-256 `c033a20e6606d136dd1ee9e9ad9262c6aff0470ae8c5c09dc8fe34116cf41fd0`, blob Git `c73c477a3ae577d3658e34f1f7726a55f34bb2f3`; 12 miembros, CRC ZIP correcto. Se recibieron y examinaron los informes, logs y manifiesto; no contiene bytes de HTML, corpus ni archivo de expectativas de texto.
- 31/31 contratos book-sync PASS. PASS_STATIC: 100 documentos/50 pares, 89 pares SVG, 376/376 salidas cotejadas, 604 referencias resueltas + 20 narrativas preservadas + 36 externas. Los 472 registros de manifiesto (incluidas huellas de todos los derivados) son **idénticos** al manifiesto REC-003 `9411cc0` custodiado; único cambio de revisión técnica, no de contenido. Manifest SHA-256 `c2c6bbded3bf8fc8a1e599d762df4504d2e186a2ae69f9d80e2613af811e92d9`.
- 20 páginas derivadas con inventarios esperados: 8 expresiones MathML/TeX, 70 tablas, 178 figuras y 316 anclas. Estos son recuentos de expectativas, no de HTML verificado.
- Chromium: 6/6 PASS, 4 combinaciones idioma/tema, 89 figuras por combinación en 7 rutas y 35 comprobaciones de tamaño por combinación (140 en total); 2 comprobaciones de tema de sistema. Sin desbordamiento de documento ni fallo de foco/alternativas no vacías en las comprobaciones dirigidas. Inventario SVG: 178 originales y variantes, 22 con rellenos claros residuales; revisar contraste perceptual, no afirmar fallo por ese indicador.
- **STOP HTML:** `Fidelity: images and alternative text /en/library/book/part-01/ch-01/`. El comparador original era fail-fast y el informe no identifica figura, campo o diferencia exacta. La etapa de navegador comprueba alternativas no vacías, no identidad textual. No inferir causa, pérdida editorial, error de detector o equivalencia por PASS previo. No se declaran PASS los controles pendientes 02/03/05/06 por resultados parciales; matriz conserva 10/4/1 y reservas hasta dictamen.

## Diagnóstico focalizado REC-004-COR-001

Candidato [5956572075d0fc5111b718cd3e0849745403aea1](https://github.com/jcarmonabastida-pixel/TGCV/commit/5956572075d0fc5111b718cd3e0849745403aea1) en web/sp2-ie-rec-004, 1 commit encima del candidato anterior; exactamente dos archivos (fidelity-audit.mjs y workflow). Agregar modalidad book-fidelity-html: instalar dependencias bloqueadas, regenerar staging (para identidad y expectativas), build preview una vez y cotejo HTML de todas las 20 páginas. No se repiten 31 contratos ni 6 pruebas de navegador: no cambian generador, navegador, estilos, configuración ni contenidos. Comparaciones de destinos, textos alternativos, celdas, expresiones y anclas conservan criterio exacto; se sustituyen errores fail-fast por inventario de todas las discrepancias con ubicación/índices, huellas, longitudes, primer código Unicode diferente y señales de equivalencia de blancos/NFC exclusivamente diagnósticas. STOP si existe cualquier diferencia. No subir expectativas ni HTML. No se supone ni declara corregida la causa hasta obtener evidencias. Sintaxis Node, YAML y bash -n PASS; ejecución real pendiente GH Actions.

```bash
gh workflow run tgcv-web-browser-validation.yml \
  --repo jcarmonabastida-pixel/TGCV \
  --ref web/sp2-ie-rec-004 \
  -f candidate_branch=web/sp2-ie-rec-004 \
  -f candidate_sha=5956572075d0fc5111b718cd3e0849745403aea1 \
  -f mode=book-fidelity-html
```

Recepción: comprobar SHA exacto, comparar manifiesto con el run recibido y revisar informe HTML completo, resolver discrepancias justificadamente sin modificar significado editorial. Después revisión visual humana focalizada, decisión de Dirección y cierre. Sin promoción, publicación, modificación editorial, main, integración acumulativa ni gasto adicional.

**TRACK:** conservar En QA, registrar el resultado parcial y nueva siguiente actuación mediante DEC-WEB-TRACK-007 (evento de seguimiento sin cambio de estado, únicamente IE.4). No reabrir IE.1/2/3/5 ni certificar cierre.
