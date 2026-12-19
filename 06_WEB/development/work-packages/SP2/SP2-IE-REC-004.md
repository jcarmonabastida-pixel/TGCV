# SP2-IE-REC-004 · Candidato de cotejo de fidelidad editorial y visual

**Fecha:** 2026-12-19. Dirección solicita continuar tras [SP2-IE-CLOSE-002](SP2-IE-CLOSE-002.md), dentro del mandato autorizado [PT2.4-IMPL-001](../EXEC-003/PT2.4-IMPL-001.md). IE.4 permanece abierto; no aceptación ni integración. [Saneamiento de matriz y contrato en preflight](SP2-IE-REC-004-PREFLIGHT.md): recuperación verificada de cuatro IDs/criterios perdidos en CSV; ningún cambio de dictamen.

## Bases y candidato

- Editorial fijo 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f; técnica acumulativa 9411cc0fc454e60a597cbf3abd3ce16976698d6c. Candidato aislado [9a504e758a04a8bfa13287ce2cad165267ded381](https://github.com/jcarmonabastida-pixel/TGCV/commit/9a504e758a04a8bfa13287ce2cad165267ded381), web/sp2-ie-rec-004, comparación independiente 1 commit delante, 0 detrás, exactamente tres archivos: scripts/book-sync/fidelity-audit.mjs, tests/book/fidelity.spec.ts (ambos bajo web/) y workflow registrado .github/workflows/tgcv-web-browser-validation.yml.
- Solo auditoría y modalidad QA book-fidelity, no cambios de corpus, generador, estilos, configuración, dependencias, main, rama acumulativa, originales ni disponibilidad del Libro. Previsualización aislada, no promoción ni publicación, 0 créditos adicionales.
- Se reutiliza QA histórica de 90 E2E/36 a11y, tres motores/tres tamaños, revisión humana 7/7 y REC-003 (31 contratos, build autónomo 24 rutas y 2 smoke ES/EN, derivados históricos idénticos). No atribuir esas cifras al nuevo SHA. Figuras históricas en detalle CH1, no cobertura total. No repetir matriz completa ni reabrir cierres.

## Comprobaciones focalizadas propuestas

| Control | Prueba del candidato y límite |
|---|---|
| 02 · Fidelidad | 100 Markdown admitidos: partición de segmentos originales con solo ediciones autorizadas de destinos y anclas, compare íntegro de capítulos/síntesis y cuerpos de glosario, encabezados, énfasis, fórmulas, datos, pies, reservas, ejercicios y soluciones. 2 apéndices bibliográficos adicionales y citas CH6 cotejadas con sus blobs/revisión y registros aprobados. No invocar renderizador como oráculo. Se conserva texto fuente; no se certifica corrección científica ni traducción. |
| 03 · ES/EN | 50 pares de documentos, anclas numeradas en 56 secciones por idioma, 43 pares de términos, 35 referencias por idioma, 89 pares SVG; comprobar rutas y anclas explícitas en HTML, no inferir equivalencia semántica de traducción por número. |
| 05 · SVG | 178 originales idénticos por SHA y 178 dark: solo tokens fill/stroke aprobados; resto de bytes intactos; inventario de pintura residual; todas las figuras de seis capítulos en claro/oscuro con alt y carga real, 89 por idioma por tema, cinco tamaños. La comprobación de tokens, carga y reflujo no demuestra contraste instrumental ni lectura visual completa. Revisión humana focalizada pendiente. |
| 06 · Matemática y tablas | Cotejo de secuencia de expresiones TeX con anotaciones MathML, ausencia de errores KaTeX, tablas GFM e HTML celda a celda y encabezados semánticos; navegación/foco de tablas desbordadas con soluciones desplegadas. Fórmulas Unicode se conservan en bytes del cuerpo; no afirmar que toda notación sea KaTeX. |

Job único book-fidelity: una instalación del checkout y otra del preview; 31 contratos existentes; una generación admitida con oráculo vigente, manifiesto, auditoría de staging independiente del renderizador, inventario SVG previo, preview detached, build una vez por Playwright, seis pruebas dirigidas Chromium escritorio (cuatro combinaciones idioma/tema, recorrido de 7 rutas en cinco viewports 1920×1080, 1440×900, 1152×900, 768×1024, 390×844; dos comprobaciones de tema de sistema). Auditoría HTML separada incluso si falla prueba interactiva y existe dist. Los informes solo contienen inventarios, identificadores, huellas, recuentos y diagnóstico; archivo de expectativas con texto se conserva exclusivamente en runner, no se suben derivados ni capturas. No nueva certificación WCAG, traducción, contraste perceptual, dispositivos físicos ni matriz de motores; se delimitarán reservas a partir de resultados y revisión humana.

**Local efectivamente comprobado:** Node --check módulo de auditoría e inspección sintáctica de JS equivalente a la prueba TS, YAML y bash -n de todos los pasos nuevos. No se ejecutó el corpus ni se instalaron dependencias localmente (Node 24.24.0, runtime no de aceptación); prueba de tipos, contratos reales, build y navegador pendientes GH Actions. Los controles 02/03/05/06 conservan parcial; matriz corregida 10 acreditado_preview, 4 parcial, 1 F5. No PASS anticipado.

## Ejecución autorizada

```bash
gh workflow run tgcv-web-browser-validation.yml \
  --repo jcarmonabastida-pixel/TGCV \
  --ref web/sp2-ie-rec-004 \
  -f candidate_branch=web/sp2-ie-rec-004 \
  -f candidate_sha=9a504e758a04a8bfa13287ce2cad165267ded381 \
  -f mode=book-fidelity
```

Recepción: comprobar SHA exacto, logs, manifiesto y comparación histórica, informes estático/HTML, inventario SVG y datos de navegador. Si falla, diagnóstico focalizado sin editar originales ni corregir significado científico. Completar revisión humana y reservas antes de decisión explícita de Dirección. TRACK IE.4 de Pendiente a En ejecución, no en QA hasta lanzamiento confirmado ni aceptación hasta decisión expresa. Ningún otro WP cambia.

## Recepción y sincronización TRACK · PASS

[Corte atómico 751a1d6830c20da8a2118cbded0f45e91cd6852c](https://github.com/jcarmonabastida-pixel/TGCV/commit/751a1d6830c20da8a2118cbded0f45e91cd6852c), exclusivamente cuatro productos. check (183), apply con huella inicial fijada y check (184); prefijo histórico idéntico, únicamente IE.4 de Pendiente a En ejecución. Recuperación independiente por SHA de track.py y cuatro productos, coincidencia byte a byte, check PASS. **46 WP, 184 registros, 38 cerrados, F2 10/13, 4 pendientes, 1 en ejecución, 3 autorizados, cero en QA y pendiente de aceptación.** [Visor público](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) comprobado sincronizado en revisión exacta 751a1d6830c20da8a2118cbded0f45e91cd6852c; IE.4 en ejecución, histórico 184 resultados y transición confirmada, descarga «Huella verificada · 751a1d68». Sin redepliegue del visor. Huellas:

- WP-HISTORY.csv: `d11890a18030804ed4ad2c53f4e0636fb9911cc9a3bba688d42adf6e5b8e5aaa`
- WP-STATUS.csv: `32aad327b9740bf3b31cebb7d49f801f90eb70321e15b15088e19c5ae2969b2f`
- TGCV-WEB-TRACK-001.xlsx: `873b49c7dc635bf0888dc7f9d54a5f60d8a484d9109e3fde9cfdd42bf1df1a31`
- TRACK-VIEW.json: `ca8ffb9bdb0be6e495cd93e00829b093aaf73eaf951d42e0cbad431a1a81e1fd`

La revisión del visor corresponde al commit de TRACK-VIEW.json, no al presente registro documental. Siguiente: lanzamiento y recepción de QA sobre candidato exacto.
