# DEC-WEB-PT4.3-INTEG-001 · Control de ejecución

[Mandato registrado](https://github.com/jcarmonabastida-pixel/TGCV/commit/267dc570caf22cf1e5cf506695a97142c5f47497) · 14 de diciembre de 2026 UTC. [Antecedentes, admisión y custodia](PT4.3-QA-001-REV-001-RETORNO.md). [Ficha de revisión humana ES/EN](DEC-WEB-PT4.3-INTEG-001-HUMANA.md).

## Corte previo a publicación

- F1 remota web/pt1-1-continuidad sigue en d82330cd8b396030c664c5fea8a5e271dba83463. Sujeto local limpio 412b1810be43c91d1d34dab1d7b900c5414b9862, árbol b18d938f2c99155406f125515bf89b9ea76e1a72. 13 rutas. Sin cambio en el Playground. No hace falta componer con otro árbol mientras F1 permanezca idéntica.
- Coordinador local 662f882fd274c133d60701da973a6ff83710a2c9, árbol f2823a74af29fb213b63d89b487ac0a5e83710c6, base 005a19ee16af7e9aa8ffd091fb589f01fa7f393e. 14 rutas. Se comparó cada elemento con el ZIP recibido y se verificó SHA256SUMS. Plantilla idéntica en la ruta registrada. Actionlint conforme. Sin incorporar el ZIP ni pruebas privadas. Dos paquetes Git incrementales locales verificados, independientes de los árboles de trabajo.
- Diffs de ambos objetos revisados para difusión técnica. Sin secretos detectados ni datos de participantes. Coinciden interfaz de despacho y preparación del control histórico. Comprobados los filtros push de ambos árboles definitivos, sin coincidencias con las referencias y cambios previstos. No hay eventos create ni workflow_run en esos árboles. El resultado no cubre automatismos externos.
- El workflow 445678261 está activo. La consulta de reglas efectivas para ambos nombres dio listas vacías. La solicitud única de protección específica sin bypass, prohibiendo actualizaciones, borrado y force push, recibió HTTP 403 Resource not accessible by integration. GitHub indicó administration=write. No se repitió la escritura. La respuesta se refiere a esta credencial. No invalida los permisos generales del propietario. Las lecturas de política de Actions y hooks también devolvieron 403. No se ha derivado autorización de esos errores.
- STOP antes de publicar, reservar o despachar. La autorización existe. Falta protección efectiva y acreditación residual de política, operador, automatismos, capacidad y coste. El propietario puede actuar con su sesión sin transferir credenciales. Solicitud única cursada. La regla debe permitir creación inicial controlada y bloquear cambios posteriores. Confirmar en ambos nombres y verificar de nuevo tras la creación. No sustituir por ejecución sobre main.
- Contador 0/1. Sin run, resultado hospedado, originales de ejecución, custodia ni promoción remota de Home en este corte. Se comprobó localmente el fraccionamiento autorizado con un fichero de prueba de 50 331 651 bytes, recomposición exacta de dos volúmenes y rechazo de alteración. No constituye custodia real. El destino necesita confirmación de Actions deshabilitado independiente de la de Exchange.

## A1–A13 · Alcance del dictamen

Se conserva la [matriz completa de controles](PT4.3-QA-001-PREFLIGHT-RETORNO.md). Ningún resultado previo se transforma en resultado hospedado.

| Criterios | Evidencia previa conservada | Dictamen actual |
|---|---|---|
| A1, A2 | Apertura, retorno, veto, permiso e integridad estructural | Favorable en Cloud, pendiente hospedada |
| A3, A4 | Comparación triple y mecanismos de realización | Favorable en el alcance ensayado, pendiente hospedada y revisión editorial y científica aplicable |
| A5 | Nueve perfiles, seis contrastes y 45 magnitudes | Cotejo conforme, pendiente regresión hospedada |
| A6, A7 | Abstención, integridad, H3, contingencia y recuperación | OBS-01 y OBS-02 aceptadas, pendiente batería hospedada |
| A8, A9 | Teclado, axe, motores y anchos | Parcial, pendiente hospedada y revisión humana de accesibilidad y dispositivos |
| A10 | Explicaciones y estados | Reserva de comprensión humana |
| A11 | Mediciones incrementales de laboratorio | Favorable en laboratorio previo, pendiente nueva medición hospedada |
| A12 | Montaje Astro bilingüe sobre F1 | Regresión global y promoción aislada pendientes |
| A13 | Protocolo bilingüe | Sin resultados humanos en esta actuación |

## Visualización

Las capturas del expediente COR de 1280 y 360 píxeles en ambos idiomas corresponden al candidato conservado. Se cotejaron con el objeto de transferencia anterior. Para revisar el candidato construido en Cloud, servir localmente web/dist del checkout verificado, con enlace exclusivo a 127.0.0.1. Abrir / y /en/ y seguir Cuatro conceptos → Nuevas posibilidades → Áreas de oportunidad. Conmutar idioma tras comparar perfiles. Conservar Hero independiente. Tras QA favorable, promover el objeto exacto en rama aislada si F1 sigue igual o identificar y validar las diferencias del compuesto, sin esperar al cierre de las reservas humanas.

## Protección efectiva acreditada · 14 de diciembre de 2026 UTC

Dirección acredita la creación por el propietario del [ruleset 29440002](https://github.com/jcarmonabastida-pixel/TGCV/rules/29440002), activo y limitado a las dos referencias de evaluación, sin actores exentos. Resuelto el impedimento de protección del corte anterior. La denegación de escritura al conector se conserva como antecedente. No se repitió la creación.

Comprobación independiente antes de publicar mediante GET /repos/jcarmonabastida-pixel/TGCV/rules/branches/{branch}. Ambas consultas devolvieron exclusivamente las tres reglas del repositorio con ID 29440002.

| Referencia | Actualización | Borrado | Force push | Creación |
|---|---|---|---|---|
| web/pt4-3-cor-001 | update | deletion | non_fast_forward | sin restricción de creación |
| qa/pt4-3-preflight-001 | update | deletion | non_fast_forward | sin restricción de creación |

Las dos ramas todavía no existían al consultar. La protección previa queda acreditada. Tras publicar habrá que verificar ambas puntas y la marca de protección sobre los objetos creados. La autorización agrupada sigue vigente. La intervención del propietario para la protección ha terminado.

Continúan pendientes únicamente las condiciones administrativas no visibles, incluidos política de Actions y retención, automatismos externos, operación efectiva, coste adicional cero y configuración del destino de custodia. La API devolvió 403 en las consultas de Actions de TGCV y del destino, hooks y consumo. La interfaz de Cloud requiere autenticación. No se infieren resultados de los 403. Sin publicación técnica, reserva ni despacho en este corte. PT1.2 avanza por separado y su última actualización documental se conserva.

## Publicación verificada y reserva exclusiva · 14 de diciembre de 2026 UTC

El propietario confirma Actions habilitado en TGCV, ausencia de automatismos externos incompatibles, GitHub Free, TGCV público y Actions deshabilitado en el destino de custodia. Queda sustituido el STOP de protección y publicación.

- [Facturación oficial](https://github.com/github/docs/blob/46d01f663ac417d2cbea55cea18891e676ca95be/content/billing/concepts/product-billing/github-actions.md) y [alcance](https://github.com/github/docs/blob/46d01f663ac417d2cbea55cea18891e676ca95be/data/reusables/actions/actions-billing.md). Uso gratuito de Actions con runner estándar en el repositorio público. La medición de almacenamiento de artefactos contra la franquicia privada no se traslada a este run público. Sin larger runners, caché compartida, LFS, paquetes de pago ni API de pago. Coste adicional previsto cero por clase de uso, sin inferir saldo de facturación.
- [Límites](https://github.com/github/docs/blob/46d01f663ac417d2cbea55cea18891e676ca95be/content/actions/reference/limits.md). Free admite 20 jobs estándar concurrentes y seis horas por job hospedado. Cero runs de TGCV en curso, cola, espera, pendientes o solicitados al corte. La asignación efectiva se comprueba en el run. Un único ubuntu-24.04, 120 minutos y control inicial de 10 GiB.
- [Run previo 48918074368](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48918074368) exitoso sobre d717c36831c7a203ec7cdc15c79bc23351f36e63. Mismos tres SHA oficiales de checkout, setup-node y upload-artifact. Ambos artefactos creados el 12 y con expiración el 19 de diciembre. Evidencia operativa de admisión y retención, sin atribuirse lectura administrativa. Mantener 512 MiB y siete días.
- Custodia en Git ordinario privado con acceso de escritura y lectura, repositorio activo y ruta nueva disponible. [Límites de Git](https://github.com/github/docs/blob/46d01f663ac417d2cbea55cea18891e676ca95be/content/repositories/creating-and-managing-repositories/repository-limits.md) de 100 MB por objeto y 2 GB por push. Volúmenes de 48 MiB si procede. La consulta de reglas privadas está restringida por plan. No cambiar plan ni visibilidad. Acreditar custodia solo por relectura de originales.
- Publicados y recuperados [coordinador](https://github.com/jcarmonabastida-pixel/TGCV/commit/662f882fd274c133d60701da973a6ff83710a2c9) y [candidato](https://github.com/jcarmonabastida-pixel/TGCV/commit/412b1810be43c91d1d34dab1d7b900c5414b9862) en las dos ramas protegidas. API protected true en ambas. Árbol candidato y workflow idénticos. Cero runs derivados de las creaciones.

**Reserva PT4.3-INTEG-001/1 de 1.** Operador Codex Cloud. Workflow 445678261, ref qa/pt4-3-preflight-001 en 662f882fd274c133d60701da973a6ff83710a2c9, candidate_branch web/pt4-3-cor-001, candidate_sha 412b1810be43c91d1d34dab1d7b900c5414b9862, árbol b18d938f2c99155406f125515bf89b9ea76e1a72, mode full. Marca temporal de reserva en el commit de esta entrada. Sin despacho paralelo ni reintento. Reconciliar incertidumbre por lectura.

## Ejecución única · 14 de diciembre de 2026 UTC

Reserva [e7145c76](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7145c76ea4aa3f1e45b17ab43eb84081a1aca15). Petición única a las 09:04:01 UTC, respuesta HTTP 204. [Run 49250268445](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49250268445), creado a las 09:04:02 UTC, workflow_dispatch 445678261, intento 1, job 151518289905. Referencia y SHA de coordinación conformes. Runner asignado. El intento queda consumido con independencia del resultado.

## Resultado hospedado · 14 de diciembre de 2026 UTC

**Favorable en el alcance automatizado.** [Job 151518289905](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49250268445/job/151518289905) de 09:04:07 a 09:15:23 UTC, 11 min 16 s. Un solo intento, un job, todos los pasos con éxito. Se verificaron por API y log de job las identidades de coordinador y sujeto, árbol y padres, sonda AppArmor con Seccomp y espacio PID, y retirada del perfil. Identidad de entrada y salida coincidentes. Se conserva el dictamen independiente de las reservas humanas.

| Criterio | Resultado observado |
|---|---|
| A1 y A2 | PASS técnico. Apertura y retorno, permisos, veto y rechazo estructural. |
| A3 y A4 | PASS técnico. Perfiles, mecanismos, comparación y P1-L ES/EN. No sustituye aprobación editorial y científica humana. |
| A5 | PASS. Nueve perfiles, seis contrastes y 45 magnitudes contra referencia bloqueada. |
| A6 y A7 | PASS técnico. Diez condiciones por motor e idioma, 60 recuperaciones. H3, abstención y contingencia. |
| A8 | Parcial. Teclado, accesibilidad automatizada y estados de fallo superados. Pendientes lector real y revisión WCAG humana. |
| A9 | Parcial. 24 combinaciones adicionales y 108 capturas validadas por el coordinador. Pendientes dispositivos y zoom real. |
| A10 | Comprensión pendiente de evaluación humana. |
| A11 | PASS en laboratorio. Cuatro series, 80 cargas y 120 interacciones. No representa INP de campo. |
| A12 | PASS en el candidato. 14 unitarias y contratos. Inventario 531 E2E y 90 de accesibilidad con 72 específicos incluidos. 567 aprobados y exactamente 54 exclusiones nominativas previstas por dispositivo, sin reintentos. |
| A13 | Pendiente de participantes. Usar la ficha bilingüe sin simular resultados. |

Valores p75 por serie. El incremento se calcula frente al control de F1 original.

| Ancho e idioma | LCP control → candidato (ms) | Δ LCP (ms) | CLS candidato | Δ CLS | Δ bytes | Interacción aproximada (ms) |
|---|---|---:|---:|---:|---:|---:|
| 360 ES | 444 → 452 | 8 | 0,001126 | 0 | 9972 | 17,4 |
| 360 EN | 444 → 464 | 20 | 0,000877 | 0 | 9957 | 17,6 |
| 1280 ES | 448 → 468 | 20 | 0,001452 | 0 | 9972 | 18,7 |
| 1280 EN | 864 → 876 | 12 | 0,001579 | 0 | 9957 | 18,2 |

[Artefacto 16733752089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49250268445/artifacts/16733752089), pt43-49250268445-1, 73 100 956 bytes, expiración 21 de diciembre de 2026 a las 09:15:16 UTC. SHA-256 comunicado por GitHub y cotejado con el log 9bd1bde582820c2ea4399b8e9e31eece4a4e90807f0c49cb2f82b9cca000aadb. SHA-256 interior registrado 5c26962f978322714c22871f569fa1fe5e6a54df1107054308b5890ee0316b31. La custodia permanente se acredita por separado mediante recuperación por commit.

## Integración técnica aislada de Home · 14 de diciembre de 2026 UTC

[Home integrada](https://github.com/jcarmonabastida-pixel/TGCV/tree/integration/home-pt4-3-001/web) en integration/home-pt4-3-001. F1 seguía en d82330cd. Promoción directa del objeto aprobado por el run, sin crear otro commit técnico. Relectura remota Git y API conforme en 412b1810be43c91d1d34dab1d7b900c5414b9862 y árbol b18d938f2c99155406f125515bf89b9ea76e1a72. Diferencia de contenido vacía respecto al sujeto. Sin nueva ejecución ni despliegue. Main permanece en d717c36831c7a203ec7cdc15c79bc23351f36e63. La incidencia de descarga para custodia se trata independientemente de los resultados completos del job.

| Home completa | Escritorio | Móvil |
|---|---|---|
| Español | [1280 px](PT4.3-INTEG-001/home-es-1280.png) | [360 px](PT4.3-INTEG-001/home-es-360.png) |
| English | [1280 px](PT4.3-INTEG-001/home-en-1280.png) | [360 px](PT4.3-INTEG-001/home-en-360.png) |

Capturas locales complementarias de Chromium con sandbox sobre el build del mismo candidato, sin interfaz del navegador. Se comprobó un Playground dentro de Nuevas posibilidades, un enlace de idioma en cabecera, tres casos comparados, idioma de documento, orden de secciones y ancho sin desbordamiento en los cuatro escenarios. El activo pendiente de Hero permanece independiente.

Para revisar, obtener esa rama en un directorio de trabajo nuevo, cotejar el SHA y entrar en web. Con Node 22.23.5 y npm 10.9.9 ejecutar npm ci --engine-strict --strict-peer-deps --include=optional, npm run build y ./node_modules/.bin/astro preview --host 127.0.0.1. Abrir la dirección local indicada en / y /en/. Tras Cuatro conceptos, comparar los tres casos y cambiar de idioma. Revisar la sección de oportunidades a continuación. Sin sitio público. Permanecen la [evaluación experta y las sesiones reales](DEC-WEB-PT4.3-INTEG-001-HUMANA.md) y el dictamen humano definitivo.

## Primer acuse de custodia · 14 de diciembre de 2026 UTC

Custodia parcial verificada en destino privado por clonación independiente de la revisión 30f86217d83976ab81337107761264e8b4478110. Cuatro JSON de GitHub Actions y log textual del conector de 340 219 bytes, SHA-256 a8fc01d77e039e95d21e1cd30361972598f6c240f8bb11be2d1e4b7bc58116f8. Cotejo binario y manifiesto conformes. Las redirecciones de descarga del ZIP de artefacto y los logs originales se denegaron desde Cloud. Pendiente completar originales y recuperarlos por commit exacto. No relanzar Actions.

## Cierre de la incidencia de custodia · 14 de diciembre de 2026 UTC

Custodia permanente completada. Complemento e23b1ac686fc25cb53d0ab9b45d03966f1844ed9 en TGCV-Evidence, rama custody/pt4-3-qa-001, sin sobrescribir el primer depósito. Run 49250268445, intento 1, job 151518289905, artefacto 16733752089. Descarga del conector de GitHub con comprobación previa del host autorizado. Recuperación por clon independiente y verificación del commit remoto exacto.

| Original | Bytes | SHA-256 |
|---|---:|---|
| ZIP externo | 73100956 | 9bd1bde582820c2ea4399b8e9e31eece4a4e90807f0c49cb2f82b9cca000aadb |
| payload.zip | 73100820 | 5c26962f978322714c22871f569fa1fe5e6a54df1107054308b5890ee0316b31 |
| logs.zip | 56528 | 2d05c7bc0b0f47697c63f619ed7db4a6e69dfac4ce2710aeeb0d4dc9e39e50d1 |
| Registro del job | 340219 | a8fc01d77e039e95d21e1cd30361972598f6c240f8bb11be2d1e4b7bc58116f8 |

Recomposición binaria ordenada de 50331648 y 22769308 bytes. Huellas parciales, tamaños, comparación byte a byte, CRC, rutas seguras y 208/208 archivos internos conformes. El log de job extraído del ZIP oficial coincide con el primer depósito. Sin nueva QA ni cambios en la integración. Solo se cierra la incidencia de custodia. PT4.3 sigue pendiente de aceptación, con A8, A9, A10 y A13 abiertas.

## Restablecimiento de red · 14 de diciembre de 2026 UTC

Dirección confirma el restablecimiento de la política restringida original de 150 entradas y la retirada de los tres destinos temporales. Finalizado el uso excepcional. La consulta de la instancia ya iniciada aún muestra 153 entradas y una versión de origen distinta de la última publicada. Se registra por separado la confirmación del propietario y la falta de convergencia observada en esa instancia. No volver a utilizar las excepciones. Esta observación operativa no altera la integridad de la custodia.

## Cierre administrativo de restauración de red · 14 de diciembre de 2026 UTC

Dirección confirma el guardado definitivo de la configuración restringida original de 150 entradas y la retirada de los tres dominios temporales. La observación de Cloud de las 10:52 UTC sustituye la discrepancia anterior de 153 entradas. Modo restricted, estado enforced, observación vigente y revisión aplicada 4 de 4. Las 150 entradas configuradas, los grupos predefinidos y los 151 nombres efectivos coinciden exactamente, comparados como listas ordenadas, con la captura previa a la ampliación. El nombre adicional de la lista efectiva ya existía en el corte original. Ninguno de los tres destinos temporales figura en la política efectiva.

Se cierra la incidencia administrativa por confirmación del propietario y comprobación de la restauración efectiva. Alcance de la comprobación: Cloud reanudó la misma instancia, cuya versión de origen difiere de la última publicada. No se pudo comprobar el arranque de una segunda instancia desde esta sesión. Queda esa comprobación independiente para el próximo arranque nuevo. Sin pruebas de conectividad, descargas de originales, cambios de permisos, nuevas ejecuciones ni modificación de Home. PT4.3 permanece pendiente de aceptación con A8, A9, A10 y A13 abiertas.

## Aceptación y cierre formal · 2026-12-18

[PT4.3-CLOSE-001](PT4.3-CLOSE-001.md) registra la autorización de Dirección y cierre con reservas A8, A9, A10 y A13. La aceptación pendiente queda superada exclusivamente con esas reservas; se preservan resultados, alcance y SHA históricos. La comprobación de segunda instancia no se declara realizada. No se altera Home ni se ejecutan nuevas pruebas.

