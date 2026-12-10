# TV-ILLUSTRATION-VALIDATION-001 · V01–V10 · Revisión independiente del candidato

**Fecha:** 2026-12-10  
**Dictamen:** **TRANSFERENCIA E INTEGRIDAD PASS; REVISIÓN ESTÁTICA FAVORABLE CON DOS OBSERVACIONES DE ADOPCIÓN PENDIENTES.**  
**Fuente canónica:** `jcarmonabastida-pixel/TGCV`, `strategy/transformational-value-learning`. **Candidato no integrado.**

## 1. Procedencia y recepción

- Repositorio privado de intercambio: [TGCV-Exchange](https://github.com/jcarmonabastida-pixel/TGCV-Exchange).
- Commit exacto de entrega: [`bcbfa00410cd56541bd4117e21fd409fdc895713`](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/bcbfa00410cd56541bd4117e21fd409fdc895713).
- [ZIP original](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/bcbfa00410cd56541bd4117e21fd409fdc895713/BOOK/CH06/TV-ILLUSTRATION-VALIDATOR-V01-V10/TV-ILLUSTRATION-VALIDATOR-V01-V10.zip) · [manifiesto](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/bcbfa00410cd56541bd4117e21fd409fdc895713/BOOK/CH06/TV-ILLUSTRATION-VALIDATOR-V01-V10/TRANSFER_MANIFEST.json).
- ZIP recuperado en Base64 mediante conector GitHub, decodificado y comprobado de forma independiente: **547392 bytes** y SHA-256 **`e1ce29af361c33ecc78356cd4d4c00fb1be0f639554b56872c7a28735d99cb9a`**, coincidencia exacta con el manifiesto.
- Archivo ZIP descomprimido en memoria: **22 ficheros**, entradas válidas, comprobación CRC-32 **22/22**, y sumas SHA-256 declaradas en `SHA256SUMS` **21/21 PASS** (el fichero de sumas no se incluye a sí mismo).
- GitHub registra exactamente dos archivos añadidos en ese commit: ZIP y manifiesto; consulta de runs por `push` del commit: **0**. Repo privado y rama principal `main` comprobados. El ajuste administrativo de Actions sigue sujeto a confirmación previa de Dirección T03/T04, no se ha podido releer directamente.
- Origen declarado: checkout editorial **`991f1514e407ea9cc2a9d2c8369d90eb8e096cd5`**, registro de autorización `9bb2f386cc6eb018f3dde6c5834c61ff2fbdc682`.

## 2. Revisión del paquete

Se extrajeron y examinaron `INFORME.md`, `candidate/validate.py`, `candidate/provision.py`, `candidate/workflow.template.yml`, `candidate/requirements-render.txt`, `regression.py`, `evidence/regression.log`, `evidence/environment.json` y el manifiesto de prueba focalizada. No se ejecutó código extraído del ZIP.

| Unidad | Resultado atribuido al productor y contraste independiente |
| --- | --- |
| V01 | **PASS local informado**: sustitución por `rsvg-convert` 2.60.0; SVG 6.1 ES/EN según manifiesto, sin nueva ejecución independiente. |
| V02 | **PASS local informado; hospedado pendiente**: binario librsvg Debian 13, fuentes TTF IBM oficiales y Pillow fijados por hashes; librerías dinámicas del sistema registradas, pero no reproducidas en Ubuntu 24.04. |
| V03 | **PASS local informado**: archivos Regular 400, Medium 500, SemiBold 600 y rasteres distintos; la implementación verifica selección efectiva mediante traza y hashes. |
| V04 | **Favorable estático**: identidad Git, inventario, XML restrictivo y distinción base/candidato. Inspección preliminar independiente de etiquetas y nombres de atributos de los **66 SVG originales** (`TV-DIA-013` a `045`, ES/EN, base indicada): sin vocabulario fuera de la lista permitida. Esto NO equivale a ejecución de `safe_svg`, prueba de atributos-valores ni renderizado de 66 archivos. |
| V05 | **Favorable estático**: staging, directorio nuevo, inventario de salida y fallo explícito, sin reejecución independiente. |
| V06 | **Favorable estático**: composición alfa sobre blanco con `Image.alpha_composite`; regresión sintética PASS según log, no reejecutada. |
| V07 | **Favorable estático**: manifiesto v2 con hashes, revisiones, fuentes, versiones, pares y `visual_review: pending`. |
| V08 | **PASS estático informado, hospedado pendiente**: plantilla fuera de `.github/workflows`, lectura, runner Ubuntu 24.04, límites y artefacto temporal; sin activación. |
| V09 | **18/18 PASS según log íntegro incluido y validado por SHA**; pruebas positivas/negativas relevantes, pero no ejecutadas de nuevo en el entorno independiente. |
| V10 | **PASS de intercambio**: commit, bytes, CRC, sumas y manifiesto comprobados directamente. |

### Observación O1 · Numeración en rangos parciales — corregir antes de declarar reutilización general

En `candidate/validate.py`, `generate` utiliza `enumerate(range(args.first_id, args.last_id + 1), 1)` y produce `label = f"{args.chapter}.{index:02d}"`. Si se valida únicamente `--chapter 6 --first-id 14 --last-id 14`, el artefacto se denominará `6.01` aunque `TV-DIA-014` corresponde a la figura 6.2. La parametrización sirve para el rango completo que comienza en 013 y para la prueba 6.1, pero no conserva el número editorial en cualquier subconjunto. **Añadir mapeo explícito de ID→número de figura procedente de datos autorizados, o parámetro de inicio numérico verificado**, con regresión de subconjunto no inicial y de capítulos diferentes. No inferir el número a partir del primer ID de cada ejecución.

### Observación O2 · Entorno hospedado y librerías dinámicas — gate antes de adoptar

`candidate/provision.py` descarga y extrae solo el ejecutable de `librsvg2-bin` 2.60.0 empaquetado para **Debian 13**. El manifiesto de la prueba lista librerías dinámicas del entorno Debian de Codex; el workflow propone **Ubuntu 24.04**. Las versiones y la resolución del backend en el runner hospedado no están acreditadas. La verificación del SHA del ejecutable por sí sola no acredita compatibilidad del enlace dinámico ni reproducción del render. Se necesita comprobación `--version`, dependencia cargada/compatibilidad, selección tipográfica 400/500/600, PNG focalizado y hashes en Ubuntu 24.04, sin mezclar librerías incompatibles ni ampliar permisos implícitamente. Consulta técnica: [Debian librsvg2-bin](https://packages.debian.org/trixie/librsvg2-bin) y [Ubuntu noble-updates](https://packages.ubuntu.com/source/noble-updates/libs/). **No se afirma que falle: el resultado es pendiente de prueba.**

### Observaciones de alcance y aceptación

- La revisión parcial de atributos de 66 SVG no incluye comprobación tipográfica efectiva, exactitud lingüística, recortes ni solapamientos: permanecen 0/66 renderizados en el control completo de capítulo.
- El manifiesto focalizado registra `visual_review: pending`, de forma coherente con la separación técnica/editorial.
- La plantilla permanece inactiva. Su ejecución requiere autorización específica; la activación del workflow desde la rama principal requiere decisión independiente. No modificar `main`.
- El programa de regresión y las salidas pueden someterse a una prueba independiente, pero el resultado 18/18 actualmente procede del log firmado por integridad del productor, no de una reejecución en este chat.

## 3. Dictamen y transición

**APTO PARA CORRECCIÓN FOCALIZADA Y PREPARACIÓN DE UNA PRUEBA DE COMPATIBILIDAD HOSPEDADA; NO APTO AÚN PARA ADOPCIÓN GLOBAL COMO VALIDADOR REUTILIZABLE NI PARA CIERRE DEL CONTROL 5.**

Próximos gates: (1) resolver O1 y añadir regresión para un subconjunto no inicial; (2) demostrar equivalencia del backend y fuentes en Ubuntu 24.04 sin ampliar permisos, mediante ejecución autorizada; (3) revisar nuevamente el candidato final y autorizar explícitamente su integración; (4) ejecutar e inspeccionar 66 SVG y 33 parejas; (5) validación técnica independiente y custodia seleccionada, seguida de cierre documentado.

```mermaid
flowchart TD
 A[Exchange: ZIP y 21 hashes PASS] --> B[Revisión independiente: estática favorable]
 B --> C[O1: corregir numeración de rangos parciales]
 B --> D[O2: demostrar compatibilidad Ubuntu 24.04]
 C --> E{Candidato final acreditado?}
 D --> E
 E -->|No| F[BLOCKED: no integrar]
 E -->|Sí| G[Revisión y autorización de integración]
 G --> H[Renderizar 66 SVG + 33 parejas]
 H --> I[Inspección editorial y validación independiente]
 I --> J[Dictamen y custodia de evidencias]
```

## Autorización de la iteración O1–O2

2026-12-10: Dirección autoriza expresamente la iteración O1–O2: corregir numeración editorial de subconjuntos mediante mapeo autorizado o parámetro de inicio verificado, añadir regresiones de subconjunto no inicial y otros capítulos; comprobar compatibilidad efectiva de librsvg y fuentes 400/500/600 en Ubuntu 24.04 aislado, con prueba focalizada y procedencia de dependencias. Si no existe entorno Ubuntu 24.04 autorizado, declarar O2 BLOCKED; no sustituir por Debian ni activar Actions. Entregar candidato, diff, pruebas y manifiesto por TGCV-Exchange en ruta nueva BOOK/CH06/TV-ILLUSTRATION-VALIDATOR-O1-O2/. Mantener base editorial 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 y candidato V01–V10 de Exchange bcbfa00410cd56541bd4117e21fd409fdc895713. No integración, main, ejecución completa de capítulo, ampliación de permisos ni cierre del control 5 autorizados.
