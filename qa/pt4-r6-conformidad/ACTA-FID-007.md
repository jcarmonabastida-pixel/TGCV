# R2-FID-007 · Correctivo de Puerta 2

**Estado** · Candidato remitido al cotejo de Dirección. La conformidad integral y la recepción definitiva corresponden a Dirección.

El candidato continúa en `web/pt4-demostrador-integrado-r6-conformidad`. SHA técnico `73faab19af383003c1e3f6503884669b607d59fc`, árbol `web` `99e39d02b0ae9c51ed53d288e18eea6d4fd5af8a` y árbol `.github` `19406d51a6c95dd9fc82062f57a3f38099f9e21d`. La base de entrega comprobada fue `10d1536116004a0df2d5b0b954d5517ba3d52f3f`. [Mandato fijado](https://github.com/jcarmonabastida-pixel/TGCV/blob/77a98cb9573e3f4e68245e7120b2d401076c781a/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-007-MANDATO-CORRECTIVO-FINAL-R6.md)

## Resultados

La enumeración TGCV sigue contando candidatas completas según el motor. Diamond muestra A → C como ruta del sistema hasta un estado intermedio cuando C es alcanzable en la variante. Se puede seleccionar y trasladar esa secuencia. El criterio original para las dos candidatas que terminan en D se conserva.

La intervención se abre desde la arista, el control de Variante y el inspector. Los accesos comparten vista previa y confirmación. El guardado de una sección de A8 conserva un borrador local del caso con su historial. Formalizar el aprendizaje sigue requiriendo las tres secciones. El resultado sintético deja editar fecha e incertidumbre y fija valor, unidad y procedencia desde la traza vigente.

Los 19 hallazgos y su relación con V00–V09 y C01–C12 figuran en la matriz. [Matriz de hallazgos](MATRIZ-FID-007.md)

## Verificación focalizada

Se ejecutaron 39 pruebas unitarias del demostrador. Astro completó la comprobación con 0 errores, 0 avisos y 5 indicaciones preexistentes. Se comprobó el lint de los archivos afectados.

El primer cotejo dio 6 resultados satisfactorios y 6 fallos. Entre los fallos, el resumen de comparación no reaparecía tras recuperar la sesión, la confirmación del editor de resultado podía quedar fuera del viewport y el flujo A8 quedó sin confirmar en tableta. Se conservaron los resultados con su SHA. [Run 51030584181](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51030584181) · [Artefacto del diagnóstico](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51030584181/artifacts/17535765481)

El segundo cotejo verificó la restauración de la comparación, la confirmación del resultado y el borrador A8. Pasaron 12 recorridos en Chromium en el SHA `87f13dc2f8ae46a8e9a1eeb8789fe34fab22892f`. El examen de las capturas detectó etiquetas recortadas en la navegación de tableta y acciones de Entrada demasiado anchas en escritorio. El ajuste posterior conserva los flujos funcionales, devuelve a los botones su ancho de contenido y comprueba la alineación y la legibilidad del rail. [Run 51031608208](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51031608208)

El siguiente cotejo conservó nueve resultados satisfactorios y tres fallos del control de anchura de la navegación en escritorio. La candidata posterior alinea los botones a la izquierda, restringe su ancho al rail y revisa el contenido de los controles visibles. [Run 51032609279](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51032609279) · [Artefacto del diagnóstico](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51032609279/artifacts/17536555670)

En el SHA técnico final pasaron los 12 recorridos focalizados de Chromium en escritorio 1440 × 900, tableta 768 × 1024 y móvil 390 × 844. Se reutilizó el boceto de referencia y se omitieron sus tres capturas repetidas. La prueba móvil usó tacto y teclado. El cotejo cubre el producto en español y tema claro. [Run 51033398155](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51033398155)

## Cotejo visual

Se conservaron 102 PNG del artefacto original del SHA final. El ZIP adjuntado por Dirección coincide byte a byte con la copia recuperada del conector de GitHub. Su SHA-256 es `7b3accecfb6d63e09843dfe6bacefafcdc46f21ae29df2dcca376deb5a3c1bae`. Las 27 parejas usan el boceto autorizado, blob `e8b4998438ea87fab00e6b28379e34812ef4efa6`, y las capturas del candidato. Incluyen el área visible, páginas completas y estados adicionales de interacción. [Capturas y estados](CAPTURAS-FID-007.md) · [Artefacto original](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51033398155/artifacts/17536436448)

Los botones de Entrada recuperan su ancho de contenido y quedan alineados. En tableta, las descripciones del escenario y «Ajustar» ya se ven por separado. A 768 px, el rótulo auxiliar «Etapas computacionales» ocupa tres líneas y parte la segunda palabra. Queda registrado como ajuste tipográfico localizado antes de la acumulativa. En móvil la cabecera de la web integrada conserva idioma, tema y menú. Los grafos, las métricas y los detalles siguen el orden de lectura de la página completa. [Experimentar en tableta](evidencia/fid-007/tablet/V03-candidato-viewport.png) · [Intervención en móvil](evidencia/fid-007/mobile/V03-candidato-edicion-completa.png)

## Revisión y capacidad

La lectura de admisión fue de 266 créditos, con 88 % de cuota de cinco horas y 9 % semanal. El techo adicional efectivo es de 150 créditos y la reserva protegida es de 110. La lectura no mide el consumo del mandato. La acumulativa final, incluidos los perfiles históricos de Firefox y WebKit y la reserva Q28 de Firefox ES escritorio y EN tableta, sigue pendiente de la conformidad expresa de Puerta 2.

[Procedimiento WSL con libro ES/EN PREVIEW_ONLY](WSL-FID-007.md) · [Guion humano ES/EN](REVISION-FID-007.md) · [Guía de uso ES](GUIA-FID-007-ES.md) · [User guide EN](GUIDE-FID-007-EN.md)
