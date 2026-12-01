# C10-S — Comparación post-hoc de variantes de recentrado Tier A

**Audit ID:** C10S-NESTED-MR-RECENTERING-COMPARISON-AUDIT-001  
**Fecha:** 2026-11-29  
**Estado:** POST_HOC_COMPARISON_COMPLETE / RECENTERING_VARIANTS_NOT_VALIDATED / TIER_A_GLOBAL_NOT_VALIDATED / NO_METHOD_CHANGE  
**Alcance:** exclusivamente los 8.000 registros originales de Tier A; sin simulaciones, nuevos datasets ni remuestreos.

## 1. Autorización y procedencia

- Repositorio: `jcarmonabastida-pixel/TGCV`
- Run original: `46104676103`
- Artifact ID: `15246882314`
- Artifact: `c10s-nested-mr-validation-6406d22ab5d94ca4db05bdd37cef5d5b37b39dc7-A`
- SHA-256 ZIP recalculado: `dfd0c0ebbc5a567db92328015762905b37a6dcc07b3014151e264103f7c5c20a`
- SHA-256 publicado por GitHub: coincide exactamente.
- Código original: `6406d22ab5d94ca4db05bdd37cef5d5b37b39dc7`
- Blob revisado del bootstrap: `03_EXPERIMENTS/C10-S/harness/theta_a_nested_mc_precision.py`, SHA `e009ff1a95eef58ed746e2b8d47e5b19c9c503e8`
- Método: `TGCV_NESTED_MR_BOOTSTRAP` v1.2.
- Protocolo: `C10S-NESTED-MR-BOOTSTRAP-VALIDATION-001` v002.
- Autorización: confirmación explícita del usuario en esta conversación para comparar las variantes recentradas exclusivamente sobre los registros Tier A existentes.

## 2. Integridad del artefacto

**PASS.**

- ZIP legible, con 19 archivos.
- Los 18 hashes internos de `SHA256SUMS.txt` coinciden con el contenido de cada archivo.
- Ocho ficheros JSONL, exactamente 1.000 registros por celda (8.000 en total).
- Índices `replicate_index` completos y únicos de 0 a 999 en cada celda.
- 8.000 semillas de dataset únicas y 8.000 semillas bootstrap únicas.
- Todos los registros identifican el run, el commit de código y el hash de protocolo originales.
- Los 1.000 remuestreos declarados por registro son válidos.
- Todos los estimadores, verdades y extremos de intervalo necesarios son finitos.
- Los 16 recuentos de cobertura percentil originales se reconciliaron con los ocho archivos summary: coincidencia exacta.

No se filtraron registros. Se conservaron estimaciones y extremos negativos de `between_raw`.

## 3. Variantes comparadas

Para cada registro se conservaron los límites percentiles originales `[L,U]` y se calcularon dos traslaciones, según el diseño analítico v001:

- **W — within:** `c_W = estimate_within / R`; límites ajustados `[L+c_W, U+c_W]`.
- **B — between_raw:** `c_B = (estimate_between_raw + estimate_within/R)/M − estimate_within/R`; límites ajustados `[L+c_B, U+c_B]`.

Como comparador histórico se recalculó el intervalo básico/reflejado: `[2 × estimate − U, 2 × estimate − L]`.

Cada corrección se aplicó solamente a su componente correspondiente: W a `within_ms` y B a `between_raw`. La cobertura se evaluó frente a la verdad analítica del registro.

Se mantuvo la regla v002 por celda y componente: cobertura empírica entre 0,93 y 0,97, y el intervalo Wilson bilateral del 95% debe contener 0,95. No se modificó esa regla.

## 4. Resultados por celda y componente

Coberturas expresadas en porcentaje. Para recentrado se muestra además el intervalo Wilson del 95%. PASS/FAIL aplica conjuntamente las dos condiciones v002.

| Celda | Componente | Percentil v1.2 | Recentrado | Wilson recentrado | Básico | Recentrado |
|---|---|---:|---:|---:|---:|---|
| F1 balanced M10/R5 | within | 84,0 | 93,0 | 91,2–94,4 | 91,3 | FAIL |
| F1 balanced M10/R5 | between_raw | 93,8 | 89,4 | 87,3–91,2 | 79,4 | FAIL |
| F1 balanced M30/R20 | within | 94,9 | 98,5 | 97,5–99,1 | 97,2 | FAIL |
| F1 balanced M30/R20 | between_raw | 90,7 | 89,0 | 86,9–90,8 | 85,6 | FAIL |
| F1 high-between M10/R5 | within | 84,3 | 92,7 | 90,9–94,2 | 89,8 | FAIL |
| F1 high-between M10/R5 | between_raw | 80,1 | 81,6 | 79,1–83,9 | 78,7 | FAIL |
| F1 high-between M30/R20 | within | 93,8 | 98,6 | 97,7–99,2 | 97,5 | FAIL |
| F1 high-between M30/R20 | between_raw | 86,5 | 87,7 | 85,5–89,6 | 86,4 | FAIL |
| F1 low-between M10/R5 | within | 79,9 | 92,0 | 90,2–93,5 | 91,1 | FAIL |
| F1 low-between M10/R5 | between_raw | 98,2 | 99,7 | 99,1–99,9 | 68,7 | FAIL |
| F1 low-between M30/R20 | within | 95,5 | 98,6 | 97,7–99,2 | 97,2 | FAIL |
| F1 low-between M30/R20 | between_raw | 87,8 | 98,9 | 98,0–99,4 | 62,9 | FAIL |
| F5 beta22 M10/R5 | within | 94,2 | 96,7 | 95,4–97,6 | 76,6 | FAIL |
| F5 beta22 M10/R5 | between_raw | 98,7 | 97,7 | 96,6–98,5 | 76,9 | FAIL |
| F5 beta22 M30/R20 | within | 91,8 | 95,5 | 94,0–96,6 | 83,1 | PASS |
| F5 beta22 M30/R20 | between_raw | 95,4 | 94,9 | 93,4–96,1 | 84,9 | PASS |

### Resumen de aceptación

| Variante | Comparaciones que pasan v002 |
|---|---:|
| Percentil v1.2 original | 6/16 |
| Recentramiento W/B | 2/16 |
| Básico/reflejado | 0/16 |

Las dos comparaciones que pasan tras recentrar son las dos componentes de F5 beta22 M30/R20. Ninguna de las ocho comparaciones F1 pasa. El percentil original conserva sus seis PASS históricos; la corrección no los preserva todos.

## 5. Transiciones pareadas de cobertura

Las transiciones se calcularon emparejando cada registro por `replicate_index`.

| Componente | Variante | Pierden cobertura | Ganan cobertura | Cambio neto de cubiertos |
|---|---|---:|---:|---:|
| within | Recentrado W | 74 | 546 | +472 |
| between_raw | Recentrado B | 134 | 211 | +77 |
| within | Básico | 629 | 683 | +54 |
| between_raw | Básico | 1.297 | 220 | −1.077 |

El recentrado W aumenta la cobertura empírica en las ocho celdas, pero en varias la lleva por encima del límite superior v002 (97%); en otras sigue por debajo del rango. El aumento global no equivale a calibración.

El recentrado B presenta un efecto heterogéneo. En particular, F1 low-between M30/R20 pasa de 87,8% a 98,9%, una sobrecorrección clara. En otras celdas la cobertura apenas cambia o disminuye. No aparece un comportamiento estable entre las ocho fixtures.

El intervalo básico vuelve a mostrar un deterioro marcado de `between_raw`, coherente con la auditoría anterior.

## 6. Invariantes y límites de la comparación

- Las dos variantes recentradas son traslaciones aditivas; la anchura del intervalo permanece inalterada hasta precisión de máquina en los 16 pares celda/componente.
- El intervalo básico también conserva la anchura, como ya se había verificado en la auditoría anterior.
- No se truncaron límites ni estimadores negativos de `between_raw`.
- No se alteraron los estimadores puntuales, los datos, las semillas, las réplicas bootstrap, el método v1.2, el protocolo v002 ni el código.
- La comparación evalúa cobertura sobre las mismas ocho fixtures que motivaron el diseño. No constituye validación independiente ni permite elegir una corrección por ajuste a Tier A.
- La traslación corrige el desplazamiento condicional algebraico propuesto, pero no la forma, dispersión, colas ni otras propiedades de las distribuciones bootstrap.

## 7. Dictamen

**Las variantes de recentrado W y B no quedan validadas por Tier A.** Aunque W mejora la cobertura empírica de `within` en las ocho celdas, solo una comparación within pasa la regla v002; B tampoco produce una calibración consistente. En conjunto, únicamente 2 de 16 comparaciones pasan, frente a 6 de 16 con el percentil v1.2 original.

El resultado no demuestra que la identidad algebraica de recentrado sea incorrecta. Demuestra que centrar la distribución bootstrap en el estimador observado no basta para obtener cobertura nominal en estas fixtures. La anchura y la forma permanecen intactas, por lo que la falta de calibración restante no puede atribuirse al desplazamiento de centro exclusivamente.

**Disposición:** `RECENTERING_W_NOT_VALIDATED` / `RECENTERING_B_NOT_VALIDATED` / `BASIC_NOT_VALIDATED` / `TIER_A_GLOBAL_NOT_VALIDATED` / `NO_METHOD_CHANGE`.

No se selecciona una variante sustituta. El percentil v1.2 permanece como referencia histórica, sin elevar su estado de validación global. Tier B y la ejecución científica C10-S siguen sin autorización y no se han ejecutado.

**Siguiente operación metodológica recomendada:** no seguir probando traslaciones sobre Tier A. Revisar la distribución bootstrap y la construcción de cuantiles, por separado para `within` y `between_raw`, y definir una hipótesis de calibración que pueda evaluarse en evidencia independiente antes de cualquier cambio de método.
