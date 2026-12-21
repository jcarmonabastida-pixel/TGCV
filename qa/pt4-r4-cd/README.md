# Recepción técnica · R2-FID-004 v0.1

Rama `web/pt4-demostrador-integrado-r4-cd`. SHA técnico `080883f98846063b5338d477dd2a4cc9bde5dc2f`. El commit documental que contiene este expediente conserva los árboles web y de workflow de ese SHA. La [guía WSL](WSL.md) fija la revisión probada, las versiones Node.js/npm y el staging aislado del libro ES/EN en PREVIEW_ONLY.

| Corte | Alcance y evidencia |
|---|---|
| R | Reservas A+B verificadas en `b30343199c54d59c8799382d2f4e55c223bc9bbd`. [Control R](CONTROL-R.md) |
| C | Experiencia funcional y Q20 en `dd38d01c9e7021a6fcee116f5907be0b939958f7`. [Control C](CONTROL-C.md) |
| D | Diamond y CLINIC-001 guiados, dos walkthroughs Esencial y continuidad de sesión en `8de494ae84df586d569744e30abdf1de68b32e93`. [Control D](CONTROL-D.md) |
| E | Validación integrada y correctivos solicitados por Dirección. [Panel lateral](INC-R4-E-01.md) · [Entrada y caso propio](INC-R4-E-02-03.md) · [Copias y selector JSON](INC-R4-E-04.md) · [Validación exacta](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50764001009) |

El ensayo anterior al correctivo sobre `d480813433eef4f84a0c178789a5846781d01cf5` completó Chromium y WebKit. En Firefox se cerró la página durante dos comprobaciones Q28 EN. Se conserva el diagnóstico de esa ejecución en [metadatos](evidencias/E/actions-previo-correctivo.json). El [run intermedio 50758707615](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50758707615) pasó en los tres motores con el primer manejo del panel lateral.

El candidato incorpora recuperación explícita, identificación de expedientes y conservación del JSON seleccionado al cambiar el ancho. Las nueve pruebas focalizadas del SHA de recepción pasaron en Chromium. Firefox ejecuta las mismas reglas de axe en modo directo, con una aserción que comprueba la ausencia de marcos en el área auditada. El ajuste responde a cierres repetidos del renderer durante el cotejo parcial de axe en ese motor. [Control focalizado](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50763685565)

## Resultado acumulativo

| Motor | Resultado de la ejecución | Comprobaciones de las incidencias |
|---|---|---|
| Chromium | 159 pruebas aprobadas, junto con build y cotejo base/candidato | 9 de 9 |
| WebKit | 135 pruebas aprobadas | 9 de 9 |
| Firefox | 132 aprobadas y 3 cierres de página en Q28 EN en el intento 1. La repetición de ese único job obtuvo 133 aprobadas y 2 cierres en Q28 ES | 9 de 9 en ambos intentos |

Cada combinación de idioma y dispositivo de Q28 en Firefox pasó en al menos uno de los dos intentos sobre el mismo SHA. Actions conserva conclusión **failure** y Q28 queda parcial por falta de una ejecución reproducible sin cierres en Firefox. Hay 16 informes axe custodiados sin infracciones detectadas en los estados auditados. Los resultados inconclusos de contraste siguen remitidos a revisión humana. [Intento 1, Firefox](evidencias/E/firefox-intento-1.json) · [Intento 2, Firefox](evidencias/E/firefox-intento-2.json) · [Informes axe](evidencias/E/axe.json)

Pasaron 61 pruebas Vitest, 122 de MOI, 36 del generador del libro, la concordancia de los oráculos, los casos de carrera Q20 y el control de aislamiento legal. TypeScript informó cero errores y cinco indicaciones preexistentes. [Contratos y consola de Actions](evidencias/E/chromium-contratos.json) · [Q20](evidencias/E/q20-carrera.json) · [Aislamiento legal](evidencias/E/legal-isolation.json)

## Evidencias y matrices

- [63 FID](correctivos.csv), [113 observaciones HV](HV-FID.csv) y [ocho reservas AB-R](AB-R.csv). Se conservan siete PASS históricos y los resultados de A+B en columnas separadas.
- [254 requisitos](requisitos.csv), [40 capacidades](capacidades.csv), [32 grupos Q](grupos-qa.csv), [16 requisitos CAS](CAS.csv), [18 criterios VIS](VIS.csv) y [12 controles ACC-D](ACC-D.csv). Cada fila conserva fuente, oráculo y resultados previos. Los deltas distinguen la evidencia parcial de criterios sin validación diferencial individual. FC10 sigue diferida.
- [Capturas identificadas y huellas](indice-capturas.csv), [comparación de carga](evidencias/E/comparison.json), [incidencias por navegador y dispositivo](evidencias/E/incidencias-por-perfil.json), [resultado de copias y paridad](evidencias/E/copias-y-paridad.json), [resumen de axe](evidencias/E/axe.json) y [pares de contraste medidos](evidencias/E/contraste-opaco.json).
- [Libro PREVIEW_ONLY](evidencias/E/libro.json), [artefactos custodiados y huellas verificadas de ZIP](evidencias/E/artefactos.json), [inventario remoto de ambos intentos](evidencias/E/artefactos-remotos.json), [commits incrementales](evidencias/E/commits.txt), [diff técnico](evidencias/E/diff-tecnico.txt) y [verificación de custodia](custodia.md).

Q31 compara A+B y el candidato con el mismo navegador y runner. Home ES/EN conserva el mismo HTML generado y el demostrador sigue cargándose bajo demanda. Experimenta y Experiment transfirieron 2.804 bytes más antes de abrir el espacio de trabajo en la muestra. Los tiempos son descriptivos para una ejecución por origen y ruta. Las verificaciones de libro utilizaron los mismos parámetros que la guía, en runners Linux, y produjeron manifiestos idénticos con 472 entradas. Los bloques Bash de la guía también se comprobaron con `bash -n`. [Carga comparada](evidencias/E/comparison.json) · [Manifiesto del libro](evidencias/E/libro-manifest.json)

## Reservas para recepción

La cobertura automatizada queda limitada a los perfiles y tareas documentados. Dirección mantiene el cotejo de fidelidad visual, terminología, lector de pantalla, táctil, foco, contraste y capacidad de interpretar los recorridos. La guía pública del demostrador continúa pendiente de URL localizada autorizada en PT4.11. [Tareas de revisión humana](REVISION-HUMANA.md) · [Ocho controles](ACC-humana.csv)

El núcleo y los fixtures conservan su identidad con A+B. Perfil 3 operativo y alcance exhaustivo del oráculo. La completitud de la enumeración se informa por separado. Los perfiles 1 y 2 quedan para las referencias históricas que admiten replay versionado. CLINIC-001 continúa como caso ficticio con formalización computacional pendiente. Sus cifras son descriptivas y el plan A7 conserva carácter de propuesta.

Dirección decide la aceptación en PT4.11. [Control presupuestario final](CONTROL-E.md)
